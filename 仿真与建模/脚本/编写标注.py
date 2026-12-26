import csv,json,re
from pathlib import Path
from 项目路径 import ROOT, MATERIAL_DIR, ANNOTATIONS
rows=list(csv.DictReader((MATERIAL_DIR/'我的题目.txt').open()))
D=[]
def prop(n,s,q,zh,f,why,sub=''):
 return dict(id=f'p{n}',sentence=s,quote=q,zh=zh,function=f,reason=why,subtype=sub)
def ns(s,n,name,why): return dict(type='NS',S=s,N=n,name=name,reason=why)
def mn(groups,name,why): return dict(type='MN',N=groups,name=name,reason=why)
P=prop
A=dict(rows[0]); A['sentences']=[
'The disaster-relevant authorities could make an uninformed decision due to the lack of a clear picture of the urban resilience to adverse natural events.',
'Previous studies seldom examine the near-real-time human dynamics, which are critical to disaster emergency response and mitigation, in response to the development and evolution of a natural hazard.',
'In this study, we used the aggregated Tencent location request data (TLR) to examine the variations in collective human activities in response to rains in 346 cities in China.',
'Then we report a comprehensive study of the urban resilience to rains across the mainland China.',
'Our results show that, on average, a 1-mm increase in rainfall intensity is associated with a 0.49% increase of the human activity anomalies.',
'In the cities of northwestern and southeastern China, human activity anomalies are affected more by rainfall intensity and rainfall duration, respectively.',
'Our results highlight the unequal urban resilience to rains across China, showing current heavy rain warning standards underestimate the impacts of heavy rains on the residents in the northwest arid region and the central underdeveloped areas, and overestimate the impacts on the residents in the southeastern coastal area.',
'An overhaul of current heavy rain alert standards therefore is needed to better serve the residents in our study area.']
A['props']=[
P(1,1,'authorities could make an uninformed decision','灾害相关部门可能作出信息不足的决策。','F1','以决策风险交代研究的现实背景。'),
P(2,1,'due to the lack of a clear picture of the urban resilience to adverse natural events','对城市应对不利自然事件的韧性尚缺乏清晰认识。','F3','指出认知不足；与p1的因果联系另作RST记录。'),
P(3,2,'Previous studies seldom examine the near-real-time human dynamics … in response to the development and evolution of a natural hazard','已有研究很少考察自然灾害发展演变过程中近实时的人类活动响应。','F3','seldom直接指出近实时动态研究不足。'),
P(4,2,'which are critical to disaster emergency response','近实时的人类活动动态对灾害应急响应十分关键。','F1','说明研究对象的实践重要性。'),
P(5,2,'and mitigation','近实时的人类活动动态对减灾十分关键。','F1','与应急响应并列的另一项实际作用。'),
P(6,3,'we used the aggregated Tencent location request data (TLR)','本研究使用聚合后的腾讯位置请求数据。','F4','交代研究数据来源；标为方法性研究介绍。','M'),
P(7,3,'to examine the variations in collective human activities in response to rains in 346 cities in China','本研究考察中国346座城市的集体人类活动对降雨的响应变化。','F4','交代研究对象、范围和所开展的分析。','M'),
P(8,4,'we report a comprehensive study of the urban resilience to rains across the mainland China','作者报告了覆盖中国大陆城市降雨韧性的综合研究。','F4','总述研究工作，尚未给出具体发现。','M'),
P(9,5,'on average, a 1-mm increase … is associated with a 0.49% increase of the human activity anomalies','平均而言，降雨强度每增加1毫米，与人类活动异常指标增加0.49%相关。','F4','给出降雨强度与活动异常的平均关联。','R'),
P(10,6,'northwestern … affected more by rainfall intensity … respectively','在中国西北城市，人类活动异常受降雨强度的影响更大。','F4','respectively将西北对应到降雨强度。','R'),
P(11,6,'southeastern … affected more by … rainfall duration, respectively','在中国东南城市，人类活动异常受降雨持续时间的影响更大。','F4','respectively将东南对应到降雨持续时间。','R'),
P(12,7,'Our results highlight the unequal urban resilience to rains across China','研究结果揭示中国城市应对降雨的韧性存在不均衡。','F5','把地区性结果概括为韧性差异这一认识。'),
P(13,7,'standards underestimate … residents in the northwest arid region','现行暴雨预警标准低估了暴雨对西北干旱地区居民的影响。','F4','指出西北干旱区的预警标准偏差。','R'),
P(14,7,'and the central underdeveloped areas','现行暴雨预警标准低估了暴雨对中部欠发达地区居民的影响。','F4','与p13同方向、不同地区的判断。','R'),
P(15,7,'overestimate … residents in the southeastern coastal area','现行暴雨预警标准高估了暴雨对东南沿海地区居民的影响。','F4','保留与p13、p14相反的偏差方向。','R'),
P(16,8,'An overhaul … therefore is needed','有必要全面调整现有暴雨预警标准。','F7','提出依据研究结果形成的政策建议。'),
P(17,8,'to better serve the residents in our study area','调整预警标准旨在更好地服务研究区域内的居民。','F7','交代调整预警标准的预期目的。')]
A['relations']=[
ns([2],[1],'Non-volitional Cause','due to明确把认知不足作为信息不足决策风险的原因；不推定其为唯一原因。'),
mn([[4],[5]],'List','应急响应与减灾是近实时动态的两项并列用途，整项列举计1次。'),
ns([1,2,3,4,5],[6,7,8],'Background','决策背景与研究缺口帮助读者理解开展该项研究的必要性。'),
ns([6,7],[8],'Elaboration','数据、对象和范围把综合研究的总述具体化。'),
ns([6,7,8],list(range(9,16)),'Background','研究来源与覆盖范围构成理解后续发现的背景，不直接当作证明发现为真的证据。'),
mn([[10],[11]],'Contrast','同一研究框架内对比西北的强度影响与东南的持续时间影响。'),
ns([10,11],[12],'Evidence','两个地区的不同响应特征支持韧性不均衡的概括，限于摘要提供的支持。'),
mn([[13],[14]],'List','西北干旱区与中部欠发达区是被低估的两项地区实例。'),
mn([[13,14],[15]],'Contrast','对比预警标准低估影响与高估影响的地区。'),
ns([13,14,15],[12],'Elaboration','三项标准偏差具体展开不均衡在预警适用性上的表现。'),
ns([9],[12],'Background','总体关联为地区差异结论提供经验背景；单一平均效应本身不能证明地区差异。'),
ns([12,13,14,15],[16],'Motivation','预警标准在不同地区的偏差提高有关部门采取调整行动的必要性。'),
ns([17],[16],'Purpose','better serve说明调整行动希望达到的目的。')]
A['contribution']='借助位置请求数据比较城市活动对降雨的响应，并指出现行暴雨预警标准在不同地区的偏差（p9—p15），由此提出调整建议及其目的（p16—p17）。'
A['notes']=['原始文本在critical和intensity后分别夹有“10”“15”，这里按疑似行号删除，清理前文本另存。p9中的0.49%指活动异常指标的变化，不能改写成正常活动量增加或韧性提高。', 'p4、p5分别说明近实时动态对应急响应和减灾的作用；p10、p11依据respectively对应西北、东南及各自的降雨因素。p13、p14按地区拆开，而p7中的346座城市随研究范围保留。', 'due to、therefore和to better serve分别用于说明原因、引出建议和交代目的，关系记入RST。could、seldom及高估、低估等限定已写进命题，逐句公式不再重复添加否定或蕴含符号。', 'p12从地区发现概括出韧性不均衡，因此选F5。r7用地区响应差异支持这一概括，选Evidence；r10说明不均衡怎样体现在预警标准上，选Elaboration。两处都涉及差异，作用却有区别。']
A['conclusion']='这篇摘要从城市活动的降雨响应切入，先报告平均关联，再比较地区差异，最后指出预警标准的适用问题并提出调整建议。p12既可看作结果，也可看作解释；我选F5，因为它把具体发现概括为韧性不均衡。地区响应为这一判断提供支持，预警偏差则进一步说明其具体表现。'
D.append(A)
B=dict(rows[1]);B['sentences']=[
'While conceptual definitions provide a foundation for the study of disasters and their impacts, the challenge for researchers and practitioners alike has been to develop objective and rigorous measures of resilience that are generalizable and scalable, taking into account spatiotemporal dynamics in the response and recovery of localized communities.',
'In this paper, we analyze mobility patterns of more than 800,000 anonymized mobile devices in Houston, Texas, representing approximately 35% of the local population, in response to Hurricane Harvey in 2017.',
'Using changes in mobility behavior before, during, and after the disaster, we empirically define community resilience capacity as a function of the magnitude of impact and time-to-recovery.',
'Overall, we find clear socioeconomic and racial disparities in resilience capacity and evacuation patterns.',
'Our work provides new insight into the behavioral response to disasters and provides the basis for data-driven public sector decisions that prioritize the equitable allocation of resources to vulnerable neighborhoods.']
B['props']=[
P(1,1,'conceptual definitions provide a foundation for the study of disasters and their impacts','概念性定义为灾害及其影响的研究提供了基础。','F2','承认已有概念研究的作用。'),
P(2,1,'the challenge … develop objective and rigorous measures of resilience','研究者和实践者面临开发客观且严谨的韧性度量的挑战。','F3','直接指出尚待解决的测度问题。'),
P(3,1,'that are generalizable and scalable','所需的韧性度量应具有可泛化性与可扩展性。','F3','补充目标度量应满足的两项适用要求。'),
P(4,1,'taking into account spatiotemporal dynamics in the response and recovery of localized communities','所需的韧性度量应考虑地方社区响应与恢复过程中的时空动态。','F3','补充测度应涵盖的动态维度。'),
P(5,2,'we analyze mobility patterns … in Houston, Texas … in response to Hurricane Harvey in 2017','本研究分析休斯敦在2017年哈维飓风中的移动模式。','F4','研究工作及事件范围介绍。','M'),
P(6,2,'more than 800,000 anonymized mobile devices','研究数据涉及80多万台匿名移动设备。','F4','说明数据的设备规模。','M'),
P(7,2,'representing approximately 35% of the local population','作者称研究样本约代表当地人口的35%。','F4','说明原文所称的人口覆盖情况。','M'),
P(8,3,'Using changes in mobility behavior before, during, and after the disaster','本研究使用灾前、灾中和灾后的移动行为变化。','F4','说明构造度量所用的时间维度与行为信息。','M'),
P(9,3,'we empirically define community resilience capacity as a function of the magnitude of impact and time-to-recovery','本研究将社区韧性能力实证定义为受灾影响程度与恢复时间的函数。','F4','以两个变量定义韧性，是研究提出的度量成果。','R'),
P(10,4,'socioeconomic … disparities in resilience capacity','研究发现社区韧性能力存在明显的社会经济差异。','F4','社会经济差异与韧性能力相对应。','R'),
P(11,4,'racial disparities in resilience capacity','研究发现社区韧性能力存在明显的种族差异。','F4','种族差异与韧性能力相对应。','R'),
P(12,4,'socioeconomic … disparities in … evacuation patterns','研究发现疏散模式存在明显的社会经济差异。','F4','社会经济差异与疏散模式相对应。','R'),
P(13,4,'racial disparities in … evacuation patterns','研究发现疏散模式存在明显的种族差异。','F4','种族差异与疏散模式相对应。','R'),
P(14,5,'provides new insight into the behavioral response to disasters','本研究为理解灾害中的行为响应提供了新认识。','F6','作者对研究在该领域内意义的概括。'),
P(15,5,'provides the basis for data-driven public sector decisions','本研究为数据驱动的公共部门决策提供了依据。','F7','从研究贡献延伸至公共决策用途。'),
P(16,5,'decisions that prioritize the equitable allocation of resources to vulnerable neighborhoods','上述公共决策以优先向脆弱社区公平配置资源为导向。','F7','补充公共决策应优先考虑的资源配置目标。')]
B['relations']=[
ns([1],[2,3,4],'Concession','While承认概念研究已有基础，同时把客观度量的未解挑战置于核心。'),
ns([3,4],[2],'Elaboration','可泛化、可扩展和时空动态具体说明目标度量的要求。'),
ns([2,3,4],[9],'Solutionhood','实证定义是对所述测度问题的回应；不声称所有要求已被完全解决。'),
ns([6,7],[5],'Elaboration','设备规模与人口覆盖率补充研究数据的具体属性。'),
ns([8],[9],'Elaboration','灾前、灾中、灾后的变化说明实证定义的操作依据。'),
ns([5,6,7],[8,9],'Background','地点、灾害事件与样本框架帮助理解韧性指标的形成。'),
mn([[10],[11],[12],[13]],'List','按两类差异维度与两类结果对象列出四项发现，整项列举计1次。'),
ns([5,6,7,8,9],[10,11,12,13],'Background','数据与测度设计交代差异结果的研究语境，不把样本规模本身当成结果证据。'),
ns([14],list(range(5,14)),'Evaluation','new insight是作者对数据分析及发现所作的领域价值评价。'),
ns([15,16],list(range(9,14)),'Evaluation','将测度与不平等发现的价值延伸至公共资源配置。'),
ns([16],[15],'Elaboration','定语从句明确所指公共决策的目标导向。')]
B['contribution']='以受灾影响程度和恢复时间定义社区韧性（p9），再报告韧性及疏散模式的社会经济与种族差异（p10—p13）。公平配置资源是这些发现的应用方向（p15—p16）。'
B['notes']=['第一句较长，p2—p4分别对应测度难题、适用要求和时空动态要求。generalizable与scalable仍保留在同一条要求中。第四句则按“两类差异×两类结果”展开为p10—p13，因为每一项都可以分别判断。', 'p9给出了韧性的函数定义，但没有给出计算式，因此保留文字表达。p6、p7分别说明设备数量和人口覆盖，80多万台设备也不能直接换算为80多万名独立受试者。', 'While的让步关系放在RST中。灾前、灾中、灾后说明数据覆盖的阶段，并非三个供选择的条件，因此逐句公式仍用合取。', 'r3选Solutionhood，理由是p9直接回应了前文的测度问题，但这不足以说明所有适用要求都已验证。末句的r10选Evaluation，是因为作者在评价研究的公共用途；若强调推动部门行动，也可考虑Motivation，但摘要未直接提出行动要求。']
B['conclusion']='这篇摘要先指出韧性难以客观度量，再用哈维飓风中的移动数据提出实证定义，随后集中列出韧性和疏散模式的差异。它的结构围绕测度问题展开。p9与前文用问题回应关系相连，但我没有把这种回应理解为可泛化性已被验证；结尾的公平配置资源也只是应用方向。'
D.append(B)
C=dict(rows[2]);C['sentences']=[
'Despite recent advances in climate change attribution, many health impacts remain unmeasured [1].',
'Here we leverage over a century of clinical data [2] to investigate whether human-caused climate change has increased the burden of childhood malaria across sub-Saharan Africa.',
'We find a robust effect of temperature and extreme precipitation on prevalence, consistent with previous findings at local scales and in laboratory experiments.',
'We estimate that rising temperatures have probably increased malaria in East and southern Africa, but averted a comparable number of cases in West Africa, with a net impact of 1 excess case per 1,000 children (95% confidence interval (CI) −4 to 6) across the continent.',
'Over the coming century, we project that climate change could marginally accelerate the elimination of malaria in West and central Africa, where the present-day burden is highest; across the continent, this could avert 1 (low greenhouse gas emissions: 95% CI −2 to 6) to 20 (high greenhouse gas emissions: 95% CI 0–52) cases per 1,000 children by the end of the century.',
'However, reducing future global warming from 3 °C to under 2 °C could prevent an average of 5 excess cases per 1,000 in high-elevation (more than 1 km) East Africa and in southern Africa (95% CIs −3 to 13 and −4 to 14, respectively) by 2100.',
'Our study resolves a decades-old debate about one of the first suspected health impacts of climate change, providing a template for future work measuring its true global burden.']
C['props']=[
P(1,1,'recent advances in climate change attribution','气候变化归因研究近期取得了进展。','F2','交代相关研究进展。'),
P(2,1,'many health impacts remain unmeasured','气候变化的许多健康影响仍未得到量化测量。','F3','指出健康影响的量化缺口。'),
P(3,2,'leverage over a century of clinical data','本研究使用跨越一个多世纪的临床数据。','F4','交代数据时间跨度。','M'),
P(4,2,'investigate whether human-caused climate change has increased … childhood malaria across sub-Saharan Africa','本研究考察人为气候变化是否增加了撒哈拉以南非洲儿童的疟疾负担。','F4','交代要检验的问题，whether保留了问题的开放性。','M'),
P(5,3,'a robust effect of temperature … on prevalence','研究发现温度对疟疾患病率具有稳健影响。','F4','报告温度对患病率的效应。','R'),
P(6,3,'a robust effect of … extreme precipitation on prevalence','研究发现极端降水对疟疾患病率具有稳健影响。','F4','与温度效应并列的发现。','R'),
P(7,3,'consistent with previous findings at local scales and in laboratory experiments','上述发现与既有地方尺度研究及实验室实验的发现一致。','F5','联系已有发现，说明本研究结果与既有认识一致。'),
P(8,4,'rising temperatures have probably increased malaria in East … Africa','作者估计，气温上升很可能增加了东非的疟疾病例。','F4','报告东非的历史影响，保留估计语气。','R'),
P(9,4,'and southern Africa','作者估计，气温上升很可能增加了非洲南部的疟疾病例。','F4','同一句中另一个受影响地区；限定沿用p8。','R'),
P(10,4,'but averted a comparable number of cases in West Africa','同一历史估计认为，气温上升在西非避免了数量相当的疟疾病例。','F4','与东非、非洲南部形成方向相反的地区结果。','R'),
P(11,4,'net impact of 1 excess case per 1,000 children (95% … CI −4 to 6) across the continent','非洲大陆历史净影响估计为每千名儿童增加1例，95%置信区间为−4至6例。','F4','净效应与区间作为同一估计保留；区间跨零。','R'),
P(12,5,'Over the coming century … could marginally accelerate … in West and central Africa','未来一个世纪，作者预测气候变化可能略微加快西非和中非的疟疾消除进程。','F4','研究已报告的预测结果，保留could与marginally。','R'),
P(13,5,'where the present-day burden is highest','西非和中非是当前疟疾负担最高的地区。','F1','插入当前负担背景，帮助解释地区预测的意义。'),
P(14,5,'across the continent … avert 1 (low greenhouse gas emissions: 95% CI −2 to 6) … by the end of the century','在低温室气体排放情景下，作者预测到本世纪末，气候变化可能使非洲大陆每千名儿童避免1例疟疾，95%置信区间为−2至6例。','F4','低排放预测的点估计和区间共同构成一个结果。','R'),
P(15,5,'20 (high greenhouse gas emissions: 95% CI 0–52) cases per 1,000 children','在高温室气体排放情景下，同一预测为每千名儿童可能避免20例疟疾，95%置信区间为0至52例。','F4','高排放预测与p14具有相同的时间及大陆范围。','R'),
P(16,6,'reducing … from 3 °C to under 2 °C could prevent an average of 5 … high-elevation … East Africa and … southern Africa … respectively … by 2100','若将未来全球升温由3℃降至低于2℃，到2100年，在海拔超过1千米的东非及非洲南部可平均每千名儿童避免5例额外病例；两地区的95%置信区间分别为−3至13例、−4至14例。','F4','保留整体平均值与分别对应的区间，不擅自为每个地区各赋一个均值5。','R'),
P(17,7,'resolves a decades-old debate about one of the first suspected health impacts of climate change','作者认为，本研究解决了关于气候变化最早被怀疑的健康影响之一的数十年争论。','F6','概括作者认为本研究在领域内解决的问题。'),
P(18,7,'providing a template for future work measuring its true global burden','作者提出，本研究为未来测量气候变化真实全球健康负担的工作提供了范式。','F7','提出研究路径对后续全球健康负担测量的用途。')]
C['relations']=[
ns([1],[2],'Concession','Despite承认归因进展，同时突出健康影响仍未量化的缺口。'),
ns([2],[3,4],'Background','量化缺口解释本研究问题和数据分析的研究语境。'),
ns([3],[4],'Elaboration','长期临床数据具体说明该研究问题的分析基础；不用扩充清单中的Means。'),
mn([[5],[6]],'List','温度与极端降水效应作为两项并列发现。'),
ns([7],[5,6],'Evidence','与地方研究和实验室结果一致，被作者用来加强对本研究发现的信任。'),
ns([5,6],list(range(8,12)),'Background','气候因素效应是理解历史气候变化影响估计的研究背景；摘要未展开完整归因推理。'),
mn([[8],[9]],'List','东非与非洲南部是历史估计中增加病例的两个地区。'),
mn([[8,9],[10]],'Contrast','but明确对比增加病例与避免病例的地区性方向。'),
ns([11],[8,9,10],'Elaboration','大陆净估计补充地区估计的总体规模与不确定性。'),
ns([13],[12],'Background','当前负担最高帮助理解西非、中非消除进程预测的实际背景。'),
mn([[14],[15]],'Contrast','对比低、高排放情景下同一大陆尺度指标的估计及区间。'),
ns([14,15],[12],'Elaboration','从地区性消除进程延伸补充大陆尺度的情景预测；明确两者空间范围不同。'),
mn([[12,13,14,15],[16]],'Contrast','However将大陆及西中非的潜在有利预测与东非高海拔及非洲南部的减缓收益并置；比较对象具有不同地区范围。'),
ns([17],list(range(5,17)),'Evaluation','resolves a debate是对当前发现和估计的领域价值评价。'),
ns([18],list(range(3,17)),'Evaluation','providing a template评价研究路径对未来全球负担研究的用途。')]
C['contribution']='用长期临床数据估计儿童疟疾的历史与未来变化，并通过地区、排放情景的比较展示影响差异（p5—p16）。结尾的“解决争论”和“提供范式”是作者对这些结果的贡献评价（p17—p18）。'
C['notes']=['原文中的[1]、[2]保留为引文标记，词数统计时不计。历史估计按地区拆为p8、p9和p10；各估计的点值与置信区间保留在同一命题中。p16只给出了一个整体平均收益及两个地区各自的区间，因此没有再按地区拆分均值。', '未来预测虽然谈的是尚未发生的情况，仍是本研究已经报告的结果，所以标为F4-R。p18谈后续研究如何使用这一范式，才归F7。p13补充当前疾病负担，主要起背景作用，故归F1。', 'p16把升温情景和收益合为一条带条件的命题，公式中只记录该命题，不另加→。同样，p4中的whether表示作者要研究的问题，不能提前读成气候变化已经增加了疟疾负担。', '历史大陆净影响的95%置信区间为−4至6，几个未来情景的区间也包含零或以零为界。只看点估计容易忽略这种不确定性。r13的对照还涉及不同地区，大陆总体收益与部分地区的减缓收益可以并存。']
C['conclusion']='这篇摘要用长期临床数据估计气候变化对儿童疟疾的影响，重点在于地区差异及历史、未来情景之间的对照。大陆净影响很小，并不意味着各地区影响都小。标注时，我把未来预测归为F4，把供后续研究使用的范式归为F7：前者是本研究的结果，后者才是未来用途。'
D.append(C)
# attach formula groups and normalized input
for d in D:
 d['normalized_abstract']=' '.join(d['sentences'])
 d['formulas']=[{'sentence':i,'props':[p['id'] for p in d['props'] if p['sentence']==i], 'formula':' ∧ '.join(p['id'] for p in d['props'] if p['sentence']==i)} for i in range(1,len(d['sentences'])+1)]
 for i,r in enumerate(d['relations'],1): r['id']=f'r{i}'
for d in D: d['library']={'P0002':'A','P0131':'B','P0288':'C'}[d['Abstract_ID']]
D.sort(key=lambda d:d['library'])
ANNOTATIONS.write_text(json.dumps(D,ensure_ascii=False,indent=2))
print([(d['Abstract_ID'],len(d['props']),len(d['sentences']),len(d['relations']),len(d['conclusion'])) for d in D])
