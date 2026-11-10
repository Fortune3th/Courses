#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
篇章修辞结构图 - 极简高精学术重绘 (Minimalist Clean RST Diagrams)
- 保持原版极简、清爽的学术风格 (无花哨色块，无冗余卡片，无视觉噪音)
- 严格按照单核 S->N、多核 N1...Nk 结构清晰展开
- 采用 Matplotlib 矢量绘制，输出高清 PNG (300 DPI)、SVG 与 PDF
"""

import json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

plt.rcParams['font.sans-serif'] = ['PingFang SC', 'Hiragino Sans GB', 'Heiti SC', 'STHeiti', 'Arial', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['figure.dpi'] = 300

WORKSPACE = Path(__file__).resolve().parent.parent
DATA_FILE = WORKSPACE / "个人报告/工作文件/标注数据.json"
OUT_DIR = Path(__file__).resolve().parent

with open(DATA_FILE, "r", encoding="utf-8") as f:
    abstracts_data = json.load(f)

def format_pset(nums):
    """格式化命题编号显示，如 [1, 2, 3] -> {p1–p3}"""
    if not nums:
        return "{}"
    if isinstance(nums[0], list):
        return [format_pset(sub) for sub in nums]
    nums = sorted(nums)
    parts = []
    start = prev = nums[0]
    for n in nums[1:] + [None]:
        if n is not None and n == prev + 1:
            prev = n
            continue
        parts.append(f"p{start}" if start == prev else f"p{start}–p{prev}")
        if n is not None:
            start = prev = n
    return "{" + ", ".join(parts) + "}"

def plot_single_rst(doc):
    aid = doc['Abstract_ID']
    relations = doc['relations']
    n_rel = len(relations)
    
    # 逻辑坐标体系设计 (参考原版黄金比例: W=2000, rowh=108)
    W = 2000
    rowh = 110
    top_margin = 150
    bottom_margin = 40
    H = top_margin + rowh * n_rel + bottom_margin
    
    # 尺寸以 inch 计 (300 DPI)
    fig_w = 16.0
    fig_h = 16.0 * (H / W)
    
    fig = plt.figure(figsize=(fig_w, fig_h), facecolor='white')
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(H, 0)  # y向下，符合直觉排版
    ax.axis('off')
    
    # 1. 顶部标题栏 (极简清爽学术排版)
    ax.text(W / 2, 50, f"{aid} 修辞关系图", fontsize=22, weight='semibold', ha='center', va='center', color='#182632')
    ax.text(W / 2, 100, "单核关系由卫星 S 指向核心 N   多核关系各参与项均为核心 N", fontsize=13, ha='center', va='center', color='#475569')
    
    # 色彩常数 (经典沉稳的学术蓝灰系)
    TEXT_COLOR = '#182632'
    LINE_COLOR = '#36566b'
    BORDER_COLOR = '#718897'
    ZEBRA_BG = '#f4f7f9'
    BOX_BG = '#ffffff'
    
    for i, r in enumerate(relations):
        y = top_margin + i * rowh
        
        # 隔行斑马纹背景
        if i % 2 == 0:
            rect = Rectangle((20, y - 8), W - 40, rowh, facecolor=ZEBRA_BG, edgecolor='none', zorder=1)
            ax.add_patch(rect)
            
        # 关系编号 (如 r1)
        ax.text(70, y + 46, r['id'], fontsize=14.5, weight='semibold', ha='center', va='center', color=TEXT_COLOR, zorder=3)
        
        if r['type'] == 'NS':
            # === 单核关系 (S -> N) ===
            s_text = f"S {format_pset(r['S'])}"
            n_text = f"N {format_pset(r['N'])}"
            
            # S 方框 (左)
            s_box = FancyBboxPatch((160, y + 10), 540, 70,
                                   boxstyle="round,pad=0,rounding_size=10",
                                   facecolor=BOX_BG, edgecolor=BORDER_COLOR, lw=1.5, zorder=2)
            ax.add_patch(s_box)
            ax.text(430, y + 46, s_text, fontsize=15, ha='center', va='center', color=TEXT_COLOR, zorder=3)
            
            # N 方框 (右)
            n_box = FancyBboxPatch((1300, y + 10), 540, 70,
                                   boxstyle="round,pad=0,rounding_size=10",
                                   facecolor=BOX_BG, edgecolor=BORDER_COLOR, lw=1.5, zorder=2)
            ax.add_patch(n_box)
            ax.text(1570, y + 46, n_text, fontsize=15, ha='center', va='center', color=TEXT_COLOR, zorder=3)
            
            # 中间连接箭头 (平直清晰)
            arrow_x1 = 725
            arrow_x2 = 1275
            arrow_y = y + 54
            
            ax.plot([arrow_x1, arrow_x2 - 12], [arrow_y, arrow_y], color=LINE_COLOR, lw=2.2, solid_capstyle='round', zorder=2)
            # 箭头头部
            ax.fill([arrow_x2, arrow_x2 - 15, arrow_x2 - 15],
                    [arrow_y, arrow_y - 6, arrow_y + 6],
                    color=LINE_COLOR, zorder=3)
            
            # 关系名称 (悬浮于箭线上方，清爽无遮挡)
            ax.text(1000, y + 30, r['name'], fontsize=14.5, weight='semibold', ha='center', va='center', color=TEXT_COLOR, zorder=3)
            
        else:
            # === 多核关系 (MN: N & N ...) ===
            groups = r['N']
            gn = len(groups)
            gap = 30
            left = 250
            right = 1750
            cw = (right - left - gap * (gn - 1)) / gn
            
            # 顶部关系名称
            ax.text(1000, y + 16, f"{r['name']}  多核心", fontsize=14.5, weight='semibold', ha='center', va='center', color=TEXT_COLOR, zorder=3)
            
            # 主水平连线
            line_y = y + 38
            ax.plot([left + cw / 2, right - cw / 2], [line_y, line_y], color=LINE_COLOR, lw=2.0, zorder=2)
            
            # 各核心分支及方框
            for j, g in enumerate(groups):
                cx = left + j * (cw + gap)
                bx = cx + cw / 2
                
                # 垂直分支引线
                ax.plot([bx, bx], [line_y, y + 48], color=LINE_COLOR, lw=2.0, zorder=2)
                
                # N 方框
                sub_box = FancyBboxPatch((cx, y + 48), cw, 48,
                                         boxstyle="round,pad=0,rounding_size=8",
                                         facecolor=BOX_BG, edgecolor=BORDER_COLOR, lw=1.5, zorder=2)
                ax.add_patch(sub_box)
                
                n_sub_text = f"N {format_pset(g)}"
                ax.text(bx, y + 72, n_sub_text, fontsize=14, ha='center', va='center', color=TEXT_COLOR, zorder=3)

    # 保存高精度矢量与位图文件
    out_png = OUT_DIR / f"{aid}_RST关系图.png"
    out_svg = OUT_DIR / f"{aid}_RST关系图.svg"
    out_pdf = OUT_DIR / f"{aid}_RST关系图.pdf"
    
    plt.savefig(out_png, dpi=300, facecolor='white')
    plt.savefig(out_svg, facecolor='white')
    plt.savefig(out_pdf, facecolor='white')
    plt.close()
    
    print(f"Generated clean minimalist {aid} RST diagram:")
    print(f"  - {out_png}")
    print(f"  - {out_svg}")
    print(f"  - {out_pdf}")

def main():
    for doc in abstracts_data:
        plot_single_rst(doc)

if __name__ == '__main__':
    main()
