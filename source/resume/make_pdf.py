"""Build resume.pdf from resume.html with the site's own tokens.
Usage: python3 make_pdf.py resume.html out.pdf"""
import asyncio,re,sys,os,tempfile
from playwright.async_api import async_playwright
here=os.path.dirname(os.path.abspath(__file__))
css=open(os.path.join(here,'..','site.css')).read()
root=re.search(r":root\{.*?\n\}",css,re.S).group(0)
src=open(sys.argv[1]).read().replace('/*TOKENS*/',root)
tmp=os.path.join(here,'_build.html');open(tmp,'w').write(src)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=await b.new_page();await pg.goto('file://'+tmp);await pg.wait_for_timeout(500)
    await pg.pdf(path=sys.argv[2],format='Letter',print_background=True,prefer_css_page_size=True)
    await b.close()
asyncio.run(m());os.remove(tmp)
