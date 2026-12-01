# 電磁鐵與單極馬達：從動手實作到科學探究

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
