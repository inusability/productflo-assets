import re, random
from playwright.sync_api import sync_playwright
css = re.search(r'CSS = """(.*?)"""', open('render_week_dec14.py').read(), re.S).group(1)
random.seed(7)
cols=['#7C5CFC','#A78BFA','#2DD4BF','#F7C948']
dots=''
for _ in range(70):
    x=random.randint(40,1160); y=random.choice([random.randint(30,260),random.randint(960,1170)])
    if x>780 and y>1030: continue
    s=random.randint(8,22); c=random.choice(cols); r=random.randint(0,60)
    shape='50%' if random.random()<.5 else '3px'
    dots+=f"<div style='position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{int(s*(0.5 if shape=='3px' else 1))}px;background:{c};border-radius:{shape};transform:rotate({r}deg);opacity:.85'></div>"
html = css + dots + """<div style='position:absolute;inset:300px 100px 260px;display:flex;flex-direction:column;justify-content:center'>
<div><span class='pill' style='font-size:24px;padding:10px 20px'>HAPPY NEW YEAR · 2027</span></div>
<div class='h' style='font-size:120px;margin-top:40px'>Happy New Year.<br><span class='t'>Here's to a clearer 2027.</span></div>
<div style='margin-top:50px;font-size:34px;font-weight:700'>Abhijeet Singh</div>
<div style='font-size:28px;color:#9aa0c3;margin-top:6px'>Founder, ProductFlo.ai</div></div>
<div class='mark' style='position:absolute;right:100px;bottom:90px;font-size:40px'>productflo<span>.ai</span></div>"""
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1200,"height":1200})
    pg.set_content(f"<!DOCTYPE html><html><head><meta charset='utf-8'></head><body style='width:1200px;height:1200px'>{html}</body></html>")
    pg.wait_for_timeout(500); pg.screenshot(path='/home/claude/productflo-assets/images/2027-01-02/productflo-founder-happy-new-year-2027.png'); b.close()
