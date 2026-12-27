#!/usr/bin/env python3
"""Validate curriculum structure, notebooks, and generated deliverables."""

from __future__ import annotations

import ast
import contextlib
import io
import json
import os
from pathlib import Path
import re
import tempfile
import time
import urllib.request


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_SOURCES = [
    "README.md",
    "CURRICULUM_STATUS.md",
    "01-textbook/main.md",
    "02-workbooks/L1-foundation/workbook.md",
    "02-workbooks/L1-foundation/answer-key.md",
    "02-workbooks/L2-application/workbook.md",
    "02-workbooks/L2-application/answer-key.md",
    "02-workbooks/L3-mastery/workbook.md",
    "02-workbooks/L3-mastery/answer-key.md",
    "03-notebooks/01-json-basics.ipynb",
    "03-notebooks/02-python-starter.ipynb",
    "03-notebooks/03-api-concepts.ipynb",
    "03-notebooks/reference-solutions.md",
    "04-reference-cards/card-7questions.md",
    "04-reference-cards/card-prompt-checklist.md",
    "04-reference-cards/card-ai-product-concepts.md",
    "04-reference-cards/card-evaluation-matrix.md",
    "04-reference-cards/card-tech-glossary.md",
    "05-templates/prd-template.md",
    "05-templates/prompt-templates.md",
    "05-templates/evaluation-rubric.md",
    "05-templates/learning-log.md",
    "06-learning-plan/12-week-roadmap.md",
    "06-learning-plan/stage-assessments.md",
    "06-learning-plan/capstone-project.md",
]

REQUIRED_PROVENANCE_AND_BUILD = [
    "ai_ability_growth_plan.md",
    "Makefile",
    "templates/eisvogel.latex",
    "scripts/check_curriculum.py",
]

EXPECTED_PDFS = {
    "01-textbook/output/textbook.pdf": ["01-textbook/main.md"],
    "02-workbooks/L1-foundation/output/L1-workbook.pdf": ["02-workbooks/L1-foundation/workbook.md"],
    "02-workbooks/L1-foundation/output/L1-answer-key.pdf": ["02-workbooks/L1-foundation/answer-key.md"],
    "02-workbooks/L2-application/output/L2-workbook.pdf": ["02-workbooks/L2-application/workbook.md"],
    "02-workbooks/L2-application/output/L2-answer-key.pdf": ["02-workbooks/L2-application/answer-key.md"],
    "02-workbooks/L3-mastery/output/L3-workbook.pdf": ["02-workbooks/L3-mastery/workbook.md"],
    "02-workbooks/L3-mastery/output/L3-answer-key.pdf": ["02-workbooks/L3-mastery/answer-key.md"],
    "04-reference-cards/output/card-7questions.pdf": ["04-reference-cards/card-7questions.md"],
    "04-reference-cards/output/card-prompt-checklist.pdf": ["04-reference-cards/card-prompt-checklist.md"],
    "04-reference-cards/output/card-ai-product-concepts.pdf": ["04-reference-cards/card-ai-product-concepts.md"],
    "04-reference-cards/output/card-evaluation-matrix.pdf": ["04-reference-cards/card-evaluation-matrix.md"],
    "04-reference-cards/output/card-tech-glossary.pdf": ["04-reference-cards/card-tech-glossary.md"],
    "05-templates/output/prd-template.pdf": ["05-templates/prd-template.md"],
    "05-templates/output/prompt-templates.pdf": ["05-templates/prompt-templates.md"],
    "05-templates/output/evaluation-rubric.pdf": ["05-templates/evaluation-rubric.md"],
    "05-templates/output/learning-log.pdf": ["05-templates/learning-log.md"],
    "06-learning-plan/output/12-week-roadmap.pdf": ["06-learning-plan/12-week-roadmap.md"],
    "06-learning-plan/output/stage-assessments.pdf": ["06-learning-plan/stage-assessments.md"],
    "06-learning-plan/output/capstone-project.pdf": ["06-learning-plan/capstone-project.md"],
}

