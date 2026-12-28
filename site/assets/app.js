const routes = {
  fundamentals: {
    title: "01–04 · 基础闭环",
    range: [1, 4],
    note: "从 Hub、数据集和 Transformers 开始，完成第一个可复现的小型流水线。",
  },
  hf: {
    title: "01–05 · 认识 Hugging Face",
    range: [1, 5],
    note: "先建立 Hub、数据集、Transformers 与 tokenizer 的最小可运行闭环。",
  },
  hub: {
    title: "06–09 · Hub 与 Tokenizers",
    range: [6, 9],
    note: "搜索、缓存、tokenizer 家族和 chat template：从模型文件走到输入格式。",
  },
  apps: {
    title: "10–14 · 应用、训练与发布",
    range: [10, 14],
    note: "构建应用，理解推理/训练取舍，并练习数据准备和模型发布。",
  },
  agents: {
    title: "15–17 · RAG、Agent 与评测",
    range: [15, 17],
    note: "将检索、工具调用、可靠性与评估连成可以验证的工作流。",
  },
  ai: {
    title: "18–22 · AI 系统基础",
    range: [18, 22],
    note: "训练、学习理论、语言模型、Agent 系统和推理基础设施。",
  },
  engineering: {
    title: "23–28 · 软件工程基础路线",
    range: [23, 28],
    note: "从算法与数据结构，走到前后端、数据库、测试和部署。",
  },
};

const courses = [
  [1, "Hugging Face Hub", "Hub 仓库、元信息、文件下载与离线缓存", "fundamentals", "hub api model card snapshot download"],
  [2, "Datasets", "用 Dataset.from_json、map、filter 完成数据处理并落盘重载", "fundamentals", "data map filter json dataset"],
  [3, "Transformers", "检查 AutoTokenizer、AutoConfig、chat template 与特殊 token", "fundamentals", "model tokenizer config chat template"],
  [4, "Mini Pipeline", "串联读数据、分词、长度统计和结果写回", "fundamentals", "pipeline tokenize data"],
  [5, "Tokenizers v1", "练习 v1 编译流水线、Padding / Truncation、流式解码与 tokenizer.json 2.0", "hub", "tokenizer compile padding truncation decode stream dlpack"],
  [6, "Hub Discovery", "比较 Hub 的发现入口、搜索语法、模型卡、许可与 gated 模型", "hub", "search discovery license gated"],
  [7, "Hub Cache and CLI", "检查本地快照、缓存策略、hf CLI 和 Token 权限", "hub", "snapshot cache cli token permissions"],
  [8, "Tokenizer Families", "对比 Qwen、GPT-2、BERT、DeBERTa 的分词结果与 offsets", "hub", "qwen gpt bert deberta offsets"],
  [9, "Chat Template", "观察多轮消息如何变成模型输入，并手算 temperature / top_p", "hub", "jinja messages generation prompt temperature top_p"],
  [10, "Gradio Demo", "用 Interface、Blocks 和 ChatInterface 组织交互式 Demo", "apps", "gradio interface blocks chatinterface queue space"],
  [11, "Inference and Deployment", "估算显存、并发与成本，比较量化格式和推理引擎", "apps", "inference deployment quantization memory concurrency cost"],
  [12, "LoRA Training Plan", "拆解 LoRA 参数与显存估算，整理 PEFT / SFT / DPO 实训模板", "apps", "lora peft sft dpo checkpoint"],
  [13, "Streaming and Collator", "练习分片加载、batched map、流式数据与动态 padding", "apps", "streaming dataset collator padding"],
  [14, "Model Card and Release", "生成并检查模型卡、评测信息、revision 和发布清单", "apps", "model card release eval revision"],
  [15, "RAG and Retrieval", "搭建切分、检索、重排和 Recall@K / MRR 评测流程", "agents", "rag retrieval tf-idf bm25 rerank recall mrr"],
  [16, "Agent and Tools", "追踪工具调用与多步 Agent 循环，认识 MCP 集成边界", "agents", "agent tools mcp codeagent toolcalling"],
  [17, "Eval and Tracking", "计算分类、困惑度、检索指标和置信区间，记录实验", "agents", "evaluation metrics bootstrap confidence trackio"],
  [18, "PyTorch Text Classification", "亲手写 Dataset、DataLoader、训练循环、验证与 checkpoint", "ai", "torch pytorch training dataloader"],
  [19, "CS 229 · ML Foundations", "用基线、切分、泛化和误差分析检查一个机器学习实验", "ai", "machine learning generalization regularization baseline evaluation"],
  [20, "CS 224N · Mini Transformer", "构建小型因果语言模型，跟踪注意力和下一个 token 训练", "ai", "transformer causal attention language model"],
  [21, "CS 329Z · Reliable Agents", "为 Agent 设计工具边界、失败恢复、步数预算和离线评测", "ai", "agent reliability tool failure recovery budget"],
  [22, "CS 349D · Inference Systems", "分析 KV cache、内存估算与本机推理微基准", "ai", "inference kv cache memory benchmark"],
  [23, "Data Structures and Algorithms", "从复杂度和基础结构练到搜索、图算法、动态规划与贪心", "engineering", "algorithm data structure complexity graph dynamic programming"],
  [24, "HTTP Backend API", "用 FastAPI 实现 REST 接口、schema 验证、状态码与 API 测试", "engineering", "http rest fastapi schema status api"],
  [25, "SQL and Relational Databases", "动手练关系约束、JOIN、索引、事务和参数化查询", "engineering", "sql sqlite join index transaction"],
  [26, "Browser Frontend Fundamentals", "从 DOM、表单和 fetch 到可访问性与 XSS 防护", "engineering", "html css javascript dom fetch accessibility xss"],
  [27, "Full-Stack AI Application", "把浏览器前端、FastAPI 和 SQLite 连成可运行的本地应用", "engineering", "frontend backend fastapi sqlite full stack"],
  [28, "Testing, Security, and Deployment", "为应用补集成测试、CI、安全边界、容器和部署检查", "engineering", "testing security github actions docker deployment"],
].map(([number, title, summary, category, keywords]) => ({
  number,
  title,
  summary,
  category,
  keywords,
  route: number <= 17 ? "hf" : number <= 22 ? "ai" : "engineering",
  path: notebookPath(number),
}));

