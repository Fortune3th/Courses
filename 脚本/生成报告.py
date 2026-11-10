import json,re
from decimal import Decimal, ROUND_HALF_UP
from 项目路径 import REPORT_DIR as O, ANNOTATIONS, TRANSITIONS, REPORT_BLOCKS
D=json.loads(ANNOTATIONS.read_text());T=json.loads(TRANSITIONS.read_text())
D.sort(key=lambda d: {'P0002':0,'P0131':1,'P0288':2}[d['Abstract_ID']])
for d in D: d['library']={'P0002':'A','P0131':'B','P0288':'C'}[d['Abstract_ID']]
F=T['nodes'];ZH={'Non-volitional Cause':'非意志性原因','List':'列举','Background':'背景','Elaboration':'详述','Contrast':'对照','Evidence':'证据','Motivation':'动机','Purpose':'目的','Concession':'让步','Solutionhood':'问题回应','Evaluation':'评价'}
B=[]
def h(t,l=1):
 if l==1 and not any(b[0]=='heading' and b[2]==1 for b in B):B.append(('outline',))
 B.append(('heading',t,l))
def p(t):B.append(('paragraph',t))
def table(headers,rows,widths=None,formula=False):
 n=1+sum(b[0]=='table' for b in B)
 abstract=next((re.search(r'P\d{4}',b[1])[0] for b in reversed(B) if b[0]=='heading' and re.search(r'P\d{4}',b[1])), '')
 caption={'摘要编号':'选文信息','标签':'功能标签与判断口径','命题':abstract+' 原子命题及功能标注','原句':abstract+' 逐句符号表达','关系':abstract+' RST关系标注','比较指标':'三篇摘要的标注与统计比较'}[headers[0]]
 B.append(('tablecaption',f'表{n}  '+caption))
 B.append(('table',headers,rows,widths,formula))
def fig(path,caption):B.append(('figure',path,caption))
def page():B.append(('page',))
def pset(a):
 a=sorted(a);out=[];s=v=a[0]
 for x in a[1:]+[None]:
  if x is not None and x==v+1:v=x;continue
  out.append(f'p{s}' if s==v else f'p{s}—p{v}')
  if x is not None:s=v=x
 return '{'+', '.join(out)+'}'
