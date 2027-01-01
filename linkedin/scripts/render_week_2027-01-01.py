"""Render LinkedIn visuals for 7-13 Jan 2027: 4 square images + a 9-slide carousel PDF (1080x1350).
Usage: python render_week_2027-01-01.py images/2027-01-01
"""
import pathlib, sys
from playwright.sync_api import sync_playwright
from brand_base import BASE

OUT = pathlib.Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
CSLUG = "saw-vs-think"
CDIR = OUT / f"carousel-{CSLUG}"
CDIR.mkdir(exist_ok=True)

FOOT = '<div class="foot"><div class="mark">productflo<span>.ai</span></div><div class="tag">%s →</div></div>'

def page(pill, l1, l2, scene, tag):
    return BASE + f"""<div class="wrap"><div class="pill">{pill}</div>
    <h1 style="font-size:100px">{l1}<br><span class="t">{l2}</span></h1><div class="scene" style="margin-top:56px">{scene}</div>{FOOT % tag}</div>"""

# Thu 7 Jan: a roadmap needs reasons (#17)
rows = [("Q1", "Search improvements", 380), ("Q2", "New dashboard", 300), ("Q3", "AI assistant", 340)]
rlist = "".join(f'''<div style="display:flex;align-items:center;gap:16px;padding:14px 0;border-top:1px solid #ffffff12">
 <span class="mono" style="color:#A78BFA;width:44px;font-size:24px">{q}</span>
 <span style="width:{w}px;background:#7C5CFC55;border-left:5px solid #7C5CFC;padding:12px 16px;border-radius:6px;font-size:24px">{t}</span>
 <span style="margin-left:auto;width:120px;text-align:center;font-family:'Comic Relief';font-size:34px;color:#F7C948">?</span></div>''' for q, t, w in rows)
road = f"""
<div class="card" style="position:absolute;left:0;top:0;width:640px;padding:24px 30px">
 <div style="display:flex;justify-content:space-between;font-size:22px;color:#9aa0c3;font-weight:700"><span>Roadmap 2027</span><span style="width:120px;text-align:center">Why?</span></div>
 <div style="margin-top:10px">{rlist}</div>
</div>
<div class="sticky" style="background:#F7C948;right:0;top:0;width:330px;transform:rotate(3deg)">why these three, in this order? 🤔</div>
<div class="sticky" style="background:#C4B5FD;right:30px;top:205px;width:280px;transform:rotate(-2deg)">evidence: ???</div>
<div class="card" style="position:absolute;left:0;top:380px;width:900px;padding:22px 28px;border-color:#2DD4BF88">
 <div style="font-size:22px;color:#2DD4BF;font-weight:700">Per line, before leadership sees it</div>
 <div style="font-size:25px;line-height:1.5;margin-top:8px">✓ Which user problem?&nbsp;&nbsp;✓ Which direction?&nbsp;&nbsp;✓ Why now?</div>
</div>"""

# Fri 8 Jan: one word, three meanings (#6)
means = [("Product", "\"finished signup\"", "#F7C948"), ("Design", "\"reached first value\"", "#C4B5FD"), ("Sales", "\"converted to paid\"", "#99F6E4")]
mcards = "".join(f'<div class="card" style="position:absolute;left:470px;top:{i*128}px;width:540px;padding:20px 26px;display:flex;align-items:center;gap:18px"><span style="width:20px;height:20px;border-radius:50%;background:{c}"></span><span style="font-size:27px;font-weight:700;width:130px">{a}</span><span style="font-size:25px;color:#cfd3ee">{b}</span></div>' for i, (a, b, c) in enumerate(means))
act = f"""
<div class="sticky" style="background:#F7C948;left:0;top:115px;width:340px;font-size:42px;text-align:center;transform:rotate(-3deg)">ACTIVATION</div>
<div style="position:absolute;left:372px;top:125px;font-size:64px;color:#F7C948">→</div>
{mcards}
<div class="card" style="position:absolute;left:0;top:420px;width:720px;padding:22px 28px;border-color:#2DD4BF88">
 <div style="font-size:22px;color:#2DD4BF;font-weight:700">Agreed definition</div>
 <div style="font-size:26px;margin-top:8px">Activation = <span class="mono" style="color:#F7C948">[which user]</span> does <span class="mono" style="color:#F7C948">[which action]</span> by <span class="mono" style="color:#F7C948">[which moment]</span></div>
</div>
<div class="sticky" style="background:#99F6E4;right:0;top:420px;width:270px;font-size:27px;transform:rotate(2.5deg)">same word,<br>three roadmaps</div>"""

