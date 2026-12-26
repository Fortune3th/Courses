# 高级计算机视觉复习资料

Open Source的华中科技大学《高级计算机视觉（专硕）》的ppt、笔记与回忆版试卷，给后人复习使用。

## 1. 目录结构

```text
高级计算机视觉/
├── ppt/            
├── 复习/           
│   ├── 00_计算机视觉复习.md      
│   ├── L01-02 ~ L15_*.md       
│   ├── 重点.md                  
│   ├── 重点.tex                
│   ├── 重点.pdf                 
│   └── figures/                
└── 试卷/
    ├── 2026高级计算机视觉.tex
    └── 2026高级计算机视觉.pdf
```

## 2. 课程内容

| 讲次 | 主题 | 对应笔记 |
|---|---|---|
| Lecture 1–2 | 光与颜色：辐射度量、BRDF、颜色空间 | `复习/L01-02_light_and_color.md` |
| Lecture 3–4 | 成像几何：针孔模型、投影、消失点 | `复习/L03-04_imaging_geometry.md` |
| Lecture 5–6 | 图像匹配、对齐与拼接 | `复习/L05-06_image_alignment.md` |
| Lecture 7 | 目标识别导论 | `复习/L07_object_recognition.md` |
| Lecture 8 | 物体识别：统计建模与三维模型匹配 | `复习/L08_object_recognition_2.md` |
| Lecture 9 | 人脸检测、识别与主成分分析 | `复习/L09_face_detection_pca.md` |
| Lecture 10 | 视觉词袋模型 | `复习/L10_visual_recognition.md` |
| Lecture 11 | 基于部件的物体识别 | `复习/L11_part_based_models.md` |
| Lecture 12 | 深度网络与视觉识别 | `复习/L12_deep_networks.md` |
| Lecture 13 | 双目立体视觉 | `复习/L13_stereo_vision.md` |
| Lecture 14 | Shape from X：光度立体、运动、散焦 | `复习/L14_shape_from_x.md` |
| Lecture 15 | 目标跟踪：卡尔曼滤波、多模型滤波 | `复习/L15_tracking.md` |

## 3. 构建与阅读

### 生成 PDF

`重点.tex` 与 `试卷/2026高级计算机视觉.tex` 都用 XeLaTeX 编译，`ctexart` 处理中文：

```sh
cd 复习 && xelatex 重点.tex && xelatex 重点.tex
cd 试卷 && xelatex 2026高级计算机视觉.tex
```

`重点.tex` 要编译两遍：第一遍生成图的交叉引用，第二遍页码与引用才稳定。图片通过 `\input{figures/*.tikz}` 引入。

### 阅读笔记

`重点.md` 的图是内嵌 TikZ 代码块的，需要能渲染 TikZ 的预览器：

1. VS Code + Markdown Preview Enhanced（TikZ 由 node-tikzjax 渲染）

2. Obsidian + obsidian-tikzjax 插件
