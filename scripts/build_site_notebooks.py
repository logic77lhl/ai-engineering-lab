from __future__ import annotations

from copy import deepcopy
from html import escape, unescape
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit, urlunsplit

import nbformat
from nbconvert import HTMLExporter

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = ROOT / "notebooks"
LESSONS = ROOT / "site" / "lessons"
GITHUB_REPO = "https://github.com/logic77lhl/ai-engineering-lab"
RAW_REPO = "https://raw.githubusercontent.com/logic77lhl/ai-engineering-lab"
LESSON_NUMBER = re.compile(r"^(\d{2})_")
HEADING = re.compile(r"^#\s+(.+?)\s*#*\s*$", re.MULTILINE)
LOCAL_PATH = re.compile(
    r"(?<![A-Za-z0-9])(?:[A-Za-z]:[\\/][^\s<>\"'`,;)]*|/(?:home|Users)/[^\s<>\"'`,;)]*)"
)
IFRAME = re.compile(r"<iframe\b[^>]*>.*?</iframe\s*>", re.IGNORECASE | re.DOTALL)
SCRIPT = re.compile(r"<script\b[^>]*>.*?</script\s*>", re.IGNORECASE | re.DOTALL)
HTML_TAG = re.compile(r"<(?P<tag>a|img)\b(?P<attrs>[^>]*)>", re.IGNORECASE)
HTML_ATTRIBUTE = re.compile(r'(?P<name>href|src)="(?P<value>[^"]+)"', re.IGNORECASE)


class HeadingCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.headings: list[tuple[str, str]] = []
        self.current_id: str | None = None
        self.current_text: list[str] = []
        self.skip_anchor = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        if tag == "h2":
            self.current_id = attributes.get("id")
            self.current_text = []
        elif tag == "a" and attributes.get("class") == "anchor-link":
            self.skip_anchor = True

    def handle_endtag(self, tag: str) -> None:
        if tag == "a" and self.skip_anchor:
            self.skip_anchor = False
        elif tag == "h2" and self.current_id:
            title = " ".join("".join(self.current_text).split())
            if title:
                self.headings.append((self.current_id, title))
            self.current_id = None
            self.current_text = []

    def handle_data(self, data: str) -> None:
        if self.current_id and not self.skip_anchor:
            self.current_text.append(data)


def cell_text(cell: nbformat.NotebookNode) -> str:
    source = cell.get("source", "")
    return "".join(source) if isinstance(source, list) else source


def sanitize_output_text(output: nbformat.NotebookNode) -> None:
    for key, value in output.items():
        if isinstance(value, str):
            output[key] = LOCAL_PATH.sub("[本机路径已隐藏]", value)
        elif isinstance(value, list):
            output[key] = [
                LOCAL_PATH.sub("[本机路径已隐藏]", item) if isinstance(item, str) else item
                for item in value
            ]
        elif isinstance(value, dict):
            sanitize_output_text(value)


def lesson_title(notebook: nbformat.NotebookNode, number: int) -> str:
    for cell in notebook.cells:
        if cell.cell_type != "markdown":
            continue
        match = HEADING.search(cell_text(cell))
        if match:
            return re.sub(r"[`*_]", "", match.group(1))
    return f"第 {number:02d} 课"


def rewrite_local_links(fragment: str, notebook_path: Path) -> str:
    def rewrite_tag(match: re.Match[str]) -> str:
        tag = match.group("tag").lower()

        def rewrite_attribute(attribute: re.Match[str]) -> str:
            name = attribute.group("name").lower()
            reference = unescape(attribute.group("value"))
            parts = urlsplit(reference)
            if parts.scheme or parts.netloc or not parts.path:
                return attribute.group(0)

            target = (notebook_path.parent / unquote(parts.path)).resolve()
            try:
                relative = target.relative_to(ROOT).as_posix()
            except ValueError:
                return attribute.group(0)

            prefix = (
                f"{RAW_REPO}/main/"
                if tag == "img" and name == "src"
                else f"{GITHUB_REPO}/blob/main/"
            )
            url = urlunsplit(("", "", prefix + relative, parts.query, parts.fragment))
            return f'{name}="{escape(url, quote=True)}"'

        attrs = HTML_ATTRIBUTE.sub(rewrite_attribute, match.group("attrs"))
        return f"<{match.group('tag')}{attrs}>"

    return HTML_TAG.sub(rewrite_tag, fragment)


