from pathlib import Path
import json,shutil,zipfile,fitz,textwrap,hashlib,re
from PIL import Image,ImageOps
R=Path(__file__).resolve().parents[1];version='1.1.0';rows=json.loads((R/'data/slides.json').read_text(encoding='utf8'))
def write(p,s):(R/p).write_text(s,encoding='utf8')
for s in rows:
 n=s['page'];receipt=json.loads((R/f'qa/illustrated/{n:02}.json').read_text(encoding='utf8'));assert receipt['status']=='reviewed',f'P{n:02} not reviewed'
 assert receipt['sha256']==hashlib.sha256((R/f'assets/illustrated/{n:02}.png').read_bytes()).hexdigest()
 s['image']=f'assets/illustrated/{n:02}.webp';s['version']=version;s['image_generation']='Codex built-in image_gen; internal model version not disclosed'
 if n==1:s['copy']=['從動手實作，到科學探究','120分鐘教師研習','電磁鐵 × 單極馬達 × 兩支影片','南科實中國小部 陳賢宗／黑熊老師'];s['body']='。'.join(s['copy'])
 s['notes']=s['notes'].replace('共用v1.0.0','共用v1.1.0').replace('SVG科學圖解為自製','正式投影片由內建生圖工具逐頁製作並經核對')