EXPECTED_NOTEBOOK_CODE_CELLS = {
    "01-json-basics.ipynb": 14,
    "02-python-starter.ipynb": 13,
    "03-api-concepts.ipynb": 10,
}


class CheckFailure(Exception):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CheckFailure(message)


def check_sources() -> None:
    missing = [
        path
        for path in [*REQUIRED_SOURCES, *REQUIRED_PROVENANCE_AND_BUILD]
        if not (ROOT / path).is_file()
    ]
    require(not missing, f"缺少源文件：{', '.join(missing)}")


def exercise_ids(text: str) -> list[str]:
    return re.findall(r"^## 练习\s+(\d+-\d+)", text, flags=re.MULTILINE)


def check_workbooks() -> None:
    expected = {
        "L1-foundation": [
            "1-1", "1-2", "1-3", "1-4",
            "2-1", "2-2", "2-3", "2-4", "2-5",
            "3-1", "3-2", "3-3",
            "4-1", "4-2", "4-3",
        ],
        "L2-application": ["1-1", "1-2", "1-3", "2-1", "2-2", "3-1", "3-2", "4-1"],
        "L3-mastery": ["1-1", "1-2", "2-1", "3-1", "3-2", "4-1", "4-2", "5-1"],
    }
    for level, expected_ids in expected.items():
        folder = ROOT / "02-workbooks" / level
        workbook = (folder / "workbook.md").read_text(encoding="utf-8")
        answers = (folder / "answer-key.md").read_text(encoding="utf-8")
        workbook_ids = exercise_ids(workbook)
        answer_ids = exercise_ids(answers)
        require(workbook_ids == expected_ids, f"{level} 练习编号或顺序不符合课程清单")
        require(answer_ids == workbook_ids, f"{level} 答案编号或顺序与练习册不一致")
        answer_matches = list(re.finditer(r"^## 练习\s+(\d+-\d+)", answers, flags=re.MULTILINE))
        for index, match in enumerate(answer_matches):
            end = answer_matches[index + 1].start() if index + 1 < len(answer_matches) else len(answers)
            block = answers[match.end():end].strip()
            require(len(block) >= 200, f"{level} 答案 {match.group(1)} 内容过短，疑似未完成")
        for deferred in ("练习册参考答案", "练习册中的参考", "见练习册", "参见练习册", "答案略"):
            require(deferred not in answers, f"{level} 答案仍把内容延后到别处：{deferred}")

    l3 = (ROOT / "02-workbooks/L3-mastery/workbook.md").read_text(encoding="utf-8")
    matches = list(re.finditer(r"^## 练习\s+(\d+-\d+)", l3, flags=re.MULTILINE))
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(l3)
        require("Joe 追问" in l3[match.start():end], f"L3 练习 {match.group(1)} 缺少 Joe 追问")


