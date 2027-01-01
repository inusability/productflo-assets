"""Render the week of 4-10 Jan 2027: 16 X images (1600x900), 4 founder quote cards (1200x1200)
and an 8-slide Instagram carousel (1080x1350).
Usage: python3 render_week_2027-01-04.py images/2027-01-04"""
import pathlib, sys, importlib.util
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).parent
_src = (HERE / "render_week_dec14.py").read_text().split("\njobs = ")[0]
_ns = {"__file__": str(HERE / "render_week_dec14.py")}; exec(_src, _ns)
CSS, x_image, founder_card = _ns["CSS"], _ns["x_image"], _ns["founder_card"]
spec = importlib.util.spec_from_file_location("w", HERE / "week_2027-01-04_social.py"); W = importlib.util.module_from_spec(spec); spec.loader.exec_module(W)

OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
CDIR = OUT / "carousel-guess-to-question"; CDIR.mkdir(exist_ok=True)

def card(pill, l1, l2, sub):
    return CSS + f"""<div style='position:absolute;inset:80px 100px;display:flex;flex-direction:column;justify-content:space-between'>
<div><div class='pill' style='font-size:22px;padding:8px 18px'>{pill}</div>
<div class='h' style='font-size:108px;margin-top:34px'>{l1}<br><span class='t'>{l2}</span></div>
<div style='font-size:36px;color:#C4B5FD;margin-top:30px;max-width:1200px;line-height:1.3'>{sub}</div></div>
<div class='mark' style='font-size:40px'>productflo<span>.ai</span></div></div>"""

def sticky(bg, x, y, w, txt, rot, fs=30):
    return f"<div class='sticky' style='background:{bg};left:{x}px;top:{y}px;width:{w}px;padding:24px;font-size:{fs}px;transform:rotate({rot}deg)'>{txt}</div>"

# Mon tip: narrow the idea
narrow = (sticky("#F7C948", 0, 240, 280, "“an app for small businesses”", -3, 32) +
  "<div style='position:absolute;left:300px;top:300px;font-size:60px;color:#F7C948'>→</div>" +
  "".join(f"<div class='card' style='position:absolute;left:390px;top:{60+i*200}px;width:420px;padding:22px 28px'><div style='color:{c};font-weight:700;font-size:24px'>{w}</div><div style='font-size:30px;margin-top:6px'>{t}</div></div>"
          for i, (w, t, c) in enumerate([("Café owner", "Weekly staff rota", "#F7C948"), ("Plumber", "Writing quotes", "#C4B5FD"), ("Boutique", "Tracking stock", "#99F6E4")])) +
  sticky("#99F6E4", 60, 620, 300, "which one? which task?", 2, 26))

# Tue tip: underline vague words
vague = ("<div class='card' style='position:absolute;left:0;top:60px;width:800px;padding:34px 40px'><div class='mono' style='color:#9aa0c3;font-size:22px'>BRIEF · Q1</div>"
  "<div style='font-size:48px;font-weight:700;margin-top:14px'>Make onboarding <span style='text-decoration:underline;text-decoration-color:#F7C948;text-decoration-thickness:7px;text-underline-offset:10px'>smoother</span>.</div></div>" +
  sticky("#F7C948", 0, 330, 250, "fewer steps for admins", -3) + sticky("#C4B5FD", 280, 360, 260, "a clearer first task for new users", 2) +
  sticky("#99F6E4", 570, 320, 240, "faster team invites", -2) +
  "<div style='position:absolute;left:0;top:660px;font-size:30px;color:#cfd3ee'>Three readings. Three projects. <b style='color:#F7C948'>Pick one.</b></div>")

# Wed tip: steal the questions
qs = ["Who is this actually for?", "What would make us stop?", "What happens when it fails?", "Is this one different? Why?"]
steal = ("<div class='card' style='position:absolute;left:0;top:40px;width:760px;padding:30px 36px'><div style='font-size:28px;font-weight:700'>📓 Questions they ask</div>" +
  "".join(f"<div style='padding:16px 0;border-bottom:1px solid #ffffff14;font-size:30px'><span style='color:#2DD4BF'>☑</span>&nbsp; {q}</div>" for q in qs) + "</div>" +
  sticky("#F7C948", 380, 560, 400, "copy the questions, not the title ✍️", -2))

