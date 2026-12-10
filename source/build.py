import json
from places import PLACES, GALLERY, HERO, PORTRAIT
ids = {}
for l in open("ids.txt"):
    if l.strip():
        k, v = l.split(); ids[k] = "/_blob/" + v
def u(k): return ids[k]

from places import ME
places = []
for p in PLACES:
    places.append(dict(id=p["id"], cat=p["cat"], name=p["name"], handle=p["handle"], where=p["where"], line=p["line"], vlog=p.get("vlog", ""), vlogDur=p.get("vlogDur", ""),
                       img=[u(i) for i in p["img"]], imgMe=[i in ME for i in p["img"]],
                       vid=[dict(src=u("v:" + v), poster=u("p:" + v), me=("V:" + v) in ME, sound=v in ("begude-entier", "aizu-vlog", "minimes-0", "e08")) for v in p["vid"]]))
from places import SHOOTS, EXTRAS
for sp in SHOOTS:
    places.append(dict(id=sp["id"], cat="modele", shootCat=sp["shootCat"], name=sp["name"], handle=sp["handle"], where=sp["where"], line=sp["line"], vlog="", vlogDur="",
                       img=[u(i) for i in sp["img"]], vid=[]))
_XL = {"hotels": "Hôtels & hébergements", "spas": "Spas & bien-être", "restos": "Restaurants", "activites": "Activités & aventures"}
for cat, lst in EXTRAS.items():
    vv = [dict(src=u("v:w%02d" % n), poster=u("p:w%02d" % n), sound=False) for n in lst if ("v:w%02d" % n) in ids]
    if vv:
        places.append(dict(id="more-" + cat, cat=cat, hidden=True, name=_XL[cat] + " · en vidéo", handle="", where="Encore plus de contenus", line="D'autres moments filmés pendant mes séjours et mes expériences.", vlog="", vlogDur="", img=[], vid=vv))
hero = []
for h in HERO:
    for p in PLACES:
        if h in p["vid"]:
            hero.append(dict(place=p["id"], vi=p["vid"].index(h), src=u("v:" + h), poster=u("p:" + h)))
js = open("p_script.js").read()
js = js.replace("__PLACES__", json.dumps(places, ensure_ascii=False, indent=0))
js = js.replace("__GALLERY__", json.dumps([[g[0], g[1]] for g in GALLERY]))
js = js.replace("__HERO__", json.dumps(hero))
js = js.replace("__PORTRAIT__", json.dumps(u(PORTRAIT)))
SOC = ["selina-1","kanha-1","lexus-1","scape-1","cretya-1","minimes-1","okuta-0","cavaliers-0","majorelle-0","atlas-0","seaesta-0","bleumathis-0","aquabella-0","ouzoud-0","riad-0"]
js = js.replace("__SOCIAL__", json.dumps([u(k) for k in SOC]))
js = js.replace("__HEROBG__", json.dumps(dict(src=u("v:kanha-0"), poster=u("p:kanha-0"))))
assert "</" not in js

L = open("tpl.html").read().split("\n")
def ln(a, b): return L[a - 1:b]   # 1-based inclusive
reels = open("p_reels.html").read().rstrip("\n").split("\n")
portrait = open("p_portrait.html").read().rstrip("\n").split("\n")
exp = open("p_exp.html").read().rstrip("\n").split("\n")
modal = open("p_modal.html").read().rstrip("\n").split("\n")
out = ln(1, 166) + reels + ln(189, 221) + portrait + ln(226, 287) + exp + ln(352, 492) + modal + ["", "</div>", "</x-dc>",
      """<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1440,"height":9200}}'>"""] + js.rstrip("\n").split("\n") + ["</script>", "</body>", "</html>"]
h = "\n".join(out) + "\n"
h = h.replace("[Ton prénom Nom]", "Alicia Bedu")
extra = """.dot .dot-label{opacity:0;transform:translateX(6px);transition:all .25s ease;pointer-events:none}\n.dot:hover .dot-label,.dot:focus-visible .dot-label{opacity:1;transform:none}\n.bounce{animation:bnc 1.6s ease-in-out infinite}\n@keyframes bnc{0%,100%{transform:translateY(-2px)}50%{transform:translateY(3px)}}\n.nextbtn:hover{background:#7FE0D4 !important}\nsection > div:not([aria-hidden]), section > ol, footer > *{position:relative;z-index:2}\n.decor{z-index:0 !important}\n@media (max-width: 900px){.decor{opacity:.35 !important}.decor img{max-width:140px}}\n.clink{transition:background-color .25s ease, transform .25s ease}\n.clink:hover{background-color:rgba(250,252,248,.3) !important;transform:translateY(-2px)}\n@media (max-width: 700px){.dots{display:none !important}}\n.eq{transform-origin:bottom;animation:eqb .9s ease-in-out infinite alternate}
.eq.e2{animation-delay:-.3s}.eq.e3{animation-delay:-.6s}.eq.e4{animation-delay:-.15s}
.eq.off{animation:none;opacity:.7}
@keyframes eqb{from{transform:scaleY(.3)}to{transform:scaleY(1)}}
.fadeimg{animation:fadeIn .4s ease both}
.tilt video{pointer-events:none}
"""
h = h.replace("@media (prefers-reduced-motion: reduce){", extra + "@media (prefers-reduced-motion: reduce){", 1)
open("project/Main.dc.html", "w").write(h)
print(len(h), h.count("<sc-if"), h.count("</sc-if>"), h.count("<sc-for"), h.count("</sc-for>"))

