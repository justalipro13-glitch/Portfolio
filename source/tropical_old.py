# ================= THÈME TROPICAL =================
import re
from decor import monstera, banana, palm, manta, fish, place
h = open("project/Main.dc.html").read()

def between(s, a, b, new):
    i = s.index(a); j = s.index(b, i)
    return s[:i] + new + s[j:]

hero = open("p_hero.html").read()
hero_decor = "".join([
    place(palm(620, dark=True, delay="-2s"), "right: -60px; bottom: 40px; z-index: 1; opacity: .9", cls="", ),
    place(palm(520, flip=True, dark=True), "right: 18%; bottom: 20px; z-index: 1; opacity: .55", cls=""),
    place(monstera(340), "left: -120px; top: -90px; z-index: 2", o="20% 10%", a0="148deg", a1="156deg", dur="8s", rot="0deg"),
    place(banana(150), "left: -30px; bottom: 60px; z-index: 2", o="50% 100%", a0="18deg", a1="26deg", dur="6s"),
    place(monstera(150, "#5CC27A", "#1C7A45"), "left: 30%; top: -60px; z-index: 2; opacity: .9", o="50% 0%", a0="170deg", a1="178deg", dur="7s", delay="-3s"),
    '<div aria-hidden="true" style="position: absolute; inset: 0; z-index: 2; pointer-events: none">'
    + "".join(f'<div class="drift" style="left: {x}%; animation-delay: {d}s; animation-duration: {t}s">{monstera(s, "#6CCB86", "#2A8A50")}</div>' for x, d, t, s in ((15, 0, 16, 34), (42, -6, 19, 26), (68, -11, 17, 30)))
    + '</div>',
])
reels_html = open("p_reels.html").read()
hero = hero.replace("__HERO_DECOR__", hero_decor).replace("__REELS__", reels_html.replace('style="flex: 1 1 380px; min-width: 0; position: relative;', 'style="flex: 1 1 380px; min-width: 0; position: relative; z-index: 3;'))
h = between(h, "<!-- ============ HERO", "<!-- ============ MARQUEE", hero)

ali = open("p_ali.html").read()
ali = ali.replace("__MANTA_BIG__", manta(240)).replace("__MANTA_SMALL__", manta(130))
ali = ali.replace("__FISH__", "".join(fish(22, c) for c in ["#F2C76B", "#7FE0D4", "#F2C76B", "#FAFCF8"] * 3))
ali_decor = place(monstera(260, "#2E8B57", "#0B4D33"), "left: -90px; bottom: -60px; z-index: 1; opacity: .8", o="30% 100%", a0="20deg", a1="28deg", dur="9s")
ali = ali.replace("__ALI_DECOR__", ali_decor)
h = between(h, "<!-- ============ ALI TRAVEL", "<!-- ============ PROCESS", ali)

# décor dans les autres sections
def add_after(s, anchor, extra, newanchor=None):
    i = s.index(anchor)
    return s[:i] + (newanchor or anchor) + extra + s[i + len(anchor):]
h = add_after(h, '<section id="moi" style="padding: 130px 0 110px; position: relative">',
    place(monstera(230), "right: -70px; top: 40px", o="80% 20%", a0="-128deg", a1="-120deg", dur="8s")
    + place(banana(110), "left: -20px; bottom: 0", o="50% 100%", a0="12deg", a1="20deg", dur="6.5s"),
    '<section id="moi" style="padding: 130px 0 110px; position: relative; overflow: hidden">')
h = add_after(h, '<section id="experiences" style="padding: 40px 0 130px; position: relative">',
    place(banana(130), "right: -10px; top: 0; opacity: .9", o="50% 100%", a0="-160deg", a1="-152deg", dur="7s")
    + place(monstera(200, "#4FB06B", "#145E3A"), "left: -90px; top: 45%; opacity: .85", o="0% 50%", a0="70deg", a1="78deg", dur="9s"),
    '<section id="experiences" style="padding: 40px 0 130px; position: relative; overflow: hidden">')
h = add_after(h, '<section id="services" style="padding: 120px 0; background: #EAD9C2; position: relative; overflow: hidden">',
    place(monstera(300), "right: -110px; bottom: -80px", o="100% 100%", a0="-40deg", a1="-32deg", dur="8s")
    + place(palm(460, flip=True), "left: -60px; bottom: -40px; opacity: .9", cls=""))
