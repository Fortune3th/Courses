// 编辑正文可直接修改下方内容；标注见../数据，图件见../图件，脚本见../脚本。
// 项目根目录编译：typst compile --root . 个人报告/个人报告.typ 个人报告/个人报告.pdf
#set document(title: "科学摘要的命题功能与修辞结构分析个人报告", date: datetime(year: 2026, month: 10, day: 19))
#set page(paper: "a4", margin: (left: 19mm, right: 19mm, top: 19mm, bottom: 18mm),
  header: align(right, text(size: 8pt, fill: rgb("555555"))[建模与仿真  科学摘要分析]),
  footer: context align(center, text(size: 9pt, counter(page).display("1"))))
#set text(font: ("Times New Roman", "Songti SC", "Libertinus Serif"), size: 10.5pt, lang: "zh", fill: black)
#set par(leading: 4.5pt, spacing: 7pt, justify: true, first-line-indent: (amount: 2em, all: true))
#set heading(numbering: none)
#show heading.where(level: 1): it => {
  block(above: 13pt, below: 8pt, sticky: true)[
    #set par(first-line-indent: 0pt)
    #text(font: ("Times New Roman", "Heiti SC"), weight: "bold", size: 15pt)[#it.body]
  ]
}
#show heading.where(level: 2): it => block(above: 10pt, below: 6pt, sticky: true)[#set par(first-line-indent: 0pt)
  #text(font: ("Times New Roman", "Heiti SC"), weight: "bold", size: 11.5pt)[#it.body]]
#show outline: it => {
  set par(first-line-indent: 0pt)
  it
}
#let report-table(cols, headers, rows, caption, kind) = {
  set text(size: 9pt)
  set table.cell(breakable: false)
  set par(leading: 3pt, spacing: 3pt, justify: false, first-line-indent: 0pt)
  table(columns: cols, inset: (x: 5pt, y: 5pt),
    align: center + horizon,
    stroke: none,
    fill: none,
    table.header(repeat: true,
      table.cell(colspan: cols.len(), align: center, inset: (top: 6pt, bottom: 7pt), text(size: 10pt, caption)),
      table.hline(stroke: 0.8pt),
      ..headers.map(h => table.cell(align: center + horizon, strong(h))),
      table.hline(stroke: 0.5pt)),
    ..rows.flatten(),
    table.footer(repeat: true, table.hline(stroke: 0.8pt)))
}


#block(above: 2pt, below: 12pt)[#set par(first-line-indent: 0pt)
#text(font: ("Times New Roman", "Heiti SC"), size: 20pt, weight: "bold", "科学摘要的命题功能与修辞结构分析个人报告")]

#block[#set par(first-line-indent: 0pt)
#text("分析对象  库A P0002  库B P0131  库C P0288")]

#block[#set par(first-line-indent: 0pt)
#text("姓名：＿＿＿    学号：＿＿＿    课程：建模与仿真    日期：2026年10月19日")]

#text("这三篇摘要都讨论自然环境变化带来的影响，但关注的问题不同：P0002估计气候变化对儿童疟疾的影响，P0131讨论怎样度量社区韧性，P0288则从城市活动响应讨论降雨韧性和预警标准。本文按原子命题、功能标签和RST关系逐篇分析，再比较它们怎样提出问题、呈现结果和说明贡献。比较范围仅限这三篇选文。")

#v(0.8em)
#outline(title: [目录], depth: 2, indent: 1.2em)

= #text("一 选文信息与统一标注口径")

