# AI Engineering Lab

AI 与软件工程系统化实战课程，涵盖 Hugging Face、PyTorch、基础算法、后端、数据库、前端与全栈工程。

课程参考 `hf-quest`、Stanford AI 课程地图及 Hugging Face 官方课程/文档。
01–04 建立基础闭环；**05–17 以实验任务、对照基线、失败分析和验收标准重构**；
18–28 延伸到 PyTorch、机器学习/Agent 推理与通用软件工程。参考官方文档及 Hugging Face、Sentence Transformers、Gradio 等开源仓库。
Notebook 中的估算、模拟和可选硬件路径均明确标注，不把示例结果当作实测结论。

## 新电脑快速复现（Windows）

仓库公开，可直接克隆。需要 Git、VS Code 和 `uv`；`uv` 会安装项目指定的 Python 3.13。

```powershell
git clone https://github.com/logic77lhl/ai-engineering-lab.git
Set-Location ai-engineering-lab
.\scripts\setup.ps1
```

脚本按提交的锁文件创建主环境、Web/PyTorch 依赖和独立的 Tokenizers v1 环境，注册 05 使用的 Tokenizers v1 内核，并运行全栈测试与依赖自检。VS Code 会从工作区自动发现 `.venv`。首次安装需要网络；PyTorch 会增加下载时间。没有 NVIDIA GPU 也能完成 CPU 教学练习。只想装轻量主环境时运行 `.\scripts\setup.ps1 -SkipPyTorch`；18、20、22 将需要另外安装 PyTorch。

后续更新或手动重建主环境时，在仓库根目录运行：

```powershell
uv sync --locked --group notebooks --extra web --extra pytorch
```

`uv.lock` 固定 Python 包版本；`requirements-tokenizers-v1.lock` 单独固定 05 的预发布 Tokenizers 环境。真实 gated/私有模型或外部推理服务仍可能需要网络和 `HF_TOKEN`，普通本地练习不需要 API key。

## 配套学习入口与项目展示

