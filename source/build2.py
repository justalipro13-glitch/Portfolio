LEGAL_ADDR = "[à compléter]"
LEGAL_SIRET = "[à compléter]"
# ================= V4 : modèle photo, catégories, ombres de palmiers, diplôme =================
import re as _re2
h = open("project/Main.dc.html").read()
def S(k): return ids["s:" + k]
def shade(kind, w, style, origin, dur="11s", delay="0s", op=".26"):
    src = {"pr": S("palm_r"), "pl": S("palm_l"), "ba": S("banana")}[kind]
    return (f'<div aria-hidden="true" class="shade" style="position: absolute; pointer-events: none; z-index: 0; opacity: {op}; {style}">'
            f'<div class="gust" style="transform-origin: {origin}; animation-duration: {dur}; animation-delay: {delay}">'
            f'<img src="{src}" alt="" class="flutter" style="width: {w}px; max-width: 60vw; height: auto; display: block; transform-origin: {origin}"></div></div>')
# 1) plus de dessins : on retire les SVG décoratifs flottants
h = _re2.sub(r'<svg class="float[^"]*" aria-hidden="true"[^>]*>.*?</svg>', '', h, flags=_re2.S)
# 2) Expériences rangées par catégorie
a = h.index('<sc-for list="{{places}}" as="p" hint-placeholder-count="6">')
b = h.index('<div class="reveal" style="border: 2px dashed', a)
card = h[a:b]
card = card[card.index("\n") + 1: card.rindex("</sc-for>")]
gstart = h.rindex('<div style="display: grid;', 0, a)
gend = h.index('Collaborons →</a>\n</div>\n</div>', b) + len('Collaborons →</a>\n</div>\n</div>')
votre = h[b: gend - len("\n</div>")]
groups = ('<div style="display: flex; flex-direction: column; gap: 72px">\n<sc-for list="{{groups}}" as="g" hint-placeholder-count="4">\n'
  '<div style="display: flex; flex-direction: column; gap: 26px">\n'
  '<div class="reveal" style="display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 12px; padding-bottom: 14px; border-bottom: 1.5px solid rgba(14,42,34,.14)">'
  '<h3 class="serif" style="margin: 0; font-weight: 400; font-size: clamp(32px, 3.6vw, 48px); line-height: 1.05">{{g.label}}</h3>'
  '</div>\n'
  '<sc-if value="{{g.hasIntro}}" hint-placeholder-val="{{false}}"><div class="reveal" style="max-width: 760px; display: flex; flex-direction: column; gap: 8px"><p class="serif" style="margin: 0; font-size: clamp(22px, 2.4vw, 28px); font-style: italic; color: #08716E">{{g.introT}}</p><p style="margin: 0; font-size: 17px; line-height: 1.65; color: #2D3D37">{{g.intro}}</p></div></sc-if>\n'
  '<sc-for list="{{g.blocks}}" as="bl" hint-placeholder-count="2">'
  '<div style="display: flex; flex-direction: column; gap: 14px">'
  '<p style="margin: 0; display: flex; align-items: center; gap: 10px; font-size: 13px; font-weight: 800; letter-spacing: .12em; text-transform: uppercase; color: #0E2A22">'
  '<sc-if value="{{bl.isPhotos}}" hint-placeholder-val="{{true}}"><svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="#08716E" stroke-width="2"><rect x="3" y="5" width="18" height="14" rx="3"></rect><circle cx="9" cy="10" r="1.6"></circle><path d="M21 16 L15 11 L6 19"></path></svg></sc-if>'
  '<sc-if value="{{bl.isVideos}}" hint-placeholder-val="{{false}}"><svg width="14" height="14" viewBox="0 0 18 18" aria-hidden="true"><path d="M5 3 L15 9 L5 15 Z" fill="#08716E"></path></svg></sc-if>'
  '{{bl.title}}</p>'
  '<sc-if value="{{bl.isPhotos}}" hint-placeholder-val="{{true}}"><div class="pgrid">'
  '<sc-for list="{{bl.items}}" as="it" hint-placeholder-count="8"><button class="ptile" onClick="{{it.open}}" data-me="{{it.me}}" aria-label="Voir la photo en grand" style="cursor: pointer; border: 0; padding: 0; border-radius: 16px; overflow: hidden; aspect-ratio: 4 / 5; background: #CFE3D8; position: relative">'
  '<img src="{{it.src}}" alt="{{it.alt}}" loading="lazy" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; display: block"></button></sc-for></div></sc-if>'
  '<sc-if value="{{bl.isVideos}}" hint-placeholder-val="{{false}}"><div class="vgrid">'
  '<sc-for list="{{bl.items}}" as="r" hint-placeholder-count="6"><button class="reel" onClick="{{r.open}}" aria-label="Voir la vidéo" style="cursor: pointer; position: relative; border: 0; padding: 0; border-radius: 18px; overflow: hidden; aspect-ratio: 9 / 16; background: #0E2A22">'
  '<img src="{{r.poster}}" alt="" loading="lazy" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover">'
  '<span aria-hidden="true" style="position: absolute; left: 50%; top: 50%; transform: translate(-50%,-50%); width: 54px; height: 54px; border-radius: 50%; background: rgba(250,252,248,.88); display: flex; align-items: center; justify-content: center; box-shadow: 0 8px 24px rgba(0,0,0,.25)"><svg width="20" height="20" viewBox="0 0 24 24" fill="#0E2A22"><path d="M8 5v14l11-7z"/></svg></span>'
  '</button></sc-for></div></sc-if>'
  '<sc-if value="{{bl.hasMore}}" hint-placeholder-val="{{false}}"><button class="morebtn" onClick="{{bl.toggle}}"><span>Voir tout</span> <span>{{bl.total}}</span><svg width="14" height="14" viewBox="0 0 18 18" aria-hidden="true"><path d="M4 7 L9 12 L14 7" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"></path></svg></button></sc-if><sc-if value="{{bl.hasLess}}" hint-placeholder-val="{{false}}"><button class="morebtn" onClick="{{bl.toggle}}"><span>Réduire</span><svg width="14" height="14" viewBox="0 0 18 18" aria-hidden="true"><path d="M4 11 L9 6 L14 11" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"></path></svg></button></sc-if>'
  '</div></sc-for>\n'
  '</div>\n</sc-for>\n' + votre.replace('min-height: 360px', 'min-height: 220px; max-width: 520px') + '\n</div>')
