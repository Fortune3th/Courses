from collections import Counter
import json,re,math
from 项目路径 import ANNOTATIONS, TRANSITIONS
D=json.loads(ANNOTATIONS.read_text())
F={'F1':'领域背景','F2':'已有研究','F3':'问题缺口','F4':'主要结果','F5':'结果解释与新认识','F6':'领域意义','F7':'更广意义与前景'}
E=Counter();END=Counter();TC=Counter();AP=Counter()
for d in D:
 text=re.sub(r'\[\d+\]','',d['normalized_abstract'])
 words=[token for token in text.split() if re.search(r"[A-Za-z0-9]",token)]
 fs=[p['function'] for p in d['props']];m=len(fs);fc=Counter(fs)
 bs=[v for i,v in enumerate(fs) if i==0 or fs[i-1]!=v]
 ec=Counter(zip(bs,bs[1:]));E.update(ec);END[bs[-1]]+=1;TC.update(fc);AP.update(set(fs))
 rc=Counter(r['name'] for r in d['relations'])
 d['metrics']={'words':len(words),'propositions':m,'sentences':len(d['sentences']),'density':m/len(words)*100,'per_sentence':m/len(d['sentences']),'connectives':{'∧':sum(v['formula'].count('∧') for v in d['formulas']),'∨':0,'¬':0,'→':0,'↔':0},'intersentence_and':len(d['sentences'])-1,'functions':{k:{'n':fc[k],'share':fc[k]/m,'first':(fs.index(k)+1)/m if k in fs else None,'first_index':fs.index(k)+1 if k in fs else None} for k in F},'coverage':len(fc),'method_count':sum(p['subtype']=='M' for p in d['props']),'result_count':sum(p['subtype']=='R' for p in d['props']),'result_first':next(i+1 for i,p in enumerate(d['props']) if p['subtype']=='R'),'blocks':bs,'rst_total':len(d['relations']),'rst_types':len(rc),'rst_counts':dict(rc),'ns':sum(r['type']=='NS' for r in d['relations']),'mn':sum(r['type']=='MN' for r in d['relations'])}
ANNOTATIONS.write_text(json.dumps(D,ensure_ascii=False,indent=2))
outs=Counter()
for (s,t),v in E.items():outs[s]+=v
stats={'nodes':F,'edges':[{'source':s,'target':t,'count':n,'probability':n/(outs[s]+END[s])} for (s,t),n in sorted(E.items())],'end':dict(END),'transition_count':sum(E.values()),'density':len(E)/(7*6),'back_count':sum(n for (s,t),n in E.items() if int(t[1:])<int(s[1:])),'node_mean':{f:TC[f]/3 for f in F},'node_presence':{f:AP[f]/3 for f in F},'degree':{f:{'in':sum(t==f for s,t in E),'out':sum(s==f for s,t in E)} for f in F},'entropy':{f:-sum((n/(outs[f]+END[f]))*math.log2(n/(outs[f]+END[f])) for (s,t),n in E.items() if s==f)-(END[f]/(outs[f]+END[f])*math.log2(END[f]/(outs[f]+END[f])) if END[f] else 0) for f in F}}
TRANSITIONS.write_text(json.dumps(stats,ensure_ascii=False,indent=2))
print(f'统计完成：{len(D)}篇摘要，{stats["transition_count"]}次跨功能转移。')
