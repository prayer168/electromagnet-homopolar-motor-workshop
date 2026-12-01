from pathlib import Path
import json,html,textwrap
R=Path(__file__).resolve().parents[1]; rows=json.loads((R/'data/slides.json').read_text(encoding='utf-8'))
N='#17374b';T='#087e83';A='#be6e2d';M='#536978';BG='#faf7ef';L='#d8e3df'
def text(x,y,s,size=27,fill=N,weight=500):
 if s=='−':return f'<path d="M{x},{y-size*.3} h{size*.6}" stroke="{fill}" stroke-width="3"/>'
 return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}">{html.escape(s)}</text>'
def line(x,y,a,b,c=N,w=4,dash=''):
 return f'<path d="M{x},{y} L{a},{b}" fill="none" stroke="{c}" stroke-width="{w}" '+(f'stroke-dasharray="{dash}"' if dash else '')+'/>'
def rect(x,y,w,h,c='#fff',stroke=L,r=12):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" stroke="{stroke}" stroke-width="2"/>'
def circle(x,y,r,c='#fff',stroke=N):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{stroke}" stroke-width="3"/>'
def arrow(x,y,a,b,c=T):
 import math
 ang=math.atan2(b-y,a-x); p1=(a-15*math.cos(ang-.45),b-15*math.sin(ang-.45));p2=(a-15*math.cos(ang+.45),b-15*math.sin(ang+.45))
 return line(x,y,a,b,c,5)+f'<path d="M{p1[0]},{p1[1]} L{a},{b} L{p2[0]},{p2[1]}" fill="none" stroke="{c}" stroke-width="5"/>'
def battery(x,y,vertical=False):
 if vertical:return rect(x,y,105,210,'#edf1ef',N)+rect(x+33,y-10,39,12,N,N,2)+text(x+44,y+38,'+',28)+text(x+44,y+185,'−',28)+text(x+20,y+110,'AA',26)+text(x+13,y+144,'1.5 V',22)
 return rect(x,y,210,85,'#edf1ef',N)+rect(x+210,y+25,12,35,N,N,2)+text(x+12,y+52,'−',30)+text(x+168,y+52,'+',30)+text(x+60,y+53,'1.5 V',24)
def coil(x,y,n=13,w=290):
 s=''
 for i in range(n):s+=f'<ellipse cx="{x+i*w/(n-1)}" cy="{y}" rx="15" ry="54" fill="none" stroke="{A}" stroke-width="6"/>'
 return s
def magnet(x,y,flip=False):
 return rect(x,y,70,45,'#e7edea',N,3)+rect(x,y,35,45,'#f4d4c0','#f4d4c0',2)+text(x+7,y+31,'S' if flip else 'N',24)+text(x+43,y+31,'N' if flip else 'S',24)
def motor(x=180,y=250):
 s=battery(x,y,True)+rect(x-10,y+210,125,38,'#b9c8c8',N,5)
 s+=f'<path d="M{x+52},{y-10} C{x+22},{y-42} {x-70},{y+38} {x-65},{y+105} L{x-45},{y+225} L{x-10},{y+225}" fill="none" stroke="{A}" stroke-width="8"/>'
 s+=circle(x+52,y-10,7,T,T)+circle(x-10,y+225,7,T,T)
 return s
