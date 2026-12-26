import re
from playwright.sync_api import sync_playwright
css = re.search(r'CSS = """(.*?)"""', open('render_week_dec14.py').read(), re.S).group(1)
def card(pill, l1, l2, sub):
    return css + f"""<div style='position:absolute;inset:80px 100px;display:flex;flex-direction:column;justify-content:space-between'>
<div><div class='pill' style='font-size:22px;padding:8px 18px'>{pill}</div>
<div class='h' style='font-size:112px;margin-top:34px'>{l1}<br><span class='t'>{l2}</span></div>
<div style='font-size:36px;color:#C4B5FD;margin-top:30px;max-width:1150px;line-height:1.3'>{sub}</div></div>
<div class='mark' style='font-size:40px'>productflo<span>.ai</span></div></div>"""
jobs = {
 "productflo-x-belief-in-january": card("A QUESTION FOR 2027","What did you believe","in January?","…that turned out to be wrong. Tell us in the replies."),
 "productflo-x-unwritten-assumption": card("FOUNDERS","The costliest assumption","is the unwritten one.","Write it down before you build on it."),
 "productflo-x-users-want-this": card("PRODUCT DISCOVERY","“Users want this”","is a hypothesis.","It becomes a finding after someone has looked."),
 "productflo-x-checking-is-the-job": card("AI &amp; PRODUCT","Writing got faster.","Checking didn’t.","AI sped up the brief. Checking it is now the job."),
 "productflo-x-resolution-2027": card("A 2027 RESOLUTION","Fewer meetings.","More clarity.","About which problem you’re actually solving."),
 "productflo-x-happy-new-year": card("HAPPY NEW YEAR","One clear problem","beats ten resolutions.","Here’s to a clearer 2027."),
 "productflo-x-blocked-find-the-owner": card("PROJECT MANAGERS","Blocked for a week?","Find the owner.","It’s rarely a speed problem. Usually it’s a question nobody owns."),
 "productflo-x-one-problem-2027": card("FIRST WEEK BACK","One product problem","to get right in 2027.","What’s yours? Tell us in the replies."),
}
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,h in jobs.items():
        pg=b.new_page(viewport={"width":1600,"height":900})
        pg.set_content(f"<!DOCTYPE html><html><head><meta charset='utf-8'></head><body style='width:1600px;height:900px'>{h}</body></html>")
        pg.wait_for_timeout(500); pg.screenshot(path=f"/home/claude/productflo-assets/images/2026-12-26/{n}.png"); pg.close()
    b.close()
