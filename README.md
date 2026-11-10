# 科学摘要分析个人报告

分析对象：库A P0002、库B P0131、库C P0288。成稿位于 `个人报告/`，包含Markdown、Typst与PDF。标题西文采用Times New Roman加粗，正文首行缩进两字，章节连续排版，正文前附章节目自动目录，表格为三线表。四幅图沿用Gemini重绘的布局与配色，PDF嵌入SVG矢量图，Markdown使用PNG。

## 目录

```text
仿真与建模/
├── README.md                 项目入口
├── build.py                  统一构建命令
├── requirements.txt          Python依赖
├── 个人报告/                  三份成稿：.md / .typ / .pdf
├── 资料/
│   ├── 大作业/                课程要求及其配套图片
│   ├── 我的题目.txt           原始三篇摘要，保留原始文件名与内容
│   └── 课堂摘录/              课堂PDF抽取文本与相关页面
├── 数据/
│   ├── 标注数据.json          命题、功能、RST关系、解释及逐篇指标
│   └── 转移统计.json          由标注计算的功能转移统计
├── 图件/                      4幅正式图，各含PNG / SVG / PDF
├── 脚本/
│   ├── 项目路径.py            所有脚本共用的路径配置
│   ├── 编写标注.py            初始标注的生成记录，不在默认构建中运行
│   ├── 统计.py                只计算统计，不绘图、不编译
│   ├── 绘制RST.py             Gemini版RST绘图脚本
│   ├── 绘制转移图.py          Gemini版转移图，数值由数据文件提供
│   ├── 生成报告.py            生成Markdown与报告结构
│   ├── 生成Typst.py           按报告结构生成Typst
│   ├── 检查PDF排版.py         渲染页面并检查文字边界
│   └── 验证项目.py            检查数据、引用、图件和PDF字体
├── 文档/                      修改、编译和人工核对说明
├── 构建/                      报告结构、验证记录、预览图片等生成文件
├── 归档/                      Gemini原始脚本和历史验证记录
└── .planning/报告整理/         任务过程记录
```

`图件/`是正式图件的唯一存放位置，脚本直接输出到这里。`数据/标注数据.json`是当前标注来源，`构建/`只保存可再生成的中间结果。默认构建不会执行初始标注脚本，也不会覆盖正文源文件。

## 使用

需要已安装Typst和Python 3.11或更新版本。绘图及PDF检查依赖可安装到虚拟环境：

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

编译当前Typst，保留手动修改的内容：

```sh
python3 build.py
```

编译并生成PDF逐页预览、检查字体与页边距：

```sh
python3 build.py --check
```

修改正文生成脚本后，重新生成Markdown、Typst与PDF：

```sh
python3 build.py --refresh --check
```

修改标注后，重算指标、重绘全部图件并重建报告：

```sh
python3 build.py --redraw --check
```

`--refresh`和`--redraw`会覆盖Markdown与Typst成稿；需要长期保留的正文修改应写入 `脚本/生成报告.py`，标注修改应写入 `数据/标注数据.json`。`--redraw`包含`--refresh`。构建命令可从任意工作目录运行，传入 `build.py` 的实际路径即可。在Codex环境中，检查工具可自动使用已有的文档Python运行时；其他环境使用当前Python及requirements中的依赖。

也可直接从项目根目录编译：

```sh
typst compile --root . 个人报告/个人报告.typ 个人报告/个人报告.pdf
```

由于图件放在成稿目录之外，直接调用Typst时需要指定项目根目录。

## 修改与核对

详细说明见 `文档/编译与修改说明.md`。姓名、学号尚待填写；提交前需人工核对语义和标注判断。自动检查只验证数据、统计、路径和排版，不能代替人工判断。

最新检查结果为 `构建/最终验证.json`，逐页预览位于 `构建/PDF预览/`。`归档/Gemini重绘原稿/`保存导入时的绘图脚本和说明，供追溯使用；日常修改应使用 `脚本/`中的活动版本。
