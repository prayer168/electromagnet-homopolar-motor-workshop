from pathlib import Path
import json
R=Path(__file__).resolve().parents[1]
def write(p,s):(R/p).write_text(s,encoding='utf-8')
p=json.loads((R/'package.json').read_text(encoding='utf-8'));p.update(name='electromagnet-homopolar-motor-workshop',version='1.0.0',private=True,type='module');p['scripts']['build']='node authoring/build.mjs';p['scripts']['dev']='python -m http.server 8942 --bind 127.0.0.1';p['scripts']['preview']='python -m http.server 8943 --bind 127.0.0.1 --directory dist';write('package.json',json.dumps(p,indent=2)+'\n')
write('README.md','''# 電磁鐵與單極馬達：從動手實作到科學探究

黑熊老師120分鐘教師研習，對象為國小高年級自然科教師。v1.0.0，2026-12-01。

[正式網站](https://prayer168.github.io/electromagnet-homopolar-motor-workshop/)

包含36頁圖解簡報、同頁序PDF、SVG/PNG單頁圖、A–F六份學習單、23個本機保存欄位、8組可複製提示詞、12題形成性檢核、電路與受力方向定性互動。

## 研習目標

- 辨認電磁鐵、單極馬達、小火車與靜電馬達的裝置、電路、能量來源與作用。
- 設計只改一項、保留重複與失敗紀錄的公平比較。
- 用CER與限制連結科學機制及可追溯證據。
- 轉化為40分鐘課堂任務與形成性評量。

## 影片整合

TVBS電磁小火車對應P20–24、學習單D、提示詞P4；胡子Huzi富蘭克林靜電馬達保留3:39起點，對應P25–28、學習單E、提示詞P5。影片僅原站連結及按需嵌入，不重製。第二支字幕未能匯出，不宣稱全片逐字查證。

## 科學與安全界線

無捏造實測、學生作品或影片逐字稿。自製SVG與互動均為教學示意，不量測或預測實際轉速、電流或磁場。單顆AA乾電池仍可能發熱，教師須先實體試作、短暫通電並隨時斷電；靜電裝置只作影片及模型比較，不提供高壓製作或人體放電活動。

## 開發與建置

以HTTP開啟，不直接雙擊HTML：`python -m http.server 8942 --bind 127.0.0.1`。`npm run build`將靜態網站完整複製到dist。原始網站不需node_modules或外部API即可執行；字型離線時使用系統中文字型，影片仍需網路。

內容母稿：data/slides.json；學習單：data/workbook.json；提示詞：data/prompts.json；來源：data/sources.json。authoring/content.py維護教學母稿，draw.py產生可縮放圖解，render.mjs渲染PNG，package.py建立同頁序PDF及配套文字。所有修改後須重做對應內容及圖像驗收。

詳見docs/references.md、docs/test-report.md與downloads/teacher-toolkit.md。封面用內建image_gen，內部模型版本未揭露；36頁科學圖解採程式SVG，不宣稱36頁都是生成式生圖。學習單僅保存在本機，換裝置前請匯出JSON備份。
''')
write('CHANGELOG.md','# Changelog\n\n## 1.0.0 — 2026-12-01\n\n建立獨立120分鐘教師研習站：36頁圖解、RWD播放器、兩支指定影片探究、六份學習單、八組提示詞、12題檢核與教師工具包。\n')
write('docs/design-spec.md','''# 網站架構與視覺規格

原網站研究基準：ai-teacher-workflow-workshop，main提交3663f4d，已fetch比對。保留簡報教室、學習單、互動練習、提示詞與下載學習路線，另建獨立專案。沒有更動原研習站。

資訊架構：首頁與120分鐘路線／36頁簡報教室／閉合電路與局部受力互動／兩影片工作站／A–F學習單／12題判斷／提示詞工作台／下載與來源。

暖白#faf7ef、深藍#17374b、青綠#087e83、琥珀#be6e2d。科學圖文分區，文字與資料以母稿為準；投影片1600×900，等比例完整呈現。圖解使用SVG，PNG/PDF同頁序。無學生實測曲線或虛構答案。

可及性：鍵盤焦點、44px以上觸控範圍、具名按鈕、可搜尋文字稿、來源支持界線、減少動態偏好。本機學習單專屬命名，不與舊站互相覆蓋。影片按需載入並提供外連備援。

|目標|互動／視覺|學習任務|成功證據|
|---|---|---|---|
|閉合電路|接點A/B切換|預測斷路與卡住的差異|畫出正端到負端路徑|
|受力方向|反轉I、B|先預測，再比較四組條件|正確辨識只反轉一項與兩項|
|公平比較|同一線圈有／無鐵芯|固定條件、重複3次|保留原始與異常紀錄|
|跨機制比較|影片小火車與靜電馬達|記觀察時間，辨識已知未知|不以外形替代機制|
|證據論述|CER與8分規準|修訂主張與限制|引用可追溯證據並連結概念|
''')
write('docs/lesson-plan.md',(R/'downloads/teacher-toolkit.md').read_text(encoding='utf-8'))
write('docs/facebook-post.md','''# 網站介紹文字（未發布）

電磁鐵與單極馬達，怎麼從「做成功」走向「說清楚」？黑熊老師120分鐘教師研習，以36頁圖解、兩支影片、可保存學習單與CER，讓老師帶回一套能實作、能比較、能評量的探究課。

https://prayer168.github.io/electromagnet-homopolar-motor-workshop/
''')
write('data/curriculum.json',json.dumps({'subject':'自然科學','level':'國小高年級教師研習','alignment':'本版以電路、電流磁效應、觀察推論、控制變因、證據與論證作課堂轉化。未宣稱特定課綱代碼逐條對照。','assessment':['閉合電路讀圖','公平比較設計','影片觀察與推論','CER四向度8分','接點診斷6分']},ensure_ascii=False,indent=2))
content=json.loads((R/'data/content.json').read_text(encoding='utf8'));write('data/content.json',json.dumps(content if 'sections' in content else {'sections':content},ensure_ascii=False,indent=2))
for f in ['js/app.js','js/navigation.js','js/interactions.js','js/progress.js','js/quiz.js']:write(f,'// 舊scaffold相容入口；正式網站統一由js/workshop.js啟動。\n')
for f in ['css/style.css','css/animation.css','css/responsive.css']:write(f,'/* 舊scaffold相容檔；正式樣式由workshop.css維護。 */\n')
ignore=(R/'.gitignore').read_text(encoding='utf8')
for entry in ['.build/','__pycache__/']:
 if entry not in ignore.splitlines():ignore+='\n'+entry+'\n'
write('.gitignore',ignore)
print('Updated documentation, static build and scaffold compatibility files')
