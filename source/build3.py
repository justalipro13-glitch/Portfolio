# ================= V5 : refonte « crème & sable », accueil plein écran, animation d'ouverture =================
import re as _re5
h = open("project/Main.dc.html").read()

# --- 1) Palette : vert sapin / menthe -> crème, sable, caramel, expresso (en une seule passe) ---
PAL = {
    "#FAFCF8": "#FBF8F3", "#0E2A22": "#2A211C", "#08716E": "#8E613C", "#7FE0D4": "#D9BB8E",
    "#3D4F48": "#4E433B", "#C7DCD3": "#DCCFC0", "#F4FAF6": "#FAF5EE", "#4E625A": "#6E6158",
    "#CFE3D8": "#E6D9C7", "#0A2A22": "#231B16", "#2D3D37": "#3E342D", "#0C4A3E": "#5A4030",
    "#EEF6F1": "#F5EFE6", "#DCEEE6": "#EBDFCF", "#C9E3DA": "#E0D2C1", "#064E4B": "#6E4A2E",
    "#DDF5F1": "#F3E6D3", "#D3ECE8": "#EEE2D2", "#BDF2EA": "#EBD3B0", "#2F6B3A": "#7A5A3A",
    "#F3F8F4": "#F8F3EC", "#E6F4EF": "#F1E8DC", "#CDE5C4": "#E5D7BF", "#B8E0C2": "#E3CFAE",
    "#9FDCD5": "#D9BF98", "#6B7D75": "#85776B", "#12463A": "#4A3527", "#0F8F89": "#A97B4F",
    "#0A221B": "#1E1713", "#0A1F19": "#1B1511",
    "rgba(250,252,248": "rgba(251,248,243", "rgba(14,42,34": "rgba(42,33,28", "rgba(6,28,22": "rgba(28,21,17",
    "rgba(127,224,212": "rgba(217,187,142", "rgba(238,246,241": "rgba(245,239,230", "rgba(8,113,110": "rgba(142,97,60",
    "rgba(180,255,245": "rgba(255,236,200",
}
_pk = {k.lower(): v for k, v in PAL.items()}
h = _re5.sub("|".join(_re5.escape(k) for k in sorted(PAL, key=len, reverse=True)), lambda m: _pk[m.group(0).lower()], h, flags=_re5.I)

# --- 2) Accueil : trois colonnes de photos verticales en fondu ---
COLS = [["selina-0", "cavaliers-0", "cretya-2", "riad-1"],
        ["kanha-0", "scape-1", "seaesta-1", "ouzoud-0"],
        ["lexus-2", "okuta-0", "dromadaire-1", "kanha-1"]]
cols = ""
for c, col in enumerate(COLS):
    cols += '<div class="hcol">'
    for k, key in enumerate(col):
        d = k * 6 - 1.5 - c * 2
        cols += f'<img class="hsl" src="{ids[key]}" alt="" loading="{"eager" if k == 0 else "lazy"}" style="--d: {d}">'
    cols += "</div>"
h = h.replace("__HERO_SLIDES__", cols)
h = _re5.sub(r'<p class="hero-in d2 serif"[^>]*>(Créons du contenu qui arrête le scroll\.?)</p>', r'<p class="hpunch hx d3">\1</p>', h)
assert 'class="hpunch' in h

