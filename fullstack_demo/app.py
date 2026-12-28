from __future__ import annotations

from collections.abc import Awaitable, Callable, Iterator
from contextlib import asynccontextmanager, contextmanager
from datetime import UTC, datetime
import os
from pathlib import Path
import sqlite3

from fastapi import FastAPI, HTTPException, Query, Request, Response
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ConfigDict, Field, field_validator


APP_DIR = Path(__file__).resolve().parent
STATIC_DIR = APP_DIR / "static"
DB_PATH = Path(
    os.environ.get("HF_PRACTICE_DB_PATH", str(APP_DIR / "data" / "fullstack.sqlite3"))
)
MAX_MESSAGE_LENGTH = 2000


@contextmanager
def connect_database() -> Iterator[sqlite3.Connection]:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH, timeout=5)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    connection.execute("PRAGMA busy_timeout = 5000")
    try:
        with connection:
            yield connection
    finally:
        connection.close()


def initialize_database() -> None:
    with connect_database() as connection:
        connection.executescript(
            """
            CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY,
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY,
                conversation_id INTEGER NOT NULL
                    REFERENCES conversations(id) ON DELETE CASCADE,
                role TEXT NOT NULL CHECK (role IN ('user', 'assistant')),
                body TEXT NOT NULL CHECK (length(body) BETWEEN 1 AND 2000),
                created_at TEXT NOT NULL
            );

            CREATE INDEX IF NOT EXISTS idx_messages_conversation_id_id
                ON messages(conversation_id, id);
            """
        )


def utc_now() -> str:
    return datetime.now(UTC).isoformat(timespec="seconds")


def build_reply(message: str) -> str:
    normalized = message.casefold()
    if "return" in normalized or "退货" in message or "退款" in message:
        return "演示规则：Returns are accepted within 30 days with a receipt."
    if "shipping" in normalized or "运费" in message or "配送" in message:
        return "演示规则：Orders over $50 ship free."
    return "这是一个本地规则演示，不是真实大模型。可以试试询问退货或运费政策。"


class MessageCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    message: str = Field(min_length=1, max_length=MAX_MESSAGE_LENGTH)
    conversation_id: int | None = Field(default=None, gt=0)

    @field_validator("message")
    @classmethod
    def trim_and_require_content(cls, value: str) -> str:
        normalized = value.strip()
        if not normalized:
            raise ValueError("message must contain non-whitespace characters")
        return normalized


@asynccontextmanager
async def lifespan(_: FastAPI):
    initialize_database()
    yield


app = FastAPI(
    title="Local Full-Stack Demo",
    version="1.0.0",
    lifespan=lifespan,
)


@app.middleware("http")
async def add_security_headers(
    request: Request,
    call_next: Callable[[Request], Awaitable[Response]],
) -> Response:
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; connect-src 'self'; img-src 'self' data:; "
        "style-src 'self'; script-src 'self'; base-uri 'none'; form-action 'self'"
    )
    return response


@app.get("/api/health")
def health_check() -> dict[str, str]:
    return {"status": "ok", "service": "local-rules-demo"}


@app.post("/api/messages", status_code=201)
def create_message(payload: MessageCreate) -> dict[str, object]:
    timestamp = utc_now()
    answer = build_reply(payload.message)

    with connect_database() as connection:
        if payload.conversation_id is None:
            cursor = connection.execute(
                "INSERT INTO conversations (created_at) VALUES (?)",
                (timestamp,),
            )
            conversation_id = int(cursor.lastrowid)
        else:
            conversation_id = payload.conversation_id
            existing = connection.execute(
                "SELECT id FROM conversations WHERE id = ?",
                (conversation_id,),
            ).fetchone()
            if existing is None:
                raise HTTPException(status_code=404, detail="conversation not found")

        user_cursor = connection.execute(
            """
            INSERT INTO messages (conversation_id, role, body, created_at)
            VALUES (?, 'user', ?, ?)
            """,
            (conversation_id, payload.message, timestamp),
        )
        assistant_cursor = connection.execute(
            """
            INSERT INTO messages (conversation_id, role, body, created_at)
            VALUES (?, 'assistant', ?, ?)
            """,
            (conversation_id, answer, timestamp),
        )

    return {
        "conversation_id": conversation_id,
        "user_message": {
            "id": int(user_cursor.lastrowid),
            "role": "user",
            "body": payload.message,
            "created_at": timestamp,
        },
        "assistant_message": {
            "id": int(assistant_cursor.lastrowid),
            "role": "assistant",
            "body": answer,
            "created_at": timestamp,
        },
    }


@app.get("/api/messages")
def list_messages(
    conversation_id: int = Query(gt=0),
    limit: int = Query(default=50, ge=1, le=100),
    before_id: int | None = Query(default=None, gt=0),
) -> dict[str, object]:
    with connect_database() as connection:
        conversation = connection.execute(
            "SELECT id FROM conversations WHERE id = ?",
            (conversation_id,),
        ).fetchone()
        if conversation is None:
            raise HTTPException(status_code=404, detail="conversation not found")

        if before_id is None:
            rows = connection.execute(
                """
                SELECT id, role, body, created_at
                FROM messages
                WHERE conversation_id = ?
                ORDER BY id DESC
                LIMIT ?
                """,
                (conversation_id, limit),
            ).fetchall()
        else:
            rows = connection.execute(
                """
                SELECT id, role, body, created_at
                FROM messages
                WHERE conversation_id = ? AND id < ?
                ORDER BY id DESC
                LIMIT ?
                """,
                (conversation_id, before_id, limit),
            ).fetchall()

    messages = [dict(row) for row in reversed(rows)]
    return {"conversation_id": conversation_id, "messages": messages}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
