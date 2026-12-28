---
license: apache-2.0
language:
- zh
- en
library_name: transformers
pipeline_tag: text-classification
base_model: Qwen/Qwen3-0.6B
tags:
- token-classification
- chinese
- hf-practice-demo
datasets:
- Salesforce/wikitext
model-index:
- name: hf-practice-demo-classifier
  results:
  - task:
      type: text-classification
    dataset:
      name: sample-zh-en
      type: local/sample.jsonl
    metrics:
    - name: Accuracy
      type: accuracy
      value: 0.875
    - name: F1
      type: f1
      value: 0.85
---

# 中文文本分类练习模型（示例）

## 用途
演示如何把 Hugging Face 三件套 + LoRA 串成一条可复现的发布链路。仅用于教学，不建议直接用于生产。

## 训练数据
本地 `data/sample.jsonl`（8 条中英混合样本），`train/validation/test` 确定性切分。

## 评测方法与结果
见下方 `model-index` 指标块；评测脚本与随机种子固定在仓库 `eval/` 目录。

## 局限
- 样本量极小，仅验证流程，不具备泛化能力；
- 未做长文本、方言与对抗样本测试；
- 底座许可证随 `base_model` 传递，商用前须核对 LICENSE 原文。

## 最小示例
```python
from transformers import AutoTokenizer
tok = AutoTokenizer.from_pretrained("<你的用户名>/<模型名>", revision="v1.0")
```