# Thu tip: roadmap three answers
rm_rows = [("Mobile app", "?", "✓", "?"), ("Integrations hub", "✓", "?", "?"), ("Usage-based pricing", "?", "?", "?")]
roadmap = ("<div class='card' style='position:absolute;left:0;top:40px;width:800px;padding:28px 32px'>"
  "<div style='display:grid;grid-template-columns:2.2fr 1fr 1fr 1fr;font-size:22px;color:#9aa0c3;font-weight:700;padding-bottom:12px'><span>2027 ROADMAP</span><span>Problem</span><span>Direction</span><span>Why now</span></div>" +
  "".join(f"<div style='display:grid;grid-template-columns:2.2fr 1fr 1fr 1fr;font-size:29px;padding:20px 0;border-top:1px solid #ffffff14'><span>{a}</span>" +
          "".join(f"<span class='mono' style='color:{'#2DD4BF' if v=='✓' else '#F87171'};font-weight:700'>{v}</span>" for v in (b, c, d)) + "</div>" for a, b, c, d in rm_rows) +
  "</div>" + sticky("#F7C948", 420, 470, 360, "no answers? park it 🅿️", 3))

# Fri tip: define the word
defs = [("Product", "“opens the app weekly”", "#99F6E4"), ("Marketing", "“clicks the newsletter”", "#F7C948"), ("Customer success", "“joins the onboarding call”", "#C4B5FD")]
word = ("<div class='h' style='position:absolute;left:0;top:10px;font-size:70px;color:#F7C948'>“ENGAGEMENT”</div>" +
  "".join(f"<div class='card' style='position:absolute;left:{i*30}px;top:{130+i*160}px;width:600px;padding:22px 28px'><span style='color:{c};font-weight:700;font-size:24px'>{w}</span><div style='font-size:30px;margin-top:6px'>{t}</div></div>" for i, (w, t, c) in enumerate(defs)) +
  sticky("#F7C948", 470, 630, 330, "which one are we measuring?", -2, 28))

# Fri promo: stages
stages = ["Ideation", "Brainstorming", "Insights", "Templates", "Reports"]
promo = ("<div class='card' style='position:absolute;left:0;top:60px;width:330px;padding:26px 30px'><div style='font-size:22px;color:#9aa0c3'>Notes</div><div style='font-size:28px;margin-top:10px;line-height:1.5'>💡 rough idea<br>for 2027…</div></div>" +
  "<div style='position:absolute;left:350px;top:120px;font-size:56px;color:#F7C948'>→</div>" +
  "<div style='position:absolute;left:440px;top:20px;width:380px'>" +
  "".join(f"<div class='card' style='margin-bottom:16px;padding:18px 24px;font-size:30px;font-weight:700;{'border-color:#2DD4BF' if i==4 else ''}'><span style='color:#F7C948'>{i+1}</span>&nbsp; {s}</div>" for i, s in enumerate(stages)) +
  "</div>" + sticky("#99F6E4", 40, 560, 300, "free plan ✨", -3, 32))

