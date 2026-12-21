"""Render LinkedIn visuals for 22-29 Dec 2026: 4 square images + a 9-slide carousel PDF (1080x1350).
Usage: python render_week_2026-12-21.py images/2026-12-21
"""
import pathlib, sys
from playwright.sync_api import sync_playwright
from brand_base import BASE

OUT = pathlib.Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
CDIR = OUT / "carousel-assumption-to-question"
CDIR.mkdir(exist_ok=True)

FOOT = '<div class="foot"><div class="mark">productflo<span>.ai</span></div><div class="tag">%s →</div></div>'

def page(pill, l1, l2, scene, tag):
    return BASE + f"""<div class="wrap"><div class="pill">{pill}</div>
    <h1>{l1}<br><span class="t">{l2}</span></h1><div class="scene" style="margin-top:64px">{scene}</div>{FOOT % tag}</div>"""

# Tue 22: blocked ticket waiting on a product decision (#16)
comments = [("Dev", "Still waiting on a decision on rejections."), ("PM", "Can we add another dev to speed it up?"),
            ("Dev", "…it's not a capacity thing 😬")]
thread = "".join(f'<div style="display:flex;gap:14px;padding:12px 0;border-top:1px solid #ffffff12;font-size:23px"><span class="mono" style="color:#A78BFA;width:48px">{w}</span><span style="color:#cfd3ee">{t}</span></div>' for w, t in comments)
blocked = f"""
<div class="card" style="position:absolute;left:0;top:0;width:610px;padding:26px 32px">
 <div style="display:flex;justify-content:space-between;align-items:center"><span class="mono" style="color:#9aa0c3;font-size:22px">APPR-214</span>
  <span style="background:#ef444433;color:#fca5a5;font-weight:700;font-size:19px;padding:6px 14px;border-radius:30px">BLOCKED · 9 days</span></div>
 <div style="font-size:30px;font-weight:700;margin-top:12px">Approval flow: reject &amp; resubmit</div>
 <div style="display:flex;gap:10px;margin-top:14px;font-size:19px;color:#9aa0c3"><span>Estimate: <s>3</s> <s>5</s> 8</span><span>·</span><span>Due: <s>Dec 4</s> <s>Dec 11</s> ?</span></div>
 <div style="margin-top:16px">{thread}</div>
</div>
<div class="sticky" style="background:#F7C948;right:0;top:10px;width:330px;transform:rotate(3deg)">who can approve this? 🤷</div>
<div class="sticky" style="background:#99F6E4;right:20px;top:220px;width:330px;transform:rotate(-2.5deg)">can it be undone?</div>
<div class="sticky" style="background:#C4B5FD;right:60px;top:400px;width:400px;transform:rotate(2deg)">what if it's rejected halfway?</div>"""

# Wed 23: "make it intuitive" (#53)
frame = """
<div class="card" style="position:absolute;left:0;top:0;width:560px;height:520px;padding:24px 28px">
 <div style="display:flex;gap:8px"><span style="width:14px;height:14px;border-radius:50%;background:#ef4444"></span><span style="width:14px;height:14px;border-radius:50%;background:#F7C948"></span><span style="width:14px;height:14px;border-radius:50%;background:#2DD4BF"></span>
 <span class="mono" style="margin-left:12px;color:#9aa0c3;font-size:19px">Approvals_v6_FINAL_final.fig</span></div>
 <div style="display:flex;gap:16px;margin-top:22px">
  <div style="width:130px;display:flex;flex-direction:column;gap:12px">""" + "".join('<div style="height:20px;border-radius:5px;background:#ffffff14"></div>' for _ in range(6)) + """</div>
  <div style="flex:1;display:flex;flex-direction:column;gap:14px">
   <div style="height:34px;border-radius:6px;background:#7C5CFC55"></div>""" + "".join('<div style="height:52px;border-radius:8px;background:#ffffff0f;border:1px solid #ffffff14"></div>' for _ in range(5)) + """
   <div style="display:flex;gap:10px"><div style="flex:1;height:40px;border-radius:8px;background:#2DD4BF88"></div><div style="flex:1;height:40px;border-radius:8px;border:1px solid #ffffff33"></div></div>
  </div></div>
</div>
<div class="card" style="position:absolute;right:0;top:20px;width:430px;padding:22px 26px;border-color:#F7C94888">
 <div style="font-size:20px;color:#9aa0c3"><b style="color:#fff">Client</b> · Fri 5:47 PM</div>
 <div style="font-size:27px;line-height:1.4;margin-top:10px">Love the direction! Can we just make it more <b style="color:#F7C948">intuitive</b>? 🙏</div>
</div>
<div class="sticky" style="background:#99F6E4;right:30px;top:230px;width:360px;transform:rotate(2.5deg)">intuitive… for doing <u>what</u>? 🤔</div>
<div class="sticky" style="background:#F7C948;right:0;top:400px;width:390px;transform:rotate(-2deg)">and what if they get it wrong?</div>"""