def chapter_navigation(fragment: str) -> str:
    collector = HeadingCollector()
    collector.feed(fragment)
    if not collector.headings:
        return ""

    links = "".join(
        f'<li><a href="#{escape(anchor, quote=True)}">{escape(title)}</a></li>'
        for anchor, title in collector.headings
    )
    return (
        '<nav class="reader-toc" aria-label="本课章节跳转">'
        "<strong>本课章节跳转</strong>"
        f"<ol>{links}</ol></nav>"
    )


def lesson_pager(previous: int | None, following: int | None) -> str:
    previous_link = (
        f'<a href="{previous:02d}.html">← 第 {previous:02d} 课</a>'
        if previous is not None
        else '<span aria-disabled="true">已经是第一课</span>'
    )
    following_link = (
        f'<a href="{following:02d}.html">第 {following:02d} 课 →</a>'
        if following is not None
        else '<span aria-disabled="true">已经是最后一课</span>'
    )
    return (
        '<nav class="lesson-pager" aria-label="前后课程导航">'
        f"{previous_link}{following_link}</nav>"
    )


def reading_page(
    number: int,
    title: str,
    notebook_path: Path,
    notebook: nbformat.NotebookNode,
    previous: int | None,
    following: int | None,
) -> str:
    title = LOCAL_PATH.sub("[本机路径已隐藏]", title)
    notebook = deepcopy(notebook)
    for cell in notebook.cells:
        cell.source = LOCAL_PATH.sub("[本机路径已隐藏]", cell_text(cell))
        if cell.cell_type == "code":
            for output in cell.get("outputs", []):
                sanitize_output_text(output)

    exporter = HTMLExporter(template_name="basic")
    fragment, _ = exporter.from_notebook_node(
        notebook,
        resources={"metadata": {"path": str(notebook_path.parent)}},
    )
    def omit_interactive_output(_: re.Match[str]) -> str:
        return (
            '<div class="interactive-omission">交互式或本机运行输出未放入静态阅读页；'
            "请打开原 Notebook 在本机运行。</div>"
        )

    fragment = IFRAME.sub(omit_interactive_output, fragment)
    fragment = SCRIPT.sub(omit_interactive_output, fragment)
    fragment = rewrite_local_links(fragment, notebook_path)
    toc = chapter_navigation(fragment)
    if LOCAL_PATH.search(fragment):
        raise ValueError(f"Local absolute path remains in lesson {number:02d}.")
    if "<iframe" in fragment.lower() or "<script" in fragment.lower():
        raise ValueError(f"Interactive HTML was not removed from lesson {number:02d}.")

    relative_path = notebook_path.relative_to(ROOT).as_posix()
    source_url = f"{GITHUB_REPO}/blob/main/{relative_path}"
    download_url = f"{RAW_REPO}/main/{relative_path}"
    code_cells = [cell for cell in notebook.cells if cell.cell_type == "code"]
    saved_output_cells = sum(bool(cell.get("outputs")) for cell in code_cells)
    if saved_output_cells:
        output_note = (
            f"源 Notebook 含 {saved_output_cells} 个带保存输出的代码单元，"
            "仅供阅读参考；网页不会执行或更新这些结果。"
        )
    else:
        output_note = "源 Notebook 没有保存运行输出；请在本机运行代码并检查真实结果。"

    kernel = notebook.metadata.get("kernelspec", {}).get("name", "python3")
    if kernel == "tokenizers-v1":
        environment = "专用内核 Python (tokenizers v1)，由 setup 脚本创建 .venv-v1。"
    elif number in {18, 20, 22}:
        environment = "主环境 Python (.venv)；需要 PyTorch extra。"
    elif number in {24, 27, 28}:
        environment = "主环境 Python (.venv)；需要 Web extra。"
    else:
        environment = "主环境 Python (.venv)。"

    heading_title = escape(title)
    back_url = "../index.html#catalog"
    intro = (
        '<aside class="reader-notice">'
        "<strong>静态阅读版，不是在线运行时</strong>"
        f"<p>{escape(output_note)}</p>"
        f'<p>运行环境：{escape(environment)} '
        f'<a href="{GITHUB_REPO}#readme" target="_blank" rel="noreferrer">本地配置说明 ↗</a></p>'
        '<p>Windows 首次配置：<code>.\\scripts\\setup.ps1</code>；'
        "配置后在 VS Code / Jupyter 选择对应内核运行。</p>"
        "</aside>"
    )
    header = (
        '<header class="reader-header">'
        '<a class="reader-brand" href="../index.html">ae<span>/</span>lab</a>'
        f'<span class="reader-count">NOTEBOOK READING · {number:02d}</span>'
        '<nav aria-label="Notebook 操作">'
        f'<a href="{back_url}">← 课程目录</a>'
        f'<a href="{source_url}" target="_blank" rel="noreferrer">GitHub 源码 ↗</a>'
        f'<a href="{download_url}" target="_blank" rel="noreferrer">下载 .ipynb ↓</a>'
        "</nav></header>"
    )
    pager = lesson_pager(previous, following)
    footer = (
        '<footer class="reader-footer">'
        f'<a href="{back_url}">返回课程地图</a>'
        '<span>课程内容由仓库中的原始 .ipynb 自动生成；不要在网页副本中维护内容。</span>'
        f'<a href="{source_url}" target="_blank" rel="noreferrer">打开可运行源文件 ↗</a>'
        "</footer>"
    )
    return (
        "<!doctype html>\n"
        '<html lang="zh-CN"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        f"<title>{heading_title} · AI Engineering Lab</title>"
        '<link rel="stylesheet" href="../assets/notebook.css?v=classic-reader-2">'
        "</head><body>"
        f"{header}<main class=\"reader-shell\"><p class=\"reader-eyebrow\">"
        f"LESSON {number:02d} / 28 · {heading_title}</p>{intro}"
        f"{pager}{toc}"
        f'<article class="notebook-content" aria-label="Notebook 阅读内容">{fragment}</article>'
        f"{pager}</main>{footer}</body></html>"
    )


