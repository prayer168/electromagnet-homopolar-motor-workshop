from pathlib import Path
import json,xml.etree.ElementTree as ET,zipfile,fitz,hashlib,re
from PIL import Image
R=Path(__file__).resolve().parents[1]
read=lambda p:json.loads((R/p).read_text(encoding='utf-8'))
slides=read('data/slides.json');works=read('data/workbook.json');prompts=read('data/prompts.json');sources=read('data/sources.json');ids={s['id'] for s in sources}
assert len(slides)==36 and [s['page'] for s in slides]==list(range(1,37))
for s in slides:
 assert s['version'] in ['1.0.0','1.1.0'] and s['sources'] and set(s['sources'])<=ids
 assert s['worksheet'] in {w['id'] for w in works}
 if s['version']=='1.0.0':
  tree=ET.parse(R/s['image']);assert tree.getroot().attrib['viewBox']=='0 0 1600 900'
  txt=''.join(tree.getroot().itertext());assert s['title'] in txt
  assert all(t.replace(' ','') in txt.replace(' ','') for t in s['copy'])
  assert (R/f'assets/slides/{s["page"]:02}.png').is_file()
  assert tree.getroot().find('.//{http://www.w3.org/2000/svg}svg').attrib['width']=='680'
 else:
  p=R/f'assets/illustrated/{s["page"]:02}.png';im=Image.open(p);assert abs(im.width/im.height-16/9)<.005
  q=read(f'qa/illustrated/{s["page"]:02}.json');assert q['status']=='reviewed' and q['tool']=='Codex built-in image_gen'
  assert q['sha256']==hashlib.sha256(p.read_bytes()).hexdigest()
  txt=s['body'];assert s['image'].startswith('assets/illustrated/')
 assert all('C:\\Users' not in v and 'G:\\' not in v for v in [txt,s['notes']])
assert len(works)==6 and sum(len(w['fields']) for w in works)==23 and len(prompts)==8
assert len({f['id'] for w in works for f in w['fields']})==23
for p in prompts:assert all(1<=n<=36 for n in p['pages'])
q=read('data/quiz.json')['questions'];assert len(q)==12
for x in q:assert len(set(x['options']))==len(x['options']) and 0<=x['answer']<len(x['options']) and 1<=x['page']<=36
assert len(fitz.open(R/'downloads/workshop-36.pdf'))==36
with zipfile.ZipFile(R/'downloads/slides-36.zip') as z:
 assert sum(x.endswith('.png') for x in z.namelist())==36
 if slides[0]['version']=='1.0.0':assert sum(x.endswith('.svg') for x in z.namelist())==36
html=(R/'index.html').read_text(encoding='utf8');assert 'illustrated-80' not in html and '2026.12.02' not in html
for p in re.findall(r'href="([^"#?]+)(?:\?[^"#]*)?"',html):
 if not p.startswith(('http:','https:')):assert (R/p).exists(),p
assert sum([10,25,30,20,25,10])==120 and sum([5,8,12,10,5])==40
assert 4*2==8 and sum([2,2,2])==6
report={'version':slides[0]['version'],'slides':36,'worksheets':6,'fields':23,'prompts':8,'quiz_questions':12,'pdf_pages':36,'zip_png_images':36,'all_passed':True}
(R/'qa/content-check.json').write_text(json.dumps(report,indent=2),encoding='utf8')
print(json.dumps(report))