#report-table((2fr, 2.6fr, 12.2fr),
([#text("摘要编号")], [#text("库号")], [#text("英文题名与研究主题")],),
(([#text("P0002")], [#text("A")], [#text("The past and future impact of climate change on childhood malaria in Africa")#linebreak()#text("气候变化对非洲儿童疟疾的历史及未来影响")],),
([#text("P0131")], [#text("B")], [#text("Measuring inequality in community resilience to natural disasters using large-scale mobility data")#linebreak()#text("哈维飓风中的社区韧性度量与不平等")],),
([#text("P0288")], [#text("C")], [#text("Quantifying unequal urban resilience to rains across China from location-aware big data")#linebreak()#text("中国城市降雨韧性与预警标准的地区差异")],),), "表1  选文信息", "text")

== #text("1 命题划分与符号计数")

#text("命题按原文顺序编号。一条命题表达一个可以单独判断的陈述；主语和指代根据上下文补全，可能性、地区、时间、情景和置信区间随结论一起保留。同一估计的数值与区间合为一条，能够分别判断的地区结果则拆开。具体拆分理由见各篇说明。")

#text("逐句公式记录一句中同时提出了哪些命题，因此本次使用的联结符都是合取∧。因果、让步和目的另用RST表示；已经写入命题的否定与条件不再重复加符号。符号数量按逐句公式统计，连接各句所需的合取另外列出。")

#text("词数只统计摘要正文：去除疑似行号和[1]等引文标记后，按空白分词，计入含字母或数字的词元。连字符词、带逗号的数字和无空格的数字区间均各计一词，单独的标点不计。三篇使用同一口径。")

== #text("2 功能标签与方法介绍的处理")

#report-table((1.4fr, 3.8fr, 11.6fr),
([#text("标签")], [#text("课堂名称")], [#text("本报告采用的判断口径")],),
(([#text("F1")], [#text("领域背景")], [#text("学科情境、实际风险、研究对象的重要性或当前状态。")],),
([#text("F2")], [#text("已有研究")], [#text("已有概念、已有研究及研究进展。")],),
([#text("F3")], [#text("问题缺口")], [#text("尚未解决的认识、测度或量化问题。")],),
([#text("F4")], [#text("主要结果")], [#text("本研究工作及主要结果；用附注M与R区分研究介绍和实质成果。")],),
([#text("F5")], [#text("结果解释与新认识")], [#text("将结果概括为认识，或将其与已有发现联系。")],),
([#text("F6")], [#text("领域意义")], [#text("作者对本研究在所属领域中贡献的概括。")],),
([#text("F7")], [#text("更广意义与前景")], [#text("公共决策、研究推广及未来工作的用途或目标。")],),), "表2  功能标签与判断口径", "text")

#text("课堂七类功能中没有单列方法类，本文把数据、对象和分析任务并入F4，附记M；实证发现、度量定义和预测结果附记R。M、R只用于区分F4内部的内容，每个命题仍只计一个主标签。对比时另列M、R数量及首个R的位置。团队汇总时需要采用一致的归类口径。")

#text("功能取决于句子在摘要中的作用。例如，作者已经得到的未来情景预测属于F4-R，提出供后续研究使用的范式则属于F7。")

== #text("3 RST记录与图的口径")

#text("RST关系采用课堂清单。核心—卫星关系记为S→N，多核心关系各项均标N。每行关系计一次，即使一项List包含多个命题，也只计一次；备选解释留在文字说明中。")

#text("标注范围参照课堂示例，同时记录局部的列举、对照、详述，以及背景、结果概括和用途等整体连接。图展示这些已选关系，并非完整RST树；关系数量和比例都以这一范围为准。")

#text("核心和卫星是相对角色，同一命题参与不同关系时，角色可以变化。Evidence记录作者怎样用一项陈述支持另一项陈述，不能代替实证检验。关系含义参照课堂材料和RST定义页，标签仍限于课堂范围。")

= #text("二 库A 摘要 P0002 的分析")

#text("The past and future impact of climate change on childhood malaria in Africa")

== #text("1 摘要原文")

#text("S1、S2等编号用于定位原句。")

#text("S1  Despite recent advances in climate change attribution, many health impacts remain unmeasured [1].")

#text("S2  Here we leverage over a century of clinical data [2] to investigate whether human-caused climate change has increased the burden of childhood malaria across sub-Saharan Africa.")

#text("S3  We find a robust effect of temperature and extreme precipitation on prevalence, consistent with previous findings at local scales and in laboratory experiments.")

#text("S4  We estimate that rising temperatures have probably increased malaria in East and southern Africa, but averted a comparable number of cases in West Africa, with a net impact of 1 excess case per 1,000 children (95% confidence interval (CI) −4 to 6) across the continent.")

#text("S5  Over the coming century, we project that climate change could marginally accelerate the elimination of malaria in West and central Africa, where the present-day burden is highest; across the continent, this could avert 1 (low greenhouse gas emissions: 95% CI −2 to 6) to 20 (high greenhouse gas emissions: 95% CI 0–52) cases per 1,000 children by the end of the century.")

#text("S6  However, reducing future global warming from 3 °C to under 2 °C could prevent an average of 5 excess cases per 1,000 in high-elevation (more than 1 km) East Africa and in southern Africa (95% CIs −3 to 13 and −4 to 14, respectively) by 2100.")

#text("S7  Our study resolves a decades-old debate about one of the first suspected health impacts of climate change, providing a template for future work measuring its true global burden.")

== #text("2 原子命题与主功能")

#report-table((1fr, 4.2fr, 5.3fr, 1.5fr, 4.8fr),
([#text("命题")], [#text("原文对应片段")], [#text("原子命题中文表述")], [#text("主功能")], [#text("判断依据")],),
(([#text("p1")], [#text("recent advances in climate change attribution")], [#text("气候变化归因研究近期取得了进展。")], [#text("F2")], [#text("交代相关研究进展。")],),
([#text("p2")], [#text("many health impacts remain unmeasured")], [#text("气候变化的许多健康影响仍未得到量化测量。")], [#text("F3")], [#text("指出健康影响的量化缺口。")],),
([#text("p3")], [#text("leverage over a century of clinical data")], [#text("本研究使用跨越一个多世纪的临床数据。")], [#text("F4-M")], [#text("交代数据时间跨度。")],),
([#text("p4")], [#text("investigate whether human-caused climate change has increased … childhood malaria across sub-Saharan Africa")], [#text("本研究考察人为气候变化是否增加了撒哈拉以南非洲儿童的疟疾负担。")], [#text("F4-M")], [#text("交代要检验的问题，whether保留了问题的开放性。")],),
([#text("p5")], [#text("a robust effect of temperature … on prevalence")], [#text("研究发现温度对疟疾患病率具有稳健影响。")], [#text("F4-R")], [#text("报告温度对患病率的效应。")],),
([#text("p6")], [#text("a robust effect of … extreme precipitation on prevalence")], [#text("研究发现极端降水对疟疾患病率具有稳健影响。")], [#text("F4-R")], [#text("与温度效应并列的发现。")],),
([#text("p7")], [#text("consistent with previous findings at local scales and in laboratory experiments")], [#text("上述发现与既有地方尺度研究及实验室实验的发现一致。")], [#text("F5")], [#text("联系已有发现，说明本研究结果与既有认识一致。")],),
([#text("p8")], [#text("rising temperatures have probably increased malaria in East … Africa")], [#text("作者估计，气温上升很可能增加了东非的疟疾病例。")], [#text("F4-R")], [#text("报告东非的历史影响，保留估计语气。")],),
([#text("p9")], [#text("and southern Africa")], [#text("作者估计，气温上升很可能增加了非洲南部的疟疾病例。")], [#text("F4-R")], [#text("同一句中另一个受影响地区；限定沿用p8。")],),
([#text("p10")], [#text("but averted a comparable number of cases in West Africa")], [#text("同一历史估计认为，气温上升在西非避免了数量相当的疟疾病例。")], [#text("F4-R")], [#text("与东非、非洲南部形成方向相反的地区结果。")],),
([#text("p11")], [#text("net impact of 1 excess case per 1,000 children (95% … CI −4 to 6) across the continent")], [#text("非洲大陆历史净影响估计为每千名儿童增加1例，95%置信区间为−4至6例。")], [#text("F4-R")], [#text("净效应与区间作为同一估计保留；区间跨零。")],),
([#text("p12")], [#text("Over the coming century … could marginally accelerate … in West and central Africa")], [#text("未来一个世纪，作者预测气候变化可能略微加快西非和中非的疟疾消除进程。")], [#text("F4-R")], [#text("研究已报告的预测结果，保留could与marginally。")],),
([#text("p13")], [#text("where the present-day burden is highest")], [#text("西非和中非是当前疟疾负担最高的地区。")], [#text("F1")], [#text("插入当前负担背景，帮助解释地区预测的意义。")],),
([#text("p14")], [#text("across the continent … avert 1 (low greenhouse gas emissions: 95% CI −2 to 6) … by the end of the century")], [#text("在低温室气体排放情景下，作者预测到本世纪末，气候变化可能使非洲大陆每千名儿童避免1例疟疾，95%置信区间为−2至6例。")], [#text("F4-R")], [#text("低排放预测的点估计和区间共同构成一个结果。")],),
([#text("p15")], [#text("20 (high greenhouse gas emissions: 95% CI 0–52) cases per 1,000 children")], [#text("在高温室气体排放情景下，同一预测为每千名儿童可能避免20例疟疾，95%置信区间为0至52例。")], [#text("F4-R")], [#text("高排放预测与p14具有相同的时间及大陆范围。")],),
([#text("p16")], [#text("reducing … from 3 °C to under 2 °C could prevent an average of 5 … high-elevation … East Africa and … southern Africa … respectively … by 2100")], [#text("若将未来全球升温由3℃降至低于2℃，到2100年，在海拔超过1千米的东非及非洲南部可平均每千名儿童避免5例额外病例；两地区的95%置信区间分别为−3至13例、−4至14例。")], [#text("F4-R")], [#text("保留整体平均值与分别对应的区间，不擅自为每个地区各赋一个均值5。")],),
([#text("p17")], [#text("resolves a decades-old debate about one of the first suspected health impacts of climate change")], [#text("作者认为，本研究解决了关于气候变化最早被怀疑的健康影响之一的数十年争论。")], [#text("F6")], [#text("概括作者认为本研究在领域内解决的问题。")],),
([#text("p18")], [#text("providing a template for future work measuring its true global burden")], [#text("作者提出，本研究为未来测量气候变化真实全球健康负担的工作提供了范式。")], [#text("F7")], [#text("提出研究路径对后续全球健康负担测量的用途。")],),), "表3  P0002 原子命题及功能标注", "proposition")

== #text("3 逐句符号表达与标注说明")

#report-table((2fr, 14.8fr),
([#text("原句")], [#text("正式符号表达")],),
(([#text("S1")], [$ p_(1) and p_(2) $],),
([#text("S2")], [$ p_(3) and p_(4) $],),
([#text("S3")], [$ p_(5) and p_(6) and p_(7) $],),
([#text("S4")], [$ p_(8) and p_(9) and p_(10) and p_(11) $],),
([#text("S5")], [$ p_(12) and p_(13) and p_(14) and p_(15) $],),
([#text("S6")], [$ p_(16) $],),
([#text("S7")], [$ p_(17) and p_(18) $],),), "表4  P0002 逐句符号表达", "formula")

#text("原文中的[1]、[2]保留为引文标记，词数统计时不计。历史估计按地区拆为p8、p9和p10；各估计的点值与置信区间保留在同一命题中。p16只给出了一个整体平均收益及两个地区各自的区间，因此没有再按地区拆分均值。")

#text("未来预测虽然谈的是尚未发生的情况，仍是本研究已经报告的结果，所以标为F4-R。p18谈后续研究如何使用这一范式，才归F7。p13补充当前疾病负担，主要起背景作用，故归F1。")

#text("p16把升温情景和收益合为一条带条件的命题，公式中只记录该命题，不另加→。同样，p4中的whether表示作者要研究的问题，不能提前读成气候变化已经增加了疟疾负担。")

#text("历史大陆净影响的95%置信区间为−4至6，几个未来情景的区间也包含零或以零为界。只看点估计容易忽略这种不确定性。r13的对照还涉及不同地区，大陆总体收益与部分地区的减缓收益可以并存。")

== #text("4 功能安排与贡献主张")

#text("主功能顺序（连续同标签合并）：F2 → F3 → F4 → F5 → F4 → F1 → F4 → F6 → F7。")

#text("主要贡献：用长期临床数据估计儿童疟疾的历史与未来变化，并通过地区、排放情景的比较展示影响差异（p5—p16）。结尾的“解决争论”和“提供范式”是作者对这些结果的贡献评价（p17—p18）。")

#text("p1—p2以研究进展和量化缺口开篇；p3—p4交代数据及问题；p5—p7报告气候因素效应并联系已有发现；p8—p11讨论历史估计；p12—p16转向未来预测并插入当前负担背景；p17—p18分别评价领域贡献与未来研究用途。")

== #text("5 RST关系与判断依据")

#report-table((1fr, 5fr, 4fr, 6.8fr),
([#text("关系")], [#text("参与内容与核心卫星")], [#text("关系名称")], [#text("判断依据")],),
(([#text("r1")], [#text("S {p1} → N {p2}")], [#text("Concession")#linebreak()#text("让步")], [#text("Despite承认归因进展，同时突出健康影响仍未量化的缺口。")],),
([#text("r2")], [#text("S {p2} → N {p3—p4}")], [#text("Background")#linebreak()#text("背景")], [#text("量化缺口解释本研究问题和数据分析的研究语境。")],),
([#text("r3")], [#text("S {p3} → N {p4}")], [#text("Elaboration")#linebreak()#text("详述")], [#text("长期临床数据具体说明该研究问题的分析基础；不用扩充清单中的Means。")],),
([#text("r4")], [#text("N {p5}；N {p6}")], [#text("List")#linebreak()#text("列举")], [#text("温度与极端降水效应作为两项并列发现。")],),
([#text("r5")], [#text("S {p7} → N {p5—p6}")], [#text("Evidence")#linebreak()#text("证据")], [#text("与地方研究和实验室结果一致，被作者用来加强对本研究发现的信任。")],),
([#text("r6")], [#text("S {p5—p6} → N {p8—p11}")], [#text("Background")#linebreak()#text("背景")], [#text("气候因素效应是理解历史气候变化影响估计的研究背景；摘要未展开完整归因推理。")],),
([#text("r7")], [#text("N {p8}；N {p9}")], [#text("List")#linebreak()#text("列举")], [#text("东非与非洲南部是历史估计中增加病例的两个地区。")],),
([#text("r8")], [#text("N {p8—p9}；N {p10}")], [#text("Contrast")#linebreak()#text("对照")], [#text("but明确对比增加病例与避免病例的地区性方向。")],),
([#text("r9")], [#text("S {p11} → N {p8—p10}")], [#text("Elaboration")#linebreak()#text("详述")], [#text("大陆净估计补充地区估计的总体规模与不确定性。")],),
([#text("r10")], [#text("S {p13} → N {p12}")], [#text("Background")#linebreak()#text("背景")], [#text("当前负担最高帮助理解西非、中非消除进程预测的实际背景。")],),
([#text("r11")], [#text("N {p14}；N {p15}")], [#text("Contrast")#linebreak()#text("对照")], [#text("对比低、高排放情景下同一大陆尺度指标的估计及区间。")],),
([#text("r12")], [#text("S {p14—p15} → N {p12}")], [#text("Elaboration")#linebreak()#text("详述")], [#text("从地区性消除进程延伸补充大陆尺度的情景预测；明确两者空间范围不同。")],),
([#text("r13")], [#text("N {p12—p15}；N {p16}")], [#text("Contrast")#linebreak()#text("对照")], [#text("However将大陆及西中非的潜在有利预测与东非高海拔及非洲南部的减缓收益并置；比较对象具有不同地区范围。")],),
([#text("r14")], [#text("S {p17} → N {p5—p16}")], [#text("Evaluation")#linebreak()#text("评价")], [#text("resolves a debate是对当前发现和估计的领域价值评价。")],),
([#text("r15")], [#text("S {p18} → N {p3—p16}")], [#text("Evaluation")#linebreak()#text("评价")], [#text("providing a template评价研究路径对未来全球负担研究的用途。")],),), "表5  P0002 RST关系标注", "text")

#block(breakable: false, above: 8pt, below: 9pt)[
#set par(first-line-indent: 0pt)
#align(center)[#image("../图件/P0002_RST关系图.svg", width: 100%)]
#v(5pt)
#align(center)[#text(size: 9pt, "图1  P0002的RST关系记录  r编号与上表逐项对应")]
]

== #text("6 单篇结论")

#text("这篇摘要用长期临床数据估计气候变化对儿童疟疾的影响，重点在于地区差异及历史、未来情景之间的对照。大陆净影响很小，并不意味着各地区影响都小。标注时，我把未来预测归为F4，把供后续研究使用的范式归为F7：前者是本研究的结果，后者才是未来用途。")

= #text("三 库B 摘要 P0131 的分析")

#text("Measuring inequality in community resilience to natural disasters using large-scale mobility data")

== #text("1 摘要原文")

#text("S1、S2等编号用于定位原句。")

#text("S1  While conceptual definitions provide a foundation for the study of disasters and their impacts, the challenge for researchers and practitioners alike has been to develop objective and rigorous measures of resilience that are generalizable and scalable, taking into account spatiotemporal dynamics in the response and recovery of localized communities.")

#text("S2  In this paper, we analyze mobility patterns of more than 800,000 anonymized mobile devices in Houston, Texas, representing approximately 35% of the local population, in response to Hurricane Harvey in 2017.")

#text("S3  Using changes in mobility behavior before, during, and after the disaster, we empirically define community resilience capacity as a function of the magnitude of impact and time-to-recovery.")

#text("S4  Overall, we find clear socioeconomic and racial disparities in resilience capacity and evacuation patterns.")

#text("S5  Our work provides new insight into the behavioral response to disasters and provides the basis for data-driven public sector decisions that prioritize the equitable allocation of resources to vulnerable neighborhoods.")

== #text("2 原子命题与主功能")

#report-table((1fr, 4.2fr, 5.3fr, 1.5fr, 4.8fr),
([#text("命题")], [#text("原文对应片段")], [#text("原子命题中文表述")], [#text("主功能")], [#text("判断依据")],),
(([#text("p1")], [#text("conceptual definitions provide a foundation for the study of disasters and their impacts")], [#text("概念性定义为灾害及其影响的研究提供了基础。")], [#text("F2")], [#text("承认已有概念研究的作用。")],),
([#text("p2")], [#text("the challenge … develop objective and rigorous measures of resilience")], [#text("研究者和实践者面临开发客观且严谨的韧性度量的挑战。")], [#text("F3")], [#text("直接指出尚待解决的测度问题。")],),
([#text("p3")], [#text("that are generalizable and scalable")], [#text("所需的韧性度量应具有可泛化性与可扩展性。")], [#text("F3")], [#text("补充目标度量应满足的两项适用要求。")],),
([#text("p4")], [#text("taking into account spatiotemporal dynamics in the response and recovery of localized communities")], [#text("所需的韧性度量应考虑地方社区响应与恢复过程中的时空动态。")], [#text("F3")], [#text("补充测度应涵盖的动态维度。")],),
([#text("p5")], [#text("we analyze mobility patterns … in Houston, Texas … in response to Hurricane Harvey in 2017")], [#text("本研究分析休斯敦在2017年哈维飓风中的移动模式。")], [#text("F4-M")], [#text("研究工作及事件范围介绍。")],),
([#text("p6")], [#text("more than 800,000 anonymized mobile devices")], [#text("研究数据涉及80多万台匿名移动设备。")], [#text("F4-M")], [#text("说明数据的设备规模。")],),
([#text("p7")], [#text("representing approximately 35% of the local population")], [#text("作者称研究样本约代表当地人口的35%。")], [#text("F4-M")], [#text("说明原文所称的人口覆盖情况。")],),
([#text("p8")], [#text("Using changes in mobility behavior before, during, and after the disaster")], [#text("本研究使用灾前、灾中和灾后的移动行为变化。")], [#text("F4-M")], [#text("说明构造度量所用的时间维度与行为信息。")],),
([#text("p9")], [#text("we empirically define community resilience capacity as a function of the magnitude of impact and time-to-recovery")], [#text("本研究将社区韧性能力实证定义为受灾影响程度与恢复时间的函数。")], [#text("F4-R")], [#text("以两个变量定义韧性，是研究提出的度量成果。")],),
([#text("p10")], [#text("socioeconomic … disparities in resilience capacity")], [#text("研究发现社区韧性能力存在明显的社会经济差异。")], [#text("F4-R")], [#text("社会经济差异与韧性能力相对应。")],),
([#text("p11")], [#text("racial disparities in resilience capacity")], [#text("研究发现社区韧性能力存在明显的种族差异。")], [#text("F4-R")], [#text("种族差异与韧性能力相对应。")],),
([#text("p12")], [#text("socioeconomic … disparities in … evacuation patterns")], [#text("研究发现疏散模式存在明显的社会经济差异。")], [#text("F4-R")], [#text("社会经济差异与疏散模式相对应。")],),
([#text("p13")], [#text("racial disparities in … evacuation patterns")], [#text("研究发现疏散模式存在明显的种族差异。")], [#text("F4-R")], [#text("种族差异与疏散模式相对应。")],),
([#text("p14")], [#text("provides new insight into the behavioral response to disasters")], [#text("本研究为理解灾害中的行为响应提供了新认识。")], [#text("F6")], [#text("作者对研究在该领域内意义的概括。")],),
([#text("p15")], [#text("provides the basis for data-driven public sector decisions")], [#text("本研究为数据驱动的公共部门决策提供了依据。")], [#text("F7")], [#text("从研究贡献延伸至公共决策用途。")],),
([#text("p16")], [#text("decisions that prioritize the equitable allocation of resources to vulnerable neighborhoods")], [#text("上述公共决策以优先向脆弱社区公平配置资源为导向。")], [#text("F7")], [#text("补充公共决策应优先考虑的资源配置目标。")],),), "表6  P0131 原子命题及功能标注", "proposition")

== #text("3 逐句符号表达与标注说明")

#report-table((2fr, 14.8fr),
([#text("原句")], [#text("正式符号表达")],),
(([#text("S1")], [$ p_(1) and p_(2) and p_(3) and p_(4) $],),
([#text("S2")], [$ p_(5) and p_(6) and p_(7) $],),
([#text("S3")], [$ p_(8) and p_(9) $],),
([#text("S4")], [$ p_(10) and p_(11) and p_(12) and p_(13) $],),
([#text("S5")], [$ p_(14) and p_(15) and p_(16) $],),), "表7  P0131 逐句符号表达", "formula")

#text("第一句较长，p2—p4分别对应测度难题、适用要求和时空动态要求。generalizable与scalable仍保留在同一条要求中。第四句则按“两类差异×两类结果”展开为p10—p13，因为每一项都可以分别判断。")

#text("p9给出了韧性的函数定义，但没有给出计算式，因此保留文字表达。p6、p7分别说明设备数量和人口覆盖，80多万台设备也不能直接换算为80多万名独立受试者。")

#text("While的让步关系放在RST中。灾前、灾中、灾后说明数据覆盖的阶段，并非三个供选择的条件，因此逐句公式仍用合取。")

#text("r3选Solutionhood，理由是p9直接回应了前文的测度问题，但这不足以说明所有适用要求都已验证。末句的r10选Evaluation，是因为作者在评价研究的公共用途；若强调推动部门行动，也可考虑Motivation，但摘要未直接提出行动要求。")

== #text("4 功能安排与贡献主张")

#text("主功能顺序（连续同标签合并）：F2 → F3 → F4 → F6 → F7。")

#text("主要贡献：以受灾影响程度和恢复时间定义社区韧性（p9），再报告韧性及疏散模式的社会经济与种族差异（p10—p13）。公平配置资源是这些发现的应用方向（p15—p16）。")

#text("p1承认概念基础；p2—p4把问题收束为度量要求；p5—p8交代研究数据和操作依据；p9给出韧性定义；p10—p13并列报告差异；p14概括领域价值，p15—p16提出公共决策用途。")

== #text("5 RST关系与判断依据")

#report-table((1fr, 5fr, 4fr, 6.8fr),
([#text("关系")], [#text("参与内容与核心卫星")], [#text("关系名称")], [#text("判断依据")],),
(([#text("r1")], [#text("S {p1} → N {p2—p4}")], [#text("Concession")#linebreak()#text("让步")], [#text("While承认概念研究已有基础，同时把客观度量的未解挑战置于核心。")],),
([#text("r2")], [#text("S {p3—p4} → N {p2}")], [#text("Elaboration")#linebreak()#text("详述")], [#text("可泛化、可扩展和时空动态具体说明目标度量的要求。")],),
([#text("r3")], [#text("S {p2—p4} → N {p9}")], [#text("Solutionhood")#linebreak()#text("问题回应")], [#text("实证定义是对所述测度问题的回应；不声称所有要求已被完全解决。")],),
([#text("r4")], [#text("S {p6—p7} → N {p5}")], [#text("Elaboration")#linebreak()#text("详述")], [#text("设备规模与人口覆盖率补充研究数据的具体属性。")],),
([#text("r5")], [#text("S {p8} → N {p9}")], [#text("Elaboration")#linebreak()#text("详述")], [#text("灾前、灾中、灾后的变化说明实证定义的操作依据。")],),
([#text("r6")], [#text("S {p5—p7} → N {p8—p9}")], [#text("Background")#linebreak()#text("背景")], [#text("地点、灾害事件与样本框架帮助理解韧性指标的形成。")],),
([#text("r7")], [#text("N {p10}；N {p11}；N {p12}；N {p13}")], [#text("List")#linebreak()#text("列举")], [#text("按两类差异维度与两类结果对象列出四项发现，整项列举计1次。")],),
([#text("r8")], [#text("S {p5—p9} → N {p10—p13}")], [#text("Background")#linebreak()#text("背景")], [#text("数据与测度设计交代差异结果的研究语境，不把样本规模本身当成结果证据。")],),
([#text("r9")], [#text("S {p14} → N {p5—p13}")], [#text("Evaluation")#linebreak()#text("评价")], [#text("new insight是作者对数据分析及发现所作的领域价值评价。")],),
([#text("r10")], [#text("S {p15—p16} → N {p9—p13}")], [#text("Evaluation")#linebreak()#text("评价")], [#text("将测度与不平等发现的价值延伸至公共资源配置。")],),
([#text("r11")], [#text("S {p16} → N {p15}")], [#text("Elaboration")#linebreak()#text("详述")], [#text("定语从句明确所指公共决策的目标导向。")],),), "表8  P0131 RST关系标注", "text")

#block(breakable: false, above: 8pt, below: 9pt)[
#set par(first-line-indent: 0pt)
#align(center)[#image("../图件/P0131_RST关系图.svg", width: 100%)]
#v(5pt)
#align(center)[#text(size: 9pt, "图2  P0131的RST关系记录  r编号与上表逐项对应")]
]

== #text("6 单篇结论")

#text("这篇摘要先指出韧性难以客观度量，再用哈维飓风中的移动数据提出实证定义，随后集中列出韧性和疏散模式的差异。它的结构围绕测度问题展开。p9与前文用问题回应关系相连，但我没有把这种回应理解为可泛化性已被验证；结尾的公平配置资源也只是应用方向。")

= #text("四 库C 摘要 P0288 的分析")

#text("Quantifying unequal urban resilience to rains across China from location-aware big data")

== #text("1 摘要原文")

#text("S1、S2等编号用于定位原句。")

#text("S1  The disaster-relevant authorities could make an uninformed decision due to the lack of a clear picture of the urban resilience to adverse natural events.")

#text("S2  Previous studies seldom examine the near-real-time human dynamics, which are critical to disaster emergency response and mitigation, in response to the development and evolution of a natural hazard.")

#text("S3  In this study, we used the aggregated Tencent location request data (TLR) to examine the variations in collective human activities in response to rains in 346 cities in China.")

#text("S4  Then we report a comprehensive study of the urban resilience to rains across the mainland China.")

#text("S5  Our results show that, on average, a 1-mm increase in rainfall intensity is associated with a 0.49% increase of the human activity anomalies.")

#text("S6  In the cities of northwestern and southeastern China, human activity anomalies are affected more by rainfall intensity and rainfall duration, respectively.")

#text("S7  Our results highlight the unequal urban resilience to rains across China, showing current heavy rain warning standards underestimate the impacts of heavy rains on the residents in the northwest arid region and the central underdeveloped areas, and overestimate the impacts on the residents in the southeastern coastal area.")

#text("S8  An overhaul of current heavy rain alert standards therefore is needed to better serve the residents in our study area.")

== #text("2 原子命题与主功能")

#report-table((1fr, 4.2fr, 5.3fr, 1.5fr, 4.8fr),
([#text("命题")], [#text("原文对应片段")], [#text("原子命题中文表述")], [#text("主功能")], [#text("判断依据")],),
(([#text("p1")], [#text("authorities could make an uninformed decision")], [#text("灾害相关部门可能作出信息不足的决策。")], [#text("F1")], [#text("以决策风险交代研究的现实背景。")],),
([#text("p2")], [#text("due to the lack of a clear picture of the urban resilience to adverse natural events")], [#text("对城市应对不利自然事件的韧性尚缺乏清晰认识。")], [#text("F3")], [#text("指出认知不足；与p1的因果联系另作RST记录。")],),
([#text("p3")], [#text("Previous studies seldom examine the near-real-time human dynamics … in response to the development and evolution of a natural hazard")], [#text("已有研究很少考察自然灾害发展演变过程中近实时的人类活动响应。")], [#text("F3")], [#text("seldom直接指出近实时动态研究不足。")],),
([#text("p4")], [#text("which are critical to disaster emergency response")], [#text("近实时的人类活动动态对灾害应急响应十分关键。")], [#text("F1")], [#text("说明研究对象的实践重要性。")],),
([#text("p5")], [#text("and mitigation")], [#text("近实时的人类活动动态对减灾十分关键。")], [#text("F1")], [#text("与应急响应并列的另一项实际作用。")],),
([#text("p6")], [#text("we used the aggregated Tencent location request data (TLR)")], [#text("本研究使用聚合后的腾讯位置请求数据。")], [#text("F4-M")], [#text("交代研究数据来源；标为方法性研究介绍。")],),
([#text("p7")], [#text("to examine the variations in collective human activities in response to rains in 346 cities in China")], [#text("本研究考察中国346座城市的集体人类活动对降雨的响应变化。")], [#text("F4-M")], [#text("交代研究对象、范围和所开展的分析。")],),
([#text("p8")], [#text("we report a comprehensive study of the urban resilience to rains across the mainland China")], [#text("作者报告了覆盖中国大陆城市降雨韧性的综合研究。")], [#text("F4-M")], [#text("总述研究工作，尚未给出具体发现。")],),
([#text("p9")], [#text("on average, a 1-mm increase … is associated with a 0.49% increase of the human activity anomalies")], [#text("平均而言，降雨强度每增加1毫米，与人类活动异常指标增加0.49%相关。")], [#text("F4-R")], [#text("给出降雨强度与活动异常的平均关联。")],),
([#text("p10")], [#text("northwestern … affected more by rainfall intensity … respectively")], [#text("在中国西北城市，人类活动异常受降雨强度的影响更大。")], [#text("F4-R")], [#text("respectively将西北对应到降雨强度。")],),
([#text("p11")], [#text("southeastern … affected more by … rainfall duration, respectively")], [#text("在中国东南城市，人类活动异常受降雨持续时间的影响更大。")], [#text("F4-R")], [#text("respectively将东南对应到降雨持续时间。")],),
([#text("p12")], [#text("Our results highlight the unequal urban resilience to rains across China")], [#text("研究结果揭示中国城市应对降雨的韧性存在不均衡。")], [#text("F5")], [#text("把地区性结果概括为韧性差异这一认识。")],),
([#text("p13")], [#text("standards underestimate … residents in the northwest arid region")], [#text("现行暴雨预警标准低估了暴雨对西北干旱地区居民的影响。")], [#text("F4-R")], [#text("指出西北干旱区的预警标准偏差。")],),
([#text("p14")], [#text("and the central underdeveloped areas")], [#text("现行暴雨预警标准低估了暴雨对中部欠发达地区居民的影响。")], [#text("F4-R")], [#text("与p13同方向、不同地区的判断。")],),
([#text("p15")], [#text("overestimate … residents in the southeastern coastal area")], [#text("现行暴雨预警标准高估了暴雨对东南沿海地区居民的影响。")], [#text("F4-R")], [#text("保留与p13、p14相反的偏差方向。")],),
([#text("p16")], [#text("An overhaul … therefore is needed")], [#text("有必要全面调整现有暴雨预警标准。")], [#text("F7")], [#text("提出依据研究结果形成的政策建议。")],),
([#text("p17")], [#text("to better serve the residents in our study area")], [#text("调整预警标准旨在更好地服务研究区域内的居民。")], [#text("F7")], [#text("交代调整预警标准的预期目的。")],),), "表9  P0288 原子命题及功能标注", "proposition")

== #text("3 逐句符号表达与标注说明")

#report-table((2fr, 14.8fr),
([#text("原句")], [#text("正式符号表达")],),
(([#text("S1")], [$ p_(1) and p_(2) $],),
([#text("S2")], [$ p_(3) and p_(4) and p_(5) $],),
([#text("S3")], [$ p_(6) and p_(7) $],),
([#text("S4")], [$ p_(8) $],),
([#text("S5")], [$ p_(9) $],),
([#text("S6")], [$ p_(10) and p_(11) $],),
([#text("S7")], [$ p_(12) and p_(13) and p_(14) and p_(15) $],),
([#text("S8")], [$ p_(16) and p_(17) $],),), "表10  P0288 逐句符号表达", "formula")

#text("原始文本在critical和intensity后分别夹有“10”“15”，这里按疑似行号删除，清理前文本另存。p9中的0.49%指活动异常指标的变化，不能改写成正常活动量增加或韧性提高。")

#text("p4、p5分别说明近实时动态对应急响应和减灾的作用；p10、p11依据respectively对应西北、东南及各自的降雨因素。p13、p14按地区拆开，而p7中的346座城市随研究范围保留。")

#text("due to、therefore和to better serve分别用于说明原因、引出建议和交代目的，关系记入RST。could、seldom及高估、低估等限定已写进命题，逐句公式不再重复添加否定或蕴含符号。")

#text("p12从地区发现概括出韧性不均衡，因此选F5。r7用地区响应差异支持这一概括，选Evidence；r10说明不均衡怎样体现在预警标准上，选Elaboration。两处都涉及差异，作用却有区别。")

== #text("4 功能安排与贡献主张")

#text("主功能顺序（连续同标签合并）：F1 → F3 → F1 → F4 → F5 → F4 → F7。")

#text("主要贡献：借助位置请求数据比较城市活动对降雨的响应，并指出现行暴雨预警标准在不同地区的偏差（p9—p15），由此提出调整建议及其目的（p16—p17）。")

#text("p1—p5引入决策风险、认知缺口和研究重要性；p6—p8介绍研究工作；p9—p11报告活动响应；p12将发现概括为韧性不均衡；p13—p15具体展开预警标准偏差；p16—p17转入政策建议与目的。")

== #text("5 RST关系与判断依据")

#report-table((1fr, 5fr, 4fr, 6.8fr),
([#text("关系")], [#text("参与内容与核心卫星")], [#text("关系名称")], [#text("判断依据")],),
(([#text("r1")], [#text("S {p2} → N {p1}")], [#text("Non-volitional Cause")#linebreak()#text("非意志性原因")], [#text("due to明确把认知不足作为信息不足决策风险的原因；不推定其为唯一原因。")],),
([#text("r2")], [#text("N {p4}；N {p5}")], [#text("List")#linebreak()#text("列举")], [#text("应急响应与减灾是近实时动态的两项并列用途，整项列举计1次。")],),
([#text("r3")], [#text("S {p1—p5} → N {p6—p8}")], [#text("Background")#linebreak()#text("背景")], [#text("决策背景与研究缺口帮助读者理解开展该项研究的必要性。")],),
([#text("r4")], [#text("S {p6—p7} → N {p8}")], [#text("Elaboration")#linebreak()#text("详述")], [#text("数据、对象和范围把综合研究的总述具体化。")],),
([#text("r5")], [#text("S {p6—p8} → N {p9—p15}")], [#text("Background")#linebreak()#text("背景")], [#text("研究来源与覆盖范围构成理解后续发现的背景，不直接当作证明发现为真的证据。")],),
([#text("r6")], [#text("N {p10}；N {p11}")], [#text("Contrast")#linebreak()#text("对照")], [#text("同一研究框架内对比西北的强度影响与东南的持续时间影响。")],),
([#text("r7")], [#text("S {p10—p11} → N {p12}")], [#text("Evidence")#linebreak()#text("证据")], [#text("两个地区的不同响应特征支持韧性不均衡的概括，限于摘要提供的支持。")],),
([#text("r8")], [#text("N {p13}；N {p14}")], [#text("List")#linebreak()#text("列举")], [#text("西北干旱区与中部欠发达区是被低估的两项地区实例。")],),
([#text("r9")], [#text("N {p13—p14}；N {p15}")], [#text("Contrast")#linebreak()#text("对照")], [#text("对比预警标准低估影响与高估影响的地区。")],),
([#text("r10")], [#text("S {p13—p15} → N {p12}")], [#text("Elaboration")#linebreak()#text("详述")], [#text("三项标准偏差具体展开不均衡在预警适用性上的表现。")],),
([#text("r11")], [#text("S {p9} → N {p12}")], [#text("Background")#linebreak()#text("背景")], [#text("总体关联为地区差异结论提供经验背景；单一平均效应本身不能证明地区差异。")],),
([#text("r12")], [#text("S {p12—p15} → N {p16}")], [#text("Motivation")#linebreak()#text("动机")], [#text("预警标准在不同地区的偏差提高有关部门采取调整行动的必要性。")],),
([#text("r13")], [#text("S {p17} → N {p16}")], [#text("Purpose")#linebreak()#text("目的")], [#text("better serve说明调整行动希望达到的目的。")],),), "表11  P0288 RST关系标注", "text")

#text("r1选非意志性原因，是因为认知不足造成决策风险；r12则以有关部门为行动主体，说明研究发现为何促使其调整预警标准。")

#block(breakable: false, above: 8pt, below: 9pt)[
#set par(first-line-indent: 0pt)
#align(center)[#image("../图件/P0288_RST关系图.svg", width: 100%)]
#v(5pt)
#align(center)[#text(size: 9pt, "图3  P0288的RST关系记录  r编号与上表逐项对应")]
]

== #text("6 单篇结论")

#text("这篇摘要从城市活动的降雨响应切入，先报告平均关联，再比较地区差异，最后指出预警标准的适用问题并提出调整建议。p12既可看作结果，也可看作解释；我选F5，因为它把具体发现概括为韧性不均衡。地区响应为这一判断提供支持，预警偏差则进一步说明其具体表现。")

= #text("五 三篇摘要的比较与功能转移")

== #text("1 三篇摘要统一对比表")

#text("表中比例按各篇命题数或关系数计算，保留一位小数。功能首次位置以“首次命题序号/总命题数”表示；未出现的功能记为不适用。四舍五入后，比例合计可能略偏离100%。")

#report-table((4.8fr, 4fr, 4fr, 4fr),
([#text("比较指标")], [#text("库A P0002")], [#text("库B P0131")], [#text("库C P0288")],),
(([#text("正文词数")], [#text("241")], [#text("151")], [#text("209")],),
([#text("句数与命题数")], [#text("7句；18命题")], [#text("5句；16命题")], [#text("8句；17命题")],),
([#text("每句平均命题数")], [#text("2.57")], [#text("3.20")], [#text("2.13")],),
([#text("每百词命题数")], [#text("7.47")], [#text("10.60")], [#text("8.13")],),
([#text("句内联结符号")], [#text("1种；∧ 11次；其余0次")], [#text("1种；∧ 11次；其余0次")], [#text("1种；∧ 9次；其余0次")],),
([#text("句际另计合取")], [#text("∧ 6次")], [#text("∧ 4次")], [#text("∧ 7次")],),
([#text("功能覆盖数")], [#text("7/7")], [#text("5/7")], [#text("5/7")],),
([#text("F1 领域背景")#linebreak()#text("数量 占比 首次位置")], [#text("1；5.6%；13/18")], [#text("0；0.0%；不适用")], [#text("3；17.6%；1/17")],),
([#text("F2 已有研究")#linebreak()#text("数量 占比 首次位置")], [#text("1；5.6%；1/18")], [#text("1；6.3%；1/16")], [#text("0；0.0%；不适用")],),
([#text("F3 问题缺口")#linebreak()#text("数量 占比 首次位置")], [#text("1；5.6%；2/18")], [#text("3；18.8%；2/16")], [#text("2；11.8%；2/17")],),
([#text("F4 主要结果")#linebreak()#text("数量 占比 首次位置")], [#text("12；66.7%；3/18")], [#text("9；56.3%；5/16")], [#text("9；52.9%；6/17")],),
([#text("F5 结果解释与新认识")#linebreak()#text("数量 占比 首次位置")], [#text("1；5.6%；7/18")], [#text("0；0.0%；不适用")], [#text("1；5.9%；12/17")],),
([#text("F6 领域意义")#linebreak()#text("数量 占比 首次位置")], [#text("1；5.6%；17/18")], [#text("1；6.3%；14/16")], [#text("0；0.0%；不适用")],),
([#text("F7 更广意义与前景")#linebreak()#text("数量 占比 首次位置")], [#text("1；5.6%；18/18")], [#text("2；12.5%；15/16")], [#text("2；11.8%；16/17")],),
([#text("F4内部的M与R")], [#text("M 2；R 10")], [#text("M 4；R 5")], [#text("M 3；R 6")],),
([#text("首个实质成果R的位置")], [#text("p5；5/18 = 27.8%")], [#text("p9；9/16 = 56.3%")], [#text("p9；9/17 = 52.9%")],),
([#text("RST总数与种类数")], [#text("15项；7种")], [#text("11项；6种")], [#text("13项；8种")],),
([#text("Background 背景")], [#text("3；20.0%")], [#text("2；18.2%")], [#text("3；23.1%")],),
([#text("Elaboration 详述")], [#text("3；20.0%")], [#text("4；36.4%")], [#text("2；15.4%")],),
([#text("List 列举")], [#text("2；13.3%")], [#text("1；9.1%")], [#text("2；15.4%")],),
([#text("Contrast 对照")], [#text("3；20.0%")], [#text("0；0.0%")], [#text("2；15.4%")],),
([#text("Evidence 证据")], [#text("1；6.7%")], [#text("0；0.0%")], [#text("1；7.7%")],),
([#text("Concession 让步")], [#text("1；6.7%")], [#text("1；9.1%")], [#text("0；0.0%")],),
([#text("Solutionhood 问题回应")], [#text("0；0.0%")], [#text("1；9.1%")], [#text("0；0.0%")],),
([#text("Evaluation 评价")], [#text("2；13.3%")], [#text("2；18.2%")], [#text("0；0.0%")],),
([#text("Non-volitional Cause")#linebreak()#text("非意志性原因")], [#text("0；0.0%")], [#text("0；0.0%")], [#text("1；7.7%")],),
([#text("Motivation 动机")], [#text("0；0.0%")], [#text("0；0.0%")], [#text("1；7.7%")],),
([#text("Purpose 目的")], [#text("0；0.0%")], [#text("0；0.0%")], [#text("1；7.7%")],),
([#text("核心—卫星关系")], [#text("10；66.7%")], [#text("10；90.9%")], [#text("9；69.2%")],),
([#text("多核心关系")], [#text("5；33.3%")], [#text("1；9.1%")], [#text("4；30.8%")],),
([#text("贡献及其组织")], [#text("历史地区差异通过r8对照；未来情景通过r11、r13对照。")], [#text("p9以r3回应测度问题；p10—p13通过r7并列呈现差异。")], [#text("地区响应差异通过r7支持韧性不均衡；预警偏差通过r12推动政策调整。")],),
([#text("结尾的作用")], [#text("p17—p18评价争论解决并提出未来研究范式。")], [#text("p14—p16评价新认识并连接公平配置资源的用途。")], [#text("p16—p17提出预警调整建议和服务居民的目的。")],),), "表12  三篇摘要的标注与统计比较", "comparison")

== #text("2 功能转移图与可复算口径")

#text("每篇先按命题顺序排列功能，合并连续相同的标签，再统计相邻功能段的转移。各篇分别统计，最后一段进入“结束”。转移概率P(i→j)等于i→j的次数，除以从i转到其他功能及在i结束的总次数。")

#text("P0002：F2 → F3 → F4 → F5 → F4 → F1 → F4 → F6 → F7 → 结束。")

#text("P0131：F2 → F3 → F4 → F6 → F7 → 结束。")

#text("P0288：F1 → F3 → F1 → F4 → F5 → F4 → F7 → 结束。")

#block(breakable: false, above: 8pt, below: 9pt)[
#set par(first-line-indent: 0pt)
#align(center)[#image("../图件/三篇摘要功能转移图.svg", width: 100%)]
#v(5pt)
#align(center)[#text(size: 9pt, "图4  三篇摘要合并的功能转移图  概率显示取整  精确分数见下文")]
]

#text("三篇都出现F3、F4和F7，F1、F2、F5、F6各出现于两篇。F4共30个命题，平均每篇10.00个，逐篇占比的均值为58.6%；其中9个是研究介绍M，21个是成果R。F4的内容最多，与三篇都着重介绍本研究及其发现有关。")

#text("不计“结束”节点，7个功能之间共有11种有向边，密度为11÷(7×6)=26.2%。F4接收来自F1、F3、F5的转移，入度为3；又转向F1、F5、F6、F7，出度为4。它既承接背景和问题，也连接解释与意义，是图中连接最丰富的部分。")

#text("各边的具体概率为：F1→F3为1/3、F1→F4为2/3；F2→F3为2/2；F3→F1为1/3、F3→F4为2/3；F4→F1、F4→F7各为1/6，F4→F5、F4→F6各为2/6；F5→F4、F6→F7均为2/2；F7→结束为3/3。这些概率描述本次三篇选文，样本数量不足以支持对各库的概括。")

#text("F4有四种去向，概率分别为1/6、2/6、2/6、1/6，按H=−ΣP log₂P计算，熵为1.918 bit。若把功能编号减小的转移记作回返，则F3→F1出现1次，F5→F4出现2次，F4→F1出现1次，共占4/18=22.2%。其中，P0002的p13在预测结果间补充当前疾病负担，形成F4→F1→F4。这种回返有明确的说明作用，不能仅凭顺序判断行文好坏。")

== #text("3 有依据的比较结论")

#text("P0131只有151词，是三篇中最短的一篇，却拆出了16个命题，每百词10.60个。相比之下，P0288为209词、17个命题，每百词8.13个；P0002为241词、18个命题，每百词7.47个。P0131在一句中集中列出度量要求，又把两类差异与两类结果交叉列举，因而命题较密。P0002较长的数值和区间仍属于同一估计，所以词数增加得更多。密度在这里反映了表述和拆分方式，不能直接用来比较信息价值。")

#text("三篇进入结果的节奏也不同。P0002在p5就报告温度效应，之后依次展开历史估计与未来预测，首个成果的位置为27.8%。P0131和P0288都到p9才给出首个成果，相对位置分别为56.3%和52.9%，前面花了更多篇幅交代测度要求、数据与任务。按A、B、C顺序，F4占比分别为66.7%、56.3%和52.9%；这里的F4同时包括研究介绍与结果，需结合M、R数量一起看。")

#text("P0131的贡献紧扣“怎样度量”这一问题：p2—p4提出要求，p9给出实证定义，两者用Solutionhood连接，占其全部关系的1/11。另两篇更依赖对照。P0002有3项Contrast，占20.0%，分别呈现历史地区差异、排放情景差异和减缓收益；P0288有2项，占15.4%，突出不同地区的响应因素与预警偏差方向。对照在两篇中都很重要，但所比较的对象并不相同。")

#text("三篇最后都转入F7，落点却不同。P0288的p12—p15指出预警标准的地区偏差，随后提出调整建议，结果与行动之间用Motivation连接。P0131把不平等发现用于说明公平配置资源的意义；P0002则着重说明研究如何回应长期争论，并为后续工作提供范式。")

#text("从命题逻辑看，本文各逐句式都可以满足，未出现同一对象、同一条件下同时断言p与¬p的情况。P0002中一地病例增加、另一地病例减少，比较范围不同，不能当作矛盾。不过，合取公式只记录作者同时说了什么；科学结论是否成立，还要检查数据与分析方法，不能由公式本身判断。")

= #text("六 阅读与写作启示")

#text("第一，读定量结果时，要先看清数字在描述什么。P0288的0.49%对应活动异常指标，不能读成正常活动量增加，更不能直接读成韧性提高。P0002的大陆净估计还需要结合地区和置信区间理解。自己写摘要时，也应把对象、范围和不确定性与数字放在一起。")

#text("第二，贡献应能回应开头的问题。P0131先提出韧性难以客观度量，再用受灾程度和恢复时间定义韧性，前后关系很清楚。但摘要没有充分展示可泛化性和可扩展性的检验。写贡献时，需要说清解决到了哪一步，避免把提出指标写成所有要求都已满足。")

#text("第三，从结果写到用途，中间要有具体依据。P0288先指出哪些地区被低估、哪些地区被高估，再提出调整预警标准，建议的来由容易理解。P0002则把情景预测放在结果部分，把研究范式留在结尾。这样的安排有助于读者分清已经得到的结果和希望实现的用途。")

= #text("七 参考资料与辅助说明")

#text("课程材料：《科学摘要分析作业与报告提纲》，功能分类见第8—9页，标注与比较要求见第19—25页。")

#text("选文：课程摘要库A的P0002、库B的P0131、库C的P0288，题名及原文见各篇分析。分析范围限于摘要；P0002中的[1]、[2]为原文引文标记。")

#text("关系定义：RST维护站点Relation Definitions（")#link("https://www.sfu.ca/rst/01intro/definitions.html")[sfu.ca/rst]#text("），用于核对关系含义。访问日期：2026年10月19日。")

#text("辅助说明：分析过程使用AI辅助释义、提出命题与关系标注建议，以及统计、绘图和排版。")