def main() -> None:
    notebooks = sorted(NOTEBOOKS.rglob("*.ipynb"))
    if not notebooks:
        raise FileNotFoundError(f"No notebooks found in {NOTEBOOKS}")

    lessons: dict[int, tuple[Path, nbformat.NotebookNode, str]] = {}
    for notebook_path in notebooks:
        match = LESSON_NUMBER.match(notebook_path.stem)
        if not match:
            continue
        number = int(match.group(1))
        if number in lessons:
            raise ValueError(f"Duplicate Notebook number: {number:02d}")
        notebook = nbformat.read(notebook_path, as_version=4)
        title = lesson_title(notebook, number)
        lessons[number] = (notebook_path, notebook, title)

    if not lessons:
        raise ValueError(f"No numbered lesson notebooks found in {NOTEBOOKS}")

    LESSONS.mkdir(parents=True, exist_ok=True)
    expected_files = {f"{number:02d}.html" for number in lessons}
    for existing in LESSONS.glob("[0-9][0-9].html"):
        if existing.name not in expected_files:
            existing.unlink()

    numbers = sorted(lessons)
    for index, number in enumerate(numbers):
        notebook_path, notebook, title = lessons[number]
        previous = numbers[index - 1] if index > 0 else None
        following = numbers[index + 1] if index + 1 < len(numbers) else None
        page = reading_page(number, title, notebook_path, notebook, previous, following)
        (LESSONS / f"{number:02d}.html").write_text(page, encoding="utf-8")

    print(f"Rendered {len(lessons)} static Notebook reading pages to {LESSONS.relative_to(ROOT)}.")


if __name__ == "__main__":
    main()
