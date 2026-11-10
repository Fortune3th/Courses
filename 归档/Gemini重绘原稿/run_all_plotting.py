#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
一键执行所有学术图件重绘脚本 (Master Plotting Runner)
依序执行：
1. plot_rst_diagrams.py: 重新绘制 P0002, P0131, P0288 修辞关系图 (PNG/SVG/PDF)
2. plot_transition_graph.py: 重新绘制三篇摘要功能状态转移图 (PNG/SVG/PDF)
"""

import subprocess
import sys
from pathlib import Path

CUR_DIR = Path(__file__).resolve().parent

WORKSPACE = CUR_DIR.parent

def run_script(script_name):
    script_path = CUR_DIR / script_name
    print(f"\n[RUNNING] {script_name} ...")
    res = subprocess.run([sys.executable, str(script_path)], cwd=str(CUR_DIR))
    if res.returncode != 0:
        print(f"[ERROR] Failed to run {script_name}")
        sys.exit(res.returncode)
    print(f"[COMPLETED] {script_name} finished successfully.")

def main():
    import shutil
    print("=" * 60)
    print("开始重绘个人报告中的所有学术图件 (Matplotlib 出版级渲染)")
    print("=" * 60)
    run_script("plot_rst_diagrams.py")
    run_script("plot_transition_graph.py")
    
    # 自动同步至 个人报告/图件
    target_dir = WORKSPACE / "个人报告/图件"
    target_dir.mkdir(exist_ok=True)
    for ext in ["*.png", "*.svg", "*.pdf"]:
        for f in CUR_DIR.glob(ext):
            shutil.copy2(f, target_dir / f.name)
    print(f"\n[SYNC] 所有新版图件已同步至: {target_dir}")
    
    # 尝试自动编译 Typst 报告
    typ_file = WORKSPACE / "个人报告/个人报告.typ"
    pdf_file = WORKSPACE / "个人报告/个人报告.pdf"
    if typ_file.exists():
        typst_cmd = shutil.which("typst")
        if typst_cmd:
            print("[COMPILE] 正在重新编译个人报告.pdf ...")
            c_res = subprocess.run([typst_cmd, "compile", str(typ_file), str(pdf_file)])
            if c_res.returncode == 0:
                print("[SUCCESS] 个人报告.pdf 编译成功！")
    
    print("\n" + "=" * 60)
    print("所有学术图件已全部成功重绘并完成同步！")
    print("=" * 60)

if __name__ == '__main__':
    main()