h = h[:gstart] + groups + h[gend:]
h = _re2.sub(r'<p style="[^"]*">Les photos défilent toutes seules\. Ouvre une carte pour tout voir en grand, vidéos comprises\.</p>\n?', '', h)
# 3) section Modèle photo après « Qui suis-je »
k = h.index("<!-- ============ CHIFFRES")
h = h[:k] + open("p_model.html").read().replace("__SHADES_MODELE__",
      shade("pl", 560, "left: 0; top: 40px", "0% 25%", "12s")) + h[k:]
h = h.replace('<a class="ul" href="#moi">Qui suis-je</a>', '<a class="ul" href="#moi">Qui suis-je</a>\n<a class="ul" href="#modele">Modèle photo</a>', 1)
# 4) diplôme
dip = ('\n<div class="reveal" style="display: flex; align-items: center; gap: 16px; max-width: 600px; background: #FAFCF8; border: 1.5px solid rgba(8,113,110,.28); border-radius: 22px; padding: 18px 20px; box-shadow: 0 18px 40px -30px rgba(14,42,34,.55)">'
       '<span style="flex: 0 0 52px; width: 52px; height: 52px; border-radius: 16px; background: #08716E; display: flex; align-items: center; justify-content: center"><svg width="26" height="26" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="#FAFCF8" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M2 9 L12 4 L22 9 L12 14 Z"></path><path d="M6 11 V16 C 6 17.5, 9 19, 12 19 C 15 19, 18 17.5, 18 16 V11"></path><path d="M22 9 V14"></path></svg></span>'
       '<span style="display: flex; flex-direction: column; gap: 4px"><strong style="font-size: 17px; color: #0E2A22">Certifiée en community management</strong>'
       '<span style="font-size: 14px; line-height: 1.55; color: #3D4F48">Certification « Développer son activité avec le community management » (Up&amp;Com, enregistrée auprès de France Compétences), obtenue en 2026. Je sais donc aussi comment faire vivre vos contenus sur les réseaux.</span></span></div>')