# Thu 24: promo — notes app to plan (#101)
notes = [("app idea?? 🤔", "Mar 14"), ("onboarding thing (fix??)", "May 2"), ("B2B version of this", "Jul 30"), ("pricing?? figure out", "Sep 9"), ("rename app (again)", "Oct 21")]
nlist = "".join(f'<div style="padding:13px 0;border-bottom:1px solid #ffffff12"><div style="font-size:25px;font-weight:700">{t}</div><div style="font-size:18px;color:#9aa0c3;margin-top:3px">{d} · No additional text</div></div>' for t, d in notes)
steps = ["Ideate", "Brainstorm", "Summarise", "Select Template", "Generate"]
flow = "".join(f'<div style="display:flex;align-items:center;gap:14px;padding:10px 0;font-size:25px"><span class="mono" style="width:38px;height:38px;border-radius:50%;background:{"#2DD4BF" if i==0 else "#7C5CFC55"};color:{"#0D0E1A" if i==0 else "#fff"};display:flex;align-items:center;justify-content:center;font-size:20px;font-weight:700">{i+1}</span>{s}</div>' for i, s in enumerate(steps))
promo = f"""
<div class="card" style="position:absolute;left:0;top:0;width:480px;padding:22px 30px">
 <div style="font-size:22px;color:#F7C948;font-weight:700">‹ Notes</div>
 <div style="margin-top:6px">{nlist}</div>
</div>
<div style="position:absolute;left:500px;top:150px;font-size:64px;color:#F7C948">→</div>
<div class="card" style="position:absolute;right:0;top:20px;width:400px;padding:24px 30px;border-color:#2DD4BF88">
 <div style="font-size:22px;color:#2DD4BF;font-weight:700">ProductFlo.ai flow</div>
 <div style="margin-top:8px">{flow}</div>
</div>
<div class="sticky" style="background:#F7C948;right:40px;top:440px;width:310px;font-size:25px;padding:18px 22px;transform:rotate(-2deg)">free plan ✓</div>"""

# Mon 28: assumption cost grows (#32)
deps = [("Billing logic", 0), ("Permissions model", 120), ("Pricing page", 240), ("3 customer contracts", 360)]
dcards = "".join(f'<div class="card" style="position:absolute;right:0;top:{y}px;width:470px;padding:18px 26px;font-size:26px;display:flex;justify-content:space-between"><span>{t}</span><span class="mono" style="color:#F7C948">🔒</span></div>' for t, y in deps)
founders = f"""
<div style="position:absolute;left:0;top:0;width:470px;height:520px;border-radius:18px;background:#f4f4f6;box-shadow:0 30px 60px rgba(0,0,0,.45)">
 <div class="mono" style="position:absolute;top:16px;left:22px;color:#555;font-size:19px">WHITEBOARD · week 1</div>
 <div class="sticky" style="background:#F7C948;left:60px;top:120px;width:300px;transform:rotate(-3deg)">customers pay per seat</div>
 <div style="position:absolute;left:70px;top:360px;font-family:'Comic Relief';color:#7C5CFC;font-size:26px;transform:rotate(-2deg)">peel off anytime ✌️</div>
</div>
<div class="mono" style="position:absolute;left:490px;top:10px;color:#9aa0c3;font-size:19px">6 months later</div>
<div style="position:absolute;top:40px;left:0;right:0;bottom:0">{dcards}</div>"""

pages = {
    "productflo-linkedin-blocked-ticket-unmade-decision.png": page("PRODUCT &amp; PROJECT LEADS", "Not a slow team.", "An unmade decision.", blocked, "Find who owns the answer"),
    "productflo-linkedin-make-it-intuitive.png": page("DESIGNERS &amp; AGENCIES", "\"Make it intuitive.\"", "For which task?", frame, "Brief the task first"),
    "productflo-linkedin-notes-app-to-plan.png": page("FREE PLAN", "From notes app", "to a real plan.", promo, "Start at productflo.ai"),
    "productflo-linkedin-assumption-cost-grows.png": page("FOUNDERS", "Cheap on a sticky.", "Costly in production.", founders, "Test it before you build"),
}

