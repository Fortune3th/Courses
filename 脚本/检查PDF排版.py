from pathlib import Path
from PIL import Image,ImageDraw
import pypdfium2 as pdfium
import pdfplumber
from 项目路径 import REPORT_DIR as O, BUILD_DIR
Q=BUILD_DIR/'PDF预览';Q.mkdir(exist_ok=True)
for old in list(Q.glob('page-*.png'))+list(Q.glob('contact-*.png')):old.unlink()
pdf=pdfium.PdfDocument(O/'个人报告.pdf');ims=[]
for i in range(len(pdf)):
 f=Q/f'page-{i+1:02}.png';pdf[i].render(scale=2).to_pil().save(f);ims.append(f)
for start in range(0,len(ims),12):
 sheet=Image.new('RGB',(1200,4*440),'#ddd');dr=ImageDraw.Draw(sheet)
 for j,f in enumerate(ims[start:start+12]):
  im=Image.open(f);im.thumbnail((385,410));x=j%3*400+(400-im.width)//2;y=j//3*440+24;sheet.paste(im,(x,y));dr.text((j%3*400+10,j//3*440+5),f.stem,fill='black')
 sheet.save(Q/f'contact-{start//12+1}.png')
with pdfplumber.open(O/'个人报告.pdf') as doc:
 bad=[]
 for i,p in enumerate(doc.pages,1):
  for c in p.chars:
   if c['x0']<35 or c['x1']>p.width-35 or c['top']<20 or c['bottom']>p.height-20:bad.append((i,c.get('text'),c['x0'],c['top']))
 print('页数',len(doc.pages),'超出安全页边距的文字数',len(bad));print(bad[:10])
 assert not bad
