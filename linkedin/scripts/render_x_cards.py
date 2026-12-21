import re
from playwright.sync_api import sync_playwright
css = re.search(r'CSS = """(.*?)"""', open('render_week_dec14.py').read(), re.S).group(1)
def card(pill, l1, l2, sub):
    return css + f"""<div style='position:absolute;inset:80px 100px;display:flex;flex-direction:column;justify-content:space-between'>
<div><div class='pill' style='font-size:22px;padding:8px 18px'>{pill}</div>
<div class='h' style='font-size:118px;margin-top:34px'>{l1}<br><span class='t'>{l2}</span></div>
<div style='font-size:36px;color:#C4B5FD;margin-top:30px;max-width:1150px;line-height:1.3'>{sub}</div></div>
<div class='mark' style='font-size:40px'>productflo<span>.ai</span></div></div>"""
jobs = {
 "productflo-x-not-a-slow-team": card("PROJECT MANAGERS","Not a slow team.","An unmade decision.","Blocked for 9 days? Before adding another dev, ask who owns the answer."),
 "productflo-x-intuitive-for-which-task": card("DESIGN TEAMS","Intuitive?","For which task?","Agree on the task first. Then debate the layout."),
 "productflo-x-write-down-the-why": card("BEFORE YOU LOG OFF","Write down the why.","January-you won't remember.","Why did you make this quarter's biggest product decision?"),
}
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,h in jobs.items():
        pg=b.new_page(viewport={"width":1600,"height":900})
        pg.set_content(f"<!DOCTYPE html><html><body style='width:1600px;height:900px'>{h}</body></html>")
        pg.wait_for_timeout(400); pg.screenshot(path=f"/home/claude/productflo-assets/images/2026-12-21/{n}.png"); pg.close()
    b.close()
