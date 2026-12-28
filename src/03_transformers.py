"""练习 3 · transformers：AutoTokenizer、AutoConfig、apply_chat_template。

运行：.venv/Scripts/python.exe src/03_transformers.py
先跑 01_hub.py 把 tokenizer.json 缓存下来，这样断网也能完成本练习。
"""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
os.environ.setdefault("HF_HOME", str(ROOT / "cache"))
MODEL = "Qwen/Qwen3-0.6B"


def fallback_demo() -> None:
    """完全离线时的最小分词演示（兼容 transformers 5.27 自带的 tokenizers 0.23）。"""
    from tokenizers import Tokenizer, models, pre_tokenizers

    tok = Tokenizer(models.WordLevel(vocab={"[UNK]": 0, "hi": 1, "hello": 2}, unk_token="[UNK]"))
    tok.pre_tokenizer = pre_tokenizers.Whitespace()
    enc = tok.encode("hi hello")
    print("[离线降级] ids:", enc.ids, "| tokens:", enc.tokens)


def main() -> None:
    from transformers import AutoConfig, AutoTokenizer

    try:
        try:  # 先用本地缓存，避免镜像限流
            tok = AutoTokenizer.from_pretrained(MODEL, local_files_only=True)
            cfg = AutoConfig.from_pretrained(MODEL, local_files_only=True)
        except Exception:
            tok = AutoTokenizer.from_pretrained(MODEL)
            cfg = AutoConfig.from_pretrained(MODEL)
    except Exception as exc:
        print("AutoTokenizer 加载失败:", type(exc).__name__, str(exc)[:140])
        print("提示：先运行 01_hub.py 下载 tokenizer.json，或检查网络 / HF_ENDPOINT")
        fallback_demo()
        return

    print("模型类型:", cfg.model_type, "| 词表大小:", cfg.vocab_size)
    text = "Hello, tokenizers!"
    enc = tok(text, return_tensors=None)
    print("ids:", enc["input_ids"])
    print("token 字符串:", tok.convert_ids_to_tokens(enc["input_ids"]))
    print("decode:", tok.decode(enc["input_ids"], skip_special_tokens=True))

    # 聊天模板：LLM 推理必备
    if tok.chat_template:
        messages = [{"role": "user", "content": "用一句话解释 tokenization"}]
        rendered = tok.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
        print("聊天模板渲染:\n", rendered)
    else:
        print("该 tokenizer 未附带 chat_template")

    # 可选真实推理：需 uv add torch，并设 HF_RUN_INFERENCE=1 才会触发下载权重
    if os.environ.get("HF_RUN_INFERENCE") == "1":
        import torch
        from transformers import pipeline

        print("torch:", torch.__version__, "（开始下载模型权重，请耐心等待）")
        clf = pipeline("text-classification", model="uer/roberta-base-finetuned-dianping-chinese")
        print("分类结果:", clf("这个分词器速度很快")[0])
    else:
        print("跳过模型推理；需要时执行 uv add torch 并设 HF_RUN_INFERENCE=1")


if __name__ == "__main__":
    main()