h = add_after(h, '<section aria-label="Comment on travaille ensemble" style="padding: 130px 0 110px">',
    place(palm(380), "right: -40px; bottom: 0; opacity: .85", cls=""),
    '<section aria-label="Comment on travaille ensemble" style="padding: 130px 0 110px; position: relative; overflow: hidden">')
h = add_after(h, 'border-radius: 40px; padding: clamp(48px, 7vw, 96px) clamp(28px, 6vw, 80px); display: flex; flex-direction: column; align-items: center; text-align: center; gap: 26px">',
    place(monstera(240, "#2E8B57", "#0B4D33"), "left: -70px; bottom: -70px; opacity: .9", o="0% 100%", a0="30deg", a1="38deg", dur="8s")
    + place(banana(120, "#4FB06B", "#14663A"), "right: 20px; top: -40px", o="50% 0%", a0="-170deg", a1="-162deg", dur="6s"))
h = add_after(h, 'border-radius: 36px; padding: 56px 48px; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(230px, 100%), 1fr)); gap: 40px; position: relative; overflow: hidden">',
    '<div aria-hidden="true" class="swim s3" style="position: absolute; top: 55%; left: 0; pointer-events: none; opacity: .35"><div class="mantabob">' + manta(120, "#3CC6C0", "#7FE0D4") + '</div></div>')

# palette
MAP = [("#F4EBDD", "#EEF6F1"), ("#FBF7F0", "#FAFCF8"), ("#2B2420", "#0E2A22"), ("#A54A26", "#08716E"), ("#7E3518", "#064E4B"),
       ("#236A70", "#0C4A3E"), ("#1C5A5F", "#0A3D33"), ("#2C7378", "#1A5F4F"), ("#EDC58F", "#7FE0D4"), ("#D9C3A5", "#CFE3D8"),
       ("#EAD9C2", "#DCEEE6"), ("#F6EEE2", "#F4FAF6"), ("#556030", "#2F6B3A"), ("#6B5E55", "#4E625A"), ("#4F443D", "#3D4F48"),
       ("#3F352F", "#2D3D37"), ("#D9CFC4", "#C7DCD3"), ("#DDEBEA", "#D3ECE8"), ("#B9603A", "#0F8F89"), ("#F6D7B4", "#BDF2EA"),
       ("#F6E5D3", "#DDF5F1"), ("#9FC2C0", "#9FDCD5"), ("#D7A37F", "#B8E0C2"), ("#C9CBB0", "#CDE5C4"), ("#D9893F", "#E8A93A"),
       ("#8A9463", "#4E9A5B"), ("#4A3A2D", "#2D3D37"), ("#5A4636", "#2D3D37"),
       ("rgba(244,235,221", "rgba(238,246,241"), ("rgba(43,36,32", "rgba(14,42,34"), ("rgba(165,74,38", "rgba(8,113,110")]
for a, b in MAP:
    h = h.replace(a, b).replace(a.lower(), b)

