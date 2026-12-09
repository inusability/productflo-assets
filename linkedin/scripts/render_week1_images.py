"""Render the three sample LinkedIn post images (1200x1200) with Playwright."""
import pathlib, sys
from playwright.sync_api import sync_playwright

OUT = pathlib.Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)

from brand_base import BASE


CSV = BASE + """
<div class="wrap">
 <div class="pill">PMs, BE HONEST</div>
 <h1>One export button.<br><span class="t">Three different problems.</span></h1>
 <div class="scene">
  <div class="card" style="position:absolute;left:0;top:30px;width:600px;padding:34px 38px">
   <div class="mono" style="color:#A78BFA;font-size:24px">FEAT-482 · Backlog</div>
   <div style="font-size:40px;font-weight:700;margin:14px 0 18px">"Can we get a CSV export?"</div>
   <div style="display:flex;gap:12px;font-size:21px">
     <span style="background:#2DD4BF22;color:#2DD4BF;padding:6px 14px;border-radius:30px">Customer request</span>
     <span style="background:#7C5CFC33;color:#C4B5FD;padding:6px 14px;border-radius:30px">Est: 2 pts</span>
   </div>
   <div style="margin-top:26px;padding-top:20px;border-top:1px solid #ffffff1a;color:#9aa0c3;font-size:24px">Why do they need it? <span style="color:#F7C948">— nobody asked</span></div>
  </div>
  <div class="sticky" style="background:#F7C948;right:0;top:0;width:330px;transform:rotate(3deg)">audit next month? 📋</div>
  <div class="sticky" style="background:#99F6E4;right:30px;top:175px;width:340px;transform:rotate(-2.5deg)">merging it with 2 other tools?</div>
  <div class="sticky" style="background:#C4B5FD;right:0;top:360px;width:350px;transform:rotate(2deg)">same chart in Excel every Monday? 📈</div>
 </div>
 <div class="foot"><div class="mark">productflo<span>.ai</span></div><div class="tag">Context before scope →</div></div>
</div>"""

AI = BASE + """
<div class="wrap">
 <div class="pill">HOT TAKE</div>
 <h1>The draft got faster.<br><span class="t">The checking didn't.</span></h1>
 <div class="scene">
  <div class="card" style="position:absolute;left:0;top:20px;width:520px;padding:30px 34px">
   <div style="display:flex;align-items:center;gap:12px;color:#2DD4BF;font-size:24px;font-weight:700">⚡ AI draft ready <span class="mono" style="color:#9aa0c3;font-weight:400;margin-left:auto">4.2s</span></div>
   <div style="font-size:31px;font-weight:700;margin:18px 0 16px">Product brief v1</div>
   <div style="height:14px;background:#ffffff1f;border-radius:8px;margin-bottom:12px"></div>
   <div style="height:14px;background:#ffffff1f;border-radius:8px;width:88%;margin-bottom:12px"></div>
   <div style="height:14px;background:#ffffff1f;border-radius:8px;width:94%;margin-bottom:12px"></div>
   <div style="height:14px;background:#ffffff1f;border-radius:8px;width:70%"></div>
  </div>
  <div class="card" style="position:absolute;right:0;top:110px;width:470px;padding:30px 34px;border-color:#F7C94866">
   <div style="color:#F7C948;font-size:24px;font-weight:700">🔍 Review · still in progress</div>
   <div style="font-size:27px;line-height:1.9;margin-top:14px">
    <div>☐ Right question?</div>
    <div>☐ Missing context?</div>
    <div>☐ Fits our constraints?</div>
    <div>☐ Would we act on it?</div>
   </div>
  </div>
  <div class="sticky" style="background:#F7C948;left:60px;top:390px;width:390px;transform:rotate(-3deg)">"we saved so much time!" … right? 🙃</div>
 </div>
 <div class="foot"><div class="mark">productflo<span>.ai</span></div><div class="tag">Questions first, drafts second →</div></div>
</div>"""

FLOW = BASE + """
<div class="wrap">
 <div class="pill">FOUNDERS & BUILDERS</div>
 <h1>Start with a question.<br><span class="t">Not a template.</span></h1>
 <div class="scene">
  <div class="card" style="position:absolute;left:0;top:10px;width:430px;padding:26px 30px">
   <div class="mono" style="color:#9aa0c3;font-size:22px;margin-bottom:14px">/planning-docs</div>
   <div style="font-size:24px;line-height:2;color:#cfd3ee">
    <div>📄 PRD_template.docx</div>
    <div>📄 Persona_template.docx</div>
    <div>📄 Strategy_v3.docx</div>
    <div>📄 Untitled document (4)</div>
   </div>
  </div>
  <div class="sticky" style="background:#F7C948;left:40px;top:300px;width:360px;transform:rotate(-3deg)">why does this doc even exist? 🤔</div>
  <div style="position:absolute;right:0;top:0;width:520px;display:flex;flex-direction:column;gap:14px">
   STEPS_HERE
  </div>
 </div>
 <div class="foot"><div class="mark">productflo<span>.ai</span></div><div class="tag">Free plan available →</div></div>
</div>"""

steps = [("1", "Ideate", "drop in the rough idea"), ("2", "Brainstorm", "guided questions"),
         ("3", "Summarise", "fix what's missing"), ("4", "Select template", "PRD, persona & more"),
         ("5", "Generate", "output with the thinking inside")]
rows = ""
for n, t, s in steps:
    hi = n == "3"
    rows += f"""<div class="card" style="display:flex;align-items:center;gap:20px;padding:18px 24px;{'border-color:#2DD4BF;background:#123436' if hi else ''}">
     <div style="width:52px;height:52px;border-radius:50%;background:{'#2DD4BF' if hi else '#7C5CFC'};color:#0D0E1A;font-weight:700;font-size:26px;display:flex;align-items:center;justify-content:center">{n}</div>
     <div><div style="font-size:29px;font-weight:700">{t}</div><div style="font-size:21px;color:#9aa0c3">{s}</div></div></div>"""
FLOW = FLOW.replace("STEPS_HERE", rows)

pages = {
    "productflo-linkedin-csv-export-request.png": CSV,
    "productflo-linkedin-ai-draft-review.png": AI,
    "productflo-linkedin-question-not-template.png": FLOW,
}
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1200, "height": 1200})
    for name, html in pages.items():
        pg.set_content("<!DOCTYPE html><html><body>" + html + "</body></html>")
        pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUT / name))
        print("wrote", name)
    b.close()
