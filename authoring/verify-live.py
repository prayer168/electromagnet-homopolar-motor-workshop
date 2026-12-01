from pathlib import Path
import urllib.request,json,hashlib,concurrent.futures
R=Path(__file__).resolve().parents[1];base='https://prayer168.github.io/electromagnet-homopolar-motor-workshop/'
def get(p):
 with urllib.request.urlopen(base+p,timeout=30) as r:return r.read()
slides=json.loads(get('data/slides.json'));assert len(slides)==36
def check(s):
 b=get(s['image']);assert hashlib.sha256(b).digest()==hashlib.sha256((R/s['image']).read_bytes()).digest();return s['page']
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:verified=list(ex.map(check,slides))
for p in ['downloads/workshop-36.pdf','downloads/slides-36.zip','assets/social-preview.png']:
 assert hashlib.sha256(get(p)).digest()==hashlib.sha256((R/p).read_bytes()).digest()
for p in ['downloads/transcripts.md','downloads/prompts.md','downloads/teacher-toolkit.md','js/workshop.js','data/workbook.json']:
 assert get(p).decode('utf8').replace('\r\n','\n')==(R/p).read_text(encoding='utf8')
print(json.dumps({'live_url':base,'slides_match':len(verified),'downloads_match':True,'version':slides[0]['version']}))