def check_cross_references() -> None:
    textbook = (ROOT / "01-textbook/main.md").read_text(encoding="utf-8")
    legacy = re.findall(r"L[123] 练习册·第\s*\d+(?:-\d+)?\s*题", textbook)
    require(not legacy, f"教材仍有易错全局题号引用：{legacy}")

    workbook_paths = {
        "1": ROOT / "02-workbooks/L1-foundation/workbook.md",
        "2": ROOT / "02-workbooks/L2-application/workbook.md",
        "3": ROOT / "02-workbooks/L3-mastery/workbook.md",
    }
    workbook_id_sets = {
        level: set(exercise_ids(path.read_text(encoding="utf-8")))
        for level, path in workbook_paths.items()
    }
    reference_pattern = re.compile(
        r"L([123]) 练习册[^\n]*?（练习\s+(\d+-\d+)(?:\s+至\s+(\d+-\d+))?）"
    )
    references = reference_pattern.findall(textbook)
    require(references, "教材没有识别到练习册题号引用")
    for level, first_id, last_id in references:
        ids = workbook_id_sets[level]
        require(first_id in ids, f"教材引用不存在的 L{level} 练习 {first_id}")
        if last_id:
            require(last_id in ids, f"教材引用不存在的 L{level} 练习 {last_id}")

    for notebook_name in re.findall(r"`([^`]+\.ipynb)`", textbook):
        require((ROOT / "03-notebooks" / notebook_name).is_file(), f"教材引用不存在的 Notebook：{notebook_name}")

    for relative_path in re.findall(r"`((?:0[1-6]|scripts|templates)/[^`]+)`", textbook):
        require((ROOT / relative_path).exists(), f"教材引用不存在的路径：{relative_path}")

    stale_phrases = (
        "JSON 的 5 种",
        "（5 种数据类型）",
        "JSON（JavaScript Object Notation）是 AI 产品中最常用的数据格式",
        "输出 Schema」——就是 JSON 的结构",
        "你实际上是在设计一个 JSON Schema",
        "所有 AI API 的请求和响应都是 JSON",
        "每个 AI API 都有调用频率限制",
        "中文≈0.5-1",
        "约 0.5-1 个汉字",
        "统计显著性最低要求",
        "RAG 的核心技术",
        "/v1/chat/completions",
        "gpt-4o-mini",
        "Groq（免费",
        "目前 Agent 在复杂任务上的成功率仍然有限",
        "超越行业平均水平",
        "能稳定产出高质量结果的 Prompt",
    )
    for relative_path in REQUIRED_SOURCES:
        source = ROOT / relative_path
        if source.suffix not in {".md", ".ipynb"}:
            continue
        text = source.read_text(encoding="utf-8")
        for stale in stale_phrases:
            require(stale not in text, f"{relative_path} 仍含陈旧/过度承诺内容：{stale}")


def check_notebooks() -> None:
    notebook_paths = sorted((ROOT / "03-notebooks").glob("*.ipynb"))
    require(len(notebook_paths) == 3, "Notebook 数量不是 3")

    old_key = os.environ.pop("OPENAI_API_KEY", None)
    old_model = os.environ.pop("OPENAI_MODEL", None)
    old_public_demo = os.environ.pop("RUN_PUBLIC_HTTP_DEMO", None)
    old_urlopen = urllib.request.urlopen
    old_sleep = time.sleep

    def offline(*_args, **_kwargs):
        raise OSError("offline curriculum validation")

    urllib.request.urlopen = offline
    time.sleep = lambda _seconds: None
    try:
        for notebook_path in notebook_paths:
            notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
            require(notebook.get("nbformat") == 4, f"{notebook_path.name} nbformat 不是 4")
            kernelspec = notebook.get("metadata", {}).get("kernelspec", {})
            require(kernelspec.get("name") == "python3", f"{notebook_path.name} 缺少 python3 kernelspec")
            language_info = notebook.get("metadata", {}).get("language_info", {})
            require(language_info.get("name") == "python", f"{notebook_path.name} 缺少 Python language_info")

            cell_ids = [cell.get("id") for cell in notebook.get("cells", [])]
            require(all(cell_ids), f"{notebook_path.name} 存在缺少 id 的单元格")
            require(len(cell_ids) == len(set(cell_ids)), f"{notebook_path.name} 单元格 id 存在重复")

            code_cells = [cell for cell in notebook["cells"] if cell.get("cell_type") == "code"]
            require(
                len(code_cells) == EXPECTED_NOTEBOOK_CODE_CELLS[notebook_path.name],
                f"{notebook_path.name} 代码单元格数量与课程清单不一致",
            )
            require(
                all(cell.get("execution_count") is None and not cell.get("outputs") for cell in code_cells),
                f"{notebook_path.name} 分发版应保持未执行且不保存输出",
            )
            namespace = {"__name__": "__main__"}
            with tempfile.TemporaryDirectory(prefix="qiqi-notebook-") as tmp:
                previous_cwd = Path.cwd()
                os.chdir(tmp)
                try:
                    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                        for index, cell in enumerate(code_cells, start=1):
                            source = "".join(cell.get("source", []))
                            compiled = compile(source, f"{notebook_path.name}:cell-{index}", "exec")
                            exec(compiled, namespace)
                finally:
                    os.chdir(previous_cwd)
    finally:
        urllib.request.urlopen = old_urlopen
        time.sleep = old_sleep
        if old_key is not None:
            os.environ["OPENAI_API_KEY"] = old_key
        if old_model is not None:
            os.environ["OPENAI_MODEL"] = old_model
        if old_public_demo is not None:
            os.environ["RUN_PUBLIC_HTTP_DEMO"] = old_public_demo


