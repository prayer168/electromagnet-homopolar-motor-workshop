from pathlib import Path
import json,zipfile,fitz,textwrap,hashlib
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parents[1];rows=json.loads((R/'data/slides.json').read_text(encoding='utf8'));sources=json.loads((R/'data/sources.json').read_text(encoding='utf8'));refs={s['id']:s for s in sources}
doc=fitz.open()
for s in rows:
 p=R/f'assets/slides/{s["page"]:02}.png';page=doc.new_page(width=1600,height=900);page.insert_image(page.rect,filename=str(p));page.insert_text((15,15),'\n'.join([s['title']]+textwrap.wrap(s['body'],65)),fontname='china-t',fontsize=9,render_mode=3)
doc.set_metadata({'title':'電磁鐵與單極馬達｜36頁研習簡報','author':'陳賢宗／黑熊老師','subject':'v1.0.0；教學示意，非學生實測'})
doc.save(R/'downloads/workshop-36.pdf',garbage=4,deflate=True);doc.close()
with zipfile.ZipFile(R/'downloads/slides-36.zip','w',zipfile.ZIP_DEFLATED) as z:
 for s in rows:
  for ext in ['svg','png']:
   p=R/f'assets/slides/{s["page"]:02}.{ext}';z.write(p,p.name)
 z.writestr('README.txt','電磁鐵與單極馬達 v1.0.0\nP01–P36；SVG可縮放，PNG離線播放。科學圖解為自製教學示意，不含實測資料。\n'.encode('utf8'))
trans=['# 電磁鐵與單極馬達｜36頁文字稿與講師備忘','版本v1.0.0；2026-12-01。頁序與網站、PDF、SVG及PNG相同。']
for s in rows:
 trans += [f'## P{s["page"]:02} {s["title"]}', '\n'.join('- '+x for x in s['copy']), '學習單：'+s['worksheet'],'### 講師備忘',s['notes'],'### 來源與界線']
 for k in s['sources']:
  t=refs[k];trans += [f'{k} [{t["title"]}]({t["url"]})｜{t["scope"]}']