# ================= V3 : thème tropical, images réelles =================
_old = open("tropical_old.py").read().split("\n")
exec("\n".join(_old[56:94]))   # MAP + css
h = open("project/Main.dc.html").read()
def between(s, a, b, new):
    i = s.index(a); j = s.index(b, i)
    return s[:i] + new + s[j:]
def C(k): return ids["c:" + k]
def real(k, w, style, o="50% 100%", a0="-2deg", a1="2.5deg", dur="6s", delay="0s", flip=False, extra=""):
    return ""
    tf = "transform: scaleX(-1);" if flip else ""
    return (f'<div aria-hidden="true" class="decor" style="position: absolute; pointer-events: none; {style}"><div style="{tf}">'
            f'<div class="sway" style="--o: {o}; --a0: {a0}; --a1: {a1}; animation-duration: {dur}; animation-delay: {delay}">'
            f'<img src="{C(k)}" alt="" style="width: {w}px; height: auto; display: block; {extra}"></div></div></div>')

# hero
hero = open("p_hero.html").read()
hero_decor = (real("dattier", 260, "right: 10px; bottom: 30px; z-index: 1; opacity: .95", o="50% 100%", a0="-1.5deg", a1="2deg", dur="5s", extra="filter: brightness(.75) saturate(1.1)")
              + real("frond", 300, "left: 0; top: 0; z-index: 2", o="0% 0%", a0="-4deg", a1="3deg", dur="6s", flip=True, extra="filter: brightness(.85)"))
reels_html = open("p_reels.html").read()
hero = hero.replace("__HERO_DECOR__", hero_decor).replace("__REELS__", reels_html.replace('style="flex: 1 1 380px; min-width: 0; position: relative;', 'style="flex: 1 1 380px; min-width: 0; position: relative; z-index: 3;'))
h = between(h, "<!-- ============ HERO", "<!-- ============ MARQUEE", hero)
# plus de bandeau @
h = between(h, "<!-- ============ MARQUEE", "<!-- ============ QUI SUIS-JE", "")

# Ali Travel sous l'eau, avec la vraie photo de la tortue
ali = open("p_ali.html").read()
i = ali.index('<div aria-hidden="true" style="position: absolute; inset: 0; pointer-events: none">'); j = ali.index("__ALI_DECOR__")
ali = ali[:i] + ('<img src="' + ids["kanha-1"] + '" alt="" aria-hidden="true" class="herobg" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: 50% 0%; opacity: .55" data-t="1">'
      '<div aria-hidden="true" style="position: absolute; inset: 0; background: linear-gradient(180deg, rgba(4,60,80,.55), rgba(3,30,45,.85))"></div>'
      '<div aria-hidden="true" style="position: absolute; inset: 0; pointer-events: none"><span class="bubble" style="left: 12%"></span><span class="bubble b2" style="left: 28%"></span><span class="bubble b3" style="left: 47%"></span><span class="bubble" style="left: 66%; animation-delay: -3s"></span><span class="bubble b2" style="left: 81%; animation-delay: -5s"></span><span class="bubble b3" style="left: 93%; animation-delay: -1s"></span></div>') + ali[j:]
ali = ali.replace("__ALI_DECOR__", "")
ali = ali.replace('<div aria-hidden="true" class="caustics"', '<div aria-hidden="true" class="caustics" data-x="1"')
h = between(h, "<!-- ============ ALI TRAVEL", "<!-- ============ PROCESS", ali)

def add_after(s, anchor, extra, newanchor=None):
    i = s.index(anchor)
    return s[:i] + (newanchor or anchor) + extra + s[i + len(anchor):]
h = add_after(h, '<section id="moi" style="padding: 130px 0 110px; position: relative">',
    real("frond", 240, "right: 0; top: 0; opacity: .95", o="100% 0%", a0="-3deg", a1="3deg", dur="6.5s"),
    '<section id="moi" style="padding: 130px 0 110px; position: relative; overflow: hidden">')
