from pathlib import Path
import json,hashlib,zipfile,fitz
R=Path(__file__).resolve().parents[1]
edit=(R/'authoring/illustrated/p17-final-edit.txt').read_text(encoding='utf8')
for name in ['final-specs.json','actual-specs.json']:
 p=R/'authoring/illustrated'/name;d=json.loads(p.read_text(encoding='utf8'));d[16]['final_generation_request']=edit;p.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
for name in ['final-prompts.md','actual-prompts.md']:
 p=R/'authoring/illustrated'/name;s=p.read_text(encoding='utf8')
 if '## P17最後追加核定修訂' not in s:s+='\n\n## P17最後追加核定修訂\n\n'+edit
 p.write_text(s,encoding='utf8')
(R/'downloads/image-generation-prompts.md').write_bytes((R/'authoring/illustrated/final-prompts.md').read_bytes())
revisions={1:'移除不必要小圖與備忘，補正式講師欄',2:'移除開路亮燈錯誤',5:'重繪四裝置，修正單極馬達接點',11:'單AA、空芯比較、鐵芯同軸',16:'局部受力正確，移除錯誤場線',17:'抽象原向反向標籤，非空間向量圖',18:'由一般線圈馬達改回單極馬達',19:'移除電池座，負端直觸磁鐵',21:'移除不存在的外部短路線',22:'移除電池座，同名極朝內',26:'移除對稱轉子轉矩誤示，改為帶電物受力',29:'修訂模型圖留白，避免預填答案',32:'直立單極馬達、缺少下端接點',33:'開路燈泡不發光',35:'交付機制圖留白，不預填答案',36:'移除微型錯誤電路與假影片畫面'}
(R/'qa/illustrated/revisions.json').write_text(json.dumps({'version':'1.1.0','date':'2026-12-01','tool':'Codex built-in image_gen','internal_model_version':'not disclosed','revisions':[{'page':n,'correction':v,'status':'corrected and reviewed'} for n,v in revisions.items()]},ensure_ascii=False,indent=2),encoding='utf8')
with zipfile.ZipFile(R/'downloads/slides-36.zip') as z:
 for n in range(1,37):assert z.read(f'{n:02}.png')==(R/f'assets/illustrated/{n:02}.png').read_bytes()
doc=fitz.open(R/'downloads/workshop-36.pdf');doc[16].get_pixmap(matrix=fitz.Matrix(.8,.8)).save(R/'.build/pdf-v11-p17.png')
p=R/'docs/test-report.md';old=p.read_text(encoding='utf8')
if '## v1.1.0新版驗收' not in old:
 p.write_text('# 驗收與測試紀錄\n\n## v1.1.0新版驗收 · 2026-12-01\n\n36頁均為內建image_gen獨立生成，含P01正式封面，逐頁目視核對並修訂；詳見qa/illustrated與docs/image-provenance.md。未揭露內部模型版本。\n\n自動檢核：36圖/頁序/雜湊、36頁PDF、ZIP中36張PNG逐位元對照、6學習單23欄、8提示詞、12檢核題、來源及站內連結通過。npm run build通過。\n\nChrome實測：封面全畫面、P16跳轉、Escape退出並保留頁碼、End跳到P36、36縮圖；手機直向及橫向完整等比例顯示。測試瀏覽器有縮放，實際CSS寬度312/675/656px，無水平溢出；平板尺寸切換保留P36。原生Fullscreen請求在此控制環境被拒，填滿視窗備援正常，未聲稱此次通過原生Fullscreen。鍵盤在數字欄位內優先編輯，不攔截左右鍵。\n\n本次未做實體手機觸控、iOS原生全螢幕或實體馬達/電磁鐵實驗。以下v1.0.0是前版歷史紀錄，不能當作新版新增測試。\n\n## v1.0.0歷史紀錄\n\n'+old.removeprefix('# 驗收與測試紀錄').lstrip(),encoding='utf8')
print('Final prompt, revision log, PNG ZIP byte matching, PDF render and test report recorded')
