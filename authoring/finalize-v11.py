from pathlib import Path
import json,re
R=Path(__file__).resolve().parents[1]
p=R/'authoring/publish-illustrated.py';s=p.read_text(encoding='utf8')
s=s.replace("css+='", "css=css if 'Full generated cover' in css else css+'")
s=s.replace("write('CHANGELOG.md',", "if '## 1.1.0' not in (R/'CHANGELOG.md').read_text(encoding='utf8'):write('CHANGELOG.md',")
s=s.replace(".replace('workshop.css?v=1','workshop.css?v=1.1.0').replace('workshop.js?v=1','workshop.js?v=1.1.0')","")
s=s.replace('authoring/illustrated/specs.json、authoring/illustrated/prompts.md','authoring/illustrated/final-specs.json、authoring/illustrated/final-prompts.md')
p.write_text(s,encoding='utf8')
p=R/'README.md';s=p.read_text(encoding='utf8').replace('SVG/PNG單頁圖','36張PNG單頁圖與舊SVG封存版').replace('自製SVG與互動均為教學示意','生成投影片、舊SVG與互動均為教學示意')
s=s.replace('authoring/content.py維護教學母稿，draw.py產生可縮放圖解，render.mjs渲染PNG，package.py建立同頁序PDF及配套文字。','v1.1.0使用authoring/illustrated/final-specs.json與final-prompts.md，內建生圖後由save_generated.py保存，review_generated.py登記核對，再由publish-illustrated.py打包。content.py、draw.py、render.mjs、package.py為舊SVG版工作流，請勿用來覆寫新版母稿與圖檔。')
p.write_text(s,encoding='utf8')
p=R/'package-lock.json';d=json.loads(p.read_text());d['version']='1.1.0';d['packages']['']['version']='1.1.0';p.write_text(json.dumps(d,indent=2)+'\n')
p=R/'slides.html';s=p.read_text(encoding='utf8').replace("fetch('data/slides.json')","fetch('data/slides.json?v=1.1.0')");p.write_text(s,encoding='utf8')