css = """.sway{transform-origin:var(--o,50% 100%);animation:sway 7s ease-in-out infinite;will-change:transform}
@keyframes sway{0%,100%{transform:rotate(var(--a0,-3deg))}50%{transform:rotate(var(--a1,4deg))}}
.palmsway{transform-origin:150px 135px;animation:palm 5s ease-in-out infinite}
@keyframes palm{0%,100%{transform:rotate(-3deg)}35%{transform:rotate(4deg) skewX(2deg)}70%{transform:rotate(-1deg)}}
.drift{position:absolute;top:-60px;animation:drift 17s linear infinite;opacity:.85}
@keyframes drift{0%{transform:translate(0,0) rotate(0)}25%{transform:translate(60px,220px) rotate(80deg)}50%{transform:translate(-20px,450px) rotate(160deg)}75%{transform:translate(70px,680px) rotate(250deg)}100%{transform:translate(10px,940px) rotate(340deg)}}
.swim{animation:swim 26s linear infinite;will-change:transform}
.swim.s2{animation-name:swim2;animation-duration:38s;animation-delay:-14s}
@keyframes swim2{0%{transform:translateX(calc(100vw + 300px)) rotate(-90deg)}50%{transform:translateX(50vw) translateY(-25px) rotate(-84deg)}100%{transform:translateX(-300px) rotate(-90deg)}}
.swim.s3{animation-duration:30s}
@keyframes swim{0%{transform:translateX(-300px) translateY(0) rotate(90deg)}25%{transform:translateX(25vw) translateY(-30px) rotate(84deg)}50%{transform:translateX(50vw) translateY(20px) rotate(96deg)}75%{transform:translateX(75vw) translateY(-20px) rotate(86deg)}100%{transform:translateX(calc(100vw + 300px)) translateY(0) rotate(90deg)}}
.mantabob{animation:bob 3s ease-in-out infinite}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-10px)}}
.mantawing{transform-origin:100px 70px;animation:flap 3s ease-in-out infinite}
@keyframes flap{0%,100%{transform:scaleX(1)}50%{transform:scaleX(.8) scaleY(1.04)}}
.school{animation:school 22s linear infinite}
@keyframes school{0%{transform:translateX(110vw)}100%{transform:translateX(-300px)}}
.bubble{position:absolute;bottom:-20px;width:10px;height:10px;border-radius:50%;border:1.5px solid rgba(255,255,255,.55);background:rgba(255,255,255,.08);animation:bubble 9s ease-in infinite}
.bubble.b2{width:6px;height:6px;animation-duration:7s;animation-delay:-2s}
.bubble.b3{width:14px;height:14px;animation-duration:11s;animation-delay:-6s}
@keyframes bubble{0%{transform:translate(0,0);opacity:0}10%{opacity:1}50%{transform:translate(14px,-45vh)}100%{transform:translate(-8px,-95vh);opacity:0}}
.caustics{background:repeating-linear-gradient(100deg,rgba(255,255,255,0) 0 60px,rgba(180,255,245,.10) 60px 90px,rgba(255,255,255,0) 90px 170px);transform-origin:50% 0;animation:rays 9s ease-in-out infinite alternate;mask-image:linear-gradient(180deg,#000,transparent);-webkit-mask-image:linear-gradient(180deg,#000,transparent)}
@keyframes rays{from{transform:skewX(-8deg) translateX(-40px)}to{transform:skewX(8deg) translateX(40px)}}
.sunrays{background:repeating-conic-gradient(from 200deg at 70% 0%,rgba(255,240,200,.12) 0 4deg,rgba(255,240,200,0) 4deg 12deg);mask-image:radial-gradient(circle at 70% 0%,#000 10%,transparent 70%);-webkit-mask-image:radial-gradient(circle at 70% 0%,#000 10%,transparent 70%);animation:rays 12s ease-in-out infinite alternate}
.herobg{animation:herozoom 30s ease-in-out infinite alternate}
@keyframes herozoom{from{transform:scale(1)}to{transform:scale(1.08)}}
.btn-aqua:hover{background-color:#FAFCF8 !important;color:#0A2A22 !important}
"""
h = h.replace("@media (prefers-reduced-motion: reduce){", css + "@media (prefers-reduced-motion: reduce){", 1)

# JS : vidéo de fond du hero
bg = dict(src=u("v:kanha-0"), poster=u("p:kanha-0"))
h = h.replace("var PORTRAIT =", "var HEROBG = " + json.dumps(bg) + ";\nvar PORTRAIT =", 1)
h = h.replace("this.statsRef = function", "this.heroBgRef = function (el) { if (el && self._hb !== el) { self._hb = el; self.forcePlay(el); } };\n    this.statsRef = function", 1)
h = h.replace("portrait: PORTRAIT,", "portrait: PORTRAIT, heroBg: HEROBG, setHeroBg: self.heroBgRef,", 1)
h = h.replace("var WORDS = ['hôtels', 'villas', 'restaurants', 'spas', 'activités', 'marques'];", "var WORDS = ['hôtels', 'villas', 'restaurants', 'spas', 'activités', 'marques'];")
h = h.replace('"height":8600', '"height":9000')
open("project/Main.dc.html", "w").write(h)
print("tropical ok", len(h))
