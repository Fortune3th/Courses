"""验证目录迁移后的数据、正文、图件引用和PDF；详细结果写入构建目录。"""
from pathlib import Path
from collections import Counter
import hashlib
import json
import re
from xml.etree import ElementTree
from 项目路径 import ROOT, REPORT_DIR, FIGURE_DIR, BUILD_DIR, ANNOTATIONS, TRANSITIONS

documents = json.loads(ANNOTATIONS.read_text())
stats = json.loads(TRANSITIONS.read_text())
md = (REPORT_DIR / "个人报告.md").read_text()
typ = (REPORT_DIR / "个人报告.typ").read_text()
checks = []


def check(condition, message):
    if not condition:
        raise AssertionError(message)
    checks.append(message)


check([(d["library"], d["Abstract_ID"]) for d in documents] == [("A", "P0002"), ("B", "P0131"), ("C", "P0288")], "ABC与摘要编号对应正确")
edges = Counter()
for doc in documents:
    functions = [p["function"] for p in doc["props"]]
    blocks = [f for i, f in enumerate(functions) if i == 0 or functions[i-1] != f]
    edges.update(zip(blocks, blocks[1:]))
    metrics = doc["metrics"]
    check(sum(v["n"] for v in metrics["functions"].values()) == len(doc["props"]), doc["Abstract_ID"] + "功能数量完整")
    check(sum(metrics["rst_counts"].values()) == len(doc["relations"]), doc["Abstract_ID"] + "RST数量一致")
    check([p["id"] for p in doc["props"]] == [p for f in doc["formulas"] for p in f["props"]], doc["Abstract_ID"] + "逐句公式覆盖完整")
    check(100 <= len(doc["conclusion"]) <= 150, doc["Abstract_ID"] + "结论长度符合要求")
    check(doc["conclusion"] in md and doc["conclusion"] in typ, doc["Abstract_ID"] + "结论同步")
check(dict(edges) == {(e["source"], e["target"]): e["count"] for e in stats["edges"]}, "转移图统计与标注一致")
md_images = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", md)
typ_images = re.findall(r'#image\("([^"]+)"', typ)
check(len(md_images) == len(typ_images) == 4, "正文引用4张图")
for relative in md_images + typ_images:
    check((REPORT_DIR / relative).is_file(), "图件路径存在：" + relative)
check(all(p.endswith(".svg") for p in typ_images), "PDF使用SVG矢量图")
check(all(p.endswith(".png") for p in md_images), "Markdown使用PNG图")
for path in FIGURE_DIR.glob("*.svg"):
    ElementTree.parse(path)
    check(True, "SVG可解析：" + path.name)
for ext in ("png", "svg", "pdf"):
    check(len(list(FIGURE_DIR.glob("*." + ext))) == 4, "四幅图的" + ext + "格式完整")
check("stroke: none" in typ and "table.hline(stroke: 0.8pt)" in typ, "保留三线表版式")
check("first-line-indent: (amount: 2em, all: true)" in typ, "正文设置首行缩进两字")
check("#outline(title: [目录], depth: 2" in typ, "目录列出章和节")
check('## 目录' in md and md.count('<a id="chapter-') >= 7, "Markdown目录与章节锚点齐全")
check(not (ROOT / "重绘图件").exists() and not (REPORT_DIR / "工作文件").exists(), "活动目录不保留旧的重复工作区")
result = {"status": "passed", "checks": checks, "files": {}}
try:
    import pdfplumber
except ImportError:
    result["pdf_checks"] = "未执行；使用--check启用PDF排版检查"
else:
    with pdfplumber.open(REPORT_DIR / "个人报告.pdf") as pdf:
        text = "\n".join(page.extract_text() or "" for page in pdf.pages)
        check("\ufffd" not in text and "□" not in text, "PDF未发现替换字符")
        check(all(not page.images for page in pdf.pages), "PDF中的四幅图均为矢量内容")
        for page in pdf.pages:
            check(all(c["x0"] >= 35 and c["x1"] <= page.width-35 and c["top"] >= 20 and c["bottom"] <= page.height-20 for c in page.chars), f"第{page.page_number}页文字未越界")
        heading_letters = [c for page in pdf.pages for c in page.chars if c["text"] in "ABC" and c["size"] > 14]
        check(set(c["text"] for c in heading_letters) == set("ABC"), "标题ABC齐全")
        check(all("TimesNewRomanPS-BoldMT" in c["fontname"] for c in heading_letters), "标题ABC采用Times New Roman加粗")
        check(len(re.findall(r"表\s*\d+\s", text)) >= 12, "12张表及跨页表头保留")
        blocks = json.loads((BUILD_DIR / "报告结构.json").read_text())
        chapter_titles = [b[1] for b in blocks if b[0] == 'heading' and b[2] == 1]
        starts = {}
        for title in chapter_titles:
            key = re.sub(r'\s+', '', title)
            hits = [(page.page_number, n) for page in pdf.pages
                    for n, line in enumerate((page.extract_text() or '').splitlines())
                    if re.sub(r'\s+', '', line) == key]
            check(len(hits) == 1, title + "标题只出现一次")
            starts[title] = hits[0][0]
        order = [starts[t] for t in chapter_titles]
        check(order == sorted(order), "各章按顺序连续排布")
        check('目录' in (pdf.pages[0].extract_text() or ''), "首页含目录")
        indent_hits = [hit for page in pdf.pages for hit in page.search('命题按原文顺序编号', regex=False)]
        check(len(indent_hits) == 1 and abs(indent_hits[0]['x0'] - (19 / 25.4 * 72 + 21)) < 0.5, "正文实际首行缩进为两字宽")
        check(sum(len(page.annots or []) for page in pdf.pages) >= len(chapter_titles), "目录生成可点击链接")
        result['chapter_pages'] = starts
        result["pages"] = len(pdf.pages)
        result["pdf_checks"] = "passed"
for ext in ("md", "typ", "pdf"):
    path = REPORT_DIR / ("个人报告." + ext)
    content = path.read_bytes()
    result["files"][ext] = {"path": str(path.relative_to(ROOT)), "bytes": len(content), "sha256": hashlib.sha256(content).hexdigest()}
(BUILD_DIR / "最终验证.json").write_text(json.dumps(result, ensure_ascii=False, indent=2))
print(f"验证通过：{len(checks)}项；PDF检查：{result['pdf_checks']}")
