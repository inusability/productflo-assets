"""Render images for the week of 14-20 Dec 2026: 6 X images (1600x900), 7 Instagram carousel slides (1080x1350), 4 founder cards (1200x1200)."""
import pathlib, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from week_dec14_content import IG_SLIDES, FOUNDER

OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)

CSS = """<style>*{margin:0;padding:0;box-sizing:border-box}
body{background:#0D0E1A;font-family:'DM Sans';color:#fff;position:relative;overflow:hidden}
.g1{position:absolute;border-radius:50%;background:radial-gradient(circle,rgba(124,92,252,.3),transparent 65%)}
.g2{position:absolute;border-radius:50%;background:radial-gradient(circle,rgba(45,212,191,.14),transparent 65%)}
.dots{position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.05) 1.5px,transparent 1.5px);background-size:36px 36px}
.h{font-family:'Anton';text-transform:uppercase;line-height:1.02}.t{color:#2DD4BF}
.mark{font-weight:700;letter-spacing:-1px}.mark span{color:#7C5CFC}
.pill{display:inline-block;background:#F7C948;color:#0D0E1A;font-weight:700;letter-spacing:2px;border-radius:8px;transform:rotate(-1.5deg)}
.card{background:#181B33;border:1px solid rgba(167,139,250,.25);border-radius:20px;box-shadow:0 26px 50px rgba(0,0,0,.45)}
.sticky{position:absolute;font-family:'Comic Relief';font-weight:700;color:#1a1a2e;line-height:1.25;border-radius:6px;box-shadow:0 16px 30px rgba(0,0,0,.45)}
.mono{font-family:'Anonymous Pro'}
.chip{display:inline-block;padding:8px 16px;border-radius:30px;font-size:22px;background:#7C5CFC33;color:#C4B5FD;margin:0 8px 10px 0}
</style><div class='g1' style='width:900px;height:900px;right:-250px;top:-450px'></div><div class='g2' style='width:700px;height:700px;left:-300px;bottom:-400px'></div><div class='dots'></div>"""

def x_image(pill, l1, l2, sub, scene, tag):
    return CSS + f"""
    <div style='position:absolute;left:60px;top:70px;width:820px;height:760px'>{scene}</div>
    <div style='position:absolute;left:940px;top:120px;width:600px'>
      <div class='pill' style='font-size:22px;padding:10px 18px'>{pill}</div>
      <div class='h' style='font-size:96px;margin-top:30px'>{l1}<br><span class='t'>{l2}</span></div>
      <div style='font-size:28px;color:#cfd3ee;margin-top:28px;line-height:1.4'>{sub}</div>
    </div>
    <div class='mark' style='position:absolute;right:60px;bottom:50px;font-size:40px'>productflo<span>.ai</span></div>
    <div style='position:absolute;left:940px;bottom:58px;color:#F7C948;font-size:24px;font-weight:600'>{tag} →</div>"""

rows = lambda items, col='#A78BFA', val='P1': "".join(
    f"<div style='display:flex;justify-content:space-between;padding:12px 0;border-bottom:1px solid #ffffff14;font-size:26px'><span>{i}</span><span class='mono' style='color:{col}'>{val}</span></div>" for i in items)