def relation_text(r):return 'S '+pset(r['S'])+' → N '+pset(r['N']) if r['type']=='NS' else '；'.join('N '+pset(a) for a in r['N'])
def fmt(v,k=1):return str(Decimal(str(v)).quantize(Decimal(1).scaleb(-k),rounding=ROUND_HALF_UP))
def pc(v):return fmt(v*100)+'%'
B.append(('title','科学摘要的命题功能与修辞结构分析个人报告'))
p('分析对象  库A P0002  库B P0131  库C P0288')
p('姓名：＿＿＿    学号：＿＿＿    课程：建模与仿真    日期：2026年10月19日')
p('这三篇摘要都讨论自然环境变化带来的影响，但关注的问题不同：P0002估计气候变化对儿童疟疾的影响，P0131讨论怎样度量社区韧性，P0288则从城市活动响应讨论降雨韧性和预警标准。本文按原子命题、功能标签和RST关系逐篇分析，再比较它们怎样提出问题、呈现结果和说明贡献。比较范围仅限这三篇选文。')
h('一 选文信息与统一标注口径')
table(['摘要编号','库号','英文题名与研究主题'],[[d['Abstract_ID'],d['library'],d['Title']+'\n'+s] for d,s in zip(D,['气候变化对非洲儿童疟疾的历史及未来影响','哈维飓风中的社区韧性度量与不平等','中国城市降雨韧性与预警标准的地区差异'])],[2,2.6,12.2])
h('1 命题划分与符号计数',2)
p('命题按原文顺序编号。一条命题表达一个可以单独判断的陈述；主语和指代根据上下文补全，可能性、地区、时间、情景和置信区间随结论一起保留。同一估计的数值与区间合为一条，能够分别判断的地区结果则拆开。具体拆分理由见各篇说明。')
p('逐句公式记录一句中同时提出了哪些命题，因此本次使用的联结符都是合取∧。因果、让步和目的另用RST表示；已经写入命题的否定与条件不再重复加符号。符号数量按逐句公式统计，连接各句所需的合取另外列出。')
p('词数只统计摘要正文：去除疑似行号和[1]等引文标记后，按空白分词，计入含字母或数字的词元。连字符词、带逗号的数字和无空格的数字区间均各计一词，单独的标点不计。三篇使用同一口径。')
h('2 功能标签与方法介绍的处理',2)
table(['标签','课堂名称','本报告采用的判断口径'],[
['F1','领域背景','学科情境、实际风险、研究对象的重要性或当前状态。'],
['F2','已有研究','已有概念、已有研究及研究进展。'],
['F3','问题缺口','尚未解决的认识、测度或量化问题。'],
['F4','主要结果','本研究工作及主要结果；用附注M与R区分研究介绍和实质成果。'],
['F5','结果解释与新认识','将结果概括为认识，或将其与已有发现联系。'],
['F6','领域意义','作者对本研究在所属领域中贡献的概括。'],
['F7','更广意义与前景','公共决策、研究推广及未来工作的用途或目标。']],[1.4,3.8,11.6])
p('课堂七类功能中没有单列方法类，本文把数据、对象和分析任务并入F4，附记M；实证发现、度量定义和预测结果附记R。M、R只用于区分F4内部的内容，每个命题仍只计一个主标签。对比时另列M、R数量及首个R的位置。团队汇总时需要采用一致的归类口径。')
p('功能取决于句子在摘要中的作用。例如，作者已经得到的未来情景预测属于F4-R，提出供后续研究使用的范式则属于F7。')
h('3 RST记录与图的口径',2)
p('RST关系采用课堂清单。核心—卫星关系记为S→N，多核心关系各项均标N。每行关系计一次，即使一项List包含多个命题，也只计一次；备选解释留在文字说明中。')
p('标注范围参照课堂示例，同时记录局部的列举、对照、详述，以及背景、结果概括和用途等整体连接。图展示这些已选关系，并非完整RST树；关系数量和比例都以这一范围为准。')
p('核心和卫星是相对角色，同一命题参与不同关系时，角色可以变化。Evidence记录作者怎样用一项陈述支持另一项陈述，不能代替实证检验。关系含义参照课堂材料和RST定义页，标签仍限于课堂范围。')
for k,d in enumerate(D,2):
 page();h(f'{["","","二","三","四"][k]} 库{d["library"]} 摘要 {d["Abstract_ID"]} 的分析')
 p(d['Title'])
 h('1 摘要原文',2)
 p('S1、S2等编号用于定位原句。')
 for i,s in enumerate(d['sentences'],1):p(f'S{i}  '+s)
 h('2 原子命题与主功能',2)
 table(['命题','原文对应片段','原子命题中文表述','主功能','判断依据'],[[x['id'],x['quote'],x['zh'],x['function']+('-'+x['subtype'] if x['subtype'] else ''),x['reason']] for x in d['props']],[1,4.2,5.3,1.5,4.8])
 h('3 逐句符号表达与标注说明',2)
 table(['原句','正式符号表达'],[[f'S{x["sentence"]}',x['formula']] for x in d['formulas']],[2,14.8],True)
 for n in d['notes']:p(n)
 h('4 功能安排与贡献主张',2)
 p('主功能顺序（连续同标签合并）：'+' → '.join(d['metrics']['blocks'])+'。')
 p('主要贡献：'+d['contribution'])
 if d['Abstract_ID']=='P0288':
  p('p1—p5引入决策风险、认知缺口和研究重要性；p6—p8介绍研究工作；p9—p11报告活动响应；p12将发现概括为韧性不均衡；p13—p15具体展开预警标准偏差；p16—p17转入政策建议与目的。')
 elif d['Abstract_ID']=='P0131':
  p('p1承认概念基础；p2—p4把问题收束为度量要求；p5—p8交代研究数据和操作依据；p9给出韧性定义；p10—p13并列报告差异；p14概括领域价值，p15—p16提出公共决策用途。')
 else:
  p('p1—p2以研究进展和量化缺口开篇；p3—p4交代数据及问题；p5—p7报告气候因素效应并联系已有发现；p8—p11讨论历史估计；p12—p16转向未来预测并插入当前负担背景；p17—p18分别评价领域贡献与未来研究用途。')
 h('5 RST关系与判断依据',2)
 table(['关系','参与内容与核心卫星','关系名称','判断依据'],[[r['id'],relation_text(r),r['name']+'\n'+ZH[r['name']],r['reason']] for r in d['relations']],[1,5,4,6.8])
 if d['Abstract_ID']=='P0288':p('r1选非意志性原因，是因为认知不足造成决策风险；r12则以有关部门为行动主体，说明研究发现为何促使其调整预警标准。')
 fig('../图件/'+d['Abstract_ID']+'_RST关系图.png',f'图{k-1}  {d["Abstract_ID"]}的RST关系记录  r编号与上表逐项对应')
 h('6 单篇结论',2);p(d['conclusion'])