anc = "parce que je reste naturelle et sincère.</p>\n</div>"
assert anc in h
h = h.replace(anc, anc + dip, 1)
# 5) carte « Shooting modèle » dans Ce que j'apporte
anc2 = "comme au Château de la Bégude.</p>\n</div>"
assert anc2 in h
h = h.replace(anc2, anc2 + """
<div class="svc reveal" style="background: #F4FAF6; border-radius: 26px; padding: 32px; display: flex; flex-direction: column; gap: 14px">
<span class="svc-ic" style="width: 56px; height: 56px; border-radius: 18px; background: #08716E; display: flex; align-items: center; justify-content: center"><svg width="26" height="26" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="#FAFCF8" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="7" width="18" height="13" rx="3"></rect><path d="M8 7 L9.5 4 H14.5 L16 7"></path><circle cx="12" cy="13.5" r="3.5"></circle></svg></span>
<h3 class="serif" style="margin: 0; font-size: 26px; font-weight: 400">Shooting modèle</h3>
<p style="margin: 0; font-size: 16px; line-height: 1.6; color: #3D4F48">Je pose pour vos photos produit, vos lookbooks et vos campagnes : mode, beauté, hôtellerie ou automobile. <a href="#modele" style="font-weight: 700">Voir mes shootings →</a></p>
</div>""", 1)
# 6) ombres de palmiers et de bananiers qui bougent avec le vent (sections claires)
def addshade(sec_start, html):
    global h
    i = h.index(sec_start); j = h.index(">", i) + 1
    tag = h[i:j]
    if "overflow: hidden" not in tag: tag = tag.replace('style="', 'style="overflow: hidden; ', 1)
    if "position: relative" not in tag: tag = tag.replace('style="', 'style="position: relative; ', 1)
    h = h[:i] + tag + html + h[j:]
addshade('<section id="experiences"', shade("pr", 600, "right: 0; top: 60px", "100% 25%", "11s") + shade("pl", 520, "left: 0; top: 1400px", "0% 25%", "12s", "-3s", ".2"))
addshade('<section id="moi"', shade("pl", 560, "left: 0; top: 40px", "0% 25%", "12.5s", "-4s", ".22"))
addshade('<section id="services"', shade("pr", 560, "right: 0; top: 40px", "100% 25%", "10s", "-1s", ".22"))
addshade('<section aria-label="Comment on travaille ensemble"', shade("pl", 360, "left: 0; top: 20px", "0% 25%", "11.5s", "-6s", ".2"))
#addshade('<section id="contact"', shade("pr", 700, "right: 0; top: -40px", "100% 25%", "12s", "-3s", ".2"))
css = """.shade{mix-blend-mode:multiply}
.gust{animation:gust 11s ease-in-out infinite;will-change:transform}
.flutter{animation:flutter 3.1s ease-in-out infinite}
@keyframes gust{0%{transform:rotate(0) skewX(0)}14%{transform:rotate(1.6deg) skewX(1deg)}24%{transform:rotate(-.4deg) skewX(-.3deg)}38%{transform:rotate(1deg) skewX(.6deg)}52%{transform:rotate(3deg) skewX(2.2deg)}60%{transform:rotate(1.2deg) skewX(.8deg)}68%{transform:rotate(2.4deg) skewX(1.6deg)}82%{transform:rotate(.2deg)}100%{transform:rotate(0) skewX(0)}}
@keyframes flutter{0%,100%{transform:translate(0,0) rotate(0)}30%{transform:translate(2px,-1px) rotate(.5deg)}60%{transform:translate(-1px,1px) rotate(-.4deg)}}
.pgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:14px}
.vgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:16px}
@media (max-width:700px){.pgrid{grid-template-columns:repeat(3,1fr);gap:6px}.vgrid{grid-template-columns:repeat(2,1fr);gap:8px}.ptile,.reel{border-radius:10px !important}}
.ptile img{transition:transform .5s ease}.ptile:hover img{transform:scale(1.06)}
.reel{transition:transform .3s ease}
.reel:hover{transform:translateY(-4px)}
@media (max-width: 700px){.shade{opacity:.16 !important}.shade img{max-width:85vw !important}}
@media (prefers-reduced-motion: reduce){.gust,.flutter{animation:none}}
"""
h = h.replace("@media (prefers-reduced-motion: reduce){", css + "@media (prefers-reduced-motion: reduce){", 1)
open("project/Main.dc.html", "w").write(h)
print("v4 ok", len(h), h.count("<sc-for"), h.count("</sc-for>"), h.count("<sc-if"), h.count("</sc-if>"))
# WhatsApp + réponse sous 24h
WA = "https://wa.me/33638104552?text=" + "Bonjour%20Alicia%2C%20je%20souhaiterais%20vous%20proposer%20une%20collaboration."
_wa = ('<a href="' + WA + '" target="_blank" rel="noopener" class="clink" style="display: flex; align-items: center; gap: 8px; color: inherit; text-decoration: none; padding: 10px 16px; border-radius: 999px; background: rgba(250,252,248,.14)">'
       '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20 L5.3 16.2 A8 8 0 1 1 8 18.8 Z"></path><path d="M9 9.5 C9 12.5 11.5 15 14.5 15 L15.5 13.8 L13.8 12.8 L13 13.5 C12 13 11 12 10.5 11 L11.2 10.2 L10.2 8.5 Z"></path></svg>WhatsApp · 06 38 10 45 52</a>\n')
