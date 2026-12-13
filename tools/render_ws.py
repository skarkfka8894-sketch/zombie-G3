import asyncio,sys,os
from playwright.async_api import async_playwright
async def main(d):
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':794,'height':1123},device_scale_factor=2)
    for f in sorted(os.listdir(d)):
      if not f.endswith('.html'):continue
      await pg.goto('file://'+os.path.join(d,f));await pg.wait_for_load_state('networkidle');await pg.evaluate('document.fonts.ready.then(()=>0)');await pg.wait_for_timeout(1500)
      n=os.path.join(d,f[:-5]);await pg.pdf(path=n+'.pdf',width='210mm',height='297mm',print_background=True);await pg.screenshot(path=n+'.png')
    await b.close()
asyncio.run(main(sys.argv[1]))
