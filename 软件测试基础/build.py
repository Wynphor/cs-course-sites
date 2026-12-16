from pathlib import Path
import fitz,json,re,shutil,csv
ROOT=Path(__file__).parent
SRC=ROOT/'sources'
for d in ['assets','slides','sources','maps']: (ROOT/d).mkdir(exist_ok=True)
pages=[]
for fi,f in enumerate(sorted(SRC.glob('*.pdf'))):
 if f.resolve() != (ROOT/'sources'/f.name).resolve():
  shutil.copy2(f,ROOT/'sources'/f.name)
 doc=fitz.open(f)
 for i,p in enumerate(doc):
  txt=p.get_text(); ident=f'f{fi}p{i+1}'
  p.get_pixmap(matrix=fitz.Matrix(1.25,1.25)).save(str(ROOT/'slides'/f'{ident}.png'))
  lines=[x.strip() for x in txt.splitlines() if x.strip() and 'yx.ityxb.com' not in x]
  title=' · '.join(lines[:3])[:90] or '图示页：请查看原页'
  pages.append(dict(id=ident,file=f.name,chapter=fi,page=i+1,title=title,text=txt,image=f'slides/{ident}.png'))
(ROOT/'assets'/'pages.js').write_text('window.PAGES='+json.dumps(pages,ensure_ascii=False)+';',encoding='utf8')
with (ROOT/'coverage.csv').open('w',encoding='utf-8-sig',newline='') as out:
 w=csv.writer(out);w.writerow(['课件','PDF页码','页面标题','网页入口','处理方式'])
 for p in pages:w.writerow([p['file'],p['page'],p['title'],'index.html#'+p['id'],'全文索引＋原页图像；原文保留，不排除'])
print('Extracted and rendered',len(pages),'pages')

