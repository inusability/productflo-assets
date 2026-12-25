"""Render LinkedIn visuals for 30 Dec 2026 - 6 Jan 2027: 4 square images + a 9-slide carousel PDF (1080x1350).
Usage: python render_week_2026-12-25.py images/2026-12-25
"""
import pathlib, sys
from playwright.sync_api import sync_playwright
from brand_base import BASE

OUT = pathlib.Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
CSLUG = "decode-vague-brief"
CDIR = OUT / f"carousel-{CSLUG}"
CDIR.mkdir(exist_ok=True)

FOOT = '<div class="foot"><div class="mark">productflo<span>.ai</span></div><div class="tag">%s →</div></div>'

def page(pill, l1, l2, scene, tag):
    return BASE + f"""<div class="wrap"><div class="pill">{pill}</div>
    <h1 style="font-size:100px">{l1}<br><span class="t">{l2}</span></h1><div class="scene" style="margin-top:56px">{scene}</div>{FOOT % tag}</div>"""

# Wed 30 Dec: AI productivity = whole path to a usable answer (#79)
segs = [("Gather inputs", 230, "#7C5CFC88"), ("Gen", 64, "#2DD4BF"), ("Review", 190, "#7C5CFC88"), ("Fix the wrong section", 330, "#7C5CFC88")]
bar = "".join(f'<div style="width:{w}px;height:96px;background:{c};border-radius:12px;display:flex;align-items:center;justify-content:center;font-size:23px;font-weight:700;color:{"#0D0E1A" if c=="#2DD4BF" else "#fff"}">{t}</div>' for t, w, c in segs)
aiprod = f"""
<div class="card" style="position:absolute;left:0;top:0;width:1020px;padding:30px 36px">
 <div style="display:flex;justify-content:space-between;align-items:center">
  <span class="mono" style="color:#9aa0c3;font-size:22px">DEMO · "write a product brief"</span>
  <span style="background:#2DD4BF33;color:#5eead4;font-weight:700;font-size:22px;padding:6px 16px;border-radius:30px">⚡ Generated in 0:11</span></div>
 <div style="font-size:24px;color:#9aa0c3;margin-top:26px">The whole path to a usable answer</div>
 <div style="display:flex;gap:8px;margin-top:14px">{bar}</div>
 <div style="display:flex;gap:8px;margin-top:10px;font-size:19px;color:#9aa0c3"><span style="width:230px">before the prompt</span><span style="width:64px"></span><span style="width:190px">after</span><span>"that user need is made up"</span></div>
</div>
<div class="sticky" style="background:#F7C948;left:150px;top:350px;width:420px;font-size:34px;transform:rotate(-2.5deg)">the demo only timed this bit 👆</div>
<div class="sticky" style="background:#99F6E4;right:20px;top:370px;width:400px;font-size:34px;transform:rotate(2deg)">fast to generate ≠ fast to use</div>"""

# Thu 31 Dec: find the disagreement before another alignment meeting (#10)
mtgs = [("Mon", "Alignment: Project Atlas"), ("Wed", "Atlas alignment (cont.)"), ("Mon", "Atlas sync, re-align"), ("Thu", "Atlas alignment v4 🙃")]
mlist = "".join(f'<div style="display:flex;gap:16px;align-items:center;padding:12px 0;border-top:1px solid #ffffff12"><span class="mono" style="color:#A78BFA;width:52px;font-size:22px">{d}</span><span style="background:#7C5CFC44;border-left:5px solid #7C5CFC;padding:8px 14px;border-radius:6px;font-size:23px;flex:1">{t}</span></div>' for d, t in mtgs)
align = f"""
<div class="card" style="position:absolute;left:0;top:0;width:520px;padding:24px 30px">
 <div style="font-size:22px;color:#9aa0c3;font-weight:700">Calendar · next 2 weeks</div>
 <div style="margin-top:10px">{mlist}</div>
</div>
<div class="card" style="position:absolute;right:0;top:0;width:470px;padding:24px 28px;border-color:#2DD4BF88">
 <div style="font-size:22px;color:#2DD4BF;font-weight:700">Answer separately, in writing</div>
 <div style="font-size:25px;line-height:1.5;margin-top:12px">1. What problem, for whom?<br>2. What evidence?<br>3. Which trade-off won't you make?</div>
</div>
<div class="sticky" style="background:#F7C948;left:400px;top:430px;width:280px;transform:rotate(-3deg)">Sales: "deals"</div>
<div class="sticky" style="background:#C4B5FD;right:0;top:420px;width:300px;transform:rotate(2.5deg)">Support: "tickets"</div>
<div class="sticky" style="background:#99F6E4;right:20px;top:230px;width:420px;transform:rotate(-1.5deg)">…oh. Different problems. 💡</div>"""

