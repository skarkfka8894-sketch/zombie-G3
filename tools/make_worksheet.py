# 생존 일지(학생용·교사용) HTML 만들기. 사용: python3 make_worksheet.py 출력폴더
import sys,os
OUT=sys.argv[1]
ZONES=[
 ('우리 교실','자극과 반응','🧟 민준',[(1,'자극은 신경을 따라 ','뇌',' 로 전달된다.')],(2,4)),
 ('급식실','화학 반응','🧟 서연',[(3,'새로운 물질이 생기는 변화 = ','화학',' 변화')],(4,7)),
 ('체육관','운동과 에너지','🧟 지호',[(5,'<b style="font-size:17px">속력</b> = <span class="fr2"><span>이동 거리</span><span>걸린 ','시간','</span></span>')],(6,5)),
 ('방송실','날씨와 바다','🧟 하은',[(7,'바람은 기압이 ','높은',' 곳에서 낮은 곳으로 분다.')],(8,2)),
 ('보건실','생식과 유전','🧟 도윤',[(9,'부모의 형질이 자손에게 전해지는 것 = ','유전','')],(10,8)),
 ('🩸 물렸을 때','2학년 복습 · 혈액','',[(11,'피를 멈추게 하는 성분 = ','혈소판',''),(12,'병균과 싸우는 성분 = ','백혈구','')],None),
]
C='①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮'
def page(teacher):
  def bl(a,w=110): return f'<span class="bl{" ans" if teacher else ""}" style="min-width:{w}px">{a if teacher else ""}</span>'
  cards=''
  for name,unit,fr,lines,num in ZONES:
    ls=''.join(f'<div class="ln"><span class="no">{C[n-1]}</span><span>{pre}{bl(a)}{post}</span></div>' for n,pre,a,post in lines)
    nm=f'<div class="ln num"><span class="no">{C[num[0]-1]}</span>치료제 재료 번호 {bl(num[1],60)}</div>' if num else ''
    chk=f'<span class="fr">{fr} 구출 <span class="ck"></span></span>' if fr else ''
    cards+=f'<div class="card"><div class="rh"><span class="rn">{name}</span><span class="ru">{unit}</span>{chk}</div>{ls}{nm}</div>'
  stamp='<div class="stamp">교사용<br><small>정답지</small></div>' if teacher else ''
  return f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>{"교사용 " if teacher else ""}생존 일지 · 3학년 맛보기</title>