X_IMG = {
 "x-narrow-the-idea": x_image("FOUNDERS, TRY THIS", "Narrow it", "before you build.", "One business. One task. One workaround you can study.", narrow, "Make it testable"),
 "x-everyone-is-not-an-audience": card("FOUNDERS", "“It’s for everyone”", "is not an audience.", "It’s the hard choice, postponed."),
 "x-poll-hardest-part": card("QUICK POLL", "Which part is hardest", "to pin down?", "A) Who it’s for &nbsp;·&nbsp; B) The problem &nbsp;·&nbsp; C) What to leave out &nbsp;·&nbsp; D) Team agreement"),
 "x-underline-vague-words": x_image("DESIGNERS, TRY THIS", "Underline the", "vague words.", "Every word two people could read differently is a decision nobody made.", vague, "Decode the brief"),
 "x-quick-win": card("DESIGNERS", "“Quick win”", "quick for whom?", "Winning what, exactly? Ask before you sketch."),
 "x-steal-the-questions": x_image("CAREER SWITCHERS", "Steal the", "questions.", "Senior judgment is mostly questions asked earlier. Write them down.", steal, "Learn the habit"),
 "x-judgment-written-down": card("PRODUCT TEAMS", "Judgment scales", "when it’s written down.", "Until then, it lives in one person’s calendar."),
 "x-thread-vague-brief": card("THREAD 🧵", "Decode a vague brief", "in 5 steps.", "“Make reporting easier” is three projects, not one."),
 "x-roadmap-three-answers": x_image("PRODUCT LEADERS", "Three answers", "per line.", "Problem. Direction. Why now. Before the roadmap goes to leadership.", roadmap, "Make it explain itself"),
 "x-roadmap-todo-list": card("PRODUCT LEADERS", "A roadmap without reasons", "is a to-do list with dates.", "Put the why next to every line."),
 "x-take-ai-specs": card("OUR TAKE", "AI didn’t break specs.", "It sped up weak ones.", "Review the reasoning before the formatting."),
 "x-define-the-word": x_image("BEFORE PLANNING", "Define the", "word first.", "Three people, one sentence each, written separately. Then compare.", word, "Find the gap"),
 "x-same-word": card("PRODUCT OPS", "Same word.", "Different meanings.", "Half of “misalignment” starts here."),
 "x-free-plan-idea-to-doc": x_image("FREE PLAN", "From rough idea", "to first doc.", "Describe it. Answer guided questions. Review. Pick a template. Generate.", promo, "Start free"),
 "x-write-down-the-why": card("WORTH REPEATING", "Write down the why", "while you remember it.", "What we knew. What we chose. What would change our mind."),
 "x-sunday-question": card("SUNDAY QUESTION", "One question you wish", "someone had asked.", "Before your last project started. Tell us below."),
}

def ig_slide(i, l1, l2, sub):
    n = len(W.IG_SLIDES); big = i in (0, n - 1)
    return CSS.replace("width:900px;height:900px;right:-250px", "width:800px;height:800px;right:-300px") + f"""
    <div style='position:absolute;inset:110px 90px 150px 90px;display:flex;flex-direction:column;justify-content:center'>
      <div class='h' style='font-size:{150 if big else 136}px'>{l1}<br><span class='t'>{l2}</span></div>
      <div style='font-size:54px;line-height:1.35;color:#cfd3ee;margin-top:50px'>{sub}</div></div>
    <div class='mark' style='position:absolute;left:90px;bottom:80px;font-size:44px'>productflo<span>.ai</span></div>
    <div style='position:absolute;right:90px;bottom:88px;color:#F7C948;font-size:32px;font-weight:600'>{'Swipe →' if i < n-1 else 'Save 💾'}</div>
    <div class='mono' style='position:absolute;right:90px;top:70px;color:#9aa0c3;font-size:30px'>{i+1}/{n}</div>"""

jobs = [(f"productflo-{k}.png", 1600, 900, v) for k, v in X_IMG.items()]
jobs += [(f"productflo-{f[0]}.png", 1200, 1200, founder_card(f[4], f[5])) for f in W.FOUNDER]
jobs += [(f"carousel-guess-to-question/productflo-ig-carousel-guess-to-question-slide-{i+1}.png", 1080, 1350, ig_slide(i, *s[:3])) for i, s in enumerate(W.IG_SLIDES)]

with sync_playwright() as p:
    b = p.chromium.launch()
    for name, w, h, html in jobs:
        pg = b.new_page(viewport={"width": w, "height": h})
        pg.set_content(f"<!DOCTYPE html><html><head><meta charset='utf-8'></head><body style='width:{w}px;height:{h}px'>{html}</body></html>")
        pg.wait_for_timeout(400); pg.screenshot(path=str(OUT / name)); pg.close(); print("wrote", name)
    b.close()
