# 처음부터 끝까지 자동 플레이 (일부러 틀리기 포함). 사용: 사이트 폴더를 localhost:8766에 띄우고 실행
import asyncio,os,re
from playwright.async_api import async_playwright
SH=os.environ.get('SH','/tmp/shots/')
ANS={}  # 문제 텍스트 → 정답은 페이지의 Q에서 읽음
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=await b.new_page(viewport={'width':1280,'height':720})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.add_init_script('window.__READSEC=0;window.__PW='+repr(os.environ.get('PW',''))+'');await pg.goto('http://localhost:8766/index.html');await pg.wait_for_timeout(600)
    W=pg.wait_for_timeout
    await pg.screenshot(path=SH+'00_title.png')
    await pg.click('#bno');await W(150);await pg.screenshot(path=SH+'01_gag.png');await W(400)
    assert await pg.locator('#bno').count()==0
    await pg.click('#bgo');await W(200)
    async def pump(limit=400):
      """열린 창(대화·휴대폰·일지·문제)을 처리. 아무 창도 없으면 반환"""
      shot=0
      for _ in range(limit):
        if await pg.is_visible('#mg'):
          name=await pg.inner_text('#mgt')
          if name not in seen_mg:
            seen_mg.append(name);await W(300);await pg.screenshot(path=SH+f'5{len(seen_mg)}_mg.png')
          await pg.evaluate('window.__mg&&window.__mg.solve&&window.__mg.solve()');await W(300);continue
        if await pg.is_visible('#clue'):
          if 'clue' not in seen_mg: seen_mg.append('clue');await pg.screenshot(path=SH+'41_clue.png')
          await pg.click('#clueok');await W(80);continue
        if await pg.locator('#srch').count():
          if 'srch' not in seen_mg: seen_mg.append('srch');await W(200);await pg.screenshot(path=SH+'40_search.png')
          await pg.evaluate('window.__search&&window.__search.solve()');await W(200);continue
        if await pg.is_visible('#ws'):
          await pg.click('#wsok');await W(80);continue
        if await pg.is_visible('#phone'):
          await pg.click('#phok');await W(60);continue
        if await pg.is_visible('#howto'):
          await pg.click('#hok');await W(80);continue
        if await pg.is_visible('#dlg'):
          await pg.click('#dnext');await W(80);continue
        if await pg.is_visible('#q'):
          await solve();continue
        if await pg.is_visible('#door'):
          return 'door'
        if await pg.is_visible('#sneak'):
          return 'sneak'
        if await pg.is_visible('#map'):
          return 'map'
        if await pg.locator('.hot').count():
          await pg.locator('.hot').first.click();await W(100);continue
        if await pg.locator('#lastbtn').count():
          await pg.screenshot(path=SH+'90_end.png');await pg.click('#lastbtn')
          await pg.wait_for_selector('#bno2',timeout=8000);await pg.click('#bno2');await W(300);await pg.screenshot(path=SH+'92_no.png')
          await pg.evaluate("document.querySelector('#byes').click()");await W(800)
          assert '선생님께' in await pg.inner_text('#endc');return 'end'
        await W(100)
      return 'timeout'
    wrong_once={'v':0}
    seen_mg=[]
    async def solve():
      tx=await pg.inner_text('#qtx')
      q=await pg.evaluate('''t=>{for(const k in Q)for(const q of Q[k])if(q.tx===t)return q;for(const q of BOSSQ)if(q.tx===t)return q;for(const k in EXTRA)if(EXTRA[k].q.tx===t)return EXTRA[k].q;return null}''',tx)
      if 'BOSS' not in seen_mg and await pg.locator('.bosshp').count(): seen_mg.append('BOSS');await pg.screenshot(path=SH+'60_boss.png')
      if q is None and '수첩 순서' in tx: q={'type':'order','seq':['💧 눈물 한 방울','🍞 구운 빵 조각','🌊 짠 바닷물','🧫 세포 배양액','💦 땀 한 방울']}
      assert q,tx
      t=q['type']
      if t=='choice':
        if wrong_once['v']<2:
          wrong_once['v']+=1
          w=[o for o in q['opts'] if o!=q['ans']][0]
          await pg.locator('.opt',has_text=w).first.click();await W(150)
          await pg.screenshot(path=SH+f'1{wrong_once["v"]}_wrong.png');await W(400)
        await pg.locator('.opt').filter(has_text=re.compile('^'+re.escape(q['ans'])+'$')).first.click()
      elif t in('num','cell'):
        if t=='cell':
          for _ in range(3): await pg.click('#qbody .btn');await W(50)
        for d in str(q['ans'][0]): await pg.locator('.keys button',has_text=re.compile('^'+d+'$')).click()
        await pg.locator('.keys button.ok').click()
      elif t=='sort':
        for _ in range(len(q['cards'])):
          c=await pg.inner_text('.card');bn=[x[1] for x in q['cards'] if x[0]==c][0]
          await pg.locator('.opt',has_text=bn).click();await W(40)
      elif t=='match':
        for l,r in q['pairs']:
          await pg.locator('.match .col').nth(0).locator('.mc',has_text=l).click()
          await pg.locator('.match .col').nth(1).locator('.mc').filter(has_text=re.compile('^'+r+'$')).click();await W(30)
      elif t=='order':
        await pg.screenshot(path=SH+'80_order.png')
        for s in q['seq']: await pg.locator('.chip',has_text=s).click();await W(30)
      await W(250)
    async def sneak():
      await pg.screenshot(path=SH+'20_sneak.png')
      caught=False
      for _ in range(400):
        if not await pg.is_visible('#sneak'):return
        st=await pg.get_attribute('#sneak','data-state')
        if st=='danger' and not caught:
          caught=True;await pg.click('#stepbtn');await W(100);await pg.screenshot(path=SH+'21_caught.png');await W(300);continue
        if st in('safe','warn'):
          try: await pg.click('#stepbtn',timeout=500)
          except Exception: pass
        await W(30)
    r=await pump();shots=0
    order=['broadcast','cafeteria','gym','office','broadcast','library','nurse','lab']
    seen=[]
    while r!='end':
      if r=='map':
        await pg.screenshot(path=SH+f'3{len(seen)}_map.png')
        k=order[len(seen)];seen.append(k)
        if k=='broadcast' and len(seen)==1:  # 잠긴 방 확인
          await pg.click('.zone[data-k=broadcast]');await W(200);await pg.screenshot(path=SH+'35_locked.png')
          if await pg.is_visible('#dlg'): await pg.click('#dnext');await W(100)
          continue
        await pg.click(f'.zone[data-k={k}]');await W(150)
      elif r=='sneak':await sneak()
      elif r=='door':
        await pg.screenshot(path=SH+'70_door.png')
        for d in '11111':await pg.locator('#dkeys button',has_text=re.compile('^'+d+'$')).click()
        await pg.locator('#dkeys button',has_text='확인').click();await W(300);await pg.screenshot(path=SH+'71_door_wrong.png');await W(300)
        code=await pg.evaluate('__CODE')
        for d in code:await pg.locator('#dkeys button',has_text=re.compile('^'+d+'$')).click()
        await pg.locator('#dkeys button',has_text='확인').click();await W(300)
      elif r=='timeout':
        await pg.screenshot(path=SH+'99_timeout.png');print('TIMEOUT');break
      r=await pump()
    await W(800);await pg.screenshot(path=SH+'91_final.png')
    print('END',await pg.evaluate('window.__END'),'ws',await pg.evaluate('window.__wsLog'),'gauge',await pg.evaluate('__S.gauge'))
    print('MG',seen_mg);print('ERRS',errs)
    await b.close()
asyncio.run(main())