<link href="https://fonts.googleapis.com/css2?family=Black+Han+Sans&family=Gaegu:wght@700&family=Gothic+A1:wght@600;800&display=swap" rel="stylesheet">
<style>
@page{{size:A4;margin:0}}body{{margin:0}}
.pg{{width:794px;height:1123px;box-sizing:border-box;position:relative;overflow:hidden;background:#eef0e6;font-family:'Gothic A1',sans-serif;font-weight:600;color:#111;padding:0 0 20px}}
.hd{{background:#14201a;color:#fff;padding:24px 45px 10px;position:relative}}
.hd:before{{content:'';position:absolute;left:-20px;right:-20px;top:8px;height:13px;transform:rotate(-1.2deg);background:repeating-linear-gradient(135deg,#9be15d 0 16px,#14201a 16px 32px)}}
.k{{font-size:16px;letter-spacing:.2em;color:#9be15d}}
h1{{margin:6px 0 4px;font-family:'Black Han Sans',sans-serif;font-weight:400;font-size:36px;line-height:1.1;color:#c8ff7a}}
h1 span{{color:#fff}}
.who{{display:flex;gap:14px;margin-top:10px;font-size:16px}}
.who b{{display:inline-block;width:90px;border-bottom:2px solid #fff;height:20px}}
.goal{{margin:12px 45px 4px;background:#fff;border:2px solid #14201a;border-radius:10px;padding:8px 14px;font-size:14.5px;line-height:1.5;box-shadow:3px 3px 0 #14201a}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:12px 14px;margin:10px 45px 0}}
.card{{background:#fbfaf4;border:1.5px solid #14201a;border-radius:6px;padding:7px 12px 8px;box-shadow:3px 3px 0 #14201a;display:flex;flex-direction:column;gap:5px;min-height:136px}}
.rh{{display:flex;align-items:center;gap:8px;border-bottom:1.5px solid #14201a;padding-bottom:5px}}
.rn{{font-family:'Black Han Sans',sans-serif;font-weight:400;font-synthesis:none;font-size:24px}}
.ru{{font-size:13px;color:#456}}
.fr{{margin-left:auto;font-size:13px;display:flex;align-items:center;gap:4px}}
.ck{{width:16px;height:16px;border:2px solid #14201a;border-radius:3px;background:#fff;display:inline-block}}
.ln{{display:flex;align-items:center;gap:6px;font-size:16px;line-height:1.9}}
.no{{flex:none;width:26px;height:26px;border-radius:50%;background:#14201a;color:#fff;font-size:15px;display:flex;align-items:center;justify-content:center}}
.fr2{{display:inline-flex;flex-direction:column;align-items:stretch;vertical-align:middle;line-height:1.6;margin-left:8px;font-size:17px;font-weight:800}}.fr2>span{{text-align:center;padding:2px 10px}}.fr2>span:first-child{{border-bottom:3.5px solid #111;margin-bottom:4px}}
.num{{background:#fff6cc;border-radius:6px;padding:2px 6px;font-weight:800}}
.bl{{display:inline-block;height:28px;border:2px dashed #2f7a1f;border-radius:4px;background:#fff;vertical-align:middle;margin:0 3px;text-align:center;line-height:26px}}
.ans{{color:#d0161b;font-weight:800;border-color:#d0161b;background:#fff4f2}}
.keys{{margin:12px 45px 0;display:flex;gap:18px;background:#fbfaf4;border:2px solid #14201a;border-radius:6px;padding:4px 14px;box-shadow:3px 3px 0 #14201a}}.keys .ln{{flex:1}}
.lab{{margin:14px 45px 0;background:#fbfaf4;border:2px solid #14201a;border-radius:6px;padding:10px 14px;box-shadow:3px 3px 0 #14201a}}
.code{{display:flex;align-items:center;gap:8px;font-size:15px;font-weight:800;background:#e3f3d6;border-left:5px solid #2f7a1f;padding:6px 10px;margin-top:8px}}
.code i{{font-style:normal;display:inline-flex;flex-direction:column;align-items:center;gap:1px}}.code i em{{font-style:normal;display:flex;width:38px;height:38px;border:2px dashed #2f7a1f;border-radius:5px;background:#fff;align-items:center;justify-content:center;font-size:22px;color:#d0161b}}.code i u{{text-decoration:none;font-size:11.5px;color:#456;font-weight:600}}.code>span{{margin-right:10px;line-height:1.35}}
.foot{{margin:12px 45px 0;font-family:'Gaegu',cursive;font-size:18px;line-height:1.35;background:#fff;border:1.5px solid #14201a;border-radius:12px;padding:8px 14px}}
.qr{{position:absolute;right:45px;top:26px;background:#fff;border-radius:8px;padding:6px 6px 4px;text-align:center;color:#111;font-size:11.5px;font-weight:800;line-height:1.2}}.qr img{{width:104px;height:104px;display:block}}
.stamp{{position:absolute;right:200px;top:40px;border:4px double #d0161b;color:#d0161b;background:rgba(255,255,255,.92);font-weight:800;font-size:26px;padding:4px 14px;transform:rotate(-8deg);text-align:center;line-height:1.1}}
.stamp small{{font-size:14px;letter-spacing:.1em}}
</style></head><body><div class="pg">
<div class="hd">{stamp}<div class="qr"><img src="qr_short.png">📱 bit.ly/4jEyV4I</div><div class="k">3학년 과학 맛보기 탈출 · 생존 일지</div>
<h1>낮잠 깨니 좀비 학교,<br><span>가람쌤을 구하라!</span></h1>
<div class="who">학번 <b></b> 이름 <b style="width:130px"></b></div></div>
<div class="goal">📚 <b>오늘의 목표</b>: 3학년 과학을 <b>미리 살짝 맛보는 아주 쉬운 예습</b>! 아직 안 배웠어도 괜찮아요. 게임 속 설명을 잘 읽고, <b>"생존 일지에 적자"</b> 창이 뜨면 그 번호 칸에 적어요. (구역 순서는 자유!)</div>
<div class="grid">{cards}</div>
<div class="keys"><div class="ln"><span class="no">⑭</span><span style="white-space:nowrap"><b>🗂️ 교무실 열쇠함</b> = ②+④ → {bl('11',60)}</span></div><div class="ln"><span class="no">⑮</span><span style="white-space:nowrap"><b>📚 도서관 카드키</b> = ⑥ → {bl('5',50)}번 책장</span></div></div>
<div class="lab"><div class="rh"><span class="rn">🧪 과학 준비실</span><span class="ru">재해·재난과 안전</span><span class="fr">🧑‍🏫 가람쌤 구출 <span class="ck"></span></span></div>
<div class="code"><span>🔒 준비실 문 비밀번호<br><small style="font-weight:600;font-size:12.5px">위 ②④⑥⑧⑩ 칸의 재료 번호를 차례로 옮겨 적어요</small></span>{''.join(f'<i><em>{d if teacher else ""}</em><u>{c}</u></i>' for c,d in zip('②④⑥⑧⑩','47528'))}</div>
<div class="ln" style="margin-top:6px"><span class="no">⑬</span><span>감염병 예방: 비누로 {bl('손',70)} 꼼꼼히 씻기</span></div></div>
<div class="foot">✏️ 오늘 미리 살펴본 내용 중 3학년 때 가장 기대되는 것은? ______________________________</div>
</div></body></html>'''
for t,fn in [(False,'생존일지_G3맛보기.html'),(True,'생존일지_G3맛보기_교사용.html')]:
  open(os.path.join(OUT,fn),'w').write(page(t))
print('ok')