def diagram(kind):
 # All elements inside a 680×500 viewBox. Text outside apparatus boundaries.
 s=''
 if kind in ['cover','motor','contacts','protocol']:
  s=motor(290,155)+text(115,80,'銅線轉子式單極馬達',30,N,700)
  s+=line(342,145,480,125,T,2)+text(485,130,'接點 A',23,T)
  s+=line(280,380,470,380,T,2)+text(480,389,'接點 B',23,T)
  s+=text(135,455,'正端 → 銅線 → 磁鐵 → 負端',25)
 elif kind in ['electromagnet','circuit','polarity']:
  s=rect(160,185,360,30,'#b3c2c8',N,4)+coil(195,200,12,285)
  s+=battery(205,360)+line(180,200,100,200,A,5)+line(100,200,100,400,A,5)+line(100,400,205,400,A,5)+line(500,200,570,200,A,5)+line(570,200,570,400,A,5)+line(570,400,475,400,A,5)+line(445,400,427,400,A,5)+line(445,400,470,376,A,5)
  s+=text(190,90,'絕緣線圈',30)+text(220,125,'各匝不短路；兩端去漆',23,M)+text(490,455,'斷電狀態',23,T)
  if kind=='polarity':s+=circle(90,100,33)+arrow(90,125,90,75,A)+text(35,158,'指南針',21)+text(170,290,'交換接線，比較偏轉；先量無電基準',23)
  elif kind=='circuit':s+=text(120,290,'開關未閉合，無持續電流',24)
  else:
   for x,y in [(180,290),(240,315),(300,285)]:s+=f'<rect x="{x}" y="{y}" width="38" height="14" rx="7" transform="rotate(-20 {x} {y})" fill="none" stroke="{M}" stroke-width="3"/>'
   s+=text(380,300,'相同迴紋針',23)
 elif kind in ['train','trainpoles','video1','traininquiry']:
  s+=text(95,70,'電磁小火車｜側面投影示意',28,N,700)
  s+='<g opacity="0.38">'+coil(80,256,23,520)+'</g>'
  s+=battery(235,215)+magnet(165,235,True)+magnet(445,235,False)
  s+=line(190,335,485,335,T,8)+text(190,380,'兩磁鐵接點之間通電',26,T)
  s+=text(80,440,'裸銅線圈要接觸磁鐵導電表面',25)
  if kind=='trainpoles':s+=text(195,125,'N → 電池 ← N',30,A)+text(180,170,'兩內側同名極，兩外側同名極',24)
  else:s+=text(100,145,'線圈軌道固定；電池與磁鐵移動',25,M)
 elif kind=='force':
  for x in [150,260,370,480,590]:
   for y in [150,250,350]:s+=circle(x,y,9,'#fff',T)+circle(x,y,2,T,T)
  s+=arrow(130,250,540,250,A)+text(545,245,'I',32,A)+arrow(360,250,360,415,N)+text(380,410,'F',32)
  s+=text(110,80,'局部直導線：B 出紙面 ⊙',29,T)+text(95,475,'不直接指定整台馬達的順／逆時針',25)
 elif kind=='cycle':
  s+=text(45,65,'富蘭克林模型：電荷轉移循環',28,N,700)
  for i,(label,mark) in enumerate([('異號吸引','-'),('電荷轉移','+'),('同號排斥','+')]):
   x=110+i*220;s+=circle(x,210,48,'#e3eeea',T)+text(x-13,223,mark,36,T)+text(x-70,315,label,25)
   if i<2:s+=arrow(x+65,210,x+145,210,A)
  s+=text(60,405,'轉移後電荷改變，後續作用跟著改變',24)+text(60,455,'概念模型，不是影片逐格重現',22,M)
 elif kind in ['static','video2']:
  s+=text(85,65,'靜電作用｜概念示意',30,N,700)
  s+=circle(160,220,65,'#f4d4c0',A)+text(142,232,'+',40,A)+circle(510,220,65,'#d5eeea',T)+text(492,232,'−',40,T)
  s+=circle(335,220,30,'#f4d4c0',A)+text(322,230,'+',30,A)+arrow(380,220,422,220,T)+text(260,318,'同號互斥，異號互吸',28)
  s+=text(90,400,'需持續的能量與電荷轉移過程',25)+text(90,445,'非影片逐格重現；不提供高壓接線',22,M)
 elif kind in ['compare','matrix']:
  for i,(a,b,c) in enumerate([('單極馬達','電流 × 磁場','旋轉'),('電磁小火車','局部線圈 × 磁鐵','平移'),('靜電馬達','電荷 × 電場','旋轉')]):
   y=80+i*130;s+=text(35,y,a,28,N,700)+arrow(50,y+40,200,y+40,T)+text(235,y+48,b,26)+text(520,y+48,c,25,A)
 elif kind in ['table','truth','rubric','assessment']:
  if kind=='table': headers=['條件','1次','2次','3次']; data=[['無鐵芯','實測','實測','實測'],['有鐵芯','實測','實測','實測']]
  elif kind=='truth':headers=['改變','方向預期'];data=[['只反轉電流','相反'],['只反轉磁場','相反'],['兩者都反轉','相同']]
  elif kind=='rubric':headers=['向度','0分','1分','2分'];data=[[a,'缺漏','部分','完整'] for a in ['主張','證據','推理','限制']]
  else:headers=['得分證據','配分'];data=[['指出B接點缺失','2分'],['完整閉合迴路','2分'],['發熱與斷電理由','2分']]
  widths=[280]+[105]*(len(headers)-1) if len(headers)==4 else [390,180]
  for rowi,row in enumerate([headers]+data):
   x=30;y=65+rowi*72
   for j,item in enumerate(row):s+=rect(x,y,widths[j],68,'#e3eeea' if rowi==0 else '#fff',L,3)+text(x+14,y+43,item,24);x+=widths[j]
  s+=text(35,465,'觀察視角、幾何與其他條件要一致' if kind=='truth' else '自編研習表格；不含虛構實測結果',23,M)
 elif kind in ['timeline','lesson']:
  vals=[10,25,30,20,25,10] if kind=='timeline' else [5,8,12,10,5];labs=['開場','電磁鐵','單極馬達','影片','CER','離場'] if kind=='timeline' else ['預測','裝置','觀察','CER','收拾'];tot=sum(vals)
  s+=text(55,85,f'總計 {tot} 分鐘',42,N,700);x=45
  for i,(v,l) in enumerate(zip(vals,labs)):
   w=v/tot*580;s+=rect(x,150,w,120,T if i%2==0 else A,'none',0)+text(x+8,218,str(v),24,'white');x+=w
  for i,(v,l) in enumerate(zip(vals,labs)):s+=text(55+(i%3)*205,340+(i//3)*62,f'{l} {v}分',25)
 elif kind in ['fair','variables']:
  s+=text(80,70,'同一線圈，只改是否放入鐵芯',28,N,700)
  s+=coil(140,180,9,370)+text(130,280,'A 無鐵芯',30,T)+rect(120,345,410,20,'#b3c2c8',N,4)+coil(140,355,9,370)+text(130,460,'B 有鐵芯',30,A)
 elif kind in ['cer','poe','observe','boundary']:
  labels={'cer':['C｜主張：在＿＿條件下','E｜證據：第＿＿次觀察','R｜推理：因為＿＿機制'],'poe':['P｜預測：我認為＿＿','O｜觀察：我記錄＿＿','E｜解釋：我修改＿＿'],'observe':['看見｜時間＋條件＋現象','推論｜可能原因，不當事實','驗證｜一次改一項再比較'],'boundary':['資料支持｜這次條件內的解釋','尚未知｜未量測與未控制因素','下一步｜可排除替代解釋的測試']}[kind]
  for i,a in enumerate(labels):s+=rect(40,55+i*140,580,110,'#fff',L,4)+rect(40,55+i*140,9,110,[T,A,N][i],'none',0)+text(70,120+i*140,a,28)
 else:
  mapping={'goals':['辨認裝置','設計比較','證據解釋','教學評量'],'safety':['檢查材料','短暫接通','立即斷電','清點磁鐵'],'steps':['斷電裝配','短暫拾取','記錄斷電','交替重複'],'diagnose':['接點是否導通？','轉子是否卡住？','磁鐵表面導電？','發熱立即斷電'],'ai':['原始紀錄','查核與追問','教師修訂','回到課堂'],'exit':['機制圖','變因表','CER草稿','安全與評量'],'resources':['簡報與備忘','A–F學習單','提示詞','來源與紀錄']}
  labels=mapping.get(kind,['觀察','預測','檢驗','修訂'])
  for i,a in enumerate(labels):
   x=55+(i%2)*315;y=100+(i//2)*210;s+=circle(x+35,y,30,'#e3eeea',T)+text(x+25,y+10,str(i+1),28,T)+text(x-5,y+75,a,26)
   if i in [0,2]:s+=arrow(x+165,y+20,x+235,y+20,A)
 return '<svg xmlns="http://www.w3.org/2000/svg" width="680" height="500" viewBox="0 0 680 500" role="img">'+s+'</svg>'
for r in rows:
 n=r['page'];vis=diagram(r['visual']);(R/f'assets/diagrams/{n:02}.svg').parent.mkdir(parents=True,exist_ok=True)
 (R/f'assets/diagrams/{n:02}.svg').write_text(vis,encoding='utf-8')
 # Full standalone slide with approved content. No arbitrary generated numbers or answers.
 s=f'<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900"><title>{html.escape(r["title"])}</title><rect width="1600" height="900" fill="{BG}"/><g font-family="Microsoft JhengHei, Noto Sans CJK TC, sans-serif">'
 s+=rect(58,55,8,76,T,T,0)+text(90,72,'黑熊老師  /  電磁鐵與單極馬達',23,M)+text(88,132,r['title'],47,N,700)
 s+=f'<g transform="translate(60 205) scale(1.08)">{vis}</g>'
 y=260
 for j,tx in enumerate(r['copy']):
  s+=text(840,y,f'{j+1:02}',23,T,700)
  # CJK wrapping counts Latin too; conservative line length keeps clear of boundaries.
  for k,t in enumerate(textwrap.wrap(tx,21)):s+=text(888,y+k*46,t,30,N,600)
  y+=max(82,46*len(textwrap.wrap(tx,21))+28)
 s+=line(70,812,1530,812,L,2)+text(70,854,f'教學示意 · 自編任務／表格 · 學習單 {r["worksheet"]} · 來源：'+', '.join(r['sources']),21,M)+text(1390,854,f'{n:02} / 36',25,T,700)+'</g></svg>'
 (R/f'assets/slides/{n:02}.svg').write_text(s,encoding='utf-8')
print('36 standalone SVG slides + 36 matching diagrams')
