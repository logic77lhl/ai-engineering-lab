"""练习 4 · 三件套串起来：读数据 -> 找 tokenizer -> 批量分词 -> 统计长度分布。

运行：.venv/Scripts/python.exe src/04_mini_pipeline.py
"""

import os
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
os.environ.setdefault("HF_HOME", str(ROOT / "cache"))
MODEL = "Qwen/Qwen3-0.6B"


def main() -> None:
    # 1) datasets：读取本地语料
    from datasets import Dataset

    ds = Dataset.from_json(str(ROOT / "data" / "sample.jsonl"))
    texts = ds["text"]

    # 2) huggingface_hub + transformers：优先用真实 tokenizer
    from transformers import AutoTokenizer

    try:
        try:  # 先用本地缓存，避免镜像限流
            tok = AutoTokenizer.from_pretrained(MODEL, local_files_only=True)
        except Exception:
            tok = AutoTokenizer.from_pretrained(MODEL)
        source = f"AutoTokenizer({MODEL})"
    except Exception:
        from tokenizers import Tokenizer, models, pre_tokenizers

        tok = Tokenizer(models.WordLevel(vocab={"[UNK]": 0}, unk_token="[UNK]"))
        tok.pre_tokenizer = pre_tokenizers.Whitespace()
        source = "离线迷你 WordLevel（仅演示流程）"

    # 3) 批量分词并统计
    if hasattr(tok, "encode_batch"):
        lengths = [len(tok.encode(t).ids) for t in texts]
    else:
        lengths = [len(tok(t, add_special_tokens=False)["input_ids"]) for t in texts]

    print("tokenizer 来源:", source)
    print("样本数:", len(texts), "| token 数分布:", dict(Counter(lengths)))
    print("最长:", max(lengths), "| 平均:", round(sum(lengths) / len(lengths), 2))

    # 4) 把 token 数写回数据集并保存
    ds = ds.add_column("token_len", lengths)
    ds.save_to_disk(str(ROOT / "data" / "processed"))
    print("已把 token_len 列写回并保存到 data/processed")


if __name__ == "__main__":
    main()
