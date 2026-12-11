# ===== build5 : refonte inspirée des références (titres condensés + script, accueil photo plein cadre, bordeaux) =====
import re as _r5
h = open("project/Main.dc.html").read()
HERO_ID = "d8e24221de9f1b8bd0d82cb04d2b0c4b"
# polices
if 'family=Oswald' not in h:
    h = h.replace("family=Pinyon+Script", "family=Oswald:wght@400;500;600&amp;family=Pinyon+Script", 1)
# accent bordeaux à la place du sable
h = h.replace('#8E613C', '#7B2D3B').replace('#A97B4F', '#93404F')
# --- accueil : une seule grande photo + prénom en script ---
_a = h.index('<div class="hcols" aria-hidden="true">'); _b = h.index('<div class="hshade"', _a)
h = h[:_a] + '<div class="hmedia" aria-hidden="true"><img src="/_blob/' + HERO_ID + '" alt="" loading="eager"></div>\n' + h[_b:]
h = h.replace('<div class="hnamewrap"><h1 class="hname hx d1"><span>Alicia</span> <span>Bedu</span></h1><span class="hsig" aria-hidden="true">Alicia</span></div>',
              '<h1 class="hname hx d1">Alicia Bedu</h1>', 1)
# phrases d'accroche déplacées sous l'accueil (comme « Hi! I'm… » des références)
_s = h.index('<p class="hline hx d3">'); _e = h.index('</p>', h.index('<p class="hpunch hx d3">')) + 4
_moved = h[_s:_e].replace('class="hline hx d3"', 'class="iline"').replace('class="hpunch hx d3"', 'class="ipunch"')
h = h[:_s] + h[_e:]
_ts = h.index('<div class="trustband"')
h = h[:_ts] + '<section class="introsec" aria-label="Accroche"><div class="introwrap reveal">' + _moved + '</div></section>\n' + h[_ts:]
# --- contact : bandeau de photos (comme « Let's create together ») ---
_c = h.index('<section id="contact"'); _sun = h.index('<div class="sun"', _c); _sune = h.index('</div>', _sun) + 6
if 'class="cstrip"' not in h:
    h = h[:_sune] + '\n<div class="cstrip" aria-hidden="true"><sc-for list="{{gallery}}" as="g" hint-placeholder-count="6"><img src="{{g.src}}" alt="" loading="lazy"></sc-for></div>' + h[_sune:]
