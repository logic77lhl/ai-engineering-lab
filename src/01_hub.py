"""练习 1 · huggingface_hub：缓存目录、模型元信息、下载单文件、离线模式。

运行：.venv/Scripts/python.exe src/01_hub.py
"""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
os.environ.setdefault("HF_HOME", str(ROOT / "cache"))
MODEL = "Qwen/Qwen3-0.6B"


def main() -> None:
    import huggingface_hub
    from huggingface_hub import HfApi, hf_hub_download

    print("huggingface_hub:", huggingface_hub.__version__)
    print("HF_HOME:", os.environ["HF_HOME"])
    print("HF_ENDPOINT:", os.environ.get("HF_ENDPOINT", "https://huggingface.co"))

    # 1) 查询模型信息（需要联网；国内慢可设 HF_ENDPOINT=https://hf-mirror.com）
    try:
        info = HfApi().model_info(MODEL)
        print("模型可访问:", info.id, "| 仓库文件数:", len(info.siblings))
    except Exception as exc:
        print("联网查询失败（可设 HF_ENDPOINT，或用本地缓存）:", type(exc).__name__, str(exc)[:120])
        return

    # 2) 只下载 tokenizer.json，不拉几 GB 的模型权重
    path = hf_hub_download(MODEL, "tokenizer.json")
    print("tokenizer.json 已缓存:", path)

    # 3) local_files_only=True：断网也能读缓存
    offline = hf_hub_download(MODEL, "tokenizer.json", local_files_only=True)
    print("离线读取同一文件:", offline)

    # 4) 查看缓存里有哪些仓库
    try:
        print("缓存仓库数:", len(huggingface_hub.scan_cache_dir().repos))
    except Exception as exc:
        print("缓存扫描跳过:", type(exc).__name__)


if __name__ == "__main__":
    main()