# Mon 11 Jan: promo, the PRD comes last (#88)
steps = ["Ideate", "Brainstorm", "Summarise", "Select Template", "Generate"]
flow = "".join(f'<div style="display:flex;align-items:center;gap:14px;padding:9px 0;font-size:25px"><span class="mono" style="width:38px;height:38px;border-radius:50%;background:{"#2DD4BF" if i<3 else "#7C5CFC"};color:{"#0D0E1A" if i<3 else "#fff"};display:flex;align-items:center;justify-content:center;font-size:20px;font-weight:700">{i+1}</span>{s}</div>' + ('<div style="font-size:18px;color:#2DD4BF;letter-spacing:2px;padding:2px 0 8px 52px">▲ THINKING</div>' if i == 2 else '') for i, s in enumerate(steps))
prd = f"""
<div class="card" style="position:absolute;left:0;top:10px;width:460px;height:520px;padding:28px 32px">
 <div style="font-size:30px;font-weight:700">PRD v1</div>
 {''.join(f'<div style="height:16px;background:#ffffff14;border-radius:8px;margin-top:22px;width:{w}%"></div>' for w in (92, 80, 88, 60, 85, 70, 90, 55))}
</div>
<div class="sticky" style="background:#F7C948;left:40px;top:120px;width:300px;transform:rotate(-4deg)">who is this for?</div>
<div class="sticky" style="background:#C4B5FD;left:190px;top:270px;width:280px;transform:rotate(3deg)">what's hard today?</div>
<div class="sticky" style="background:#99F6E4;left:20px;top:400px;width:300px;transform:rotate(-2deg)">which assumption?</div>
<div class="card" style="position:absolute;right:0;top:0;width:470px;padding:22px 30px;border-color:#2DD4BF88">
 <div style="font-size:22px;color:#2DD4BF;font-weight:700">ProductFlo.ai</div>
 <div style="margin-top:6px">{flow}</div>
 <div style="font-size:18px;color:#A78BFA;letter-spacing:2px;padding:4px 0 0 52px">▲ OUTPUT, LAST</div>
</div>
<div class="sticky" style="background:#F7C948;right:20px;top:430px;width:220px;font-size:27px;padding:16px 20px;transform:rotate(2deg)">free plan ✓</div>"""

# Wed 13 Jan: "too busy" isn't a brief (#54)
tiles = "".join(f'<div style="background:{c};border-radius:8px;height:{h}px"></div>' for c, h in [("#7C5CFC55", 70), ("#2DD4BF44", 70), ("#F7C94844", 70), ("#A78BFA44", 70), ("#7C5CFC44", 110), ("#2DD4BF33", 110), ("#A78BFA55", 110), ("#F7C94833", 110), ("#7C5CFC33", 80), ("#2DD4BF55", 80), ("#A78BFA33", 80), ("#7C5CFC55", 80)])
busy = f"""
<div class="card" style="position:absolute;left:0;top:0;width:540px;padding:22px 24px">
 <div style="font-size:20px;color:#9aa0c3;font-weight:700">Dashboard · v2</div>
 <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:12px">{tiles}</div>
</div>
<div style="position:absolute;left:30px;top:395px;background:#fff;color:#0D0E1A;font-size:26px;font-weight:600;padding:16px 22px;border-radius:18px 18px 18px 4px;box-shadow:0 18px 34px rgba(0,0,0,.45)">Client: "feels too busy" 🤔</div>
<div class="card" style="position:absolute;right:0;top:0;width:440px;padding:24px 28px;border-color:#2DD4BF88">
 <div style="font-size:22px;color:#2DD4BF;font-weight:700">Agree before the review</div>
 <div style="font-size:24px;line-height:1.5;margin-top:10px">1. What is the user trying to do here?<br>2. What should they notice first?<br>3. What evidence shapes the hierarchy?</div>
</div>
<div class="sticky" style="background:#F7C948;left:440px;top:420px;width:230px;transform:rotate(-3deg)">busy for whom?</div>
<div class="sticky" style="background:#C4B5FD;right:0;top:400px;width:340px;font-size:27px;transform:rotate(2deg)">round 3:<br>"now it feels empty" 🙃</div>"""

pages = {
    "productflo-linkedin-roadmap-needs-reasons.png": page("PRODUCT LEADS", "Project names", "aren't reasons.", road, "Give every line a reason"),
    "productflo-linkedin-one-word-three-meanings.png": page("SAAS TEAMS", "One word.", "Three meanings.", act, "Define it before you plan"),
    "productflo-linkedin-prd-comes-last.png": page("FREE PLAN", "The PRD", "comes last.", prd, "Think first at productflo.ai"),
    "productflo-linkedin-too-busy-isnt-a-brief.png": page("DESIGN AGENCIES", "\"Too busy\"", "isn't a brief.", busy, "Agree the purpose first"),
}

# ---------- Carousel 1080x1350: observation vs interpretation (#22) ----------
N = 9
CBASE = BASE.replace("width:1200px;height:1200px", "width:1080px;height:1350px")
def slide(n, body, tag="Swipe"):
    num = f'<div class="mono" style="position:absolute;top:70px;right:80px;color:#9aa0c3;font-size:26px">{n}/{N}</div>'
    return CBASE + num + f'<div class="wrap" style="inset:90px 80px"><div style="flex:1;display:flex;flex-direction:column;justify-content:center;padding-bottom:40px">{body}</div>{FOOT % tag}</div>'

