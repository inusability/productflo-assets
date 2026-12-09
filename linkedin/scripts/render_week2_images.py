"""Render week-2 LinkedIn visuals: 4 square images + a 9-slide carousel PDF (1080x1350)."""
import pathlib, sys
from playwright.sync_api import sync_playwright
from brand_base import BASE

OUT = pathlib.Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)

FOOT = '<div class="foot"><div class="mark">productflo<span>.ai</span></div><div class="tag">%s →</div></div>'

def page(pill, l1, l2, scene, tag):
    return BASE + f"""<div class="wrap"><div class="pill">{pill}</div>
    <h1>{l1}<br><span class="t">{l2}</span></h1><div class="scene">{scene}</div>{FOOT % tag}</div>"""

# Tue: backlog vs strategy
rows = ["Dark mode", "Export to PDF", "Fix login timeout", "CEO's idea: AI chatbot", "Slack integration",
        "Bulk edit", "Refactor billing", "Customer X: custom field"]
items = "".join(f'<div style="display:flex;justify-content:space-between;padding:11px 0;border-bottom:1px solid #ffffff12;font-size:23px"><span>{r}</span><span class="mono" style="color:#A78BFA">P1</span></div>' for r in rows)
backlog = f"""
<div class="card" style="position:absolute;left:0;top:0;width:560px;padding:24px 32px">
 <div style="display:flex;justify-content:space-between;font-size:22px;color:#9aa0c3"><b style="color:#fff">Backlog</b><span class="mono">247 items</span></div>
 <div style="margin-top:8px">{items}</div>
 <div style="text-align:center;color:#9aa0c3;font-size:22px;padding-top:12px">+ 239 more…</div>
</div>
<div class="sticky" style="background:#F7C948;right:10px;top:20px;width:380px;transform:rotate(3deg)">everything is P1 🙃</div>
<div class="card" style="position:absolute;right:0;top:230px;width:420px;padding:26px 30px;border-color:#2DD4BF77">
 <div style="color:#2DD4BF;font-weight:700;font-size:24px">Strategy.doc</div>
 <div style="font-size:23px;line-height:1.9;margin-top:10px;color:#cfd3ee">
  <div>Who we serve: <span style="color:#F7C948">?</span></div>
  <div>Outcome this quarter: <span style="color:#F7C948">?</span></div>
  <div>What we won't do: <span style="color:#F7C948">?</span></div></div>
</div>"""

# Wed: beautiful filter panel vs actual need
chips = "".join(f'<span style="background:#7C5CFC33;color:#C4B5FD;padding:7px 14px;border-radius:30px;font-size:19px">{c}</span>' for c in
                ["Status", "Owner", "Region", "Date range", "Priority", "Tags", "Team", "Channel", "SLA", "Value", "Stage", "Source"])
filters = f"""
<div class="card" style="position:absolute;left:0;top:0;width:600px;padding:28px 32px">
 <div style="font-size:26px;font-weight:700">Filters <span style="color:#9aa0c3;font-weight:400;font-size:20px">· 12 options</span></div>
 <div style="display:flex;flex-wrap:wrap;gap:10px;margin-top:18px">{chips}</div>
 <div style="margin-top:22px;height:12px;border-radius:6px;background:linear-gradient(90deg,#7C5CFC,#2DD4BF)"></div>
 <div style="display:flex;gap:12px;margin-top:22px">
  <div style="flex:1;background:#7C5CFC;border-radius:10px;padding:12px;text-align:center;font-weight:700;font-size:21px">Apply</div>
  <div style="flex:1;border:1px solid #ffffff33;border-radius:10px;padding:12px;text-align:center;font-size:21px">Save view</div></div>
</div>
<div class="sticky" style="background:#99F6E4;right:0;top:40px;width:370px;transform:rotate(3deg)">user: "I just need the 3 things that need action today" 😅</div>
<div class="sticky" style="background:#F7C948;right:40px;top:330px;width:330px;transform:rotate(-2.5deg)">…but the brief said "filtering"</div>"""

