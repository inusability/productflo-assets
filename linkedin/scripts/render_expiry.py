import re, sys
from playwright.sync_api import sync_playwright
css = re.search(r'CSS = """(.*?)"""', open('render_week_dec14.py').read(), re.S).group(1)
models = ["GPT-4o","GPT-4o mini","GPT-4.1","GPT-4.1 mini"]
def tag(m, sz):
    return f"""<div class='card' style='position:relative;padding:{int(22*sz)}px {int(26*sz)}px;display:flex;flex-direction:column;gap:{int(10*sz)}px'>
<div class='mono' style='font-size:{int(18*sz)}px;color:#9aa0c3;letter-spacing:2px'>MODEL</div>
<div style='font-size:{int(40*sz)}px;font-weight:700;color:#fff'>{m}</div>
<div class='mono' style='font-size:{int(18*sz)}px;color:#A78BFA'>status: deprecated</div>
<div style='position:absolute;right:{int(-14*sz)}px;top:{int(-18*sz)}px;transform:rotate(8deg);border:{int(4*sz)}px solid #F7C948;color:#F7C948;border-radius:10px;padding:{int(6*sz)}px {int(12*sz)}px;font-family:Anton;font-size:{int(22*sz)}px;letter-spacing:1px;background:#0D0E1A'>BEST BEFORE<br>14 JAN 2027</div></div>"""
def page(w,h,sz,cols):
    grid = "".join(tag(m,sz) for m in models)
    return css + f"""<div style='position:absolute;inset:{int(70*sz)}px {int(80*sz)}px;display:flex;flex-direction:column;justify-content:space-between'>
<div><div class='pill' style='font-size:{int(20*sz)}px;padding:{int(8*sz)}px {int(16*sz)}px'>AI PRODUCT TEAMS</div>
<div class='h' style='font-size:{int(96*sz)}px;margin-top:{int(26*sz)}px'>Your AI model has<br><span class='t'>an expiry date.</span></div></div>
<div style='display:grid;grid-template-columns:repeat({cols},1fr);gap:{int(34*sz)}px {int(30*sz)}px'>{grid}</div>
<div style='display:flex;justify-content:space-between;align-items:flex-end'>
<div><div style='font-size:{int(30*sz)}px;font-weight:700'>Abhijeet Singh</div><div style='font-size:{int(24*sz)}px;color:#9aa0c3'>Founder, ProductFlo.ai</div></div>
<div style='font-size:{int(18*sz)}px;color:#9aa0c3;text-align:right'>Shutdown dates: OpenAI API deprecations page,<br>retrieved 12 Dec 2026</div></div></div>"""
jobs=[("productflo-founder-model-expiry-date.png",1200,1200,page(1200,1200,1.0,2)),
      ("productflo-x-model-expiry-date.png",1600,900,page(1600,900,0.82,4))]
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,w,h,html in jobs:
        pg=b.new_page(viewport={"width":w,"height":h})
        pg.set_content(f"<!DOCTYPE html><html><body style='width:{w}px;height:{h}px'>{html}</body></html>")
        pg.wait_for_timeout(400); pg.screenshot(path=f"/home/claude/productflo-assets/images/2026-12-12/{n}"); pg.close()
    b.close()