# ---------- Carousel 1080x1350 ----------
N = 9
CBASE = BASE.replace("width:1200px;height:1200px", "width:1080px;height:1350px")
def slide(n, body, tag="Swipe"):
    num = f'<div class="mono" style="position:absolute;top:70px;right:80px;color:#9aa0c3;font-size:26px">{n}/{N}</div>'
    return CBASE + num + f'<div class="wrap" style="inset:90px 80px"><div style="flex:1;display:flex;flex-direction:column;justify-content:center;padding-bottom:40px">{body}</div>{FOOT % tag}</div>'

def step(n, title, text, ex):
    return slide(n, f"""<div class="pill">STEP {n-2}</div>
     <h1 style="font-size:116px">{title}</h1>
     <div style="font-size:46px;line-height:1.4;color:#cfd3ee;margin-top:40px">{text}</div>
     <div class="card" style="margin-top:50px;padding:36px 40px;font-size:40px;line-height:1.45"><span style="color:#2DD4BF;font-weight:700">Example → </span>{ex}</div>""")

slides = [
 slide(1, """<div class="pill">SAVE THIS</div>
   <h1 style="font-size:104px;margin-top:50px">"People leave because setup takes too long."</h1>
   <div style="font-family:Anton;font-size:84px;color:#2DD4BF;text-transform:uppercase;margin-top:34px;line-height:1.05">Is a guess,<br>not a finding.</div>
   <div style="font-size:44px;color:#cfd3ee;margin-top:50px;line-height:1.35">Turn any assumption into a question you can investigate. 5 steps →</div>"""),
 slide(2, """<div class="pill">THE TRAP</div>
   <h1 style="font-size:104px">Plausible beats checked. Every time.</h1>
   <div style="font-size:48px;line-height:1.45;color:#cfd3ee;margin-top:44px">The explanation sounds right, so the team jumps straight to the fix: "remove some steps".<br><br>Nobody asks whether the steps were ever the problem.</div>"""),
 step(3, "Write it down,<br>word for word", "Vague beliefs can't be tested. Sentences can.", "\"People leave because setup takes too long.\""),
 step(4, "Find the<br>moment", "Where exactly do people stop?", "Most drop at step 3 of 5: \"Connect your company data\"."),
 step(5, "Ask what they're<br>trying to do", "What decision is the person making right there?", "They're deciding whether to give a new tool access to company data."),
 step(6, "Find another<br>explanation", "List at least one other story that fits the same facts.", "They're not short on time. They're unsure it's safe, or whether they can undo it."),
 step(7, "Decide what would<br>tell them apart", "What evidence would favour one explanation over the other?", "Watch a few real setups. Do people pause over effort, or over trust?"),
 slide(8, """<div class="pill">BEFORE → AFTER</div>
   <div class="card" style="margin-top:50px;padding:34px 38px"><div style="color:#9aa0c3;font-size:28px">BEFORE</div><div style="font-size:48px;font-weight:700;margin-top:10px">"Setup takes too long."</div></div>
   <div style="font-size:64px;text-align:center;color:#F7C948;margin:24px 0">↓</div>
   <div class="card" style="padding:34px 38px;border-color:#2DD4BF"><div style="color:#2DD4BF;font-size:28px">AFTER</div><div style="font-size:44px;line-height:1.42;margin-top:10px">People stop at the data-connection step. Is it effort or trust? We'll watch real setups before we cut a single step.</div></div>
   <div style="font-size:28px;color:#9aa0c3;margin-top:24px">Illustrative example</div>"""),
 slide(9, """<div class="pill">YOUR TURN</div>
   <h1 style="font-size:108px;margin-top:40px">A good question<br><span class="t">beats a confident guess.</span></h1>
   <div style="font-size:46px;line-height:1.45;color:#cfd3ee;margin-top:44px">Pick one belief your team treats as fact. Run it through the 5 steps.<br><br>ProductFlo.ai's guided Brainstorm step is built to help you ask questions like these.</div>
   <div style="font-size:48px;font-weight:700;color:#F7C948;margin-top:50px">productflo.ai · free plan</div>""", tag="Follow for more"),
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
        f = CDIR / f"productflo-linkedin-carousel-assumption-slide-{i}.png"
        cp.screenshot(path=str(f)); pngs.append(f)
    b.close()

from PIL import Image
ims = [Image.open(f).convert("RGB") for f in pngs]
pdf = OUT / "productflo-linkedin-carousel-assumption-to-question.pdf"
ims[0].save(pdf, save_all=True, append_images=ims[1:], resolution=72)
print("wrote", pdf.name)