h = add_after(h, '<section id="experiences" style="padding: 90px 0 130px; position: relative">',
    real("coco", 220, "right: 0; top: 0; opacity: .9", o="50% 100%", a0="-3deg", a1="3deg", dur="7s", flip=True),
    '<section id="experiences" style="padding: 90px 0 130px; position: relative; overflow: hidden">')
h = add_after(h, '<section id="services" style="padding: 120px 0; background: #EAD9C2; position: relative; overflow: hidden">',
    real("dattier", 200, "left: 0; bottom: 0; opacity: .9", dur="5.5s") + real("frond", 240, "right: 0; top: 0", o="100% 0%", dur="7s"))
h = add_after(h, '<section aria-label="Comment on travaille ensemble" style="padding: 130px 0 110px">',
    real("coco", 180, "left: 0; top: 0; opacity: .85", flip=True, dur="6s"),
    '<section aria-label="Comment on travaille ensemble" style="padding: 130px 0 110px; position: relative; overflow: hidden">')
h = add_after(h, 'border-radius: 40px; padding: clamp(48px, 7vw, 96px) clamp(28px, 6vw, 80px); display: flex; flex-direction: column; align-items: center; text-align: center; gap: 26px">',
    real("frond", 220, "left: 0; bottom: 0; opacity: .9", o="0% 100%", flip=True, dur="6s") + real("coco", 180, "right: 0; top: 0; opacity: .9", dur="7s"))

# texte « Qui suis-je » + bulles d'expériences cliquables
h = h.replace("de nager avec les poissons à monter à cheval", "de nager avec les raies manta à monter à cheval dans le désert")
i = h.index('<div class="reveal" style="display: flex; flex-wrap: wrap; gap: 10px; margin-top: 8px">')
j = h.index("</div>", i) + len("</div>")
h = h[:i] + open("p_bubbles.html").read() + h[j:]

# chiffres
h = h.replace('<span class="serif" style="font-size: clamp(56px, 6vw, 80px); line-height: 1; font-weight: 400">[X]</span>\n<span style="font-size: 16px; color: #D9CFC4">France, Maroc, Malaisie, Indonésie…</span>',
              '<span class="serif" style="font-size: clamp(56px, 6vw, 80px); line-height: 1; font-weight: 400">{{nCountries}}</span>\n<span style="font-size: 15px; line-height: 1.6; color: #D9CFC4">{{countryList}}</span>')
h = h.replace("Vues cumulées</span>", "J'aime sur TikTok</span>")
h = h.replace('<span class="serif" style="font-size: clamp(56px, 6vw, 80px); line-height: 1; font-weight: 400">[X]</span>\n<span style="font-size: 16px; color: #D9CFC4">[ou ton taux d\'engagement]</span>',
              '<span class="serif" style="font-size: clamp(56px, 6vw, 80px); line-height: 1; font-weight: 400">+{{likes}}k</span>\n<span style="font-size: 16px; color: #D9CFC4">sur l\'ensemble de mes vidéos</span>')

