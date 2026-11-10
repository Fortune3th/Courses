# 建模与仿真 作业报告（LaTeX）编译说明

本目录下的两份报告均为**仿学术论文**排版的 LaTeX 文档，使用 ctex 文档类，
必须用 **XeLaTeX** 或 LuaLaTeX 编译（pdfLaTeX 无法处理中文）。

| 报告 | 源文件 | 输出 | 页数 | 图 |
|---|---|---|---|---|
| 课后作业一　自由落体 Simulink 仿真 | `report_free_fall.tex` | `report_free_fall.pdf` | 13 | `Figure_1.png`、`Figure_2.png` |
| 课后作业二　银行排队系统仿真 | `report_bank_queue.tex` | `report_bank_queue.pdf` | 18 | `bank_queue_fig1~3.png` |

图片与 `.tex` 位于同一目录，编译时**不要移动图片**。

---

## 一、MiKTeX 命令行编译（本机已实测通过）

```powershell
# 作业一
cd "Homework_1"
xelatex report_free_fall.tex
xelatex report_free_fall.tex      # 第二次：生成正确的目录与交叉引用

# 作业二
cd "Homework_2"
xelatex report_bank_queue.tex
xelatex report_bank_queue.tex
```

或用 `latexmk` 一步完成（自动判断编译次数）：

```powershell
latexmk -xelatex report_free_fall.tex
latexmk -xelatex report_bank_queue.tex
```

**必须编译两次**：第一次生成 `.aux`，第二次才能正确解析图表编号与交叉引用
（只编译一次会看到 “Reference ... undefined” 的警告，PDF 中显示为 `??`）。

若 MiKTeX 提示缺少宏包，在弹出的对话框中选 “Install”，或预先执行：

```powershell
mpm --install=ctex
mpm --install=tikz
mpm --install=algorithm2e
```

本机（D:\Apps\MikTex）实测结果：两份文档均**零错误、零 Overfull 警告**编译通过。

## 二、TeXstudio / WinEdt 等编辑器

在编辑器设置中把默认编译器改为 **XeLaTeX**（不要用 pdfLaTeX），
然后按两次编译按钮（或使用 “Build & View” 自动多次编译）。

## 三、Overleaf 上传

1. 新建项目，把 `.tex` 与所用 `.png` 一起上传到**同一目录**；
2. `Menu → Compiler` 选择 **XeLaTeX**；
3. 点击 Recompile（Overleaf 会自动处理多次编译）。

## 四、字体说明

文档使用 `ctexart` 的 `fontset=windows` 选项（调用系统自带的宋体/黑体/楷体）。

- **Windows**：无需任何改动，直接编译；
- **macOS / Linux**：把 `fontset=windows` 改为 `fontset=macnew` 或 `fontset=fandol`
  （fandol 字体随 TeX Live 发行，最稳妥）。

## 五、文档结构（仿论文体例）

两份报告均采用以下结构：

```
标题 / 课程·班级·学号·姓名
摘要（含关键词）
1  引言（问题背景 / 作业任务 / 本文工作）
2  数学建模（模型假设、方程建立、解析解或理论公式、参数计算）
3  仿真模型设计（模块或算法选型、结构框图/流程图、参数配置、算法伪代码）
4  仿真运行结果（数值结果表、图形结果、仿真可信度验证）
5  结果分析与讨论（回答问题、原因分析、方法讨论）
6  结论（编号列出的主要结论）
附录 A　提交文件清单与运行方法
附录 B　MATLAB 程序完整清单
```

版式细节：`booktabs` 三线表、`caption` 中文图表题注、`tikz` 结构框图、
`algorithm2e` 伪代码、`listings` 代码清单、`hyperref` 交叉引用与书签。
交叉引用（图/表/式/算法编号）全部自动生成，修改内容后重新编译两次即可同步更新。
