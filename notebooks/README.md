# Notebook 学习路线

按能力阶段分目录，编号保持全局连续。01–17 主要沿 Hugging Face 生态展开；18 补充 PyTorch 底层训练循环。

新电脑建议先在仓库根目录运行 `.\scripts\setup.ps1`。脚本根据锁文件安装主环境和 05 的独立内核，并运行全栈测试；手动设置步骤见根目录 [README](../README.md)。

## 配套入口

- [AI Engineering Lab · 独立课程站](https://logic77lhl.github.io/ai-engineering-lab/)：先按目标选路线、搜课程，再打开仓库 Notebook 实际运行；本站不嵌入其他站点。
- [全部站点 · logic77lhl](https://logic77lhl.github.io/sites/)：检索个人站点目录，发现课程之外的学习项目和在线 Demo。
- [HF 探索打卡](https://logic77lhl.github.io/hf-quest/)：规划 Hugging Face 的 42 课路径并记录探索进度；课程代码与实验见下方索引。
- [十三个尝试](https://logic77lhl.github.io/)：查看实际项目与在线 Demo；本目录聚焦课程化、可复现的练习。
- [Stanford AI 课程地图](https://logic77lhl.github.io/stanford-ai-courses/) 和 [AI Atlas](https://logic77lhl.github.io/ai-atlas/)：扩展课程来源与 AI 主题地图。

| 阶段 | 目录 | 主题 |
|---|---|---|
| 01 | [`01-foundations/`](01-foundations/) | Hub、Datasets、Transformers、最小流水线 |
| 02 | [`02-hub-tokenizers/`](02-hub-tokenizers/) | Tokenizers、Hub 搜索与缓存、tokenizer 家族、chat template |
| 03 | [`03-apps-inference/`](03-apps-inference/) | Gradio 应用、推理与部署 |
| 04 | [`04-data-training-release/`](04-data-training-release/) | LoRA 规划、流式数据、模型卡与发布 |
| 05 | [`05-rag-agents-eval/`](05-rag-agents-eval/) | RAG、Agent、评估与跟踪 |
| 06 | [`06-framework-engineering/`](06-framework-engineering/) | PyTorch 基础训练工程 |

## 运行环境

- 除 05 外，使用主环境 kernelspec `python3`（`Python (.venv)`）。
- 05 使用独立的 `tokenizers-v1` 内核。
- 18 使用主环境；需要 PyTorch 时执行 `uv sync --locked --group notebooks --extra pytorch`。
- 各 Notebook 的数据路径从仓库根目录发现。首次运行建议按编号顺序执行；GPU、网络和凭据要求在对应 Notebook 中标注。

## 课程索引

### 01 · 基础闭环

- [01 · Hugging Face Hub](01-foundations/01_huggingface_hub.ipynb)
- [02 · Datasets](01-foundations/02_datasets.ipynb)
- [03 · Transformers](01-foundations/03_transformers.ipynb)
- [04 · Mini Pipeline](01-foundations/04_mini_pipeline.ipynb)

### 02 · Hub 与 Tokenizers

- [05 · Tokenizers v1](02-hub-tokenizers/05_tokenizers_v1.ipynb)
- [06 · Hub Discovery](02-hub-tokenizers/06_hub_discovery.ipynb)
- [07 · Hub Cache and CLI](02-hub-tokenizers/07_hub_cache_and_cli.ipynb)
- [08 · Tokenizer Families](02-hub-tokenizers/08_tokenizer_families.ipynb)
- [09 · Chat Template](02-hub-tokenizers/09_chat_template.ipynb)

### 03 · 应用与推理

- [10 · Gradio Demo](03-apps-inference/10_gradio_demo.ipynb)
- [11 · Inference and Deployment](03-apps-inference/11_inference_deployment.ipynb)

### 04 · 数据、训练与发布

- [12 · LoRA Training Plan](04-data-training-release/12_training_lora_plan.ipynb)
- [13 · Streaming and Collator](04-data-training-release/13_streaming_and_collator.ipynb)
- [14 · Model Card and Release](04-data-training-release/14_model_card_and_release.ipynb)

### 05 · RAG、Agent 与评测

- [15 · RAG and Retrieval](05-rag-agents-eval/15_rag_and_retrieval.ipynb)
- [16 · Agent and Tools](05-rag-agents-eval/16_agent_and_tools.ipynb)
- [17 · Eval and Tracking](05-rag-agents-eval/17_eval_and_tracking.ipynb)

### 06 · 框架工程

- [18 · PyTorch Text Classification](06-framework-engineering/18_pytorch_text_classification.ipynb)

## Stanford 课程地图拓展（19–22）

以下是新增延伸课；原有 01–18 Notebook 保持不变。

| 编号 | 目录 | Stanford 参考 | 实战重点 |
|---|---|---|---|
| 19 | [`07-ml-foundations/`](07-ml-foundations/) | CS 229 | 切分、泛化、正则化、基线与分类评估 |
| 20 | [`08-language-modeling/`](08-language-modeling/) | CS 224N / CS 336 | 因果注意力、迷你 Transformer、下一个 token 训练 |
| 21 | [`09-agent-systems/`](09-agent-systems/) | CS 329Z / CS 329T | 工具边界、失败恢复、步数预算与离线评测 |
| 22 | [`10-inference-systems/`](10-inference-systems/) | CS 229S / CS 349D | KV cache、内存估算与本机微基准 |

### 07 · ML 基础

- [19 · CS 229 ML Foundations](07-ml-foundations/19_cs229_ml_foundations.ipynb)

### 08 · 语言模型

- [20 · CS 224N Mini Transformer](08-language-modeling/20_cs224n_mini_transformer.ipynb)

### 09 · Agent 系统

- [21 · CS 329Z Reliable Agents](09-agent-systems/21_cs329z_reliable_agents.ipynb)

### 10 · 推理系统

- [22 · CS 349D Inference Systems](10-inference-systems/22_cs349d_inference_systems.ipynb)

20 和 22 使用 PyTorch；如尚未安装，在仓库根目录执行 `uv sync --locked --group notebooks --extra pytorch`。19、21 不需要额外依赖；所有实训均不需要外部 API key。

## 软件工程基础路线（23–28）

原有 01–22 保持不变。23–28 从通用算法走到完整 Web 应用和部署工程：

| 编号 | 目录 | 内容 |
|---|---|---|
| 23 | [`11-algorithms/`](11-algorithms/) | 数据结构、复杂度、排序查找、图搜索、动态规划与贪心 |
| 24 | [`12-backend/`](12-backend/) | HTTP/REST、FastAPI、schema 验证、状态码与 API 测试 |
| 25 | [`13-databases/`](13-databases/) | SQL、关系约束、JOIN、索引、事务与参数化查询 |
| 26 | [`14-frontend/`](14-frontend/) | HTML/CSS/JavaScript、fetch、表单状态、可访问性与 XSS 基础 |
| 27 | [`15-fullstack/`](15-fullstack/) | 前端 + FastAPI + SQLite 的本地全栈应用 |
| 28 | [`16-software-engineering/`](16-software-engineering/) | 集成测试、GitHub Actions、安全边界、容器与部署检查 |

### 11 · 数据结构与算法

- [23 · Data Structures and Algorithms](11-algorithms/23_data_structures_and_algorithms.ipynb)

### 12 · 后端

- [24 · HTTP Backend API](12-backend/24_http_backend_api.ipynb)

### 13 · 数据库

- [25 · SQL and Relational Databases](13-databases/25_sql_relational_databases.ipynb)

### 14 · 前端

- [26 · Browser Frontend Fundamentals](14-frontend/26_browser_frontend_fundamentals.ipynb)

### 15 · 全栈项目

- [27 · Full-Stack AI Application](15-fullstack/27_fullstack_ai_application.ipynb)

### 16 · 工程化与部署

- [28 · Testing, Security, and Deployment](16-software-engineering/28_testing_security_deployment.ipynb)

24、27、28 使用 FastAPI/HTTP 测试依赖，在仓库根目录执行 `uv sync --locked --group notebooks --extra web`。25 使用 Python 内置 SQLite；23、26 不需额外 Python 依赖。配套可运行应用、静态前端、测试与 Docker 文件见 [`fullstack_demo/`](../fullstack_demo/)。