h = open("project/Main.dc.html").read()
anchor = '<a href="https://www.instagram.com/aliibdu/" target="_blank" rel="noopener" class="clink"'
assert anchor in h
h = h.replace(anchor, _wa + anchor, 1)
h = h.replace('<p style="position: relative; margin: 0; font-size: 20px; color: #DDF5F1">Parlons-en !</p>',
              '<p style="position: relative; margin: 0; font-size: 20px; color: #DDF5F1">Parlons-en ! <span style="display: inline-block; margin-left: 8px; font-size: 14px; font-weight: 700; padding: 6px 12px; border-radius: 999px; background: rgba(127,224,212,.18); color: #BDF2EA">Réponse sous 24h</span></p>', 1)
open("project/Main.dc.html", "w").write(h)

# Mentions légales
h = open("project/Main.dc.html").read()
a = '<p style="margin: 0; font-size: 14px; color: #4E625A">Alicia Bedu · Créatrice de contenu voyage &amp; lifestyle</p>\n</footer>'
assert a in h
LEG = open("p_legal.html").read().replace("__ADRESSE__", LEGAL_ADDR).replace("__SIRET__", LEGAL_SIRET)
h = h.replace(a, a.replace("</footer>", LEG + "</footer>"), 1)
open("project/Main.dc.html", "w").write(h)

# Textes du portfolio Wellness
h = open("project/Main.dc.html").read()
def RR(a, c):
    global h
    assert a in h, a[:60]; h = h.replace(a, c, 1)
RR('<span>à travers mon regard.</span>\n</p>', '<span>à travers mon regard.</span>\n</p>\n<p class="hero-in d2 serif" style="margin: 0; font-size: clamp(22px, 2.6vw, 32px); font-style: italic; color: #FAFCF8; text-shadow: 0 4px 24px rgba(0,0,0,.35)">Créons du contenu qui arrête le scroll.</p>')
RR('Mes derniers posts, <em style="color: #08716E">avec leurs vues</em></h2>', 'Ils ont arrêté de scroller <em style="color: #08716E">pour ça.</em></h2>')
RR('Envie de faire vivre votre lieu à travers <em>mon regard</em> ?</h2>', 'Votre lieu mérite d\'être vécu <em>avant même d\'être découvert.</em></h2>\n<p style="position: relative; margin: 0; font-size: 20px; color: #DDF5F1">Envie de le faire vivre à travers mon regard ?</p>')
open("project/Main.dc.html", "w").write(h)

# hero : retirer les rayons coupés ; tortue entière
h = open("project/Main.dc.html").read()
h = h.replace('<div aria-hidden="true" class="sunrays" style="position: absolute; top: -30%; right: 10%; width: 60%; height: 120%"></div>', '', 1)
h = h.replace('class="herobg" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: 50% 0%; opacity: .55" data-t="1">',
              'class="turtlebg" style="position: absolute; top: 90px; left: 0; width: 100%; height: calc(100% - 90px); object-fit: cover; object-position: 66% 0%; opacity: .5; -webkit-mask-image: linear-gradient(180deg, transparent, #000 10%); mask-image: linear-gradient(180deg, transparent, #000 10%)">', 1)
open("project/Main.dc.html", "w").write(h)

