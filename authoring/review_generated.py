from pathlib import Path
import argparse,json,hashlib
p=argparse.ArgumentParser();p.add_argument('--pages',required=True);p.add_argument('--note',required=True);a=p.parse_args();R=Path(__file__).resolve().parents[1]
for n in map(int,a.pages.split(',')):
 q=R/f'qa/illustrated/{n:02}.json';d=json.loads(q.read_text(encoding='utf8'));assert d['sha256']==hashlib.sha256((R/d['file']).read_bytes()).hexdigest()
 d.update(status='reviewed',review_date='2026-12-01',review_method='逐頁目視核對核定文字、單位、材料接點、方向、資料與頁碼',review_note=a.note)
 q.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
print('Reviewed pages '+a.pages)