# Fri: priority list with scores
pr = [("Bulk import", "8.4"), ("AI summary", "8.1"), ("SSO", "7.9"), ("New onboarding", "7.6"), ("Mobile app", "7.2")]
plist = "".join(f'<div style="display:flex;align-items:center;gap:16px;padding:12px 0;border-bottom:1px solid #ffffff12;font-size:24px"><span class="mono" style="color:#9aa0c3">{i+1}</span><span style="flex:1">{n}</span><span class="mono" style="color:#2DD4BF">{s}</span></div>' for i, (n, s) in enumerate(pr))
prio = f"""
<div class="card" style="position:absolute;left:0;top:0;width:560px;padding:26px 32px">
 <div style="display:flex;justify-content:space-between;font-size:22px"><b>Q1 priorities</b><span class="mono" style="color:#A78BFA">RICE score</span></div>
 <div style="margin-top:8px">{plist}</div>
</div>
<div class="sticky" style="background:#F7C948;right:0;top:20px;width:380px;transform:rotate(3deg)">priority… towards what outcome? 🤔</div>
<div class="sticky" style="background:#C4B5FD;right:30px;top:250px;width:360px;transform:rotate(-2deg)">"I just feel SSO matters" — VP, 4:58pm</div>"""

# Mon: brainstorm wall with question stickies
ideas = [("#F7C948", "AI meal planner", -3, 0, 0), ("#99F6E4", "share with friends", 2, 250, 10), ("#C4B5FD", "gamify streaks", -2, 500, 0),
         ("#FBCFE8", "voice input", 3, 750, 15), ("#F7C948", "weekly summary", 2, 30, 190), ("#99F6E4", "dark mode", -3, 280, 200)]
wall = "".join(f'<div class="sticky" style="background:{c};left:{x}px;top:{y}px;width:230px;font-size:25px;padding:20px;transform:rotate({r}deg)">{t}</div>' for c, t, r, x, y in ideas)
qs = [("who's missing from this?", 520, 190, 2), ("what if the happy path fails?", 60, 380, -2), ("what does it depend on?", 470, 390, 3)]
wall += "".join(f'<div class="sticky" style="background:#fff;border:4px dashed #7C5CFC;left:{x}px;top:{y}px;width:400px;font-size:27px;transform:rotate({r}deg)">❓ {t}</div>' for t, x, y, r in qs)

pages = {
    "productflo-linkedin-backlog-not-strategy.png": page("UNPOPULAR OPINION", "A tidy backlog", "is not a strategy.", backlog, "Make the 3 choices"),
    "productflo-linkedin-beautiful-wrong-problem.png": page("DESIGNERS & AGENCIES", "Beautiful solution.", "Wrong problem.", filters, "Question the premise"),
    "productflo-linkedin-priorities-towards-what.png": page("PRODUCT LEADERS", "First? Sure.", "Towards what?", prio, "Outcome before ranking"),
    "productflo-linkedin-brainstorm-missing-questions.png": page("FOUNDERS & BUILDERS", "37 ideas.", "0 questions.", wall, "Brainstorm free"),
}

# ---------- Carousel 1080x1350 ----------
CBASE = BASE.replace("width:1200px;height:1200px", "width:1080px;height:1350px")
def slide(n, body, tag="Swipe"):
    num = f'<div class="mono" style="position:absolute;top:70px;right:80px;color:#9aa0c3;font-size:26px">{n}/9</div>'
    return CBASE + num + f'<div class="wrap" style="inset:90px 80px"><div style="flex:1;display:flex;flex-direction:column;justify-content:center;padding-bottom:40px">{body}</div>{FOOT % tag}</div>'