- [AI Engineering Lab · 独立课程站](https://logic77lhl.github.io/ai-engineering-lab/)：按目标选路线、搜索 28 篇实战 Notebook，课程链接直接进入 GitHub 源码；不嵌入其他站点。
- [全部站点 · logic77lhl](https://logic77lhl.github.io/sites/)：所有站点的分类目录，可按分类、技术栈和描述检索；用它发现其他可体验项目。
- [HF 探索打卡 · Hugging Face 系统学习路径](https://logic77lhl.github.io/hf-quest/)：42 课学习路径、12 个探索任务与个人进度记录；用于规划和打卡，本仓库提供配套实验。
- [logic77lhl · 十三个尝试](https://logic77lhl.github.io/)：13 个项目与 7 个在线 Demo 的作品集和项目复盘；用于查看课程之外的实际作品，本仓库侧重可复现的学习过程。
- [Stanford AI 课程地图](https://logic77lhl.github.io/stanford-ai-courses/)：按课程脉络探索 AI/ML 主题，与本仓库的课程实验互相参照。
- [AI Atlas · AI 系统地图](https://logic77lhl.github.io/ai-atlas/)：AI 概念关系与边界的地图，适合补充课程索引之外的全局视角。

### Notebook 的网页阅读与实际运行

课程站的“网页阅读”是从仓库 `.ipynb` 自动生成的只读页面，便于先浏览代码、说明和已保存输出；旁边的“Notebook 源码”仍是唯一需要维护、可在本地执行的原始文件。阅读页按传统 Notebook 方式区分输入代码与已保存输出，提供章节锚点和前后课跳转。网页不会执行单元格，也不会把未运行的结果伪装成实测。生成页会过滤依赖本机服务的交互输出、隐藏 Notebook 中的绝对本机路径，并把指向仓库文件的相对链接转换成源码链接。

本地预览网站时，在仓库根目录执行：

```powershell
$env:UV_PROJECT_ENVIRONMENT = ".venv-site"
uv sync --locked --only-group notebooks --no-install-project
uv run --locked --no-sync python scripts/build_site_notebooks.py
uv run --locked --no-sync python -m http.server 8000 --directory site
```

这会使用独立的 `.venv-site/`，不改动 `.venv/` 的课程运行环境。随后打开 <http://127.0.0.1:8000>。GitHub Actions 会在课程、Notebook 或阅读器构建依赖更新时，自动生成页面并部署；日常写 Notebook 仍在 Jupyter 中进行，毋须手工维护 HTML 副本。`nbconvert` 已纳入 `notebooks` 依赖组，因此标准 setup 也能直接运行生成器。

## 环境与内核

| 项目 | 说明 |
|---|---|
| 主环境 | `.venv/`（Python 3.13）；版本由 `uv.lock` 固定，Notebook 工具在 `notebooks` dependency group |
| v1 环境 | `.venv-v1/`；由 `requirements-tokenizers-v1.lock` 固定，只供 `05_tokenizers_v1.ipynb` 使用 |
| PyTorch | setup 默认安装；轻量安装可用 `-SkipPyTorch`，之后按需执行 `uv sync --locked --group notebooks --extra pytorch` |
| Web API | 24、27、28 需要 FastAPI/HTTP 测试工具时执行 `uv sync --locked --group notebooks --extra web` |
| 内核 | `Python (.venv)`（kernelspec `python3`，01–04、06–18、19–28）与 `Python (tokenizers v1)`（kernelspec `tokenizers-v1`，仅 05） |
| 免重复选内核 | `.vscode/settings.json` 使用相对路径指向 `.venv`；安装 VS Code Python 与 Jupyter 扩展；setup 脚本会注册 05 的独立内核 |
| 缓存与镜像 | 默认使用 Hugging Face 客户端设置；可通过 `HF_ENDPOINT`、`HF_HOME` 自定义 |
| 可选训练依赖 | 真实模型推理/微调还需 `peft trl accelerate bitsandbytes`，见 12 文末 |

### 内核速查（每个 Notebook 该用哪个）

| Notebook | 内核（VS Code 右上角显示） | kernelspec 名 | 对应解释器 |
|---|---|---|---|
| 01–04、06–18、19–28 | `Python (.venv)` | `python3` | `.venv/Scripts/python.exe` |
| **05** | `Python (tokenizers v1)` | `tokenizers-v1` | `.venv-v1/Scripts/python.exe` |

> ⚠️ 两个环境不能合并：主环境 `transformers 5.27.1` 锁 `tokenizers<0.24.0,>=0.23.1`，装不了 v1。
> 05 里的 `Padding` / `Truncation` / `CompiledTokenizer` / `DecodeStream` / `set_max_threads`
> **只存在于 `.venv-v1` 的 `tokenizers 1.0.0-rc.6`**；01–04、06–28 使用主环境中的 tokenizers 0.23.3 API。

### 排错：05 报 `ImportError: cannot import name 'Padding' from 'tokenizers'`

含义：这个 Notebook 被主 `.venv`（tokenizers 0.23.3）执行了。三种修法，任选其一：

1. 点右上角内核名 → 选 **`Python (tokenizers v1)`** → 菜单 `Kernel: Restart` → 重新运行第 1 个单元格。
2. 列表里没有该内核：执行命令面板 `Developer: Reload Window`，或重新注册：
   ```powershell
   & ".\.venv-v1\Scripts\python.exe" -m ipykernel install --user --name "tokenizers-v1" --display-name "Python (tokenizers v1)"
   ```
3. 若装了 `donjayamanne.vscode-default-python-kernel`：它会让所有 Notebook 强制跟随工作区 Active Python（即 `.venv`），会盖掉 05 文件里的 kernelspec。
   本仓库有双环境，建议在扩展面板里对它选「**禁用(工作区)**」，让每个 `.ipynb` 自带的 kernelspec 生效（28 个文件都已写对，无需手动选）。

> 05 现在第 1 个单元格就是**环境自检**：再选错内核会直接报一段中文指引，而不是 `ImportError`。

## Notebook 清单

| 编号 | 文件 | 主题 | 内核 |
|---|---|---|---|
| 01 | [01_huggingface_hub.ipynb](notebooks/01-foundations/01_huggingface_hub.ipynb) | Hub 元信息 / 下载 / 离线缓存 | `python3` |
| 02 | [02_datasets.ipynb](notebooks/01-foundations/02_datasets.ipynb) | `Dataset.from_json` / `map` / `filter` / 落盘重载 | `python3` |
| 03 | [03_transformers.ipynb](notebooks/01-foundations/03_transformers.ipynb) | `AutoTokenizer` / `AutoConfig` / chat template / 特殊符 | `python3` |
| 04 | [04_mini_pipeline.ipynb](notebooks/01-foundations/04_mini_pipeline.ipynb) | 三件套串联：读数据 → 分词 → 长度统计 → 写回 | `python3` |
| 05 | [05_tokenizers_v1.ipynb](notebooks/02-hub-tokenizers/05_tokenizers_v1.ipynb) | **Tokenizers v1 完整流水线**、compile、Padding/Truncation、DecodeStream、DLPack、tokenizer.json 2.0 | `tokenizers-v1` |
| 06 | [06_hub_discovery.ipynb](notebooks/02-hub-tokenizers/06_hub_discovery.ipynb) | 六入口、搜索语法、模型页拆解、许可证与 gated | `python3` |
| 07 | [07_hub_cache_and_cli.ipynb](notebooks/02-hub-tokenizers/07_hub_cache_and_cli.ipynb) | `snapshot_download`、`scan_cache_dir`、缓存策略、`hf` CLI、Token 权限 | `python3` |
| 08 | [08_tokenizer_families.ipynb](notebooks/02-hub-tokenizers/08_tokenizer_families.ipynb) | Qwen3 / GPT-2 / BERT / DeBERTa 四家族与五部件对比、offsets、特殊符 | `python3` |
| 09 | [09_chat_template.ipynb](notebooks/02-hub-tokenizers/09_chat_template.ipynb) | Jinja2 模板、多轮、generation prompt、自定义模板、temperature/top_p 手算 | `python3` |
| 10 | [10_gradio_demo.ipynb](notebooks/03-apps-inference/10_gradio_demo.ipynb) | Gradio Interface / Blocks / ChatInterface、队列、Space 骨架 | `python3` |
| 11 | [11_inference_deployment.ipynb](notebooks/03-apps-inference/11_inference_deployment.ipynb) | 量化格式、显存与并发估算、引擎选型、成本估算 | `python3` |
| 12 | [12_training_lora_plan.ipynb](notebooks/04-data-training-release/12_training_lora_plan.ipynb) | LoRA 参数占比、微调显存、PEFT/SFT/DPO 模板、断点续训 | `python3` |
| 13 | [13_streaming_and_collator.ipynb](notebooks/04-data-training-release/13_streaming_and_collator.ipynb) | 流式数据、DatasetDict splits、batched map、动态 padding | `python3` |
| 14 | [14_model_card_and_release.ipynb](notebooks/04-data-training-release/14_model_card_and_release.ipynb) | model card YAML、eval-results、revision、发布自检 | `python3` |
| 15 | [15_rag_and_retrieval.ipynb](notebooks/05-rag-agents-eval/15_rag_and_retrieval.ipynb) | RAG 全链路：切分、TF-IDF/BM25、Rerank、Recall@K/MRR、prompt 组装 | `python3` |
| 16 | [16_agent_and_tools.ipynb](notebooks/05-rag-agents-eval/16_agent_and_tools.ipynb) | `@tool`、`ToolCollection`、`CodeAgent` 多步循环、`ToolCallingAgent`、MCP | `python3` |
| 17 | [17_eval_and_tracking.ipynb](notebooks/05-rag-agents-eval/17_eval_and_tracking.ipynb) | 分类/困惑度/检索指标、Bootstrap 置信区间、Trackio 实验记录、Lighteval 模板 | `python3` |
| 18 | [18_pytorch_text_classification.ipynb](notebooks/06-framework-engineering/18_pytorch_text_classification.ipynb) | PyTorch Dataset/DataLoader、训练循环、验证、错误分析、checkpoint | `python3`（需 `uv sync --extra pytorch`） |

## 项目目录

```text
data/            小型练习数据与生成产物
notebooks/       按学习路径分组的交互式教程（详见 notebooks/README.md）
src/             01–04 基础练习的脚本版
space_demo/      可独立启动的 Gradio Space 示例
fullstack_demo/  FastAPI + SQLite + 浏览器前端的本地全栈练习
pyproject.toml   主环境依赖；PyTorch 与 Web API 为可选 extra
```

## 附带的真实产物

- `space_demo/`：`app.py` + `requirements.txt` + `README.md`，可直接 `hf upload ... --repo-type space` 的最小 Gradio Space
- `data/tokenizer_v1_demo.json`：05 生成的 `tokenizer.json` 2.0 文件
- `data/lora_config.json`、`data/training_args_demo.json`：12 生成的 LoRA 与训练配置
- `data/release_demo/README.md`、`data/release_demo/eval_results.yaml`：14 生成并校验的 model card 与评测块
- `src/01_hub.py` ~ `04_mini_pipeline.py`：与 01–04 对应的脚本版练习

## hf-quest 42 课逐课映射

标记说明：**已落地** = 有可运行代码与真实输出；**模板** = 代码模板/估算已给，需装 torch 或 GPU 实跑；**本人操作** = 网页/账号/社区动作，需你自己完成。

### L0 起步 · 认路（6 课）

| 课 | 标题 | 状态 | 落点 |
|---|---|---|---|
| l0-1 | 注册账号并完善 profile | 本人操作 | 06 文末打卡清单 |
| l0-2 | 认清六个入口 | 已落地 | 06 六入口表 |
| l0-3 | 拆解一个模型页 | 已落地 | 06 `model_info` + README + 分片 |
| l0-4 | 搞懂 gated 模型与许可证 | 已落地 | 06 许可证判读 |
| l0-5 | 掌握搜索语法 | 已落地 | 06 `list_models` 组合过滤 |
| l0-6 | 关注与组织 | 本人操作 | 06 文末打卡清单 |

### L1 本地跑通 · 第一次推理（8 课）

| 课 | 标题 | 状态 | 落点 |
|---|---|---|---|
| l1-1 | 装 Python 环境 | 已落地 | `.venv` + `.venv-v1` |
| l1-2 | 装核心三件 | 已落地 | `pyproject.toml`（18 的 PyTorch extra；12 的微调依赖见 12） |
| l1-3 | 配缓存路径（可选镜像） | 已落地 | 07 环境变量 + 01 |
| l1-4 | pipeline 五行跑通 | 模板 | 12 文末装 torch 指引 |
| l1-5 | AutoTokenizer + AutoModel 手动加载 | 部分已落地 | tokenizer 部分 03 / 08；model 部分 12 模板 |
| l1-6 | 玩生成参数 | 已落地 | 09 NumPy 手算 temperature / top_p |
| l1-7 | 整仓下载 snapshot_download | 已落地 | 07 `allow_patterns` |
| l1-8 | 缓存管理与清理 | 已落地 | 07 `scan_cache_dir` + `delete_revisions` 策略 |

### L2 数据与词表 · 模型的嘴巴（6 课）

| 课 | 标题 | 状态 | 落点 |
|---|---|---|---|
| l2-1 | 单独用 tokenizers | 已落地 | 05（v1）+ 08（0.23 家族）+ 03 |
| l2-2 | 读懂 tokenizer.json 五部件 | 已落地 | 05（2.0）+ 08（1.0） |
| l2-3 | load_dataset + streaming | 已落地 | 13 `IterableDataset` 流式模拟 + 真实写法模板 |
| l2-4 | 数据集卡片与 splits | 已落地 | 13 `DatasetDict` + `Features` + 核对清单 |
| l2-5 | map / filter / DataCollator | 已落地 | 13 `batched=True` + 手写动态 padding collator |
| l2-6 | 上传自己的 dataset | 模板 | 07 CLI 模板（`--repo-type dataset`） |

### L3 训练与微调 · 让它学你的活（7 课）

| 课 | 标题 | 状态 | 落点 |
|---|---|---|---|
| l3-1 | Trainer 跑一个文本分类 | 模板 | 12 训练配置与模板（需装 torch） |
| l3-2 | LoRA 原理 + PEFT 配置 | 已落地 | 12 可训练参数占比真实计算 + `lora_config.json` |
| l3-3 | QLoRA 4bit 微调 | 已落地 | 12 显存对比 + 模板 |
| l3-4 | TRL SFTTrainer | 模板 | 12 代码模板 |
| l3-5 | DPO 最小跑通 | 已落地 | 12 SFT vs DPO 目标差异说明 |
| l3-6 | 评估与看榜 | 已落地 | 12 loss / perplexity / benchmark 口径表 |
| l3-7 | 训练日志与断点续训 | 已落地 | 12 `training_args_demo.json` |

### L4 推理与部署 · 让它在别人机器上跑（7 课）

| 课 | 标题 | 状态 | 落点 |
|---|---|---|---|
| l4-1 | 量化格式辨析 | 已落地 | 11 量化格式表 |
| l4-2 | llama.cpp / ollama 跑 GGUF | 模板 | 11 命令模板（需下载 GGUF） |
| l4-3 | vLLM 起 OpenAI 兼容服务 | 模板 | 11 `vllm serve` + curl 模板 |
| l4-4 | Spaces 建一个 Gradio app | 已落地 | 10 Demo + `space_demo/` 骨架 |
| l4-5 | Space 里接 Inference Providers | 说明 | 10 说明 + 骨架可扩展 |
| l4-6 | Inference Endpoints 概念与成本 | 已落地 | 11 月成本计算器 |
| l4-7 | 显存估算 | 已落地 | 11 权重 + KV Cache + 并发计算器 |

### L5 生产与贡献 · 留下痕迹（8 课）

| 课 | 标题 | 状态 | 落点 |
|---|---|---|---|
| l5-1 | 用 CLI 上传模型 | 模板 | 14 `hf upload` 命令 |
| l5-2 | 写规范的 model card | 已落地 | 14 生成并校验 YAML front-matter |
| l5-3 | 加上 eval-results | 已落地 | 14 `model-index` 指标块 |
| l5-4 | 分支、tag 与 revision | 已落地 | 14 `revision` 本地命中演示 + 写法对照 |
| l5-5 | Token 类型与权限 | 已落地 | 07 + 14 权限表 |
| l5-6 | 复现一篇 Daily Paper | 本人操作 | 14 文末打卡清单 |
| l5-7 | 参与社区 | 本人操作 | 14 文末打卡清单 |
| l5-8 | 搭一个作品集 | 本人操作 | 14 文末打卡清单 + `space_demo/` |

## 12 个探索任务对应位置

| 探索任务 | 代码辅助 |
|---|---|
| 追踪 trending 榜首 | 06 `list_models(sort="trendingScore")` |
| 对比 3 个小体量中文模型 | 06 对比表模板 |
| 10 分钟内跑通一个 pipeline | 12 装 torch 后的最小示例 |
| 下载 GGUF 本地跑 | 11 Ollama 命令模板 |
| 给自己语料算 token 数 | 08 第 4 节 + 10 Demo |
| LoRA 走完保存→上传→加载 | 12 配置 + 14 上传模板 |
| 把 demo 部署到 Space | 10 `space_demo/` |
| 复现一篇 Daily Paper | 06 / 14 打卡清单 |
| 读 3 张卡判商用 | 06 `check_license()` |
| >10GB 不落盘流式统计 | 13 流式 map 模式 |
| 用 cache API 找出最占空间 3 个仓库 | 07 `scan_cache_dir()` Top5 |
| 发布第一个自己的模型 | 14 model card + eval-results + 上传命令 |

## 之前建立的路线落点

- **Tokenizers v1 官方文档**：05 全覆盖（七步流水线、双对象模型、Padding/Truncation、DecodeStream、DLPack、2.0 JSON、0.x→v1 迁移表）
- **HF 生态分层**：基础设施 01/06/07、数据与词表 02/08/13、模型与模板 03/09、应用与部署 10/11、训练优化 12、发布 14
- **Gradio vs Streamlit**：10 开头选型对比表 + 事件驱动落地
- **生产模型选型与显存估算**：11 量化表 / 显存与并发计算器 / 引擎选型 / 成本估算 / 中文 RAG 起步组合

## Stanford AI 课程地图 × HF 官网融合映射

Stanford 地图（125 门课 / 6 条路径）给「原理与方法论」，HF 官网给「库与工程落地」。当前已打通的是 **LLM / Agent 工程** 路径：

| Stanford 路径 | 对应课程 | HF 对应 | 本项目落点 |
|---|---|---|---|
| LLM / Agent 工程 | CS 224N、329Z、224V、336 | Agents Course、smolagents、Sentence Transformers、Lighteval、Trackio | 01–04、08、09、13、**15 RAG、16 Agent、17 Eval** |
| MLSys / 推理 | CS 229S、349D、349E、217 | Inference Providers、Endpoints、Optimum、Kernels、safetensors | 07、11（后续可扩展 18–19） |
| ML 研究 | CS 229、229M、236、234 | Accelerate、TRL、Deep RL / Diffusion Course | 12（模板与估算） |
| CV / 生成 / 3D | CS 231N、236、348N、468 | timm、Diffusers、CV / 3D Course | 待补 |
| 机器人 / 具身 | CS 223A、237A、381 | LeRobot、Reachy Mini | 待补 |
| AI4Science / 医疗 | CS 229、273B、277 | 生物/医疗模型生态 | 待补 |

## 下一步建议

1. 按顺序跑 05 → 17（05 会自动使用 `Python (tokenizers v1)` 内核，其余自动使用 `Python (.venv)`）。
2. 想把 15 的稀疏检索换成真实语义 Embedding：`uv add sentence-transformers torch faiss-cpu`，按 15 第 8 节模板替换。
3. 想让 16 的 Agent 接真实 LLM：`InferenceClientModel(model_id="Qwen/Qwen3-8B")`（需 `HF_TOKEN`）或直连本机 vLLM。
4. 想跑真实推理或 LoRA 微调：`uv add torch peft trl accelerate bitsandbytes`，然后从 12 文末代码模板开始。
5. 想发布第一个 Space：`python space_demo/app.py` 本地验证后，用 10 中的 `hf upload` 命令上传。
6. 网页/社区类课程（l0-1、l0-6、l5-6、l5-7、l5-8）按各 Notebook 文末打卡清单完成。

## Stanford 课程地图延伸课（19–22）

以下为追加的新课程；原有 01–18 Notebook 不作修改。课程索引、目录和依赖说明见 [notebooks/README.md](notebooks/README.md)。

| 编号 | Notebook | 参考课程 | 实战内容 |
|---|---|---|---|
| 19 | [CS 229 · ML 基础](notebooks/07-ml-foundations/19_cs229_ml_foundations.ipynb) | CS 229 | NumPy 逻辑回归、训练/验证/测试切分、正则化和评估 |
| 20 | [CS 224N · 迷你 Transformer](notebooks/08-language-modeling/20_cs224n_mini_transformer.ipynb) | CS 224N / CS 336 | 因果注意力、next-token 训练与过拟合观察 |
| 21 | [CS 329Z · 可靠 Agent](notebooks/09-agent-systems/21_cs329z_reliable_agents.ipynb) | CS 329Z / CS 329T | 本地工具、错误恢复、预算控制和离线验收集 |
| 22 | [CS 349D · 推理系统](notebooks/10-inference-systems/22_cs349d_inference_systems.ipynb) | CS 229S / CS 349D | KV cache 数值校验、显存估算和 CPU 微基准 |

## 通用软件工程路线（23–28）

原有 01–22 保持不变；23–28 从基础算法、前后端和数据库一路练到可测试的全栈应用。

| 编号 | Notebook | 实战内容 |
|---|---|---|
| 23 | [数据结构与基础算法](notebooks/11-algorithms/23_data_structures_and_algorithms.ipynb) | 复杂度、二分查找、归并排序、BFS、动态规划与贪心反例 |
| 24 | [后端与 HTTP API](notebooks/12-backend/24_http_backend_api.ipynb) | FastAPI、输入校验、REST 状态码、分页与 HTTP 测试 |
| 25 | [SQL 与关系数据库](notebooks/13-databases/25_sql_relational_databases.ipynb) | SQLite、JOIN、约束、索引、事务与 SQL 注入防护 |
| 26 | [浏览器前端基础](notebooks/14-frontend/26_browser_frontend_fundamentals.ipynb) | HTML/CSS/JavaScript、fetch、DOM、安全与可访问性 |
| 27 | [全栈 AI 应用](notebooks/15-fullstack/27_fullstack_ai_application.ipynb) | 浏览器 + FastAPI + SQLite，提供可直接启动的本地应用 |
| 28 | [测试、安全与部署](notebooks/16-software-engineering/28_testing_security_deployment.ipynb) | 集成测试、GitHub Actions、配置、安全边界、Docker 和部署检查 |

配套应用在 [fullstack_demo/](fullstack_demo/)；只用本地规则回复，不依赖外部模型/API。运行环境、测试、容器命令与公网暴露限制见 [fullstack_demo/README.md](fullstack_demo/README.md)。
