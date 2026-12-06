#!/usr/bin/env python3
"""Check the portfolio before committing: serves the site, then at desktop and phone sizes opens the tree
and every project, and fails on broken images, JS errors, or overlapping fruit.

setup once: pip install playwright pillow && python3 -m playwright install chromium
usage:      python3 tools/check.py
"""
import asyncio, functools, http.server, os, sys, threading
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = 8765
SIZES = [("desktop 1440", 1440, 900, False), ("desktop 1280", 1280, 800, False), ("desktop 1024", 1024, 768, False),
         ("desktop 1920", 1920, 1080, False), ("phone 390", 390, 844, True)]

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass                 # no per-request log lines

class QuietServer(http.server.ThreadingHTTPServer):
    def handle_error(self, request, client_address): pass   # the browser closing a connection early isn't a problem

def serve():
    httpd = QuietServer(("127.0.0.1", PORT), functools.partial(QuietHandler, directory=ROOT))
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd

OVERLAP_JS = """()=>{const R=[...document.querySelectorAll('#fruits .fruit .ico svg')].map(s=>{const r=s.getBoundingClientRect(), p=r.width*.18; return [r.left+p,r.top+p,r.right-p,r.bottom-p,s.closest('.fruit').dataset.id]});
  const o=[]; for(let i=0;i<R.length;i++)for(let j=i+1;j<R.length;j++){const a=R[i],b=R[j]; if(Math.min(a[2],b[2])-Math.max(a[0],b[0])>0 && Math.min(a[3],b[3])-Math.max(a[1],b[1])>0) o.push(a[4]+' + '+b[4]);} return o;}"""
IMAGES_JS = """async()=>{const im=[...document.images].filter(i=>i.getAttribute('src')); im.forEach(i=>i.loading='eager');
  await Promise.all(im.map(i=>i.complete?0:new Promise(r=>{i.onload=i.onerror=r; setTimeout(r,4000)})));
  return [im.length, im.filter(i=>!i.naturalWidth).map(i=>i.getAttribute('src'))]}"""

async def main():
    httpd = serve(); base = f"http://127.0.0.1:{PORT}/index.html"; problems = []
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for label, w, h, phone in SIZES:
            pg = await b.new_page(viewport={"width": w, "height": h}, is_mobile=phone, has_touch=phone)
            errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
            await pg.goto(base + "#tree"); await pg.wait_for_timeout(1500); await pg.keyboard.press("Escape"); await pg.mouse.wheel(0, 10); await pg.wait_for_timeout(4000)
            if not phone:
                ov = await pg.evaluate(OVERLAP_JS)
                if ov: problems.append(f"{label}: overlapping fruit: {', '.join(ov)}")
            ids = await pg.evaluate("PROJECTS.map(p=>p.id)") + ["work", "about", "art"]
            seen, broken = 0, []
            for pid in ids:
                await pg.goto(base + "#" + pid); await pg.wait_for_timeout(600)
                n, bad = await pg.evaluate(IMAGES_JS); seen += n; broken += bad
            if broken: problems.append(f"{label}: broken images: {sorted(set(broken))}")
            if errs: problems.append(f"{label}: JS errors: {errs[:3]}")
            print(f"{label}: {len(ids)} pages, {seen} images checked, {len(set(broken))} broken, {len(errs)} errors")
            await pg.close()
        await b.close()
    httpd.shutdown()
    if problems:
        print("\nPROBLEMS:"); [print(" -", x) for x in problems]; return 1
    print("\nall good"); return 0

if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