# --- 3) Polices et styles ---
h = h.replace("family=Fraunces:", "family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300;1,400;1,500&amp;family=Fraunces:", 1)
CSS5 = """
.hero2{position:relative;height:100vh;height:100svh;min-height:640px;overflow:hidden;background:#1E1713;color:#FBF8F3;display:flex;align-items:center;justify-content:center}
.hcols{position:absolute;inset:0;display:grid;grid-template-columns:repeat(3,1fr);gap:3px;background:#1E1713}
.hcol{position:relative;overflow:hidden}
.hsl{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;animation:hsl 24s linear infinite both;animation-delay:calc(var(--d) * 1s);will-change:opacity,transform}
@keyframes hsl{0%{opacity:0;transform:scale(1.12)}5%{opacity:1}25%{opacity:1}30%{opacity:0;transform:scale(1.02)}100%{opacity:0;transform:scale(1)}}
.hshade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(24,18,14,.6) 0%,rgba(24,18,14,.12) 26%,rgba(24,18,14,.3) 55%,rgba(24,18,14,.82) 100%),radial-gradient(ellipse at center,rgba(24,18,14,.35),transparent 65%)}
.hcontent{position:relative;z-index:2;width:100%;max-width:1240px;padding:90px 24px 70px;display:flex;flex-direction:column;align-items:center;text-align:center;gap:18px}
.heyebrow{margin:0;font-size:12px;font-weight:700;letter-spacing:.32em;text-transform:uppercase;color:#EBD7B6}
.hname{margin:0 -.14em 0 0;font-family:'Cormorant Garamond',Georgia,serif;font-weight:300;text-transform:uppercase;font-size:clamp(54px,11.5vw,176px);line-height:.92;letter-spacing:.14em;text-shadow:0 10px 60px rgba(0,0,0,.35)}
.hname span{display:inline-block}
.hname.hx{animation-name:hname;animation-duration:1.8s}
@keyframes hname{from{opacity:0;letter-spacing:.42em;filter:blur(12px)}to{opacity:1;letter-spacing:.14em;filter:none}}
.hslogan{margin:0;font-family:'Cormorant Garamond',Georgia,serif;font-style:italic;font-weight:400;font-size:clamp(26px,3vw,40px);line-height:1.1;color:#F3E3C8}
.hcaret{display:inline-block;width:2px;height:.8em;margin-left:4px;background:#EBD7B6;vertical-align:-.05em}
.hline{margin:0;display:flex;flex-wrap:wrap;justify-content:center;align-items:baseline;gap:0 8px;font-size:clamp(16px,1.5vw,19px);color:rgba(251,248,243,.9)}
.hwords{display:inline-grid;justify-items:center;font-family:'Cormorant Garamond',Georgia,serif;font-style:italic;font-size:1.4em;color:#EBD7B6}
.hpunch{margin:0;font-family:'Cormorant Garamond',Georgia,serif;font-style:italic;font-size:clamp(22px,2.3vw,30px);color:#FBF8F3}
.hcta{display:flex;flex-wrap:wrap;justify-content:center;gap:12px;margin-top:12px}
.hbtn{display:inline-flex;align-items:center;justify-content:center;padding:17px 30px;border-radius:999px;font-size:13px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;text-decoration:none;transition:background-color .3s ease,color .3s ease,transform .3s ease}
.hbtn:hover{transform:translateY(-2px)}
.hbtn-solid{background:#FBF8F3;color:#2A211C}
.hbtn-solid:hover{background:#EBD7B6}
.hbtn-ghost{border:1px solid rgba(251,248,243,.75);color:#FBF8F3}
.hbtn-ghost:hover{background:rgba(251,248,243,.14)}
.hero2>.hfoot{position:absolute;z-index:2;left:0;right:0;bottom:0;margin:0 auto;max-width:1240px;padding:0 24px 34px;display:flex;justify-content:space-between;font-size:11px;font-weight:700;letter-spacing:.24em;text-transform:uppercase;color:rgba(251,248,243,.72)}
.hx{animation:hxin 1.3s cubic-bezier(.2,.7,.2,1) both}
.hx.d1{animation-delay:.1s}.hx.d2{animation-delay:.55s}.hx.d3{animation-delay:.7s}.hx.d4{animation-delay:.85s}.hx.d5{animation-delay:1s}
@keyframes hxin{from{opacity:0;transform:translateY(28px);filter:blur(8px)}to{opacity:1;transform:none;filter:none}}
html.intro-on:not(.intro-out) .hx{animation-play-state:paused}
@media (max-width:760px){.hcols{grid-template-columns:1fr}.hcol:nth-child(n+2){display:none}.hero2>.hfoot{display:none}.hline{flex-direction:column;align-items:center;gap:0}.hcontent{padding-bottom:110px}.hbtn{padding:15px 24px;font-size:12px}}
.serif{font-family:'Cormorant Garamond',Georgia,serif !important;font-size-adjust:.47;font-variant-numeric:lining-nums}
h2.serif,h3.serif{letter-spacing:-.005em}
.ptile,.reel,.tile{border-radius:6px !important}
.ring-item,.pcard{border-radius:10px !important}
@supports (animation-timeline: view()){.ptile,.reel{animation:tileIn linear both;animation-timeline:view();animation-range:entry 0% entry 40%}}
@keyframes tileIn{from{opacity:0;transform:translateY(30px) scale(.97)}to{opacity:1;transform:none}}
.dots{background:rgba(42,33,28,.28) !important;padding:10px 6px !important}
.trustband{padding:34px 0 !important;background:#F5EFE6 !important}
.trustband p{margin-bottom:18px !important;letter-spacing:.3em !important;font-size:11px !important}
.trustband span{font-family:'Cormorant Garamond',Georgia,serif !important;font-style:normal !important;font-weight:400 !important;text-transform:uppercase;letter-spacing:.2em;font-size:clamp(18px,1.8vw,24px) !important;opacity:.85 !important}
.nav{position:fixed !important;left:0;right:0;top:0;transition:background-color .4s ease,border-color .4s ease,color .4s ease}
html[data-scrolled] .nav{background:#F5EFE6 !important;box-shadow:0 10px 30px -20px rgba(42,33,28,.35)}
html:not([data-scrolled]) .nav{background:linear-gradient(180deg,rgba(24,18,14,.45),rgba(24,18,14,0)) !important;border-bottom-color:transparent !important;color:#FBF8F3}
html:not([data-scrolled]) .nav a,html:not([data-scrolled]) .nav nav{color:#FBF8F3}
html:not([data-scrolled]) .nav .btn-dark{background:#FBF8F3 !important;color:#2A211C !important}
html:not([data-scrolled]) .nav [role=group]{border-color:rgba(251,248,243,.5) !important}
html:not([data-scrolled]) .nav [role=group] button[aria-pressed=false]{color:#FBF8F3 !important}
html:not([data-scrolled]) .nav [role=group] button[aria-pressed=true]{background:#FBF8F3 !important;color:#2A211C !important}
"""
h = h.replace("</style>", CSS5 + "</style>", 1)
# Déc. 2026 : section « Vlogs voix off » retirée (les vlogs restent dans « Mes vidéos »)
if '<section id="vlogs"' in h:
    _v = h.index('<section id="vlogs"'); _ve = h.index('</section>', _v) + len('</section>')
    h = h[:_v] + h[_ve:]