def check_markdown_json() -> None:
    checked = 0
    for relative_path in REQUIRED_SOURCES:
        source = ROOT / relative_path
        if source.suffix != ".md":
            continue
        text = source.read_text(encoding="utf-8")
        for match in re.finditer(r"```json\s*\n(.*?)\n(?:>\s*)?```", text, flags=re.DOTALL):
            block = "\n".join(re.sub(r"^>\s?", "", line) for line in match.group(1).splitlines())
            line_number = text[:match.start()].count("\n") + 1
            try:
                json.loads(block)
            except json.JSONDecodeError as error:
                raise CheckFailure(f"{relative_path}:{line_number} 的 JSON 示例无效：{error}") from error
            checked += 1
    require(checked > 0, "没有找到可校验的 Markdown JSON 示例")


def check_markdown_python() -> None:
    checked = 0
    for relative_path in REQUIRED_SOURCES:
        source = ROOT / relative_path
        if source.suffix != ".md":
            continue
        text = source.read_text(encoding="utf-8")
        for match in re.finditer(r"```python\s*\n(.*?)\n```", text, flags=re.DOTALL):
            line_number = text[:match.start()].count("\n") + 1
            try:
                ast.parse(match.group(1), filename=f"{relative_path}:{line_number}")
            except SyntaxError as error:
                raise CheckFailure(f"{relative_path}:{line_number} 的 Python 示例语法无效：{error}") from error
            checked += 1
    require(checked > 0, "没有找到可校验的 Markdown Python 示例")


def check_pdfs() -> None:
    template = ROOT / "templates/eisvogel.latex"
    build_config = ROOT / "Makefile"
    actual_outputs = {
        path.relative_to(ROOT).as_posix()
        for path in ROOT.glob("**/output/*.pdf")
    }
    unexpected = sorted(actual_outputs - EXPECTED_PDFS.keys())
    missing = []
    stale = []
    invalid = []
    for output, source_paths in EXPECTED_PDFS.items():
        pdf = ROOT / output
        if not pdf.is_file():
            missing.append(output)
            continue
        if pdf.stat().st_size < 1_000 or pdf.read_bytes()[:5] != b"%PDF-":
            invalid.append(output)
        newest_input = max(
            [template.stat().st_mtime, build_config.stat().st_mtime, *[(ROOT / path).stat().st_mtime for path in source_paths]]
        )
        if pdf.stat().st_mtime < newest_input:
            stale.append(output)

    require(not unexpected, f"存在计划外 PDF：{', '.join(unexpected)}")
    require(not missing, f"缺少 PDF：{', '.join(missing)}")
    require(not invalid, f"PDF 文件无效：{', '.join(invalid)}")
    require(not stale, f"PDF 比源文件旧：{', '.join(stale)}")


def main() -> int:
    checks = [
        ("必需源文件", check_sources),
        ("练习与答案覆盖", check_workbooks),
        ("交叉引用与术语", check_cross_references),
        ("Markdown JSON 示例", check_markdown_json),
        ("Markdown Python 示例", check_markdown_python),
        ("Notebook 离线执行", check_notebooks),
        ("PDF 完整性与新鲜度", check_pdfs),
    ]
    failures = []
    for name, check in checks:
        try:
            check()
            print(f"✓ {name}")
        except Exception as error:
            failures.append((name, error))
            print(f"✗ {name}: {error}")

    if failures:
        print(f"\n检查失败：{len(failures)} 项")
        return 1
    print("\n全部课程检查通过。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
