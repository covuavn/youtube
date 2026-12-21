import os
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from threading import Thread
from functools import partial
from tempfile import TemporaryDirectory
from urllib.parse import urljoin,urlsplit
from xml.etree import ElementTree as ET
import re, sys
from playwright.sync_api import sync_playwright

root=Path(sys.argv[1] if len(sys.argv)>1 else 'dist').resolve()
sitemap={x.text for x in ET.fromstring((root/'sitemap.xml').read_text()).iter() if x.tag.endswith('}loc')}
files={str(p.relative_to(root)):p for p in root.rglob('*') if p.is_file()}
pages=[p for k,p in files.items() if k.endswith('index.html')]
assert len(pages)==len(sitemap)==21, (len(pages),len(sitemap))
def rel(p):return str(p.relative_to(root)).removesuffix('index.html')
for f in pages:
 src=f.read_text(); url='https://covuavn.github.io/youtube/'+rel(f)
 assert url in sitemap and f'<link rel="canonical" href="{url}">' in src, f
 assert len(re.findall(r'<h1(?:\s[^>]+)?>',src))==1,f
 assert len(re.findall(r'<meta name="description"',src))==1,f
 assert 'google-site-verification' in src,f
 for h in re.findall(r'(?:href|src)="([^"]+)"',src):
  u=urlsplit(urljoin(url,h))
  if u.netloc!='covuavn.github.io' or not u.path.startswith('/youtube/'):continue
  k=u.path.removeprefix('/youtube/')
  k+= 'index.html' if not k or k.endswith('/') else ''
  assert k in files,(f,k)
  if u.fragment: assert re.search(fr'id="{re.escape(u.fragment)}"', files[k].read_text()),(f,u.fragment)

class Silent(SimpleHTTPRequestHandler):
 def log_message(self,*_):pass

with TemporaryDirectory(prefix='xq-test-') as work:
 (Path(work)/'youtube').symlink_to(root,target_is_directory=True)
 serve=ThreadingHTTPServer(('127.0.0.1',0),partial(Silent,directory=work))
 Thread(target=serve.serve_forever,daemon=True).start()
 url=f'http://127.0.0.1:{serve.server_port}/youtube/'
 with sync_playwright() as p:
  browser=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage'])
  for width in (320,390,1280):
   page=browser.new_page(viewport={'width':width,'height':900},reduced_motion='reduce')
   frame_calls=[]
   page.route('https://**/*',lambda route: (frame_calls.append(route.request.url) if '/embed/' in route.request.url else None, route.fulfill(status=200,body='local test fixture')))
   for f in pages:
    page.goto(url+rel(f));page.locator('main h1').wait_for()
    assert page.evaluate('document.documentElement.scrollWidth') == width, (width,f)
   page.goto(url)
   nav=page.locator('#primary')
   if width<741:
    assert not nav.is_visible()
    page.get_by_role('button', name='Menu').click()
    assert nav.is_visible()
    page.keyboard.press('Escape')
    assert not nav.is_visible()
    assert page.locator('#menu-toggle').evaluate('(a)=>a===document.activeElement')
   else: assert nav.is_visible()
   if width in (390,1280):page.screenshot(path=f'/tmp/xq-home-{width}.png',full_page=True)
   page.goto(url+'blog/giai-the-co/')
   page.locator('summary').click()
   assert page.locator('details').get_attribute('open') is not None
   page.goto(url+'video/')
   assert page.locator('.jump-links a').count()==3
   page.get_by_role('link',name='Đọc cùng video',exact=True).click()
   assert page.url.endswith('#hoc-cung-video')
   if width==390:page.screenshot(path='/tmp/xq-video-editorial.png',full_page=True)
   assert page.locator('button[data-video]').count()==15
   assert page.locator('iframe').count()==0 and not frame_calls
   page.locator('button[data-video="GOjmkF4woSc"]').click()
   assert page.locator('iframe').get_attribute('src') == 'https://www.youtube-nocookie.com/embed/GOjmkF4woSc?autoplay=1'
   assert page.locator('iframe').count()==1
   page.close()
  print('PASS: 21 pages incl SEO, sitemap, all internal links; 3 widths; nav + escape; puzzle details; 15 video cards, zero eager embeds and verified click')
 serve.shutdown()