# texte d'univers en tête des expériences
h = open("project/Main.dc.html").read()
a = "Des lieux que j'ai <em"
i = h.index(a); j = h.index("</h2>", i) + 5
h = h[:j] + '\n<div class="reveal" style="max-width: 780px; display: flex; flex-direction: column; gap: 8px; margin-top: 6px"><p class="serif" style="margin: 0; font-size: clamp(22px, 2.4vw, 28px); font-style: italic; color: #08716E">Le bien-être se vit, se ressent et se partage.</p><p style="margin: 0; font-size: 17px; line-height: 1.65; color: #2D3D37">Aujourd\'hui, le besoin de déconnexion se fait ressentir : une véritable parenthèse de détente, une expérience sensorielle, un moment hors du temps. À travers un contenu authentique et immersif, je mets en lumière l\'art de vivre, la sérénité et l\'univers unique de chaque établissement, pour éveiller les sens, inspirer l\'évasion et donner envie de vivre l\'expérience à son tour.</p></div>' + h[j:]
open("project/Main.dc.html", "w").write(h)

h = open("project/Main.dc.html").read()
a = "J'adore voyager et tout ce qui touche à la découverte. J'aime absolument tout faire, de nager avec les raies manta à monter à cheval dans le désert."
assert a in h
h = h.replace(a, "J'adore voyager et tout ce qui touche à la découverte. En voyage, je combine mes deux passions : poser comme modèle photo et faire vivre les hôtels, spas, restaurants et activités que je découvre, à travers mes photos et vidéos.", 1)
open("project/Main.dc.html", "w").write(h)

# ===== Sélecteur de langue FR / EN =====
h = open("project/Main.dc.html").read()
i18n = open("p_i18n.js").read()
k = h.index("data-dc-script"); k = h.index(">", k) + 1
h = h[:k] + "\n" + i18n + "\n" + h[k:]
RR("  componentDidMount() {\n    var self = this;", "  componentDidMount() {\n    var self = this;\n    var _l = 'fr'; try { _l = localStorage.getItem('ab-lang') || 'fr'; } catch (e) {}\n    if (_l === 'en') { this.setState({ lang: 'en' }); setTimeout(function () { I18N.set('en'); }, 0); }")
RR("  renderVals() {\n    var self = this;\n    var s = this.state;", "  renderVals() {\n    var self = this;\n    var s = this.state;\n    var _en = s.lang === 'en';\n    var langVals = { setFr: function () { self.setState({ lang: 'fr' }); I18N.set('fr'); }, setEn: function () { self.setState({ lang: 'en' }); I18N.set('en'); }, frBg: _en ? 'transparent' : '#08716E', frFg: _en ? '#0E2A22' : '#FAFCF8', enBg: _en ? '#08716E' : 'transparent', enFg: _en ? '#FAFCF8' : '#0E2A22', frOn: _en ? 'false' : 'true', enOn: _en ? 'true' : 'false' };")
open("project/Main.dc.html", "w").write(h)
h = open("project/Main.dc.html").read()
RR("      portrait: PORTRAIT, heroBg:", "      lang: langVals,\n      portrait: PORTRAIT, heroBg:")
tog = ('<div role="group" aria-label="Langue / Language" style="display: inline-flex; align-items: center; gap: 2px; padding: 3px; border-radius: 999px; border: 1px solid rgba(14,42,34,.22); font-size: 13px; font-weight: 700; letter-spacing: .04em">'
       '<button type="button" onClick="{{lang.setFr}}" aria-pressed="{{lang.frOn}}" aria-label="Français" style="cursor: pointer; border: 0; border-radius: 999px; padding: 6px 11px; font: inherit; background: {{lang.frBg}}; color: {{lang.frFg}}">FR</button>'
       '<button type="button" onClick="{{lang.setEn}}" aria-pressed="{{lang.enOn}}" aria-label="English" style="cursor: pointer; border: 0; border-radius: 999px; padding: 6px 11px; font: inherit; background: {{lang.enBg}}; color: {{lang.enFg}}">EN</button></div>\n')
RR('<a href="#contact" class="btn btn-dark" style="background: #08716E', tog + '<a href="#contact" class="btn btn-dark" style="background: #08716E')
open("project/Main.dc.html", "w").write(h)

