from pathlib import Path
import argparse,shutil,json,hashlib
from PIL import Image
p=argparse.ArgumentParser();p.add_argument('--page',type=int,required=True);p.add_argument('--source',required=True);args=p.parse_args();assert 1<=args.page<=36
R=Path(__file__).resolve().parents[1];src=Path(args.source).resolve();assert src.is_file() and 'generated_images' in src.parts and src.suffix=='.png'
out=R/f'assets/illustrated/{args.page:02}.png'
hist=R/'.build/illustrated-history';hist.mkdir(parents=True,exist_ok=True)
if out.exists():shutil.copy2(out,hist/f'{args.page:02}-{hashlib.sha256(out.read_bytes()).hexdigest()[:10]}.png')
shutil.copy2(src,out);im=Image.open(out);im.convert('RGB').save(out.with_suffix('.webp'),quality=93,method=6)
receipt=dict(page=args.page,status='generated-awaiting-review',tool='Codex built-in image_gen',internal_model_version='not disclosed',size=list(im.size),sha256=hashlib.sha256(out.read_bytes()).hexdigest(),file=f'assets/illustrated/{args.page:02}.png')
(R/f'qa/illustrated/{args.page:02}.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps({'page':args.page,'saved':receipt['file'],'size':receipt['size']}))
