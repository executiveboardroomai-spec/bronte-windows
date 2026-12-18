import sys,http.server,threading,functools
from playwright.sync_api import sync_playwright
h=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/bw/site')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
h=functools.partial(Q,directory='/home/claude/bw/site')
s=http.server.ThreadingHTTPServer(('127.0.0.1',8777),h);threading.Thread(target=s.serve_forever,daemon=True).start()
pages=sys.argv[1].split(','); widths=[int(x) for x in sys.argv[2].split(',')]; full=len(sys.argv)>3
with sync_playwright() as p:
    b=p.chromium.launch();errs=[]
    for pg_ in pages:
        for w in widths:
            pg=b.new_page(viewport={'width':w,'height':844 if w<600 else 900},device_scale_factor=1)
            pg.on('pageerror',lambda e,pg_=pg_:errs.append((pg_,str(e)))); pg.on('console',lambda m,pg_=pg_: m.type=='error' and errs.append((pg_,m.text)))
            pg.goto(f'http://127.0.0.1:8777/{pg_}'); pg.evaluate("localStorage.setItem('br_cc','essential')"); pg.reload(); pg.wait_for_timeout(1800)
            pg.evaluate("document.querySelectorAll('.rv,.clip').forEach(e=>e.classList.add('in'));document.querySelectorAll('img[loading]').forEach(i=>i.loading='eager')"); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(900)
            sw=pg.evaluate('document.documentElement.scrollWidth')
            pg.screenshot(path=f'/tmp/s_{pg_[:-5]}_{w}.png',full_page=full)
            print(pg_,w,'scrollW',sw, 'H',pg.evaluate('document.body.scrollHeight'))
    print('errors',errs)
