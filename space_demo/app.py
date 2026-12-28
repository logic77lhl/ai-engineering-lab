import gradio as gr
from transformers import AutoTokenizer

MODEL = "Qwen/Qwen3-0.6B"

def load_tokenizer():
    try:
        return AutoTokenizer.from_pretrained(MODEL, local_files_only=True)
    except Exception:
        return AutoTokenizer.from_pretrained(MODEL)

tok = load_tokenizer()

def analyze(text):
    ids = tok(text, add_special_tokens=False)["input_ids"]
    pieces = tok.convert_ids_to_tokens(ids)
    detail = "\n".join(f"{i:3d} | {tid:>8} | {p}" for i, (tid, p) in enumerate(zip(ids, pieces)))
    return f"token 数：{len(ids)}", detail

demo = gr.Interface(
    fn=analyze,
    inputs=gr.Textbox(label="输入文本", value="Hello world 你好"),
    outputs=[gr.Textbox(label="统计"), gr.Textbox(label="明细", lines=10)],
    title="Token 分析 Demo",
)
demo.queue(default_concurrency_limit=4)
if __name__ == "__main__":
    demo.launch()