h = h.replace('<a class="ul" href="#vlogs">Vlogs voix off</a>', '')
open("project/Main.dc.html", "w").write(h)

# --- 4) Animation d'ouverture (insérée par export/make.py, hors du rendu de la page) ---
CARDS = [("majorelle-0", "-34vw", "-17vh", "-8deg", ".25s"), ("cretya-1", "31vw", "-21vh", "7deg", ".4s"),
         ("aquabella-1", "-27vw", "23vh", "6deg", ".55s"), ("atlas-1", "33vw", "21vh", "-5deg", ".7s"),
         ("hana-0", "1vw", "-35vh", "3deg", ".85s")]
cards = "".join(f'<div class="icard" style="--x: {x}; --y: {y}; --r: {r}; --dl: {dl}"><img src="{ids[k]}" alt=""></div>' for k, x, y, r, dl in CARDS)
intro = ('<div id="intro" aria-hidden="true">' + cards +
         '<div class="imark"><span class="iname">Alicia Bedu</span><span class="isub">I live my life</span></div>'
         '<div class="ibar"><i></i></div></div>\n'
         '<script>(function(){var d=document.documentElement,el=document.getElementById("intro"),t;'
         'try{if(sessionStorage.getItem("introSeen")||(window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches)){return;}sessionStorage.setItem("introSeen","1");}catch(e){}'
         'd.classList.add("intro-on");'
         'function end(){if(d.classList.contains("intro-out"))return;clearTimeout(t);d.classList.add("intro-out");setTimeout(function(){d.classList.remove("intro-on");d.classList.remove("intro-out");},1100);}'
         't=setTimeout(end,3300);el.addEventListener("click",end);window.addEventListener("keydown",end);})();</script>\n')
INTRO_CSS = """<style>
#intro{position:fixed;inset:0;z-index:9999;display:none;align-items:center;justify-content:center;overflow:hidden;background:radial-gradient(ellipse at center,#33281F 0%,#1E1713 70%);color:#FBF8F3;perspective:1200px;cursor:pointer}
html.intro-on #intro{display:flex}
html.intro-on body{overflow:hidden}
html.intro-out #intro{transform:translateY(-100%);transition:transform 1s cubic-bezier(.77,0,.18,1)}
.icard{position:absolute;width:clamp(104px,12vw,180px);aspect-ratio:3/4;border-radius:14px;overflow:hidden;box-shadow:0 30px 60px -20px rgba(0,0,0,.7);animation:icard 2.4s cubic-bezier(.16,.8,.2,1) both;animation-delay:var(--dl)}
.icard img{width:100%;height:100%;object-fit:cover;display:block}
@keyframes icard{0%{opacity:0;transform:translate3d(0,0,-700px) rotate(0) scale(.6)}35%{opacity:1}100%{opacity:1;transform:translate3d(var(--x),var(--y),0) rotate(var(--r)) scale(1)}}
.imark{position:relative;z-index:2;text-align:center;padding:0 16px}
.iname{display:block;font-family:'Cormorant Garamond',Georgia,serif;font-weight:300;font-size:clamp(40px,7vw,100px);line-height:1;letter-spacing:.18em;margin-right:-.18em;text-transform:uppercase;text-shadow:0 8px 40px rgba(0,0,0,.6);animation:iname 1.7s .35s cubic-bezier(.2,.7,.2,1) both}
@keyframes iname{from{opacity:0;letter-spacing:.6em;filter:blur(14px)}to{opacity:1;letter-spacing:.18em;filter:none}}
.isub{display:block;margin-top:14px;font-family:'Cormorant Garamond',Georgia,serif;font-style:italic;font-size:clamp(22px,2.6vw,32px);color:#EBD7B6;animation:isub 1s 1.3s ease both}
@keyframes isub{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
.ibar{position:absolute;left:50%;bottom:48px;width:160px;height:1px;background:rgba(251,248,243,.2);transform:translateX(-50%)}
.ibar i{display:block;height:100%;background:#EBD7B6;transform-origin:left;animation:ibar 3s cubic-bezier(.6,0,.2,1) both}
@keyframes ibar{from{transform:scaleX(0)}to{transform:scaleX(1)}}
</style>
"""
open("project/intro.html", "w").write(INTRO_CSS + intro)
print("v5 ok", len(h))
exec(open("build4.py").read())