# expériences plus haut (juste après la couverture)
i = h.index("<!-- ============ EXPÉRIENCES"); j = h.index("<!-- ============ CE QUE J'APPORTE")
blk = h[i:j]; h = h[:i] + h[j:]
k = h.index("<!-- ============ QUI SUIS-JE"); h = h[:k] + blk + h[k:]
# vlogs juste après la galerie
k = h.index("<!-- ============ QUI SUIS-JE"); h = h[:k] + open("p_vlogs.html").read() + h[k:]
# réseaux après les chiffres
k = h.index("<!-- ============ CE QUE J'APPORTE"); h = h[:k] + open("p_social.html").read() + h[k:]
# liens
h = h.replace('<a href="https://instagram.com/"', '<a href="https://www.instagram.com/aliibdu/" target="_blank" rel="noopener"')
h = h.replace('<a href="https://tiktok.com/"', '<a href="https://www.tiktok.com/@ali.bdu" target="_blank" rel="noopener"')
h = h.replace("abonnés · [@ton_insta]", "abonnés · @aliibdu").replace("abonnés · [@ton_tiktok]", "abonnés · @ali.bdu")
h = h.replace("mailto:ton-email@exemple.com", "mailto:justali.pro13@gmail.com")
h = h.replace("[Ton email]</span>", "justali.pro13@gmail.com</span>").replace("[@ton_insta]</span>", "@aliibdu</span>").replace("[@ton_tiktok]</span>", "@ali.bdu</span>").replace("Ali Travel · [lien]</span>", "Ali Travel · @justali.voyages</span>")
h = h.replace('<a href="#contact" class="btn btn-aqua" style="align-self: flex-start; margin-top: 8px;', '<a href="https://www.instagram.com/justali.voyages/" target="_blank" rel="noopener" class="btn btn-aqua" style="align-self: flex-start; margin-top: 8px;')
h = h.replace(">[Lien Ali Travel]</a>", ">Voir @justali.voyages →</a>")
h = h.replace('<a class="ul" href="#moi">Qui suis-je</a>\n<a class="ul" href="#experiences">Expériences</a>', '<a class="ul" href="#experiences">Expériences</a>\n<a class="ul" href="#moi">Qui suis-je</a>')
anc = "Des vidéos verticales authentiques qui plongent votre audience dans l'expérience, comme si elle y était.</p>\n</div>"
assert anc in h
h = h.replace(anc, anc + """
<div class="svc reveal" style="background: #F6EEE2; border-radius: 26px; padding: 32px; display: flex; flex-direction: column; gap: 14px">
<span class="svc-ic" style="width: 56px; height: 56px; border-radius: 18px; background: #2B2420; display: flex; align-items: center; justify-content: center"><svg width="26" height="26" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="#FBF7F0" stroke-width="1.8" stroke-linecap="round"><rect x="9" y="3" width="6" height="11" rx="3"></rect><path d="M5 11 a7 7 0 0 0 14 0 M12 18 V21"></path></svg></span>
<h3 class="serif" style="margin: 0; font-size: 26px; font-weight: 400">Vlogs en voix off</h3>
<p style="margin: 0; font-size: 16px; line-height: 1.6; color: #4F443D">Des vlogs d'une minute où je raconte l'expérience avec ma voix, de l'arrivée jusqu'aux petits détails, comme au Château de la Bégude.</p>
</div>""", 1)
h = h.replace('<a class="ul" href="#moi">Qui suis-je</a>', '<a class="ul" href="#vlogs">Vlogs voix off</a>\n<a class="ul" href="#moi">Qui suis-je</a>', 1)
k = h.index('<a href="#top" class="toTop btn"'); h = h[:k] + open("p_navdots.html").read() + h[k:]
h = h.replace('<div class="overlay" style="position: fixed; inset: 0; z-index: 60;', '<div class="overlay" style="position: fixed; inset: 0; z-index: 60;', 1)

MAIL = "mailto:justali.pro13@gmail.com?subject=Collaboration%20avec%20Alicia%20Bedu"
h = h.replace('<a href="mailto:justali.pro13@gmail.com" class="btn btn-light"', '<a href="' + MAIL + '" target="_blank" rel="noopener" class="btn btn-light"')
import re as _re
lines = h.split("\n")
for i, l in enumerate(lines):
    if l.startswith('<span style="display: flex; align-items: center; gap: 8px"><svg') and l.endswith("</span>"):
        tgt = None
        if "justali.pro13@gmail.com" in l: tgt = MAIL
        elif "@aliibdu" in l: tgt = "https://www.instagram.com/aliibdu/"
        elif "@ali.bdu" in l: tgt = "https://www.tiktok.com/@ali.bdu"
        elif "justali.voyages" in l: tgt = "https://www.instagram.com/justali.voyages/"
        if tgt:
            lines[i] = '<a href="' + tgt + '" target="_blank" rel="noopener" class="clink" style="display: flex; align-items: center; gap: 8px; color: inherit; text-decoration: none; padding: 10px 16px; border-radius: 999px; background: rgba(250,252,248,.14)"' + l[len('<span style="display: flex; align-items: center; gap: 8px"'):-len("</span>")] + "</a>"
h = "\n".join(lines)
for a, b in MAP:
    h = h.replace(a, b).replace(a.lower(), b)
h = h.replace("@media (prefers-reduced-motion: reduce){", css + """.slide{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:opacity 1s ease, transform 6s ease}
.clickme{animation:nudge 1.8s ease-in-out infinite}
@keyframes nudge{0%,100%{transform:translateX(0)}50%{transform:translateX(6px)}}
.tap{animation:tap 1.8s ease-in-out infinite}
@keyframes tap{0%,100%{transform:scale(1)}50%{transform:scale(.86)}}
.exp{transition:transform .3s ease, background-color .3s ease, color .3s ease}
.exp:hover{transform:translateY(-4px) scale(1.04);background-color:#0E2A22 !important;color:#FAFCF8 !important}
""" + "@media (prefers-reduced-motion: reduce){", 1)
open("project/Main.dc.html", "w").write(h)
print("v3 ok", len(h))

exec(open("build2.py").read())