function notebookPath(number) {
  const paths = {
    1: "01-foundations/01_huggingface_hub.ipynb",
    2: "01-foundations/02_datasets.ipynb",
    3: "01-foundations/03_transformers.ipynb",
    4: "01-foundations/04_mini_pipeline.ipynb",
    5: "02-hub-tokenizers/05_tokenizers_v1.ipynb",
    6: "02-hub-tokenizers/06_hub_discovery.ipynb",
    7: "02-hub-tokenizers/07_hub_cache_and_cli.ipynb",
    8: "02-hub-tokenizers/08_tokenizer_families.ipynb",
    9: "02-hub-tokenizers/09_chat_template.ipynb",
    10: "03-apps-inference/10_gradio_demo.ipynb",
    11: "03-apps-inference/11_inference_deployment.ipynb",
    12: "04-data-training-release/12_training_lora_plan.ipynb",
    13: "04-data-training-release/13_streaming_and_collator.ipynb",
    14: "04-data-training-release/14_model_card_and_release.ipynb",
    15: "05-rag-agents-eval/15_rag_and_retrieval.ipynb",
    16: "05-rag-agents-eval/16_agent_and_tools.ipynb",
    17: "05-rag-agents-eval/17_eval_and_tracking.ipynb",
    18: "06-framework-engineering/18_pytorch_text_classification.ipynb",
    19: "07-ml-foundations/19_cs229_ml_foundations.ipynb",
    20: "08-language-modeling/20_cs224n_mini_transformer.ipynb",
    21: "09-agent-systems/21_cs329z_reliable_agents.ipynb",
    22: "10-inference-systems/22_cs349d_inference_systems.ipynb",
    23: "11-algorithms/23_data_structures_and_algorithms.ipynb",
    24: "12-backend/24_http_backend_api.ipynb",
    25: "13-databases/25_sql_relational_databases.ipynb",
    26: "14-frontend/26_browser_frontend_fundamentals.ipynb",
    27: "15-fullstack/27_fullstack_ai_application.ipynb",
    28: "16-software-engineering/28_testing_security_deployment.ipynb",
  };
  return paths[number];
}

const root = document.querySelector("#course-groups");
const searchInput = document.querySelector("#course-search");
const filterButtons = [...document.querySelectorAll("[data-filter]")];
const countLabel = document.querySelector("#result-count");
const emptyState = document.querySelector("#empty-state");
let activeFilter = "all";

