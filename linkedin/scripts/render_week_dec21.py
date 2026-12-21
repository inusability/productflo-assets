"""Render the holiday fortnight (21 Dec 2026 - 1 Jan 2027): 3 LinkedIn images (1200x1200), a 7-slide carousel PDF (1080x1350),
2 founder cards (1200x1200), 3 X images (1600x900) and 2 Instagram Story cards (1080x1920).
Usage: python3 render_week_dec21.py <out_dir>"""
import pathlib, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from brand_base import BASE
# Shared styles from last week's script (only its definitions, not its render loop)
_src = (pathlib.Path(__file__).parent / "render_week_dec14.py").read_text().split("\njobs = ")[0]
_ns = {"__file__": str(pathlib.Path(__file__).parent / "render_week_dec14.py")}; exec(_src, _ns)
CSS, x_image, founder_card = _ns["CSS"], _ns["x_image"], _ns["founder_card"]
from week_dec21_content import CAROUSEL

OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
FOOT = '<div class="foot"><div class="mark">productflo<span>.ai</span></div><div class="tag">%s →</div></div>'

def page(pill, l1, l2, scene, tag):
    return BASE + f"""<div class="wrap"><div class="pill">{pill}</div>
    <h1>{l1}<br><span class="t">{l2}</span></h1><div class="scene">{scene}</div>{FOOT % tag}</div>"""

# --- shipped vs helped tracker ---
rels = [("Bulk import", "Mar"), ("New onboarding", "May"), ("AI summary", "Aug"), ("SSO", "Oct"), ("Mobile app", "Dec")]
def tracker(fs=24, w=640):
    r = "".join(f"<div style='display:flex;align-items:center;padding:12px 0;border-bottom:1px solid #ffffff12;font-size:{fs}px'>"
                f"<span style='flex:1'>{n}</span><span class='mono' style='color:#9aa0c3;width:70px'>{m}</span>"
                f"<span style='color:#2DD4BF;width:130px'>✓ shipped</span><span style='color:#F7C948;width:110px;text-align:center;font-weight:700'>?</span></div>" for n, m in rels)
    return (f"<div class='card' style='position:absolute;left:0;top:0;width:{w}px;padding:24px 30px'>"
            f"<div style='display:flex;font-size:{fs-2}px;color:#9aa0c3'><b style='flex:1;color:#fff'>2026 releases</b><span style='width:70px'></span>"
            f"<span style='width:130px'>Shipped</span><span style='width:110px;text-align:center;color:#F7C948'>Helped?</span></div>{r}</div>")
shipped_li = tracker() + "<div class='sticky' style='background:#F7C948;left:470px;top:400px;width:440px;transform:rotate(-2.5deg)'>all green… but did anyone's day get easier? 🤔</div>"
shipped_x = tracker(22, 760) + "<div class='sticky' style='background:#F7C948;left:300px;top:440px;width:440px;font-size:30px;padding:24px;transform:rotate(-2.5deg)'>all green… did it help? 🤔</div>"

# --- blocked ticket board ---
def board(scale=1.0):
    col = lambda title, cards, hl=False: (f"<div style='flex:1;background:#141729;border-radius:16px;padding:16px;{'border:2px solid #F87171' if hl else ''}'>"
        f"<div style='font-size:{int(22*scale)}px;color:#9aa0c3;margin-bottom:12px;font-weight:700'>{title}</div>{cards}</div>")
    c = lambda t, extra='': f"<div class='card' style='padding:14px 16px;margin-bottom:12px;font-size:{int(21*scale)}px'>{t}{extra}</div>"
    return (f"<div style='position:absolute;left:0;top:0;right:0;display:flex;gap:16px'>"
            + col("To do", c("Export v2") + c("Audit log"))
            + col("In progress", c("Search filters"))
            + col("Blocked", c("Approval flow", f"<div class='mono' style='color:#F87171;font-size:{int(18*scale)}px;margin-top:6px'>blocked · 9 days</div>"), True)
            + col("Done", c("Login fix")) + "</div>")
