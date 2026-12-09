"""Render profile banners (LinkedIn page, LinkedIn founder, X header) and Instagram highlight covers."""
import pathlib, sys
from playwright.sync_api import sync_playwright

OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)

CSS = """<style>*{margin:0;padding:0;box-sizing:border-box}
body{background:#0D0E1A;font-family:'DM Sans';color:#fff;position:relative;overflow:hidden}
.g1{position:absolute;border-radius:50%;background:radial-gradient(circle,rgba(124,92,252,.35),transparent 65%)}
.g2{position:absolute;border-radius:50%;background:radial-gradient(circle,rgba(45,212,191,.18),transparent 65%)}
.dots{position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.05) 1.5px,transparent 1.5px);background-size:32px 32px}
.h{font-family:'Anton';text-transform:uppercase;line-height:1.02}.t{color:#2DD4BF}
.mark{font-weight:700;letter-spacing:-1px}.mark span{color:#7C5CFC}
.pill{display:inline-block;background:#F7C948;color:#0D0E1A;font-weight:700;letter-spacing:2px;border-radius:8px}
.step{display:flex;align-items:center;gap:12px;background:#181B33;border:1px solid rgba(167,139,250,.3);border-radius:14px}
</style><div class='dots'></div>"""

def steps(size, pad, gap):
    names = [("Discover", "#7C5CFC"), ("Define", "#A78BFA"), ("Design", "#2DD4BF")]
    out = ""
    for i, (n, c) in enumerate(names):
        out += f"<div class='step' style='padding:{pad}px {pad*1.6}px;font-size:{size}px;font-weight:700'><span style='width:{size*0.7}px;height:{size*0.7}px;border-radius:50%;background:{c};display:inline-block'></span>{n}</div>"
        if i < 2:
            out += f"<div style='color:#F7C948;font-size:{size}px;font-weight:700;margin:0 {gap}px'>→</div>"
    return f"<div style='display:flex;align-items:center'>{out}</div>"

banners = {
 # LinkedIn page cover 1128x191: logo overlaps bottom-left on desktop, so keep content right of ~300px
 "linkedin-company-banner-1128x191.png": (1128, 191, CSS + """
   <div class='g1' style='width:500px;height:500px;right:-120px;top:-260px'></div>
   <div style='position:absolute;left:330px;top:34px'>
     <div class='h' style='font-size:40px'>Clarity before <span class='t'>code.</span></div>
     <div style='font-size:17px;color:#cfd3ee;margin-top:10px'>The Clarity Engine for product teams · Rough idea → execution-ready docs</div>
   </div>
   <div style='position:absolute;left:330px;top:124px'>""" + steps(16, 8, 8) + """</div>
   <div class='mark' style='position:absolute;right:40px;top:40px;font-size:24px'>productflo<span>.ai</span></div>"""),
 # LinkedIn personal 1584x396: photo covers bottom-left ~ (0-430, 180-396)
 "linkedin-founder-banner-1584x396.png": (1584, 396, CSS + """
   <div class='g1' style='width:800px;height:800px;right:-200px;top:-420px'></div>
   <div class='g2' style='width:600px;height:600px;left:300px;bottom:-420px'></div>
   <div style='position:absolute;left:500px;top:70px'>
     <div class='pill' style='font-size:18px;padding:8px 16px'>FOUNDER, PRODUCTFLO.AI</div>
     <div class='h' style='font-size:64px;margin-top:22px'>Most products don't fail at execution.<br><span class='t'>They fail at definition.</span></div>
     <div style='font-size:22px;color:#cfd3ee;margin-top:22px'>19 years in product design &amp; strategy · Building the Clarity Engine for product teams</div>
   </div>
   """),
 # X header 1500x500: avatar overlaps bottom-left, centre-ish safe
 "x-header-1500x500.png": (1500, 500, CSS + """
   <div class='g1' style='width:800px;height:800px;right:-200px;top:-400px'></div>
   <div class='g2' style='width:600px;height:600px;left:-200px;bottom:-400px'></div>
   <div style='position:absolute;left:0;right:0;top:110px;text-align:center'>
     <div class='h' style='font-size:84px'>Clarity before <span class='t'>code.</span></div>
     <div style='font-size:26px;color:#cfd3ee;margin-top:20px'>Turn a rough idea into execution-ready product docs</div>
     <div style='display:flex;justify-content:center;margin-top:34px'>""" + steps(24, 12, 12) + """</div>
   </div>
   <div class='mark' style='position:absolute;right:50px;bottom:34px;font-size:30px'>productflo<span>.ai</span></div>"""),
}

covers = [("Start here", "→", "#7C5CFC"), ("Templates", "▤", "#2DD4BF"), ("Walkthroughs", "▶", "#A78BFA"), ("Free plan", "★", "#F7C948")]
for name, icon, colour in covers:
    slug = name.lower().replace(" ", "-")
    banners[f"instagram-highlight-{slug}-1080x1920.png"] = (1080, 1920, CSS + f"""
     <div style='position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:620px;height:620px;border-radius:50%;
       background:#181B33;border:6px solid {colour};display:flex;flex-direction:column;align-items:center;justify-content:center'>
       <div style='font-size:220px;line-height:1;color:{colour}'>{icon}</div>
       <div class='h' style='font-size:70px;margin-top:20px'>{name}</div>
     </div>""")

with sync_playwright() as p:
    b = p.chromium.launch()
    for fname, (w, h, html) in banners.items():
        pg = b.new_page(viewport={"width": w, "height": h})
        pg.set_content("<!DOCTYPE html><html><body style='width:%dpx;height:%dpx'>%s</body></html>" % (w, h, html))
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT / fname))
        pg.close()
        print("wrote", fname)
    b.close()