(R/'downloads/transcripts.md').write_text('\n\n'.join(trans),encoding='utf8')
prompts=json.loads((R/'data/prompts.json').read_text(encoding='utf8'))
(R/'downloads/prompts.md').write_text('# 電磁探究教師提示詞\n\nv1.0.0 · 2026-12-01\n\n'+'\n\n'.join('## '+p['id']+' '+p['title']+'\n\n對應P'+','.join(map(str,p['pages']))+'\n\n```text\n'+p['text']+'\n```' for p in prompts),encoding='utf8')
toolkit='''# 電磁鐵與單極馬達｜教師工具包

v1.0.0 · 2026-12-01 · P01–P36

## 研習目標與架構

對象：國小高年級自然科教師。先備：電池正負端、閉合電路、磁鐵兩極。120分鐘安排：開場與安全10、電磁鐵25、單極馬達30、兩影片比較20、CER與教學25、評量與離場10，合計120分鐘。

原網站採靜態HTML/CSS/JS、JSON內容、簡報播放器、本機儲存學習單、提示詞與下載。本版沿用學習路線，改成動態讀取36頁及獨立儲存命名，沒有混入舊版80頁及保冰資料。授課主線為電磁鐵與單極馬達；小火車及靜電馬達用影片、模型和紙筆比較，不在兩小時內增加高壓設備製作或長線圈繞製。

## 備料與安全（P04、07、14、18、25）

每組：一顆1.5 V AA乾電池及電池盒／可立即斷開的接點、按壓式開關、絕緣導線、同一個預繞線圈、可抽出的鐵芯、同規格迴紋針、非金屬操作盤、記錄紙。馬達另備成人管理的導電鍍層圓盤釹磁鐵、預整形裸銅線、塑膠夾具。線圈匝數、線徑、鐵芯尺寸由教師依現有材料先實體試作確定並記錄，不聲稱一組尺寸適用所有材料。

強磁鐵有夾傷、破裂、吞食風險；離開幼兒、寵物及植入式醫療裝置。成人分發並清點，不讓磁鐵互撞。單顆AA乾電池依然可能產生很大電流；通電數秒即斷開，發熱、異味、破損或卡住立即停止。數秒不是通用安全保證，不在通電中摸金屬試溫。先斷電再整形、拆裝與排錯。不用鋰電池、市電或串聯電池加壓。

電磁鐵漆包線僅端點去漆，各匝保持絕緣；小火車軌道則需裸銅線導通，兩者不得混用。靜電影片僅觀看、模型比較與紙筆分析；不安排人體放電、高壓電源、萊頓瓶或儲能電容製作。

## 電磁鐵公平比較（P09–13，學習單B）

問題：同一線圈在本程序下，有／無鐵芯時吸起相同迴紋針的表現是否不同？固定線圈、電池、接通程序、拾取高度、物件大小材質及判定方式。交替條件，至少各3次。教師依試作訂最短可用接通時間與休息間隔；若發熱即停，不為完成表格延長通電。記錄電池使用順序、剩磁、失敗及未完成。觀察0個寫0；未接通不冒充0。迴紋針數只是操作性指標，不能等同磁場特斯拉值。若改比較匝數，必須說明線長、電阻與電流可能一起改變。

## 單極馬達（P14–19，學習單C）

版本採「固定電池／磁鐵、銅線轉子」。閉合路徑：正端—銅線頂端A—銅線—底端B—導電磁鐵—負端。支點平衡且接點輕觸；過緊可能摩擦卡住。不轉不能單憑現象判定無電流。先斷電，再檢查A、B、磁鐵導電表面與幾何。比較方向時固定俯視視角與接點，只反轉電流或磁場。兩者同反轉，局部力方向預期不變。若換電池造成支點改變，需恢復等效幾何後才可比較。

## 兩支使用者指定影片（P20–28，學習單D、E）

影片一：TVBS《電池線圈磁鐵作用，小火車靠磁場前進》。記實際觀察時間，畫兩接點間的電流段。磁鐵既提供永久磁場，也作導電接點；線圈磁場由電流產生。是接觸式電磁驅動，不是磁浮，不是永動機。示例磁極配置S-N｜電池｜N-S，兩內側同名N；整組亦可反轉。不能把「同極朝內」誤寫成所有N都朝右。教師備好可移出電池的短軌道才做延伸，不以長時間環形運轉當展示。

影片二：胡子Huzi《靜電居然也能驅動馬達？自己做個靜電產生器挑戰富蘭克林馬達吧！》，保留3:39起點。已核對標題、作者、說明與上架日，字幕未能匯出；沒有提供未核實逐字稿或聲稱全片科學逐段通過。觀看時找出可見電荷來源、電極及轉子，未知接點寫未知。Smithsonian模型說明吸引、電荷轉移、排斥循環；不把館藏模型當影片自製裝置的完全同構圖。

流程建議：2分看影片一、3分記錄與對話、3分看影片二指定起點、5分填E、5分三裝置比較、2分收斂問題，合計20分。時間是研習安排，非影片原章節時間。

## CER規準（P30–31，學習單F）

四向度各0–2分，總分8分；以下為自編形成性規準。

|向度|0分|1分|2分|
|---|---|---|---|
|主張|未回應問題或概念錯誤|有回應但未限定條件|回應問題且限定裝置、條件|
|證據|缺證據或冒造數據|有觀察但缺條件、重複或可追溯性|引用可追溯原始觀察，保留異常與重複紀錄|
|推理|機制錯誤或無連結|提到概念但未連結證據|以正確電路、磁場或電場機制解釋證據支持主張|
|限制|宣稱過度或無限制|籠統說有誤差|具體替代解釋或限制，提出能檢驗的改進|

先用同一匿名草稿共評，核對得分依據，再分別評閱。若資料只有影片，需明示不是自己實測。沒有預填的虛構學生答案。

## 情境評量答案（P32）

情境：銅線碰正端但沒碰磁鐵。1.指出B接點缺失、電路不閉合，2分。2.完整描述或畫出正端→銅線→磁鐵→負端，2分。3.說明低阻電路可能發熱且需先斷電再調整，2分。合計6分；這是另一項任務，不與CER8分混加。答「加電池」不給修復處置分。網站12題選擇題答案與解析另附於下。

## 40分鐘課程轉化（P34）

預測5、裝置與安全8、只改一項重複觀察12、CER與追問10、修訂收拾5，合計40分鐘。只選一種裝置，不把整個研習塞入一節課。成功轉動與否不是唯一評量，真實紀錄、排錯與修訂亦是學習證據。

## AI協作界線（P33）

只提供去識別化觀察、條件與問題。要求AI辨認變因混淆、未知與過度推論，不讓AI補造數據、影片時間、學生作品或逐字稿。來源需核對支持範圍，接線與受力需教師查核。本站概念互動不計算真實轉速、電流或磁場，不輸出假測量。
'''
q=json.loads((R/'data/quiz.json').read_text(encoding='utf8'))['questions'];toolkit+='\n## 網站形成性檢核答案\n\n'+'\n\n'.join(f'{i}. {x["stem"]}\n\n答案：{x["options"][x["answer"]]}。{x["explanation"]}（P{x["page"]}）' for i,x in enumerate(q,1))
(R/'downloads/teacher-toolkit.md').write_text(toolkit,encoding='utf8')
(R/'docs/references.md').write_text('# 科學來源與使用界線\n\n查核2026-12-01；影片連結與嵌入，不下載重製；所有圖解為自製示意。\n\n'+'\n\n'.join(f'## {s["id"]} {s["title"]}\n\n{s["publisher"]}｜[{s["title"]}]({s["url"]})\n\n{s["scope"]}\n\n{s["use"]}' for s in sources),encoding='utf8')
# Publish only a portable provenance statement, never private filesystem paths.
(R/'docs/image-provenance.md').write_text('''# 視覺製作紀錄

封面使用Codex內建image_gen工具生成；工具未揭露內部模型版本，不宣稱特定版本。目的為材料概念插畫，非接線操作圖。提示詞規格：16:9暖白、深藍、青綠與琥珀色科學編輯插畫；分區展示絕緣線圈電磁鐵、銅線轉子式馬達及電磁小火車材料；無人物、文字、數據、火花或實驗結果；斷開陳列，具體接點以自製SVG為準。

36張正式投影片及36張配套圖解為程式繪製SVG，再轉為PNG供PDF及離線使用；不是36張生成式圖片。繁體文字來自核定內容母稿data/slides.json；不讓生圖模型補寫數據、箭頭或學生答案。封面與社群圖的中文標題另以程式排版。
''',encoding='utf8')
receipt={'version':'1.0.0','slides':36,'pdf_pages':len(fitz.open(R/'downloads/workshop-36.pdf')),'files':{s['image']:hashlib.sha256((R/s['image']).read_bytes()).hexdigest() for s in rows}}
(R/'qa/manifest.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2),encoding='utf8')
print('Packaged PDF36, image ZIP72, teacher toolkit, prompts and transcripts')