# ===== Instagram modèle @justali.modele =====
h = open("project/Main.dc.html").read()
IGM = "https://www.instagram.com/justali.modele/"
_ig = '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="3" width="18" height="18" rx="5"></rect><circle cx="12" cy="12" r="4"></circle></svg>'
a = '<a href="https://www.instagram.com/aliibdu/" target="_blank" rel="noopener" class="clink"'
i = h.index(a); j = h.index("</a>", i) + 4
h = h[:j] + '\n<a href="' + IGM + '" target="_blank" rel="noopener" class="clink" style="display: flex; align-items: center; gap: 8px; color: inherit; text-decoration: none; padding: 10px 16px; border-radius: 999px; background: rgba(250,252,248,.14)">' + _ig + '@justali.modele · modèle photo</a>' + h[j:]
a = "ou poser pour vos campagnes, vos lookbooks et vos photos produit.</p>\n</div>\n"
assert a in h
h = h.replace(a, a + '<a href="' + IGM + '" target="_blank" rel="noopener" class="btn" style="display: inline-flex; align-items: center; gap: 10px; padding: 13px 20px; min-height: 44px; border-radius: 999px; background: #08716E; color: #FAFCF8; text-decoration: none; font-weight: 700; font-size: 15px">' + _ig + 'Mon Instagram modèle · @justali.modele</a>\n', 1)
open("project/Main.dc.html", "w").write(h)

# ===== Ali Travel : photo coucher de soleil =====
h = open("project/Main.dc.html").read()
i = h.index('class="turtlebg"'); i = h.rindex('<img', 0, i); j = h.index('>', i) + 1
h = h[:i] + '<img src="/_blob/3a89dcee0465668b14cc2ad764ece5de" alt="" aria-hidden="true" class="sunsetbg" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: 50% 52%">' + h[j:]
s = h.index('<section id="alitravel"'); e = h.index('</section>', s)
sec = h[s:e]
sec = sec.replace('background: linear-gradient(180deg, rgba(4,60,80,.55), rgba(3,30,45,.85))', 'background: linear-gradient(90deg, rgba(8,18,40,.78) 0%, rgba(8,18,40,.5) 45%, rgba(8,18,40,.08) 75%), linear-gradient(180deg, rgba(8,18,40,.45), transparent 25%)', 1)
import re
sec = re.sub(r'<div aria-hidden="true" style="position: absolute; inset: 0; pointer-events: none"><span class="bubble".*?</div>', '', sec, 1, flags=re.S)
sec = re.sub(r'<div aria-hidden="true" class="caustics"[^>]*>\s*</div>', '', sec)
h = h[:s] + sec + h[e:]
open("project/Main.dc.html", "w").write(h)

# ===== Ordre des sections (point de vue hôtels) =====
import re as _re5
h = open("project/Main.dc.html").read()
xs = h.index('<x-dc>')
body = h[xs:]
starts = [m.start() for m in _re5.finditer(r'<section[ >]', body)]
def blockstart(p):
    # include an HTML comment immediately before
    k = body.rfind('<!--', 0, p)
    if k != -1 and body[body.index('-->', k)+3:p].strip() == '': return k
    return p
bs = [blockstart(p) for p in starts]
last_end = body.index('</section>', starts[-1]) + len('</section>')
blocks = [body[bs[i]:bs[i+1]] for i in range(len(bs)-1)] + [body[bs[-1]:last_end]]
def key(b):
    m = _re5.search(r'<section([^>]*)>', b); a = m.group(1)
    i = _re5.search(r'id="([^"]*)"', a); l = _re5.search(r'aria-label="([^"]*)"', a)
    return i.group(1) if i else (l.group(1) if l else '?')