# Mon 4 Jan: promo, one broad idea, three products (#102)
pers = [("Designer", "chasing estimate approvals"), ("Consultant", "tracking client sign-offs"), ("Writer", "following up unpaid invoices")]
pcards = "".join(f'<div class="card" style="position:absolute;left:430px;top:{i*165}px;width:330px;padding:24px 26px"><div style="font-size:26px;font-weight:700">{a}</div><div style="font-size:21px;color:#9aa0c3;margin-top:4px">{b}</div></div>' for i, (a, b) in enumerate(pers))
steps = ["Ideate", "Brainstorm", "Summarise", "Select Template", "Generate"]
flow = "".join(f'<div style="display:flex;align-items:center;gap:12px;padding:10px 0;font-size:22px"><span class="mono" style="width:34px;height:34px;border-radius:50%;background:{"#2DD4BF" if i<2 else "#7C5CFC55"};color:{"#0D0E1A" if i<2 else "#fff"};display:flex;align-items:center;justify-content:center;font-size:18px;font-weight:700">{i+1}</span>{s}</div>' for i, s in enumerate(steps))
promo = f"""
<div class="sticky" style="background:#F7C948;left:0;top:130px;width:330px;font-size:36px;transform:rotate(-3deg)">"a tool for freelancers"</div>
<div style="position:absolute;left:352px;top:190px;font-size:64px;color:#F7C948">→</div>
{pcards}
<div class="card" style="position:absolute;right:0;top:0;width:220px;padding:18px 20px;border-color:#2DD4BF88">
 <div style="font-size:19px;color:#2DD4BF;font-weight:700">ProductFlo.ai</div>
 <div style="margin-top:4px">{flow}</div>
</div>
<div class="sticky" style="background:#99F6E4;right:0;top:400px;width:220px;font-size:25px;padding:16px 20px;transform:rotate(2deg)">free plan ✓</div>
<div style="position:absolute;left:0;top:400px;width:360px;font-family:'Comic Relief';color:#A78BFA;font-size:30px;line-height:1.3;transform:rotate(-1deg)">which freelancer? which task? 🤔</div>"""

# Wed 6 Jan: senior's edge = learnable questions (#63)
qs = ["Who is this actually for?", "What if the approver is on leave?", "What would make us stop?", "What happens when it fails?", "Is this one different? Why?"]
qlist = "".join(f'<div style="padding:15px 0;border-bottom:1px solid #ffffff12;font-size:28px">☐ {q}</div>' for q in qs)
learn = f"""
<div class="card" style="position:absolute;left:0;top:0;width:600px;padding:24px 32px">
 <div style="font-size:22px;color:#F7C948;font-weight:700">‹ Notes</div>
 <div style="font-size:30px;font-weight:700;margin-top:8px">Questions the senior PM asks</div>
 <div style="margin-top:8px">{qlist}</div>
</div>
<div class="sticky" style="background:#F7C948;right:0;top:20px;width:340px;transform:rotate(3deg)">not talent. a habit. ✍️</div>
<div class="sticky" style="background:#C4B5FD;right:20px;top:230px;width:330px;transform:rotate(-2deg)">try them on my own work</div>
<div class="sticky" style="background:#99F6E4;right:50px;top:420px;width:300px;transform:rotate(1.5deg)">steal these 👀</div>"""

pages = {
    "productflo-linkedin-ai-fast-to-generate.png": page("PRODUCT TEAMS", "Fast to generate.", "Slow to use.", aiprod, "Measure the whole path"),
    "productflo-linkedin-find-the-disagreement.png": page("PRODUCT LEADS", "Skip meeting #5.", "Find the disagreement.", align, "Ask 3 questions first"),
    "productflo-linkedin-one-idea-three-products.png": page("FREE PLAN", "One idea.", "Three products.", promo, "Narrow it at productflo.ai"),
    "productflo-linkedin-learnable-questions.png": page("CAREER PIVOTERS", "Their secret?", "Learnable questions.", learn, "Write the questions down"),
}

# ---------- Carousel 1080x1350: decode a vague brief (#44) ----------
N = 9
CBASE = BASE.replace("width:1200px;height:1200px", "width:1080px;height:1350px")
def slide(n, body, tag="Swipe"):
    num = f'<div class="mono" style="position:absolute;top:70px;right:80px;color:#9aa0c3;font-size:26px">{n}/{N}</div>'
    return CBASE + num + f'<div class="wrap" style="inset:90px 80px"><div style="flex:1;display:flex;flex-direction:column;justify-content:center;padding-bottom:40px">{body}</div>{FOOT % tag}</div>'

