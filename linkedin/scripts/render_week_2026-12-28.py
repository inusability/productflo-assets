"""Render the week of 28 Dec 2026 - 3 Jan 2027 (holiday week 2, theme "plan 2027 with clarity"):
4 X tip images (1600x900) and 3 founder quote cards (1200x1200).
Usage: python3 render_week_2026-12-28.py images/2026-12-28"""
import pathlib, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(pathlib.Path(__file__).parent))
_src = (pathlib.Path(__file__).parent / "render_week_dec14.py").read_text().split("\njobs = ")[0]
_ns = {"__file__": str(pathlib.Path(__file__).parent / "render_week_dec14.py")}; exec(_src, _ns)
x_image, founder_card = _ns["x_image"], _ns["founder_card"]

OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)

# Mon 28: assumptions get expensive to change (#32)
locks = "".join(f"<div class='card' style='padding:16px 22px;margin-bottom:14px;font-size:25px;display:flex;justify-content:space-between'><span>{t}</span><span>🔒</span></div>"
                for t in ["Billing logic", "Permissions model", "Pricing page", "Customer contracts"])
assume = (f"<div class='sticky' style='background:#F7C948;left:0;top:150px;width:300px;font-size:34px;padding:28px;transform:rotate(-3deg)'>“customers pay per seat”"
          f"<div style='font-size:22px;margin-top:14px;font-weight:400'>peel off anytime</div></div>"
          f"<div style='position:absolute;left:330px;top:250px;font-size:64px;color:#F7C948'>→</div>"
          f"<div style='position:absolute;left:420px;top:40px;width:400px'><div class='mono' style='color:#9aa0c3;font-size:22px;margin-bottom:14px'>6 months later</div>{locks}</div>")

# Tue 29: turn a guess into a question (#35)
guess = ("<div class='card' style='position:absolute;left:0;top:40px;width:780px;padding:30px 34px'>"
         "<div class='mono' style='color:#F87171;font-size:22px'>GUESS</div>"
         "<div style='font-size:32px;margin-top:10px;text-decoration:line-through;text-decoration-color:#F87171;color:#cfd3ee'>“People leave because setup takes too long.”</div></div>"
         "<div class='card' style='position:absolute;left:0;top:250px;width:780px;padding:30px 34px;border-color:#2DD4BF'>"
         "<div class='mono' style='color:#2DD4BF;font-size:22px'>QUESTION</div>"
         "<div style='font-size:28px;margin-top:10px;line-height:1.5'>→ Where exactly do people stop?<br>→ What were they trying to do?<br>→ What would show another explanation?</div></div>"
         "<div class='sticky' style='background:#99F6E4;left:430px;top:600px;width:340px;font-size:30px;padding:22px;transform:rotate(2deg)'>now it's testable ✅</div>")

# Wed 30: time the whole path, not the draft (#79)
steps = [("Gather the right inputs", "?", "#9aa0c3"), ("Generate the draft", "0:11 ⚡", "#2DD4BF"), ("Review the claims", "?", "#9aa0c3"), ("Fix the wrong section", "?", "#9aa0c3")]
srows = "".join(f"<div style='display:flex;justify-content:space-between;padding:18px 0;border-bottom:1px solid #ffffff14;font-size:30px'><span>{a}</span><span class='mono' style='color:{c};font-weight:700'>{b}</span></div>" for a, b, c in steps)
aitime = (f"<div class='card' style='position:absolute;left:0;top:30px;width:780px;padding:30px 36px'>"
          f"<div style='font-size:24px;color:#9aa0c3;font-weight:700'>⏱ Time to a usable answer</div>{srows}</div>"
          "<div class='sticky' style='background:#F7C948;left:380px;top:520px;width:400px;font-size:30px;padding:22px;transform:rotate(-2deg)'>the demo only timed one row 👆</div>")

# Thu 31: find the disagreement before the meeting (#10)
ans = [("Sales", "“Close bigger deals”", "#F7C948"), ("Support", "“Fewer tickets”", "#C4B5FD"), ("Product", "“More teams activate”", "#99F6E4")]
acards = "".join(f"<div class='card' style='position:absolute;left:{i*30}px;top:{110+i*170}px;width:560px;padding:22px 28px'><span style='color:{c};font-weight:700;font-size:24px'>{w}</span>"
                 f"<div style='font-size:30px;margin-top:6px'>{t}</div></div>" for i, (w, t, c) in enumerate(ans))
align = (f"<div class='mono' style='position:absolute;left:0;top:30px;color:#9aa0c3;font-size:24px'>Q1. What problem are we solving, for whom?</div>{acards}"
         "<div class='sticky' style='background:#F7C948;left:520px;top:640px;width:280px;font-size:28px;padding:20px;transform:rotate(3deg)'>that's the agenda 💡</div>")

jobs = [
 ("productflo-x-cheap-on-a-sticky.png", 1600, 900, x_image("CHECK BEFORE YOU BUILD", "Cheap on a sticky.", "Costly in production.", "Circle the assumptions that get harder to undo once they ship.", assume, "Map your assumptions")),
 ("productflo-x-guess-into-question.png", 1600, 900, x_image("PMS, TRY THIS", "Turn a guess", "into a question.", "A useful question gives an assumption something to answer to.", guess, "Make it testable")),
 ("productflo-x-time-the-whole-path.png", 1600, 900, x_image("AI + PRODUCT", "Time the whole path.", "Not the draft.", "AI productivity is time to a usable answer, not time to a first draft.", aitime, "Measure all of it")),
 ("productflo-x-find-the-disagreement.png", 1600, 900, x_image("BEFORE 2027 PLANNING", "Find the disagreement", "before the meeting.", "Ask each person 3 questions, separately, in writing. Compare.", align, "Then book the meeting")),
 ("productflo-founder-more-research.png", 1200, 1200, founder_card("You don't need more research.", "Read the research you have.")),
 ("productflo-founder-problem-shelf-life.png", 1200, 1200, founder_card("Your problem statement", "has a shelf life.")),
 ("productflo-founder-canvas-not-decision.png", 1200, 1200, founder_card("A completed canvas", "is not a decision.")),
]

with sync_playwright() as p:
    b = p.chromium.launch()
    for name, w, h, html in jobs:
        pg = b.new_page(viewport={"width": w, "height": h})
        pg.set_content(f"<!DOCTYPE html><html><body style='width:{w}px;height:{h}px'>{html}</body></html>")
        pg.wait_for_timeout(400); pg.screenshot(path=str(OUT / name)); pg.close(); print("wrote", name)
    b.close()