def step(n, title, text, ex):
    return slide(n, f"""<div class="pill">STEP {n-2}</div>
     <h1 style="font-size:124px">{title}</h1>
     <div style="font-size:46px;line-height:1.4;color:#cfd3ee;margin-top:40px">{text}</div>
     <div class="card" style="margin-top:50px;padding:36px 40px;font-size:38px;line-height:1.45"><span style="color:#2DD4BF;font-weight:700">Example → </span>{ex}</div>""")

slides = [
 slide(1, """<div class="pill">SAVE THIS FOR PLANNING</div>
   <h1 style="font-size:130px;margin-top:60px">"We need a<br>dashboard."</h1>
   <div style="font-family:Anton;font-size:76px;color:#2DD4BF;text-transform:uppercase;margin-top:30px;line-height:1.05">Is not a problem<br>statement.</div>
   <div style="font-size:36px;color:#cfd3ee;margin-top:50px">Rewrite any feature request in 5 steps →</div>"""),
 slide(2, """<div class="pill">THE TRAP</div>
   <h1 style="font-size:100px">The feature name is doing all the arguing.</h1>
   <div style="font-size:46px;line-height:1.45;color:#cfd3ee;margin-top:44px">"Dashboard", "AI", "an app for that".<br><br>When the solution is in the first sentence, the team picked an answer before agreeing on the question.</div>"""),
 step(3, "Ban the<br>feature word", "Describe the need without saying dashboard, AI, app or portal.", "Not \"we need a dashboard\" but \"people can't see what needs attention\"."),
 step(4, "Name the person<br>& the task", "Who is trying to get what done?", "An ops lead starting their day needs to know which orders need action."),
 step(5, "Find where<br>it falls short", "What's hard, slow or risky about how they do it today?", "They scan a 200-row spreadsheet every morning and still miss urgent ones."),
 step(6, "Show the<br>evidence", "What tells you this is worth solving now?", "Support tickets, interview notes, missed SLAs. Write down what you know and what you're guessing."),
 step(7, "Only now,<br>list responses", "Come up with three ways to solve it. The original feature is just one.", "A dashboard. A morning digest. A \"needs action\" flag in the existing list."),
 slide(8, """<div class="pill">BEFORE → AFTER</div>
   <div class="card" style="margin-top:50px;padding:34px 38px"><div style="color:#9aa0c3;font-size:26px">BEFORE</div><div style="font-size:46px;font-weight:700;margin-top:10px">"We need a dashboard."</div></div>
   <div style="font-size:60px;text-align:center;color:#F7C948;margin:24px 0">↓</div>
   <div class="card" style="padding:34px 38px;border-color:#2DD4BF"><div style="color:#2DD4BF;font-size:26px">AFTER</div><div style="font-size:36px;line-height:1.45;margin-top:10px">Ops leads start each day scanning a 200-row sheet to find the few orders that need action, and urgent ones slip through. We'll compare a dashboard, a morning digest and an in-list flag against that need.</div></div>
   <div style="font-size:24px;color:#9aa0c3;margin-top:24px">Illustrative example</div>"""),
 slide(9, """<div class="pill">YOUR TURN</div>
   <h1 style="font-size:112px;margin-top:40px">Explain the need.<br><span class="t">Then pick the feature.</span></h1>
   <div style="font-size:42px;line-height:1.45;color:#cfd3ee;margin-top:44px">Try it on the last request you got.<br><br>ProductFlo.ai walks you from rough idea → guided questions → summary → PRD, with the thinking still visible.</div>
   <div style="font-size:44px;font-weight:700;color:#F7C948;margin-top:50px">productflo.ai — free plan available</div>""", tag="Follow for more"),
]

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
        f = OUT / f"carousel-feature-request-slide-{i}.png"
        cp.screenshot(path=str(f)); pngs.append(f)
    b.close()

from PIL import Image
ims = [Image.open(f).convert("RGB") for f in pngs]
pdf = OUT / "productflo-linkedin-carousel-feature-request-rewrite.pdf"
ims[0].save(pdf, save_all=True, append_images=ims[1:], resolution=72)
print("wrote", pdf.name)
