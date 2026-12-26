from pathlib import Path
import json,re
from 项目路径 import REPORT_DIR as O, REPORT_BLOCKS
B=json.loads(REPORT_BLOCKS.read_text())
q=lambda s:json.dumps(str(s),ensure_ascii=False)
def text(s):return '#text('+q(s)+')'
def cell(s):
 parts=str(s).split('\n')
 return '['+'#linebreak()'.join(text(p) for p in parts)+']'
def math(s):
 s=re.sub(r'p(\d+)',lambda m:'p_('+m[1]+')',s).replace('∧','and')
 return '[$ '+s+' $]'
S=[r'''// 编辑正文可直接修改下方内容；标注见../数据，图件见../图件，脚本见../脚本。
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
''']
caption=''
for b in B:
 typ=b[0]
 if typ=='title':S.append('#block(above: 2pt, below: 12pt)[#set par(first-line-indent: 0pt)\n#text(font: ("Times New Roman", "Heiti SC"), size: 20pt, weight: "bold", '+q(b[1])+')]')
 elif typ=='heading':S.append('='*b[2]+' '+text(b[1]))
 elif typ=='outline':S.append('#v(0.8em)\n#outline(title: [目录], depth: 2, indent: 1.2em)')
 elif typ=='paragraph':
  # Render official reference as a real link and retain the supporting text.
  if 'https://www.sfu.ca/rst/01intro/definitions.html' in b[1]:
   a,c=b[1].split('https://www.sfu.ca/rst/01intro/definitions.html',1);S.append(text(a)+'#link("https://www.sfu.ca/rst/01intro/definitions.html")[sfu.ca/rst]'+text(c))
  elif b[1].startswith(('分析对象','姓名：')):S.append('#block[#set par(first-line-indent: 0pt)\n'+text(b[1])+']')
  else:S.append(text(b[1]))
 elif typ=='page':pass # 一级标题的show规则统一控制章前分页。
 elif typ=='tablecaption':caption=b[1]
 elif typ=='table':
  _,headers,rows,widths,form=b
  cols='('+', '.join(f'{w}fr' for w in widths)+')'
  hdr='('+', '.join(cell(h) for h in headers)+',)'
  rr=[]
  kind='formula' if form else {'比较指标':'comparison','命题':'proposition'}.get(headers[0],'text')
  for i,row in enumerate(rows):
   cells=[]
   for j,v in enumerate(row):
    c=math(v) if form and j==1 else cell(v)
    cells.append(c)
   rr.append('('+', '.join(cells)+',)')
  S.append('#report-table('+cols+',\n'+hdr+',\n('+',\n'.join(rr)+',), '+q(caption)+', '+q(kind)+')')
 elif typ=='figure':
  S.append('#block(breakable: false, above: 8pt, below: 9pt)[\n#set par(first-line-indent: 0pt)\n#align(center)[#image('+q(str(Path(b[1]).with_suffix('.svg')))+', width: 100%)]\n#v(5pt)\n#align(center)[#text(size: 9pt, '+q(b[2])+')]\n]')
(O/'个人报告.typ').write_text('\n\n'.join(S)+'\n')
print('Typst源文件已生成')