CSS = """
/* --- build5 : direction artistique des références --- */
:root{--wine:#7B2D3B;--wine-dark:#3E1A21}
h2.serif{font-family:'Oswald','Arial Narrow',sans-serif!important;font-weight:500!important;text-transform:uppercase;letter-spacing:.01em!important;line-height:1.02!important;font-size-adjust:none!important}
h2.serif em{font-family:'Pinyon Script',cursive!important;font-style:normal!important;text-transform:none;font-weight:400!important;letter-spacing:0;font-size:1.18em;line-height:.8;color:var(--wine)}
/* accueil */
.hero2{background:#F4EEE6!important}
.hmedia{position:absolute;inset:0;overflow:hidden;transform-origin:50% 35%;transform:scale(calc(1 - var(--hp,0) * .1));border-radius:calc(var(--hp,0) * 40px);will-change:transform}
.hmedia img{width:100%;height:100%;object-fit:cover;object-position:50% 42%;animation:hzoom 14s ease-out both}
@keyframes hzoom{from{transform:scale(1.12)}to{transform:scale(1)}}
.hshade{transform:scale(calc(1 - var(--hp,0) * .1));transform-origin:50% 35%;border-radius:calc(var(--hp,0) * 40px)}
.hname{font-family:'Pinyon Script',cursive!important;text-transform:none!important;letter-spacing:0!important;font-weight:400!important;margin:0!important;font-size:clamp(84px,14vw,230px)!important;line-height:1.05!important;text-shadow:0 10px 50px rgba(0,0,0,.35)!important}
.hname.hx{animation-name:hname2!important;animation-duration:2s!important}
@keyframes hname2{from{opacity:0;transform:translateY(24px) scale(.97);filter:blur(10px)}to{opacity:1;transform:none;filter:none}}
.hslogan{display:none!important}
.hbtn-solid{background:#FBF8F3!important;color:var(--wine)!important}
/* accroche sous l'accueil */
.introsec{padding:clamp(80px,11vw,150px) 24px clamp(60px,8vw,110px);text-align:center;background:#F4EEE6}
.introwrap{max-width:980px;margin:0 auto;display:flex;flex-direction:column;align-items:center;gap:22px}
.iline{margin:0;font-family:'Cormorant Garamond',Georgia,serif;font-size:clamp(30px,3.8vw,54px);line-height:1.15;color:#2A211C;display:flex;flex-wrap:wrap;justify-content:center;align-items:baseline;gap:.3em}
.iline .hwords{font-family:'Pinyon Script',cursive!important;font-style:normal!important;color:var(--wine)!important;font-size:1.35em!important}
.ipunch{margin:0;font-family:'Oswald',sans-serif;text-transform:uppercase;letter-spacing:.18em;font-size:clamp(14px,1.3vw,17px);color:var(--wine)}
/* « Ils m'ont accueillie » en nuage de noms, comme « Trusted by brands like » */
.trustband{-webkit-mask-image:none!important;mask-image:none!important;background:transparent!important;border:0!important;padding:10px 24px 90px!important}
.trustband>p{font-family:'Oswald',sans-serif!important;font-size:clamp(20px,2vw,28px)!important;letter-spacing:.04em!important;color:#2A211C!important;margin-bottom:26px!important}
.trustband .track{animation:none!important;width:auto!important;max-width:1100px;margin:0 auto;flex-wrap:wrap;justify-content:center;gap:14px 34px!important}
.trustband .track span{opacity:.8!important}
.trustband .track span::after{display:none!important}
.trustband .track span:nth-child(n+19){display:none}
.trustband .track span:nth-child(4n+1){font-family:'Oswald',sans-serif!important;letter-spacing:.12em!important;font-size:18px!important}
.trustband .track span:nth-child(4n+2){font-family:'Cormorant Garamond',serif!important;font-style:italic!important;text-transform:none!important;letter-spacing:0!important;font-size:24px!important}
.trustband .track span:nth-child(4n+3){font-family:'Pinyon Script',cursive!important;text-transform:none!important;letter-spacing:0!important;font-size:30px!important;color:var(--wine)!important}
.trustband .track span:nth-child(4n){font-family:'Inter','Helvetica',sans-serif!important;letter-spacing:.28em!important;font-size:13px!important;font-weight:600!important}
/* chiffres sur fond clair, grands nombres condensés */
section[aria-label="Mes chiffres"] .reveal{background:transparent!important;color:#2A211C!important;border-top:1px solid rgba(42,33,28,.15);border-bottom:1px solid rgba(42,33,28,.15);border-radius:0!important}
section[aria-label="Mes chiffres"] .reveal *{color:#2A211C!important}
section[aria-label="Mes chiffres"] .reveal svg.spin{display:none}
section[aria-label="Mes chiffres"] .serif{font-family:'Oswald',sans-serif!important;font-weight:500!important;color:var(--wine)!important}
/* contact : carte bordeaux profond + bandeau photo */
#contact .reveal{background:var(--wine-dark)!important;padding-top:0!important}
#contact .sun{display:none}
.cstrip{display:flex;gap:8px;margin:0 calc(-1 * clamp(28px,6vw,80px)) 18px;width:calc(100% + 2 * clamp(28px,6vw,80px));height:clamp(140px,18vw,240px)}
.cstrip img{flex:1;min-width:0;height:100%;object-fit:cover;filter:saturate(.9)}
.cstrip img:nth-child(n+7){display:none}
@media (max-width:760px){.cstrip img:nth-child(n+4){display:none}}
#experiences h3.serif,#modele h3.serif,#modele span.serif{font-family:'Oswald',sans-serif!important;text-transform:uppercase;font-weight:500!important;letter-spacing:.02em}
h2.serif em{line-height:1!important}
#contact h2.serif em,.proof h2.serif em,#alitravel h2.serif em{color:#F1CFC6!important}
@media (prefers-reduced-motion:reduce){.hmedia img{animation:none}.hmedia,.hshade{transform:none}}
"""
if '/* --- build5' not in h:
    h = h.replace('</style>', CSS + '</style>', 1)
open("project/Main.dc.html", "w").write(h)
print("v7 ok", len(h))