named = {key(b): b for b in blocks}
order = ['Couverture', 'moi', 'experiences', 'Galerie', 'vlogs', 'services', 'alitravel', 'modele', 'Mes chiffres', 'reseaux', 'Comment on travaille ensemble', 'contact']
assert sorted(order) == sorted(named.keys()), named.keys()
# make sure last block's trailing whitespace preserved
newbody = body[:bs[0]] + '\n'.join(named[k].rstrip() + '\n' for k in order) + body[last_end:]
h = h[:xs] + newbody
# nav order
navlinks = ['<a class="ul" href="#moi">Qui suis-je</a>', '<a class="ul" href="#experiences">Expériences</a>', '<a class="ul" href="#vlogs">Vlogs voix off</a>', '<a class="ul" href="#services">Ce que j\'apporte</a>', '<a class="ul" href="#alitravel">Ali Travel</a>', '<a class="ul" href="#modele">Modèle photo</a>']
open("project/Main.dc.html", "w").write(h)
h = open("project/Main.dc.html").read()
_links = _re5.findall(r'<a class="ul" href="#[a-z]+">[^<]*</a>', h)
_first = h.index(_links[0]); _lastp = h.index(_links[-1]) + len(_links[-1])
_seg = h[_first:_lastp]
_byhref = {_re5.search(r'#([a-z]+)', l).group(1): l for l in _links}
_ord = ['moi', 'experiences', 'vlogs', 'services', 'alitravel', 'modele']
assert sorted(_ord) == sorted(_byhref) and all(l in _seg for l in _links)
h = h[:_first] + '\n'.join(_byhref[k] for k in _ord) + h[_lastp:]
open("project/Main.dc.html", "w").write(h)

# ===== Finitions pro : bouton « Voir tout », bandeau de lieux =====
h = open("project/Main.dc.html").read()
_css = ('.morebtn{align-self:flex-start;display:inline-flex;align-items:center;gap:8px;margin-top:4px;padding:11px 20px;min-height:44px;border-radius:999px;border:1px solid rgba(14,42,34,.25);background:transparent;color:#0E2A22;font:inherit;font-size:14px;font-weight:700;cursor:pointer;transition:background .2s,color .2s}'
        '.morebtn:hover{background:#0E2A22;color:#FAFCF8}'
        '.ptile img,.reel img{transition:transform .6s cubic-bezier(.2,.7,.2,1)}.ptile:hover img,.reel:hover img{transform:scale(1.05)}'
        '.trustband{overflow:hidden;border-top:1px solid rgba(14,42,34,.08);border-bottom:1px solid rgba(14,42,34,.08);background:#FAFCF8;padding:18px 0;-webkit-mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent);mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent)}'
        '.trustband .track{display:flex;gap:44px;width:max-content;animation:marquee 60s linear infinite}'
        '.trustband span{white-space:nowrap;font-family:"Fraunces",Georgia,serif;font-style:italic;font-size:20px;color:#0E2A22;opacity:.75}'
        '.trustband span::after{content:"✦";font-style:normal;font-size:11px;margin-left:44px;color:#08716E;opacity:.7;vertical-align:middle}'
        '@media (prefers-reduced-motion:reduce){.trustband .track{animation:none}}')
if '.morebtn{' not in h:
    h = h.replace('</style>', _css + '</style>', 1)
_band = ('<div class="trustband" aria-label="Lieux où j\'ai créé du contenu">'
         '<p style="margin: 0 0 10px; text-align: center; font-size: 12px; font-weight: 800; letter-spacing: .16em; text-transform: uppercase; color: #08716E">Ils m\'ont accueillie</p>'
         '<div class="track"><sc-for list="{{marquee}}" as="mq" hint-placeholder-count="12"><span>{{mq.handle}}</span></sc-for></div></div>\n')
if 'class="trustband"' not in h:
    _i = h.index('aria-label="Couverture"'); _e = h.index('</section>', _i) + len('</section>')
    h = h[:_e] + '\n' + _band + h[_e:]
open("project/Main.dc.html", "w").write(h)
h = open("project/Main.dc.html").read()
_m = '@media (max-width:760px){nav[aria-label="Navigation principale"] a.ul{display:none}}'
if _m not in h: h = h.replace('</style>', _m + '</style>', 1)
open("project/Main.dc.html", "w").write(h)

# ===== 3D : anneau galerie, section preuve, effets =====
h = open("project/Main.dc.html").read()
_g = h.index('aria-label="Galerie"'); _ge = h.index('</section>', _g)
_cs = h.index('<div style="columns: 4 220px; column-gap: 16px">', _g)
_ce = h.index('</sc-for>\n</div>', _cs) + len('</sc-for>\n</div>')
_ring = ('<div class="ring-stage" aria-label="Galerie en 3D : faites glisser pour tourner">'
 '<div class="ring3d">'
 '<sc-for list="{{gallery}}" as="g" hint-placeholder-count="12">'
 '<button class="ring-item" onClick="{{g.open}}" aria-label="Agrandir : {{g.label}}" style="transform: {{g.tf}}">'
 '<img src="{{g.src}}" alt="{{g.label}}" loading="lazy" draggable="false">'
 '<span>{{g.label}}</span></button>'
 '</sc-for></div></div>'
 '<p class="ring-hint">Faites glisser pour explorer · cliquez pour agrandir</p>')