function makeCourseCard(course) {
  const card = document.createElement("article");
  card.className = "course-card";

  const head = document.createElement("div");
  head.className = "course-card-head";
  const number = document.createElement("span");
  number.className = "course-number";
  number.textContent = String(course.number).padStart(2, "0");
  const tag = document.createElement("span");
  tag.className = `course-tag tag-${course.route}`;
  tag.textContent = course.route === "hf" ? "HF ENGINEERING" : course.route === "ai" ? "AI SYSTEMS" : "SOFTWARE";
  head.append(number, tag);

  const title = document.createElement("h4");
  title.textContent = course.title;
  const summary = document.createElement("p");
  summary.textContent = course.summary;
  const footer = document.createElement("div");
  footer.className = "course-card-footer";
  const category = document.createElement("span");
  category.textContent = routes[course.category].title.split(" · ")[0];
  const actions = document.createElement("div");
  actions.className = "course-actions";
  const reader = document.createElement("a");
  reader.href = `lessons/${String(course.number).padStart(2, "0")}.html`;
  reader.setAttribute("aria-label", `在课程站阅读第 ${course.number} 课 ${course.title}`);
  reader.textContent = "网页阅读";
  const source = document.createElement("a");
  source.href = `https://github.com/logic77lhl/ai-engineering-lab/blob/main/notebooks/${course.path}`;
  source.target = "_blank";
  source.rel = "noreferrer";
  source.setAttribute("aria-label", `在 GitHub 上打开第 ${course.number} 课 ${course.title} Notebook`);
  source.innerHTML = "Notebook 源码 <span aria-hidden=\"true\">↗</span>";
  actions.append(reader, source);
  footer.append(category, actions);
  card.append(head, title, summary, footer);
  return card;
}

function renderCourses() {
  const query = searchInput.value.trim().toLocaleLowerCase();
  const visible = courses.filter((course) => {
    const matchesRoute = activeFilter === "all" || course.route === activeFilter;
    const searchable = `${course.number} ${course.title} ${course.summary} ${course.keywords} ${course.category}`.toLocaleLowerCase();
    return matchesRoute && (!query || searchable.includes(query));
  });
  root.replaceChildren();
  countLabel.textContent = query || activeFilter !== "all"
    ? `找到 ${visible.length} / ${courses.length} 篇课程`
    : `${courses.length} 篇课程 · 按阶段展开`;
  emptyState.hidden = visible.length > 0;
  const groups = new Map();
  for (const course of visible) {
    const group = routes[course.category];
    if (!groups.has(course.category)) groups.set(course.category, { ...group, courses: [] });
    groups.get(course.category).courses.push(course);
  }
  for (const [route, group] of groups) {
    const section = document.createElement("section");
    section.className = "course-group";
    section.dataset.route = route;
    const heading = document.createElement("div");
    heading.className = "course-group-heading";
    const title = document.createElement("h3");
    title.textContent = group.title;
    const note = document.createElement("p");
    note.textContent = group.note;
    const amount = document.createElement("span");
    amount.className = "group-count";
    amount.textContent = `${group.courses.length} ${group.courses.length === 1 ? "LESSON" : "LESSONS"}`;
    heading.append(title, note, amount);
    const grid = document.createElement("div");
    grid.className = "course-grid";
    group.courses.forEach((course) => grid.append(makeCourseCard(course)));
    section.append(heading, grid);
    root.append(section);
  }
}

filterButtons.forEach((button) => {
  button.addEventListener("click", () => {
    activeFilter = button.dataset.filter;
    filterButtons.forEach((item) => {
      const selected = item === button;
      item.classList.toggle("is-active", selected);
      item.setAttribute("aria-pressed", String(selected));
    });
    renderCourses();
  });
});

document.querySelectorAll("[data-route]").forEach((link) => {
  if (!link.matches("a")) return;
  link.addEventListener("click", () => {
    const route = link.dataset.route;
    const button = filterButtons.find((item) => item.dataset.filter === route);
    if (button) button.click();
  });
});

searchInput.addEventListener("input", renderCourses);
document.querySelector("#clear-search").addEventListener("click", () => {
  searchInput.value = "";
  activeFilter = "all";
  filterButtons[0].click();
  searchInput.focus();
});
document.addEventListener("keydown", (event) => {
  if (event.key === "/" && !["INPUT", "TEXTAREA"].includes(document.activeElement.tagName)) {
    event.preventDefault();
    searchInput.focus();
  }
  if (event.key === "Escape" && document.activeElement === searchInput) {
    searchInput.value = "";
    renderCourses();
    searchInput.blur();
  }
});

renderCourses();