SCENES = {
 "x-why-doc-exists": x_image("PMS, TRY THIS", "The 10-second test", "before any template.", "Why does this document exist? If you can't say, don't start it.",
   f"""<div class='card' style='position:absolute;left:0;top:40px;width:560px;padding:30px 36px'>
       <div class='mono' style='color:#9aa0c3;font-size:24px;margin-bottom:12px'>/planning-docs</div>
       <div style='font-size:28px;line-height:2.1;color:#cfd3ee'><div>📄 PRD_template_v3.docx</div><div>📄 Persona_template.docx</div><div>📄 Strategy_FINAL.docx</div><div>📄 Untitled document (7)</div></div></div>
     <div class='sticky' style='background:#F7C948;left:300px;top:430px;width:440px;padding:30px;font-size:36px;transform:rotate(-3deg)'>why does this doc even exist? 🤔</div>""", "Start with a question"),
 "x-three-backlog-choices": x_image("UNPOPULAR OPINION", "3 choices a backlog", "can't make.", "Who you serve. The outcome. What you won't do.",
   f"""<div class='card' style='position:absolute;left:0;top:20px;width:470px;padding:26px 32px'>
       <div style='display:flex;justify-content:space-between;font-size:24px;color:#9aa0c3'><b style='color:#fff'>Backlog</b><span class='mono'>247 items</span></div>
       {rows(['Dark mode','Export to PDF','AI chatbot','Bulk edit','Slack integration'])}</div>
     <div class='sticky' style='background:#99F6E4;left:500px;top:40px;width:300px;padding:24px;font-size:28px;transform:rotate(3deg)'>1. who we serve</div>
     <div class='sticky' style='background:#C4B5FD;left:520px;top:230px;width:300px;padding:24px;font-size:28px;transform:rotate(-2deg)'>2. the outcome this quarter</div>
     <div class='sticky' style='background:#F7C948;left:480px;top:440px;width:320px;padding:24px;font-size:28px;transform:rotate(2deg)'>3. what we WON'T do ✋</div>""", "Strategy before the queue"),
 "x-what-user-decides": x_image("DESIGNERS", "What is the user", "trying to decide?", "If nobody can answer, more polish won't help.",
   f"""<div class='card' style='position:absolute;left:0;top:40px;width:600px;padding:30px 34px'>
       <div style='font-size:30px;font-weight:700'>Filters <span style='color:#9aa0c3;font-weight:400;font-size:22px'>· 12 options</span></div>
       <div style='margin-top:18px'>{''.join(f"<span class='chip'>{c}</span>" for c in ['Status','Owner','Region','Date','Priority','Tags','Team','SLA','Stage','Source','Value','Channel'])}</div>
       <div style='margin-top:14px;height:12px;border-radius:6px;background:linear-gradient(90deg,#7C5CFC,#2DD4BF)'></div></div>
     <div class='sticky' style='background:#99F6E4;left:260px;top:430px;width:500px;padding:28px;font-size:32px;transform:rotate(-2.5deg)'>user: "I just need the 3 things that need action today" 😅</div>""", "Question the premise"),
 "x-ban-feature-word": x_image("TRY THIS TODAY", "Ban the", "feature word.", "Describe the need without saying dashboard, AI or app.",
   f"""<div style='position:absolute;left:20px;top:60px'>
       {''.join(f"<div class='card' style='display:inline-block;margin:0 18px 22px 0;padding:22px 34px;font-size:44px;font-weight:700;text-decoration:line-through;text-decoration-color:#F87171;text-decoration-thickness:6px;color:#9aa0c3'>{w}</div>" for w in ['"dashboard"','"AI"','"an app"','"a portal"'])}</div>
     <div class='sticky' style='background:#F7C948;left:120px;top:400px;width:560px;padding:32px;font-size:36px;transform:rotate(-2deg)'>who is trying to do what?<br>where does it break? ✍️</div>""", "Find the real problem"),
 "x-before-rice": x_image("PRODUCT LEADERS", "3 questions", "before RICE.", "What change? Who benefits? What must we protect? Score after.",
   f"""<div class='card' style='position:absolute;left:0;top:30px;width:470px;padding:26px 32px'>
       <div style='display:flex;justify-content:space-between;font-size:24px'><b>Q1 priorities</b><span class='mono' style='color:#A78BFA'>RICE</span></div>
       {rows(['Bulk import','AI summary','SSO','New onboarding','Mobile app'], '#2DD4BF', '8.1')}</div>
     <div class='sticky' style='background:#F7C948;left:500px;top:20px;width:300px;padding:22px;font-size:28px;transform:rotate(3deg)'>🎯 what change?</div>
     <div class='sticky' style='background:#99F6E4;left:520px;top:220px;width:300px;padding:22px;font-size:28px;transform:rotate(-2deg)'>👤 who benefits?</div>
     <div class='sticky' style='background:#C4B5FD;left:490px;top:420px;width:320px;padding:22px;font-size:28px;transform:rotate(2deg)'>🛡️ what must we protect?</div>""", "Outcome before ranking"),
 "x-free-plan-promo": x_image("FOUNDERS & BUILDERS", "From notes app", "to a real plan.", "Idea → guided questions → summary → PRD, persona, brief.",
   f"""<div class='card' style='position:absolute;left:0;top:40px;width:400px;padding:26px 30px'>
       <div style='font-size:24px;color:#9aa0c3;margin-bottom:10px'>Notes</div>
       <div style='font-size:26px;line-height:2;color:#cfd3ee'><div>💡 app idea (3am)</div><div>💡 marketplace for…?</div><div>💡 Untitled note 37</div></div></div>
     <div style='position:absolute;left:440px;top:20px;width:380px'>
       {''.join(f"<div class='card' style='margin-bottom:16px;padding:18px 24px;font-size:28px;font-weight:700;{('border-color:#2DD4BF' if i==3 else '')}'><span style='color:#F7C948'>{i+1}</span>&nbsp; {s}</div>" for i,s in enumerate(['Your idea','Guided questions','Summary','PRD · persona · brief']))}</div>""", "Free to start"),
}

