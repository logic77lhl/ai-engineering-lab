import tempfile
import unittest
from pathlib import Path

from fastapi.testclient import TestClient

from fullstack_demo import app as app_module


class FullStackApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp_dir = tempfile.TemporaryDirectory()
        app_module.DB_PATH = Path(cls.temp_dir.name) / "test.sqlite3"
        cls.client_context = TestClient(app_module.app)
        cls.client = cls.client_context.__enter__()

    @classmethod
    def tearDownClass(cls):
        cls.client_context.__exit__(None, None, None)
        cls.temp_dir.cleanup()

    def test_health_and_frontend(self):
        health = self.client.get("/api/health")
        self.assertEqual(health.status_code, 200)
        self.assertEqual(health.json()["status"], "ok")
        self.assertIn("Content-Security-Policy", health.headers)

        page = self.client.get("/")
        self.assertEqual(page.status_code, 200)
        self.assertIn("本地问答工作台", page.text)
        self.assertEqual(self.client.get("/static/app.js").status_code, 200)

    def test_message_persists_and_history_is_chronological(self):
        created = self.client.post("/api/messages", json={"message": "我想了解退货政策"})
        self.assertEqual(created.status_code, 201)
        payload = created.json()
        conversation_id = payload["conversation_id"]
        self.assertIn("30 days", payload["assistant_message"]["body"])

        follow_up = self.client.post(
            "/api/messages",
            json={"message": "运费多少？", "conversation_id": conversation_id},
        )
        self.assertEqual(follow_up.status_code, 201)
        history = self.client.get(
            "/api/messages",
            params={"conversation_id": conversation_id, "limit": 4},
        )
        self.assertEqual(history.status_code, 200)
        messages = history.json()["messages"]
        self.assertEqual(
            [message["role"] for message in messages],
            ["user", "assistant", "user", "assistant"],
        )
        self.assertIn("ship free", follow_up.json()["assistant_message"]["body"])

    def test_invalid_input_missing_conversation_and_parameterized_text(self):
        self.assertEqual(self.client.post("/api/messages", json={"message": "   "}).status_code, 422)
        self.assertEqual(self.client.post("/api/messages", json={"message": "x" * 2001}).status_code, 422)
        self.assertEqual(self.client.post("/api/messages", json={"message": "ok", "extra": 1}).status_code, 422)
        self.assertEqual(
            self.client.post(
                "/api/messages",
                json={"message": "hello", "conversation_id": 999999},
            ).status_code,
            404,
        )

        text = "'; DROP TABLE messages; --"
        created = self.client.post("/api/messages", json={"message": text})
        self.assertEqual(created.status_code, 201)
        history = self.client.get(
            "/api/messages",
            params={"conversation_id": created.json()["conversation_id"]},
        )
        self.assertEqual(history.json()["messages"][0]["body"], text)

    def test_pagination_bounds_are_validated(self):
        response = self.client.get(
            "/api/messages",
            params={"conversation_id": 1, "limit": 1000},
        )
        self.assertEqual(response.status_code, 422)


if __name__ == "__main__":
    unittest.main()
