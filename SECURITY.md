# 安全策略

## 报告漏洞

请不要公开开 issue。请通过本仓库 **Security → Report a vulnerability** 提交私密报告（GitHub Security Advisory），
或直接联系仓库所有者（GitHub 主页）。收到后会尽快确认并在修复后公开说明。

## 范围

本仓库是AI 工程课程：notebooks、示例代码与 demo 应用。重点关注：

- notebooks 与 `src/` / `scripts/` 示例代码中的不安全默认值（命令注入、任意文件读写、明文凭据）
- `space_demo/` 与 `fullstack_demo/` 演示应用的注入 / 越权 / 敏感信息暴露
- 依赖清单（`pyproject.toml`、`requirements*.txt`、`uv.lock`）与工作流权限
- 提交进仓库的凭据、Token 或个人信息泄露
- 依赖供应链与 GitHub Actions 工作流权限问题

不包含：课程内容勘误与第三方平台（Hugging Face、GitHub 等）自身的问题。

## 已知设计

- 仓库不含任何密钥；需要访问模型或接口的示例通过环境变量读取凭据，不写死在代码里。
- demo 仅作教学演示，不承诺生产可用；不要把真实密钥或私有数据填进 demo 的输入框。
- notebook 输出在提交前应清理，不包含私有路径、Token 或个人信息。
