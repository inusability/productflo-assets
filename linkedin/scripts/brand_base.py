"""Shared ProductFlo.ai LinkedIn image styles (1200x1200 base)."""
BASE = """
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{width:1200px;height:1200px;background:#0D0E1A;font-family:'DM Sans';color:#fff;position:relative;overflow:hidden}
.glow1{position:absolute;width:700px;height:700px;border-radius:50%;background:radial-gradient(circle,rgba(124,92,252,.28),transparent 65%);top:-250px;right:-200px}
.glow2{position:absolute;width:600px;height:600px;border-radius:50%;background:radial-gradient(circle,rgba(45,212,191,.13),transparent 65%);bottom:-260px;left:-220px}
.dots{position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.05) 1.5px,transparent 1.5px);background-size:36px 36px}
.wrap{position:absolute;inset:80px 90px;display:flex;flex-direction:column}
.pill{align-self:flex-start;background:#F7C948;color:#0D0E1A;font-weight:700;letter-spacing:2px;font-size:22px;padding:10px 20px;border-radius:8px;transform:rotate(-1.5deg)}
h1{font-family:'Anton';text-transform:uppercase;font-weight:400;font-size:92px;line-height:1.02;margin-top:28px}
h1 .t{color:#2DD4BF}
.scene{flex:1;position:relative;margin-top:36px}
.foot{display:flex;justify-content:space-between;align-items:flex-end}
.mark{font-weight:700;font-size:44px;letter-spacing:-1px}.mark span{color:#7C5CFC}
.tag{color:#F7C948;font-size:26px;font-weight:600}
.card{background:#181B33;border:1px solid rgba(167,139,250,.25);border-radius:22px;box-shadow:0 30px 60px rgba(0,0,0,.45)}
.sticky{position:absolute;font-family:'Comic Relief';font-weight:700;color:#1a1a2e;font-size:30px;line-height:1.25;padding:26px 28px;border-radius:6px;box-shadow:0 18px 34px rgba(0,0,0,.45)}
.mono{font-family:'Anonymous Pro'}
</style>
<div class="glow1"></div><div class="glow2"></div><div class="dots"></div>
"""
