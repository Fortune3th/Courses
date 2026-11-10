#!/usr/bin/env python3
"""编译报告；--refresh 从标注重建正文，--redraw 同时重绘，--check 检查排版。"""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
SCRIPTS = ROOT / "脚本"


def python_for(modules):
    candidates = [Path(sys.executable)]
    candidates += sorted((Path.home() / ".cache/codex-runtimes").glob("*/dependencies/python/bin/python3"))
    for candidate in candidates:
        result = subprocess.run(
            [str(candidate), "-c", ";".join(f"import {name}" for name in modules)],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        if result.returncode == 0:
            return str(candidate)
    raise SystemExit("缺少依赖 " + ", ".join(modules) + "；请先运行 python3 -m pip install -r requirements.txt。")


def run(script, python=None):
    print(f"执行：{script}", flush=True)
    subprocess.run([python or sys.executable, str(SCRIPTS / script)], cwd=ROOT, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="从数据和正文生成脚本重建MD与Typst，会覆盖两份成稿源文件")
    parser.add_argument("--redraw", action="store_true", help="使用Gemini版绘图脚本重绘，包含--refresh")
    parser.add_argument("--check", action="store_true", help="额外渲染PDF页面并检查页边距和字体")
    args = parser.parse_args()
    typst = shutil.which("typst")
    if not typst:
        raise SystemExit("找不到 typst，请先安装并加入PATH。")
    if args.refresh or args.redraw:
        run("统计.py")
    if args.redraw:
        plot_python = python_for(["matplotlib", "numpy"])
        run("绘制RST.py", plot_python)
        run("绘制转移图.py", plot_python)
    if args.refresh or args.redraw:
        run("生成报告.py")
        run("生成Typst.py")
    source = ROOT / "个人报告/个人报告.typ"
    output = source.with_suffix(".pdf")
    subprocess.run([typst, "compile", "--root", str(ROOT), str(source), str(output)], cwd=ROOT, check=True)
    if args.check:
        check_python = python_for(["PIL", "pdfplumber", "pypdfium2"])
        run("检查PDF排版.py", check_python)
        run("验证项目.py", check_python)
    else:
        run("验证项目.py")
    print(f"完成：{output}")


if __name__ == "__main__":
    main()
