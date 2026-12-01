from pathlib import Path
import json
R=Path(__file__).resolve().parents[1]
p=R/'index.html';s=p.read_text(encoding='utf8').replace('ARCHIVE · v1.1.0','ARCHIVE · v1.0.0');p.write_text(s,encoding='utf8')
p=R/'authoring/publish-illustrated.py';s=p.read_text(encoding='utf8');s=s.replace("write('index.html',index)","index=index.replace('ARCHIVE · v1.1.0','ARCHIVE · v1.0.0')\nwrite('index.html',index)");p.write_text(s,encoding='utf8')
p=R/'qa/deployment.json';old=json.loads(p.read_text(encoding='utf8'));(R/'qa/deployment-svg-v1.json').write_text(json.dumps(old,ensure_ascii=False,indent=2),encoding='utf8')
d={'version':'1.1.0','verified_date':'2026-12-01','content_commit':'e83f9f0dee2faa6fe48c6196c2095892a6199e96','workshop_url':'https://prayer168.github.io/electromagnet-homopolar-motor-workshop/','workshop_pages_run':46584321759,'workshop_deployment':'success','live_slide_content_matches':36,'live_pdf_zip_social_image_hashes_match':True,'generated_slides_reviewed':36,'cover':'P01 formal workshop cover','internal_model_version':'not disclosed','drive_sync_tracked_files':365,'portal_entry':'existing teaching-applications entry retained; same workshop URL','browser_test':'local Chrome responsive/player passed; live v1.1.0 and illustrated/17.webp verified; live browser automation interrupted before completing playback retest','physical_device_and_hardware_tests':'not performed; see docs/test-report.md'}
p.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
p=R/'docs/test-report.md';s=p.read_text(encoding='utf8');s=s.replace('## v1.0.0歷史紀錄','正式部署e83f9f0，GitHub Pages run 46584321759成功。verify-live.py核對線上36張WebP、PDF、PNG圖片包、社群封面、配套文字與JS均吻合。正式網站瀏覽器顯示v1.1.0與P17新版圖像；正式站播放重測遇瀏覽器控制連線中斷，未列為通過。原本教學應用入口保留同網址。\n\n## v1.0.0歷史紀錄',1);p.write_text(s,encoding='utf8')
print('Recorded production verification; corrected archive version badges')