def slide(key, a, b, c):
    big = key in ('hook', 'cta')
    return CSS.replace("width:900px;height:900px;right:-250px", "width:800px;height:800px;right:-300px") + f"""
    <div style='position:absolute;inset:100px 90px 90px 90px;display:flex;flex-direction:column;justify-content:center'>
      <div class='h' style='font-size:{140 if big else 120}px'>{a}<br><span class='t'>{b}</span></div>
      <div style='font-size:46px;line-height:1.4;color:#cfd3ee;margin-top:44px'>{c}</div></div>
    <div class='mark' style='position:absolute;left:90px;bottom:70px;font-size:40px'>productflo<span>.ai</span></div>
    <div class='mono' style='position:absolute;right:90px;top:70px;color:#9aa0c3;font-size:28px'>{[s[0] for s in IG_SLIDES].index(key)+1}/{len(IG_SLIDES)}</div>"""

def founder_card(l1, l2):
    return CSS + f"""
    <div style='position:absolute;inset:120px 100px;display:flex;flex-direction:column;justify-content:center'>
      <div style='font-family:Anton;font-size:180px;color:#7C5CFC;line-height:.6'>“</div>
      <div class='h' style='font-size:110px;margin-top:20px'>{l1}<br><span class='t'>{l2}</span></div>
      <div style='margin-top:60px;font-size:34px;font-weight:700'>Abhijeet Singh</div>
      <div style='font-size:28px;color:#9aa0c3;margin-top:6px'>Founder, ProductFlo.ai</div></div>"""

jobs = [(f"productflo-{k}.png", 1600, 900, v) for k, v in SCENES.items()]
jobs += [(f"carousel-backlog-choices/carousel-backlog-choices-slide-{i+1}.png", 1080, 1350, slide(*s)) for i, s in enumerate(IG_SLIDES)]
jobs += [(f"productflo-{f[0]}.png", 1200, 1200, founder_card(f[6], f[7])) for f in FOUNDER]

(OUT / "carousel-backlog-choices").mkdir(exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    for name, w, h, html in jobs:
        pg = b.new_page(viewport={"width": w, "height": h})
        pg.set_content(f"<!DOCTYPE html><html><body style='width:{w}px;height:{h}px'>{html}</body></html>")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT / name)); pg.close()
        print("wrote", name)
    b.close()