def step(n, title, text, ex):
    return slide(n, f"""<div class="pill">STEP {n-2}</div>
     <h1 style="font-size:108px">{title}</h1>
     <div style="font-size:46px;line-height:1.4;color:#cfd3ee;margin-top:40px">{text}</div>
     <div class="card" style="margin-top:50px;padding:36px 40px;font-size:44px;line-height:1.45"><span style="color:#2DD4BF;font-weight:700">Example → </span>{ex}</div>""")

def col(label, color, text):
    return f'<div class="card" style="flex:1;padding:30px 30px;border-color:{color}"><div style="color:{color};font-size:32px;font-weight:700;letter-spacing:2px">{label}</div><div style="font-size:44px;line-height:1.4;margin-top:14px">{text}</div></div>'

slides = [
 slide(1, """<div class="pill">SAVE THIS</div>
   <h1 style="font-size:124px;margin-top:50px">They opened<br>a spreadsheet.</h1>
   <div style="font-family:Anton;font-size:90px;color:#2DD4BF;text-transform:uppercase;margin-top:34px;line-height:1.05">Is that a finding?</div>
   <div style="font-size:48px;color:#cfd3ee;margin-top:50px;line-height:1.35">How to keep what you saw apart from what you think it means. 5 steps →</div>"""),
 slide(2, f"""<div class="pill">THE TRAP</div>
   <div class="card" style="margin-top:44px;padding:34px 38px"><div style="color:#9aa0c3;font-size:32px">Research notes</div><div style="font-size:52px;font-weight:700;margin-top:10px;line-height:1.3">"Users need to compare options side by side."</div></div>
   <div style="font-size:60px;text-align:center;color:#F7C948;margin:20px 0">↓ is really ↓</div>
   <div style="display:flex;gap:24px">{col("SAW", "#2DD4BF", "Switched to a spreadsheet")}{col("THINK", "#A78BFA", "Needs to compare options")}</div>
   <div style="font-size:44px;line-height:1.4;color:#cfd3ee;margin-top:40px">Two things glued together.</div>"""),
 step(3, "Write what<br>you saw", "Only what happened: actions, words, screens.", "Copied 3 prices from the product into a spreadsheet."),
 step(4, "Write what you<br>think, separately", "Put it in its own column and label it a guess.", "Maybe: needs to compare options side by side."),
 step(5, "List other<br>explanations", "At least two more that fit the same observation.", "Didn't trust the on-screen numbers. Manager wants it in a sheet."),
 step(6, "Ask what would<br>tell them apart", "Plan the question or observation that separates them.", "Next session: ask what happens to the spreadsheet afterwards."),
 step(7, "Decide only what<br>the evidence supports", "Keep the rest as open questions, not findings.", "Finding for now: people leave the product to compare. Why is still open."),
 slide(8, f"""<div class="pill">THE HABIT</div>
   <h1 style="font-size:104px;margin-top:30px">Two columns.<br><span class="t">Every time.</span></h1>
   <div style="display:flex;gap:24px;margin-top:50px">{col("SAW", "#2DD4BF", "What happened.<br>Facts you could film.")}{col("THINK", "#A78BFA", "What it might mean.<br>One guess of several.")}</div>
   <div style="font-size:32px;color:#9aa0c3;margin-top:30px">Illustrative example</div>"""),
 slide(9, """<div class="pill">YOUR TURN</div>
   <h1 style="font-size:108px;margin-top:40px">Split your notes<br><span class="t">before you decide.</span></h1>
   <div style="font-size:48px;line-height:1.45;color:#cfd3ee;margin-top:44px">Take one "finding" from your last research notes. Split it into SAW and THINK.<br><br>Structured thinking like this is what ProductFlo.ai is built around.</div>
   <div style="font-size:50px;font-weight:700;color:#F7C948;margin-top:50px">productflo.ai · free plan</div>""", tag="Follow for more"),
]
assert len(slides) == N

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1200, "height": 1200})
    for name, html in pages.items():
        pg.set_content("<!DOCTYPE html><html><body>" + html + "</body></html>")
        pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUT / name))
        print("wrote", name)
    cp = b.new_page(viewport={"width": 1080, "height": 1350})
    pngs = []
    for i, html in enumerate(slides, 1):
        cp.set_content("<!DOCTYPE html><html><body>" + html + "</body></html>")
        cp.wait_for_timeout(300)
        f = CDIR / f"productflo-linkedin-carousel-saw-vs-think-slide-{i}.png"
        cp.screenshot(path=str(f)); pngs.append(f)
    b.close()

from PIL import Image
ims = [Image.open(f).convert("RGB") for f in pngs]
pdf = OUT / f"productflo-linkedin-carousel-{CSLUG}.pdf"
ims[0].save(pdf, save_all=True, append_images=ims[1:], resolution=72)
print("wrote", pdf.name)