def step(n, title, text, ex):
    return slide(n, f"""<div class="pill">STEP {n-2}</div>
     <h1 style="font-size:112px">{title}</h1>
     <div style="font-size:46px;line-height:1.4;color:#cfd3ee;margin-top:40px">{text}</div>
     <div class="card" style="margin-top:50px;padding:36px 40px;font-size:40px;line-height:1.45"><span style="color:#2DD4BF;font-weight:700">Example → </span>{ex}</div>""")

who = [("#F7C948", "Ops lead", "\"faster exports\""), ("#C4B5FD", "Finance", "\"clearer summaries\""), ("#99F6E4", "Accounts", "\"fewer manual steps\"")]
whocards = "".join(f'<div class="card" style="display:flex;align-items:center;gap:26px;padding:28px 34px;margin-top:22px"><span style="width:26px;height:26px;border-radius:50%;background:{c}"></span><span style="font-size:44px;font-weight:700;width:300px">{a}</span><span style="font-size:44px;color:#cfd3ee">{b}</span></div>' for c, a, b in who)

slides = [
 slide(1, """<div class="pill">SAVE THIS</div>
   <h1 style="font-size:120px;margin-top:50px">"Make reporting easier."</h1>
   <div style="font-family:Anton;font-size:84px;color:#2DD4BF;text-transform:uppercase;margin-top:34px;line-height:1.05">5 words.<br>3 different projects.</div>
   <div style="font-size:46px;color:#cfd3ee;margin-top:50px;line-height:1.35">How to decode a vague brief before the first sketch. 5 steps →</div>"""),
 slide(2, f"""<div class="pill">THE TRAP</div>
   <h1 style="font-size:104px">Everyone agreed.<br><span class="t">On different things.</span></h1>
   <div style="margin-top:30px">{whocards}</div>
   <div style="font-size:44px;line-height:1.4;color:#cfd3ee;margin-top:40px">Design first, and the first review is where everyone finds out.</div>"""),
 step(3, "Underline the<br>vague words", "Easier, better, simpler, intuitive. Each one hides a choice.", "\"Make reporting <u>easier</u>.\" Easier for whom? Easier how?"),
 step(4, "Ask who does<br>the task, and why", "Name the person and what the report is for.", "Finance prepares a monthly summary for leadership."),
 step(5, "Find where it<br>gets hard", "Locate the exact moment the current way breaks.", "Numbers get copied by hand from three exports into slides."),
 step(6, "Split it into<br>separate problems", "Write each reading of the brief as its own problem.", "Slow exports. Unclear summaries. Manual copying. Three briefs, not one."),
 step(7, "Get one picked<br>before you sketch", "Ask the client which problem this project solves first.", "\"For this phase: remove the manual copying before the monthly review.\""),
 slide(8, """<div class="pill">BEFORE → AFTER</div>
   <div class="card" style="margin-top:50px;padding:34px 38px"><div style="color:#9aa0c3;font-size:30px">BEFORE</div><div style="font-size:52px;font-weight:700;margin-top:10px">"Make reporting easier."</div></div>
   <div style="font-size:64px;text-align:center;color:#F7C948;margin:24px 0">↓</div>
   <div class="card" style="padding:34px 38px;border-color:#2DD4BF"><div style="color:#2DD4BF;font-size:30px">AFTER</div><div style="font-size:44px;line-height:1.42;margin-top:10px">Finance shouldn't have to copy numbers by hand from three exports to build the monthly summary.</div></div>
   <div style="font-size:30px;color:#9aa0c3;margin-top:24px">Illustrative example</div>"""),
 slide(9, """<div class="pill">YOUR TURN</div>
   <h1 style="font-size:108px;margin-top:40px">Decode the brief<br><span class="t">before the pixels.</span></h1>
   <div style="font-size:46px;line-height:1.45;color:#cfd3ee;margin-top:44px">Take the vaguest line in your current brief. Run it through the 5 steps.<br><br>ProductFlo.ai's guided Brainstorm step is built to help you ask questions like these.</div>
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
        f = CDIR / f"productflo-linkedin-carousel-vague-brief-slide-{i}.png"
        cp.screenshot(path=str(f)); pngs.append(f)
    b.close()

from PIL import Image
ims = [Image.open(f).convert("RGB") for f in pngs]
pdf = OUT / f"productflo-linkedin-carousel-{CSLUG}.pdf"
ims[0].save(pdf, save_all=True, append_images=ims[1:], resolution=72)
print("wrote", pdf.name)
