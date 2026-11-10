#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
三篇摘要功能转移图 - 极简高精学术重绘 (Minimalist Publication Style)
- 保持原版极简、清爽的学术风格 (无花哨色块，无冗余卡片)
- 彻底解决曲线与标签重叠、交叉拥挤问题
- 采用 Matplotlib 矢量绘制，输出高清 PNG (300 DPI)、SVG 与 PDF
"""

import math
import json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

plt.rcParams['font.sans-serif'] = ['PingFang SC', 'Hiragino Sans GB', 'Heiti SC', 'STHeiti', 'Arial', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['figure.dpi'] = 300

from 项目路径 import FIGURE_DIR as OUT_DIR, TRANSITIONS
STATS = json.loads(TRANSITIONS.read_text())

# 画布尺寸 (逻辑坐标体系: 0~2400 x 0~1600)
W, H = 2300, 1550
fig = plt.figure(figsize=(15.33, 10.33), facecolor='white')
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W)
ax.set_ylim(H, 0)  # y 轴向下，符合直觉阅读坐标
ax.axis('off')

# 1. 标题与副标题 (极简学术排版)
ax.text(W / 2, 80, "三篇摘要的功能转移图", fontsize=23, weight='semibold', ha='center', va='center', color='#182632')
ax.text(W / 2, 130, "连续同标签先合并   边标签为转移概率   节点面积对应平均命题数", fontsize=13, ha='center', va='center', color='#475569')

# 2. 节点定义 (遵循原版紧凑典雅布局，微调以彻底避让交叉)
# 命题数: F1: 1.33, F2: 0.67, F3: 2.0, F4: 10.0, F5: 0.67, F6: 0.67, F7: 1.67
pos = {
    'F1': (300, 420),
    'F2': (300, 960),
    'F3': (750, 690),
    'F4': (1260, 690),
    'F5': (1720, 420),
    'F6': (1720, 980),
    'F7': (2020, 690),
    'END': (2020, 480)
}

rad = {
    'F1': 56,
    'F2': 46,
    'F3': 66,
    'F4': 142,   # 核心枢纽节点
    'F5': 46,
    'F6': 46,
    'F7': 62,
    'END': 42
}
# 保留新版布局，面积由统计中的平均命题数精确确定。
rad.update({node: 142 * math.sqrt(mean / STATS['node_mean']['F4'])
            for node, mean in STATS['node_mean'].items()})

# 3. 边及控制点精心设计 (彻底拉开回环与前向边，零重叠)
EDGES = [
    # --- 前向主干边 (顺向推进) ---
    {'s': 'F2', 't': 'F3', 'txt': '100%', 'ctrl': (490, 890)},
    {'s': 'F1', 't': 'F3', 'txt': '33%',  'ctrl': (510, 460)},
    {'s': 'F1', 't': 'F4', 'txt': '67%',  'ctrl': (770, 360)},
    {'s': 'F3', 't': 'F4', 'txt': '67%',  'ctrl': (1005, 690)},
    {'s': 'F4', 't': 'F5', 'txt': '33%',  'ctrl': (1570, 620)},
    {'s': 'F4', 't': 'F6', 'txt': '33%',  'ctrl': (1470, 920)},
    {'s': 'F4', 't': 'F7', 'txt': '17%',  'ctrl': (1640, 690)},
    {'s': 'F6', 't': 'F7', 'txt': '100%', 'ctrl': (1930, 950)},
    {'s': 'F7', 't': 'END', 'txt': '100%', 'ctrl': (2020, 585)},

    # --- 回返解释边 (大幅拉开间距，完全消除与前向边的粘连) ---
    {'s': 'F3', 't': 'F1', 'txt': '33%',  'ctrl': (450, 710)},
    {'s': 'F4', 't': 'F1', 'txt': '17%',  'ctrl': (780, 50)},   # 大弧度从顶端穿过，与 F1->F4 (360) 形成 160px 的超大安全间距
    {'s': 'F5', 't': 'F4', 'txt': '100%', 'ctrl': (1420, 260)}, # 走外围上方通道，与 F4->F5 (620) 彻底隔开 180px
]

# 控制点负责布局，概率与统计说明只读取数据，避免修改标注后图文失配。
edge_probabilities = {(e['source'], e['target']): e['probability'] for e in STATS['edges']}
expected_pairs = {(e['s'], e['t']) for e in EDGES if e['t'] != 'END'}
if expected_pairs != set(edge_probabilities):
    raise ValueError('功能转移边发生变化，请先为新增或删去的边调整绘图布局。')
for e in EDGES:
    if e['t'] == 'END':
        n = STATS['end'].get(e['s'], 0)
        total = n + sum(v['count'] for v in STATS['edges'] if v['source'] == e['s'])
        probability = n / total if total else 0
    else:
        probability = edge_probabilities[(e['s'], e['t'])]
    e['txt'] = f'{probability:.0%}'

def get_curve_points(p0, p1, p2, r0, r1):
    """计算贝塞尔曲线在圆边界上的确切端点与平滑点集"""
    p0 = np.array(p0, dtype=float)
    p1 = np.array(p1, dtype=float)
    p2 = np.array(p2, dtype=float)
    
    ts = np.linspace(0, 1, 201)
    curve = (1 - ts[:, None])**2 * p0 + 2 * (1 - ts[:, None]) * ts[:, None] * p1 + ts[:, None]**2 * p2
    
    d0 = np.linalg.norm(curve - p0, axis=1)
    d2 = np.linalg.norm(curve - p2, axis=1)
    
    mask = (d0 >= r0 + 4) & (d2 >= r1 + 10)
    valid_pts = curve[mask]
    if len(valid_pts) < 2:
        return curve
    return valid_pts

# 绘制所有曲线及箭头
EDGE_COLOR = '#3b5a6f'

for e in EDGES:
    p0 = pos[e['s']]
    p2 = pos[e['t']]
    p1 = e['ctrl']
    r0 = rad[e['s']]
    r1 = rad[e['t']]
    
    pts = get_curve_points(p0, p1, p2, r0, r1)
    
    # 绘制平滑抗锯齿曲线
    ax.plot(pts[:, 0], pts[:, 1], color=EDGE_COLOR, lw=2.4, solid_capstyle='round', zorder=2)
    
    # 绘制尖锐优雅的末端箭头
    p_last = pts[-1]
    p_prev = pts[-6] if len(pts) >= 6 else pts[0]
    ang = math.atan2(p_last[1] - p_prev[1], p_last[0] - p_prev[0])
    arrow_len = 16
    arrow_w = 0.42
    
    a1 = (p_last[0] - arrow_len * math.cos(ang - arrow_w), p_last[1] - arrow_len * math.sin(ang - arrow_w))
    a2 = (p_last[0] - arrow_len * math.cos(ang + arrow_w), p_last[1] - arrow_len * math.sin(ang + arrow_w))
    
    ax.fill([p_last[0], a1[0], a2[0]], [p_last[1], a1[1], a2[1]], color=EDGE_COLOR, zorder=3)
    
    # 精确计算曲线中点作为概率标签位置 (0.25*p0 + 0.5*p1 + 0.25*p2)
    mid_pt = 0.25 * np.array(p0) + 0.5 * np.array(p1) + 0.25 * np.array(p2)
    
    # 绘制极简清爽的概率标签 (白色底色阻挡背景，纯黑粗体字)
    bbox_dict = dict(boxstyle='square,pad=0.25', facecolor='white', edgecolor='none', zorder=4)
    ax.text(mid_pt[0], mid_pt[1], e['txt'], fontsize=13, weight='semibold', ha='center', va='center',
            color='#182632', bbox=bbox_dict, zorder=5)

# 绘制节点
NODE_BG = '#e6eff4'
NODE_BORDER = '#2d536b'

for f_id, (cx, cy) in pos.items():
    r = rad[f_id]
    
    # 节点外圆 (清爽淡蓝底 + 经典深蓝圈)
    circle = Circle((cx, cy), r, facecolor=NODE_BG, edgecolor=NODE_BORDER, lw=2.2, zorder=6)
    ax.add_patch(circle)
    
    # 节点文字
    if f_id == 'END':
        ax.text(cx, cy, "结束", fontsize=14, weight='semibold', ha='center', va='center', color='#182632', zorder=7)
    else:
        ax.text(cx, cy, f_id, fontsize=20 if f_id != 'F4' else 24, weight='semibold',
                ha='center', va='center', color='#182632', zorder=7)

# 结束状态补充标注
ax.text(pos['END'][0] + 75, pos['END'][1], "100%", fontsize=12.5, ha='left', va='center', color='#182632')

# 4. 底部学术释义 (完全恢复原版 4 行经典典雅排版)
y_bottom = 1200
ax.text(W / 2, y_bottom, "F1 领域背景   F2 已有研究   F3 问题缺口   F4 主要结果", fontsize=15.5, ha='center', va='center', color='#182632')
ax.text(W / 2, y_bottom + 52, "F5 结果解释与新认识   F6 领域意义   F7 更广意义与前景", fontsize=15.5, ha='center', va='center', color='#182632')
ax.text(W / 2, y_bottom + 120, "F4含方法性研究介绍 M 与实质成果 R   各摘要末尾进入结束状态   结束不计入图密度", fontsize=14, ha='center', va='center', color='#475569')
count = STATS['transition_count']
edge_count = len(STATS['edges'])
possible = len(STATS['nodes']) * (len(STATS['nodes']) - 1)
ax.text(W / 2, y_bottom + 172,
        f"{count}次跨功能转移   {edge_count}种有向边   密度 {edge_count}/{possible} = {STATS['density']:.1%}   回返转移 {STATS['back_count']}/{count} = {STATS['back_count']/count:.1%}",
        fontsize=15, weight='semibold', ha='center', va='center', color='#182632')

# 导出高质量文件
out_png = OUT_DIR / "三篇摘要功能转移图.png"
out_svg = OUT_DIR / "三篇摘要功能转移图.svg"
out_pdf = OUT_DIR / "三篇摘要功能转移图.pdf"

plt.savefig(out_png, dpi=300, facecolor='white')
plt.savefig(out_svg, facecolor='white')
plt.savefig(out_pdf, facecolor='white')
plt.close()

print("Minimalist clean Figure 4 generated successfully:")
print(f"  - {out_png}")
print(f"  - {out_svg}")
print(f"  - {out_pdf}")