blocked_li = board() + "<div class='sticky' style='background:#F7C948;left:330px;top:330px;width:460px;transform:rotate(-2deg)'>waiting on: a decision nobody owns 🫠</div>"
blocked_x = board(1.0) + "<div class='sticky' style='background:#F7C948;left:240px;top:420px;width:460px;font-size:30px;padding:24px;transform:rotate(-2deg)'>waiting on: a decision nobody owns 🫠</div>"

# --- roadmap sentence (X) ---
road = "".join(f"<div class='card' style='display:inline-block;margin:0 14px 16px 0;padding:16px 24px;font-size:26px;font-weight:700;color:#cfd3ee'>{t}</div>" for t in ["Search improvements", "New dashboard", "AI assistant", "Mobile app"])
roadmap_x = (f"<div style='position:absolute;left:0;top:10px'><div class='mono' style='color:#9aa0c3;font-size:24px;margin-bottom:14px'>2027 roadmap</div>{road}</div>"
             "<div class='sticky' style='background:#99F6E4;left:40px;top:330px;width:720px;font-size:32px;padding:28px;transform:rotate(-1.5deg)'>"
             "This helps <u>[who]</u> with <u>[problem]</u>, now, because <u>[evidence]</u>. ✍️</div>")

# --- plan 2027 one problem (LinkedIn) ---
feats = "".join(f"<div style='font-size:24px;padding:8px 0;color:#9aa0c3;text-decoration:line-through;text-decoration-color:#F87171'>{t}</div>" for t in ["Dark mode", "AI assistant", "New dashboard", "Mobile app", "Slack integration"])
plan_li = (f"<div class='card' style='position:absolute;left:0;top:0;width:330px;padding:22px 28px;opacity:.85'><div style='font-size:22px;font-weight:700;margin-bottom:6px'>2027 features</div>{feats}</div>"
           "<div class='card' style='position:absolute;left:250px;top:90px;width:760px;padding:40px 44px;border-color:#2DD4BF'>"
           "<div style='color:#2DD4BF;font-size:24px;font-weight:700;letter-spacing:1px'>OUR 2027 PROBLEM</div>"
           "<div style='font-size:40px;line-height:1.5;margin-top:16px'><span style='color:#F7C948'>[Who]</span> struggles to <span style='color:#F7C948'>[do what]</span> because <span style='color:#F7C948'>[why]</span>.<br>"
           "We'll know it's better when <span style='color:#F7C948'>[signal]</span>.</div></div>")

# --- carousel ---
CB = BASE.replace("width:1200px;height:1200px", "width:1080px;height:1350px")
def cslide(i, key, a, b, c):
    n = len(CAROUSEL); big = key in ("cover", "cta")
    pill = {"cover": "SAVE FOR JANUARY", "cta": "YOUR TURN"}.get(key, f"LESSON {i - 1}")
    return CB + (f"<div class='mono' style='position:absolute;top:70px;right:80px;color:#9aa0c3;font-size:26px'>{i}/{n}</div>"
        f"<div class='wrap' style='inset:90px 80px'><div style='flex:1;display:flex;flex-direction:column;justify-content:center;padding-bottom:40px'>"
        f"<div class='pill'>{pill}</div><h1 style='font-size:{128 if big else 108}px;margin-top:40px'>{a}<br><span class='t'>{b}</span></h1>"
        + (f"<div style='font-size:44px;line-height:1.45;color:#cfd3ee;margin-top:44px'>{c}</div>" if big else
           f"<div class='card' style='margin-top:56px;padding:36px 40px;font-size:40px;line-height:1.45'><span style='color:#2DD4BF;font-weight:700'>{c.split(':')[0]}: </span>{c.split(':',1)[1]}</div>")
        + f"</div>{FOOT % ('Follow for more' if key == 'cta' else 'Swipe')}</div>")