page();h('五 三篇摘要的比较与功能转移')
h('1 三篇摘要统一对比表',2)
p('表中比例按各篇命题数或关系数计算，保留一位小数。功能首次位置以“首次命题序号/总命题数”表示；未出现的功能记为不适用。四舍五入后，比例合计可能略偏离100%。')
R=[]
def row(t,fn):R.append([t]+[fn(d) for d in D])
row('正文词数',lambda d:str(d['metrics']['words']))
row('句数与命题数',lambda d:f'{d["metrics"]["sentences"]}句；{d["metrics"]["propositions"]}命题')
row('每句平均命题数',lambda d:fmt(d['metrics']['per_sentence'],2))
row('每百词命题数',lambda d:f'{d["metrics"]["density"]:.2f}')
row('句内联结符号',lambda d:f'1种；∧ {d["metrics"]["connectives"]["∧"]}次；其余0次')
row('句际另计合取',lambda d:f'∧ {d["metrics"]["intersentence_and"]}次')
row('功能覆盖数',lambda d:f'{d["metrics"]["coverage"]}/7')
for f in F:
 row(f+' '+F[f]+'\n数量 占比 首次位置',lambda d,f=f: f'{d["metrics"]["functions"][f]["n"]}；{pc(d["metrics"]["functions"][f]["share"])}；'+(f'{d["metrics"]["functions"][f]["first_index"]}/{len(d["props"])}' if d['metrics']['functions'][f]['first'] is not None else '不适用'))
row('F4内部的M与R',lambda d:f'M {d["metrics"]["method_count"]}；R {d["metrics"]["result_count"]}')
row('首个实质成果R的位置',lambda d:f'p{d["metrics"]["result_first"]}；{d["metrics"]["result_first"]}/{len(d["props"])} = {pc(d["metrics"]["result_first"]/len(d["props"]))}')
row('RST总数与种类数',lambda d:f'{d["metrics"]["rst_total"]}项；{d["metrics"]["rst_types"]}种')
for n in ['Background','Elaboration','List','Contrast','Evidence','Concession','Solutionhood','Evaluation','Non-volitional Cause','Motivation','Purpose']:
 row(n+('\n' if n=='Non-volitional Cause' else ' ')+ZH[n],lambda d,n=n:f'{d["metrics"]["rst_counts"].get(n,0)}；{pc(d["metrics"]["rst_counts"].get(n,0)/d["metrics"]["rst_total"])}')