write('data/slides.json',json.dumps(rows,ensure_ascii=False,indent=2))
# Use the accepted generated FULL COVER as homepage and share image.
shutil.copy2(R/'assets/illustrated/01.webp',R/'assets/cover.webp');shutil.copy2(R/'assets/illustrated/01.png',R/'assets/cover.png')
cover=Image.open(R/'assets/illustrated/01.png').convert('RGB');canvas=Image.new('RGB',(1200,630),'#faf7ef');im=ImageOps.contain(cover,(1200,630));canvas.paste(im,((1200-im.width)//2,(630-im.height)//2));canvas.save(R/'assets/social-preview.png')
doc=fitz.open();(R/'.build/pdf-jpg').mkdir(exist_ok=True,parents=True)
for s in rows:
 n=s['page'];p=R/f'.build/pdf-jpg/{n:02}.jpg';Image.open(R/f'assets/illustrated/{n:02}.png').convert('RGB').save(p,quality=94,subsampling=0,optimize=True)
 page=doc.new_page(width=1600,height=900);page.insert_image(page.rect,filename=str(p),keep_proportion=True);page.insert_text((15,15),'\n'.join([s['title']]+textwrap.wrap(s['body'],65)),fontname='china-t',fontsize=9,render_mode=3)
doc.set_metadata({'title':'電磁鐵與單極馬達｜36頁正式生圖簡報','author':'陳賢宗／黑熊老師','subject':'v1.1.0；36頁由Codex內建生圖逐頁繪製；教學示意，非學生實測'})
doc.save(R/'downloads/workshop-36.pdf',garbage=4,deflate=True);doc.close()
with zipfile.ZipFile(R/'downloads/slides-36.zip','w',zipfile.ZIP_STORED) as z:
 for s in rows:z.write(R/f'assets/illustrated/{s["page"]:02}.png',f'{s["page"]:02}.png')
 z.writestr('README.txt','電磁鐵與單極馬達 v1.1.0\n36張獨立完整PNG投影片，由Codex內建image_gen逐頁生成。內部模型版本未揭露。\nP01為正式研習封面；學習單、來源、講師備忘與網站同頁序。\n'.encode('utf8'))
sources=json.loads((R/'data/sources.json').read_text(encoding='utf8'));refs={s['id']:s for s in sources}
trans=['# 電磁鐵與單極馬達｜36頁文字稿與講師備忘','版本v1.1.0；2026-12-01。與網站、36頁生成圖及PDF同頁序。']
for s in rows:
 trans += [f'## P{s["page"]:02} {s["title"]}', '\n'.join('- '+x for x in s['copy']), '學習單：'+s['worksheet'],'### 講師備忘',s['notes'],'### 來源與界線']
 for k in s['sources']:
  t=refs[k];trans += [f'{k} [{t["title"]}]({t["url"]})｜{t["scope"]}']
write('downloads/transcripts.md','\n\n'.join(trans))
for name in ['downloads/prompts.md','downloads/teacher-toolkit.md','worksheet.html','js/workshop.js','docs/lesson-plan.md']:
 p=R/name;txt=p.read_text(encoding='utf8').replace('v1.0.0','v1.1.0').replace("version:'1.0.0'","version:'1.1.0'")
 if name=='js/workshop.js':
  txt=txt.replace("'data/'+x+'.json'","'data/'+x+'.json?v=1.1.0'").replace("fetch('data/quiz.json')","fetch('data/quiz.json?v=1.1.0')")
 write(name,txt)
index=(R/'index.html').read_text(encoding='utf8').replace('v1.0.0','v1.1.0')
index=index.replace('電磁鐵、銅線轉子式單極馬達及小火車材料的概念插畫','電磁鐵與單極馬達研習正式封面，含課程名稱、120分鐘教師研習與講師資訊').replace('先看現象，再找證據。<small>AI生成概念插畫；詳細接點以研習圖解為準。','36頁完整生圖簡報，從正式研習封面開始。<small>每頁由內建生圖工具繪製並經科學與文字核對。')
index=index.replace('36頁同頁序簡報 × A–F學習單 × 8組提示詞。','36頁完整生圖簡報（含正式研習封面）× A–F學習單 × 8組提示詞。').replace('36頁圖解簡報','36頁完整生圖簡報').replace('36張SVG＋PNG投影片','36張完整PNG投影片').replace('可縮放圖解與離線單頁','PNG獨立單頁，與播放器同頁序')
index=index.replace('圖解為自製教學示意','36頁投影片為內建生圖工具逐頁製作的教學示意')
shutil.copy2(R/'authoring/illustrated/actual-prompts.md',R/'downloads/image-generation-prompts.md')
archive='<a href="downloads/image-generation-prompts.md" download><small>IMAGE PROMPTS · v1.1.0</small><b>36頁生圖規格與提示詞</b><span>核定文字、科學關係與驗收項目 ↓</span></a><a href="downloads/workshop-36-svg-v1.pdf" download><small>ARCHIVE · v1.0.0</small><b>原SVG圖解版PDF</b><span>獨立保留，與新版頁碼相同 ↓</span></a><a href="downloads/slides-36-svg-v1.zip" download><small>ARCHIVE · v1.0.0</small><b>原SVG與PNG圖檔</b><span>舊版獨立封存，不混入新版播放 ↓</span></a>'
if 'IMAGE PROMPTS' not in index:index=index.replace('</div><details class="sources">',archive+'</div><details class="sources">')
index=re.sub(r'href="(downloads/(?:workshop-36.pdf|slides-36.zip|transcripts.md|prompts.md|teacher-toolkit.md))"',r'href="\1?v=1.1.0"',index)
index=index.replace('ARCHIVE · v1.1.0','ARCHIVE · v1.0.0')
write('index.html',index)
css=(R/'css/workshop.css').read_text(encoding='utf8');css=css if 'Full generated cover' in css else css+'\n/* Full generated cover and slides must remain uncropped. */\n.hero-art img{aspect-ratio:16/9;object-fit:contain}#slide-image{object-fit:contain}\n';write('css/workshop.css',css)
for p in ['project.config.json','package.json']:
 data=json.loads((R/p).read_text(encoding='utf8'));data['version']=version;write(p,json.dumps(data,ensure_ascii=False,indent=2)+'\n')
provenance='''# 36頁完整生圖簡報製作紀錄

版本v1.1.0，2026-12-01。P01–P36全部由Codex內建image_gen單頁獨立生成，P01為正式研習封面；不是把SVG轉PNG充作生圖。工具未揭露內部模型版本，不宣稱特定版本。原SVG版v1.0.0另行封存。

內容母稿data/slides.json；逐頁規格及完整提示詞authoring/illustrated/final-specs.json、authoring/illustrated/final-prompts.md。規格含教學目的、核定文字與數據、科學關係、視覺構圖、禁止新增內容、驗收項目。配套學習單、影片起點、CER規準與課程時間不變。

每張PNG保留於assets/illustrated，WebP為同一圖像的傳輸版本。逐頁生成、核對及修訂記於qa/illustrated；不合格舊候選留在製作工作區，不列入正式36頁。來源與講師備忘仍在文字配套，不將長講義縮成小字。
'''
write('docs/image-provenance.md',provenance)
if '## 1.1.0' not in (R/'CHANGELOG.md').read_text(encoding='utf8'):write('CHANGELOG.md','# Changelog\n\n## 1.1.0 — 2026-12-01\n\n依要求以內建生圖逐頁重製36張完整圖文投影片，含正式研習封面，更新播放器、PDF、圖片包與文字配套；原SVG版另行保留。\n\n'+(R/'CHANGELOG.md').read_text(encoding='utf8').replace('# Changelog','',1))
readme=(R/'README.md').read_text(encoding='utf8').replace('v1.0.0','v1.1.0').replace('36頁圖解簡報','36頁完整生圖簡報').replace('封面用內建image_gen，內部模型版本未揭露；36頁科學圖解採程式SVG，不宣稱36頁都是生成式生圖。','P01正式研習封面及其餘35頁均用內建image_gen逐頁獨立生成，內部模型版本未揭露；SVG舊版獨立保留。')
write('README.md',readme)
manifest={'version':version,'slides':36,'pdf_pages':36,'generation':'Codex built-in image_gen; internal model version not disclosed','pages':[json.loads((R/f'qa/illustrated/{s["page"]:02}.json').read_text(encoding='utf8')) for s in rows]}
write('qa/manifest.json',json.dumps(manifest,ensure_ascii=False,indent=2))
print('Published all36 reviewed generatedslides, fullcover, PDF, imageZIP, versions and archive links')