# --- stories 1080x1920 ---
def story(pill, a, b, body):
    return CSS.replace("width:900px;height:900px;right:-250px", "width:1100px;height:1100px;right:-400px") + f"""
    <div style='position:absolute;inset:260px 90px 300px 90px;display:flex;flex-direction:column;justify-content:center'>
      <div><span class='pill' style='font-size:30px;padding:12px 22px'>{pill}</span></div>
      <div class='h' style='font-size:130px;margin-top:40px'>{a}<br><span class='t'>{b}</span></div>
      <div class='card' style='margin-top:60px;padding:44px 48px;font-size:46px;line-height:1.5'>{body}</div></div>
    <div class='mark' style='position:absolute;left:90px;bottom:160px;font-size:48px'>productflo<span>.ai</span></div>"""

jobs = [
 ("productflo-linkedin-shipped-vs-helped.png", 1200, 1200, page("YEAR-END CHECK", "Shipped.", "But did it help?", shipped_li, "Check the outcome")),
 ("productflo-linkedin-blocked-ticket-decision.png", 1200, 1200, page("PROJECT MANAGERS", "Not blocked by engineering.", "Blocked by a decision.", blocked_li, "Find the owner")),
 ("productflo-linkedin-plan-2027-one-problem.png", 1200, 1200, page("PLANNING 2027", "Plan 2027 with", "one clear problem.", plan_li, "Start free")),
 ("productflo-founder-shipping-fast.png", 1200, 1200, founder_card("Shipping fast", "is not a strategy.")),
 ("productflo-founder-year-reflection.png", 1200, 1200, founder_card("The hard part is rarely the doc.", "It's the thinking before it.")),
 ("productflo-x-shipped-vs-helped.png", 1600, 900, x_image("YEAR-END CHECK", "Shipped.", "Did it help?", "3 questions for your biggest 2026 release.", shipped_x, "Check the outcome")),
 ("productflo-x-blocked-ticket.png", 1600, 900, x_image("PROJECT MANAGERS", "Blocked by", "a decision.", "Ask who owns the answer before asking engineering to go faster.", blocked_x, "Find the owner")),
 ("productflo-x-roadmap-sentence.png", 1600, 900, x_image("PLANNING 2027", "The one-sentence", "roadmap test.", "Can't fill it in? It's a candidate, not a commitment.", roadmap_x, "Keep the why")),
 ("productflo-story-backlog-lesson.png", 1080, 1920, story("2026 LESSON", "A tidy backlog", "is not a strategy.", "3 choices it can't make for you:<br><br>1️⃣ Who you serve<br>2️⃣ The outcome<br>3️⃣ What you WON'T do")),
 ("productflo-story-plan-2027.png", 1080, 1920, story("PLAN 2027", "One sentence.", "One problem.", "<span style='color:#F7C948'>[Who]</span> struggles to <span style='color:#F7C948'>[do what]</span> because <span style='color:#F7C948'>[why]</span>.<br><br>We'll know it's better when <span style='color:#F7C948'>[signal]</span>.")),
]
slides = [cslide(i, *s) for i, s in enumerate(CAROUSEL, 1)]

with sync_playwright() as p:
    b = p.chromium.launch()
    for name, w, h, html in jobs:
        pg = b.new_page(viewport={"width": w, "height": h})
        pg.set_content(f"<!DOCTYPE html><html><body style='width:{w}px;height:{h}px'>{html}</body></html>")
        pg.wait_for_timeout(400); pg.screenshot(path=str(OUT / name)); pg.close(); print("wrote", name)
    cdir = OUT / "carousel-2026-lessons"; cdir.mkdir(exist_ok=True); pngs = []
    cp = b.new_page(viewport={"width": 1080, "height": 1350})
    for i, html in enumerate(slides, 1):
        cp.set_content("<!DOCTYPE html><html><body>" + html + "</body></html>"); cp.wait_for_timeout(300)
        f = cdir / f"carousel-2026-lessons-slide-{i}.png"; cp.screenshot(path=str(f)); pngs.append(f)
    b.close()

from PIL import Image
ims = [Image.open(f).convert("RGB") for f in pngs]
pdf = OUT / "productflo-linkedin-carousel-2026-lessons.pdf"
ims[0].save(pdf, save_all=True, append_images=ims[1:], resolution=72); print("wrote", pdf.name)