row('核心—卫星关系',lambda d:f'{d["metrics"]["ns"]}；{pc(d["metrics"]["ns"]/d["metrics"]["rst_total"])}')
row('多核心关系',lambda d:f'{d["metrics"]["mn"]}；{pc(d["metrics"]["mn"]/d["metrics"]["rst_total"])}')
R.append(['贡献及其组织','历史地区差异通过r8对照；未来情景通过r11、r13对照。','p9以r3回应测度问题；p10—p13通过r7并列呈现差异。','地区响应差异通过r7支持韧性不均衡；预警偏差通过r12推动政策调整。'])
R.append(['结尾的作用','p17—p18评价争论解决并提出未来研究范式。','p14—p16评价新认识并连接公平配置资源的用途。','p16—p17提出预警调整建议和服务居民的目的。'])
table(['比较指标']+['库'+d['library']+' '+d['Abstract_ID'] for d in D],R,[4.8,4,4,4])
h('2 功能转移图与可复算口径',2)
p('每篇先按命题顺序排列功能，合并连续相同的标签，再统计相邻功能段的转移。各篇分别统计，最后一段进入“结束”。转移概率P(i→j)等于i→j的次数，除以从i转到其他功能及在i结束的总次数。')
for d in D:p(d['Abstract_ID']+'：'+' → '.join(d['metrics']['blocks'])+' → 结束。')
fig('../图件/三篇摘要功能转移图.png','图4  三篇摘要合并的功能转移图  概率显示取整  精确分数见下文')
p('三篇都出现F3、F4和F7，F1、F2、F5、F6各出现于两篇。F4共30个命题，平均每篇10.00个，逐篇占比的均值为58.6%；其中9个是研究介绍M，21个是成果R。F4的内容最多，与三篇都着重介绍本研究及其发现有关。')
p('不计“结束”节点，7个功能之间共有11种有向边，密度为11÷(7×6)=26.2%。F4接收来自F1、F3、F5的转移，入度为3；又转向F1、F5、F6、F7，出度为4。它既承接背景和问题，也连接解释与意义，是图中连接最丰富的部分。')
p('各边的具体概率为：F1→F3为1/3、F1→F4为2/3；F2→F3为2/2；F3→F1为1/3、F3→F4为2/3；F4→F1、F4→F7各为1/6，F4→F5、F4→F6各为2/6；F5→F4、F6→F7均为2/2；F7→结束为3/3。这些概率描述本次三篇选文，样本数量不足以支持对各库的概括。')
p('F4有四种去向，概率分别为1/6、2/6、2/6、1/6，按H=−ΣP log₂P计算，熵为1.918 bit。若把功能编号减小的转移记作回返，则F3→F1出现1次，F5→F4出现2次，F4→F1出现1次，共占4/18=22.2%。其中，P0002的p13在预测结果间补充当前疾病负担，形成F4→F1→F4。这种回返有明确的说明作用，不能仅凭顺序判断行文好坏。')
h('3 有依据的比较结论',2)
p('P0131只有151词，是三篇中最短的一篇，却拆出了16个命题，每百词10.60个。相比之下，P0288为209词、17个命题，每百词8.13个；P0002为241词、18个命题，每百词7.47个。P0131在一句中集中列出度量要求，又把两类差异与两类结果交叉列举，因而命题较密。P0002较长的数值和区间仍属于同一估计，所以词数增加得更多。密度在这里反映了表述和拆分方式，不能直接用来比较信息价值。')
p('三篇进入结果的节奏也不同。P0002在p5就报告温度效应，之后依次展开历史估计与未来预测，首个成果的位置为27.8%。P0131和P0288都到p9才给出首个成果，相对位置分别为56.3%和52.9%，前面花了更多篇幅交代测度要求、数据与任务。按A、B、C顺序，F4占比分别为66.7%、56.3%和52.9%；这里的F4同时包括研究介绍与结果，需结合M、R数量一起看。')
p('P0131的贡献紧扣“怎样度量”这一问题：p2—p4提出要求，p9给出实证定义，两者用Solutionhood连接，占其全部关系的1/11。另两篇更依赖对照。P0002有3项Contrast，占20.0%，分别呈现历史地区差异、排放情景差异和减缓收益；P0288有2项，占15.4%，突出不同地区的响应因素与预警偏差方向。对照在两篇中都很重要，但所比较的对象并不相同。')
p('三篇最后都转入F7，落点却不同。P0288的p12—p15指出预警标准的地区偏差，随后提出调整建议，结果与行动之间用Motivation连接。P0131把不平等发现用于说明公平配置资源的意义；P0002则着重说明研究如何回应长期争论，并为后续工作提供范式。')
p('从命题逻辑看，本文各逐句式都可以满足，未出现同一对象、同一条件下同时断言p与¬p的情况。P0002中一地病例增加、另一地病例减少，比较范围不同，不能当作矛盾。不过，合取公式只记录作者同时说了什么；科学结论是否成立，还要检查数据与分析方法，不能由公式本身判断。')
h('六 阅读与写作启示')
p('第一，读定量结果时，要先看清数字在描述什么。P0288的0.49%对应活动异常指标，不能读成正常活动量增加，更不能直接读成韧性提高。P0002的大陆净估计还需要结合地区和置信区间理解。自己写摘要时，也应把对象、范围和不确定性与数字放在一起。')
p('第二，贡献应能回应开头的问题。P0131先提出韧性难以客观度量，再用受灾程度和恢复时间定义韧性，前后关系很清楚。但摘要没有充分展示可泛化性和可扩展性的检验。写贡献时，需要说清解决到了哪一步，避免把提出指标写成所有要求都已满足。')
p('第三，从结果写到用途，中间要有具体依据。P0288先指出哪些地区被低估、哪些地区被高估，再提出调整预警标准，建议的来由容易理解。P0002则把情景预测放在结果部分，把研究范式留在结尾。这样的安排有助于读者分清已经得到的结果和希望实现的用途。')
h('七 参考资料与辅助说明')
p('课程材料：《科学摘要分析作业与报告提纲》，功能分类见第8—9页，标注与比较要求见第19—25页。')
p('选文：课程摘要库A的P0002、库B的P0131、库C的P0288，题名及原文见各篇分析。分析范围限于摘要；P0002中的[1]、[2]为原文引文标记。')
p('关系定义：RST维护站点Relation Definitions（https://www.sfu.ca/rst/01intro/definitions.html），用于核对关系含义。访问日期：2026年10月19日。')
p('辅助说明：分析过程使用AI辅助释义、提出命题与关系标注建议，以及统计、绘图和排版。')
# Markdown output
md=[]
chapter=section=0
toc=[]
for b in B:
 if b[0]=='heading':
  if b[2]==1:
   chapter+=1;section=0;anchor=f'chapter-{chapter}'
  else:
   section+=1;anchor=f'chapter-{chapter}-section-{section}'
  toc.append(('  '*(b[2]-1))+'- ['+b[1]+'](#'+anchor+')')
