"""练习 2 · datasets：读本地 jsonl、map 派生列、filter 过滤、保存与重载。

运行：.venv/Scripts/python.exe src/02_datasets.py
完全离线可跑，数据来自 data/sample.jsonl。
"""

from pathlib import Path

from datasets import Dataset

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "sample.jsonl"
OUT = ROOT / "data" / "processed"


def main() -> None:
    ds = Dataset.from_json(str(DATA))
    print("数据集:", ds)
    print("首条样本:", ds[0])

    # map 会对每一行执行函数，结果自动缓存
    ds = ds.map(lambda row: {"char_len": len(row["text"])})
    print("列:", ds.column_names, "| 字符长度:", ds["char_len"])

    # filter 按条件筛选
    positive = ds.filter(lambda row: row["label"] == "positive")
    print("正样本数:", len(positive), "/", len(ds))

    # 落盘为 Arrow 格式，下次直接 load_from_disk
    ds.save_to_disk(str(OUT))
    reloaded = Dataset.load_from_disk(str(OUT))
    print("重载成功:", reloaded)

    # 联网进阶（取消注释即可）：
    # from datasets import load_dataset
    # imdb = load_dataset("imdb", split="train[:100]")
    # print(imdb[0])


if __name__ == "__main__":
    main()