if 'class="ring3d"' not in h and _cs < _ge:
    h = h[:_cs] + _ring + h[_ce:]
if 'id="impact"' not in h:
    _v = h.index('<section id="vlogs"'); _ve = h.index('</section>', _v) + len('</section>')
    h = h[:_ve] + '\n' + open('p_proof.html').read() + h[_ve:]
_3css = ('.ring-stage{position:relative;height:clamp(440px,46vw,580px);perspective:1400px;perspective-origin:50% 30%;touch-action:pan-y;cursor:grab;user-select:none;-webkit-user-select:none}'
 '.ring-stage:active{cursor:grabbing}'
 '.ring3d{--r:760px;--back:-500px;position:absolute;left:50%;top:50%;width:0;height:0;transform-style:preserve-3d;transform:translateZ(var(--back,-220px)) rotateX(-7deg) rotateY(var(--ringA,0deg))}'
 '.ring-item{position:absolute;left:-110px;top:-150px;width:220px;height:300px;border:0;padding:0;border-radius:20px;overflow:hidden;background:#CFE3D8;cursor:pointer;backface-visibility:hidden;-webkit-backface-visibility:hidden;box-shadow:0 30px 60px -30px rgba(14,42,34,.6)}'
 '.ring-item img{width:100%;height:100%;object-fit:cover;display:block;pointer-events:none}'
 '.ring-item span{position:absolute;left:10px;bottom:10px;font-size:12px;font-weight:700;background:rgba(251,247,240,.92);color:#0E2A22;padding:5px 10px;border-radius:999px}'
 '.ring-hint{margin:8px 0 0;text-align:center;font-size:13px;font-weight:600;color:#08716E;opacity:.8}'
 '@media (max-width:760px){.ring3d{--r:500px;--back:-380px}.ring-item{left:-70px;top:-100px;width:140px;height:200px;border-radius:16px}.ring-stage{height:360px;perspective:900px}}'
 '.proof{position:relative;overflow:hidden;padding:120px 0 130px;background:radial-gradient(1200px 600px at 80% 0%,#12463A,transparent 60%),#0A221B;color:#FAFCF8}'
 '.proof-glow{position:absolute;width:620px;height:620px;left:-200px;bottom:-260px;border-radius:50%;background:radial-gradient(circle,rgba(127,224,212,.18),transparent 70%);pointer-events:none}'
 '.proof-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;perspective:1200px}'
 '.pcard{position:relative;padding:28px 26px 24px;border-radius:24px;background:linear-gradient(160deg,rgba(250,252,248,.09),rgba(250,252,248,.03));border:1px solid rgba(250,252,248,.12);transform-style:preserve-3d;transition:transform .25s ease,border-color .3s;will-change:transform}'
 '.pcard:hover{border-color:rgba(127,224,212,.5)}'
 '.pcard-wide{grid-column:1/-1;background:linear-gradient(120deg,rgba(127,224,212,.16),rgba(250,252,248,.03))}'
 '.pcard p{margin:0}.pnum{font-size:clamp(48px,5vw,68px);line-height:1;color:#7FE0D4;transform:translateZ(40px)}'
 '.ptitle{margin-top:14px!important;font-size:18px;font-weight:700;line-height:1.35;transform:translateZ(24px)}'
 '.ptext{margin-top:10px!important;font-size:15px;line-height:1.6;color:#C9E3DA}'
 '.psrc{margin-top:16px!important;font-size:11px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:rgba(250,252,248,.5)}'
 '.tilt3d{transform:perspective(900px) rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg))}'
 '[aria-label="Aperçu de mes contenus vidéo"]{transform:perspective(1200px) rotateY(var(--hx,0deg)) rotateX(var(--hy,0deg));transition:transform .4s ease-out;transform-style:preserve-3d}'
 '@media (prefers-reduced-motion:reduce){.tilt3d{transform:none}}')
if '.ring-stage{' not in h: h = h.replace('</style>', _3css + '</style>', 1)
open("project/Main.dc.html", "w").write(h)
exec(open("build3.py").read())