chapter=section=0
for b in B:
 typ=b[0]
 if typ=='title':md.append('# '+b[1])
 elif typ=='outline':md.append('<div style="page-break-before: always;"></div>\n\n## 目录\n\n'+'\n'.join(toc))
 elif typ=='heading':
  if b[2]==1:
   chapter+=1;section=0;anchor=f'chapter-{chapter}'
   md.append('<div style="page-break-before: always;"></div>')
  else:
   section+=1;anchor=f'chapter-{chapter}-section-{section}'
  md.append('<a id="'+anchor+'"></a>\n\n'+'#'*(b[2]+1)+' '+b[1])
 elif typ=='paragraph':md.append(('' if b[1].startswith(('分析对象','姓名：')) else '　　')+b[1])
 elif typ=='tablecaption':md.append(b[1])
 elif typ=='table':
  _,headers,rows,_,_=b
  clean=lambda x:str(x).replace('|','\\|').replace('\n','<br>')
  md.append('| '+' | '.join(map(clean,headers))+' |\n| '+' | '.join('---' for _ in headers)+' |\n'+'\n'.join('| '+' | '.join(map(clean,r))+' |' for r in rows))
 elif typ=='figure':md.append('!['+b[2]+']('+b[1]+')\n\n'+b[2])
(O/'个人报告.md').write_text('\n\n'.join(md)+'\n')

REPORT_BLOCKS.write_text(json.dumps(B,ensure_ascii=False,indent=2))
