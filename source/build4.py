# ===== build4 : touches éditoriales (rose poudré, signature manuscrite, mosaïques, aperçus vidéo) =====
h = open("project/Main.dc.html").read()
# police manuscrite
if 'Pinyon+Script' not in h:
    h = h.replace("family=Cormorant+Garamond:", "family=Pinyon+Script&amp;family=Cormorant+Garamond:", 1)
# signature superposée sur le nom de l'accueil
_h1 = '<h1 class="hname hx d1"><span>Alicia</span> <span>Bedu</span></h1>'
if _h1 in h and 'class="hsig"' not in h:
    h = h.replace(_h1, '<div class="hnamewrap">' + _h1 + '<span class="hsig" aria-hidden="true">Alicia</span></div>', 1)
# signature à la fin de « Qui suis-je »
_ab = "Ma communauté me fait confiance justement parce que je reste naturelle et sincère.</p>\n</div>"
if _ab in h and 'class="aboutsig"' not in h:
    h = h.replace(_ab, _ab + '\n<p class="aboutsig reveal" aria-hidden="true">Alicia</p>', 1)
# aperçu vidéo au survol : la source sur la vignette
h = h.replace('<button class="reel" onClick="{{r.open}}"', '<button class="reel" data-src="{{r.src}}" onClick="{{r.open}}"')
CSS = """
:root{--rose:#E9CFC8;--rose-deep:#C48F84}
::selection{background:#E9CFC8;color:#2A211C}
.hnamewrap{position:relative;display:inline-block}
.hsig{position:absolute;left:50%;top:62%;transform:translate(-50%,-50%) rotate(-7deg);font-family:'Pinyon Script',cursive;font-weight:400;font-size:clamp(64px,10.5vw,168px);line-height:1;color:#F1C8BE;white-space:nowrap;text-shadow:0 8px 40px rgba(0,0,0,.28);pointer-events:none;animation:hsig 1.8s 1.5s cubic-bezier(.3,.6,.2,1) both}
@keyframes hsig{from{opacity:0;clip-path:inset(0 100% 0 0)}to{opacity:.95;clip-path:inset(0 -10% 0 0)}}
.aboutsig{margin:2px 0 0;font-family:'Pinyon Script',cursive;font-size:clamp(46px,5vw,64px);line-height:1;color:var(--rose-deep)}
#moi{position:relative}
#moi::before{content:"";position:absolute;width:520px;height:520px;left:-140px;top:60px;border-radius:50%;background:radial-gradient(circle,rgba(233,207,200,.55),rgba(233,207,200,0) 68%);pointer-events:none;z-index:0}
#moi>*{position:relative;z-index:1}
.morebtn:hover{background:var(--rose)!important;border-color:var(--rose)!important;color:#2A211C!important}
/* cadres élégants */
.ptile::after,.reel::after{content:"";position:absolute;inset:9px;border:1px solid rgba(251,248,243,.0);border-radius:8px;pointer-events:none;transition:border-color .5s ease,inset .5s ease}
.ptile:hover::after,.reel:hover::after{border-color:rgba(251,248,243,.8);inset:12px}
/* mosaïques éditoriales */
@media (min-width:761px){
  .pgrid{grid-template-columns:repeat(6,1fr)!important;grid-auto-rows:calc((min(100vw,1240px) - 48px - 50px) / 6 * .625);grid-auto-flow:dense;gap:10px!important}
  .pgrid>.ptile{aspect-ratio:auto!important;grid-row:span 2;border-radius:6px!important}
  .pgrid>.ptile:nth-child(9n+1){grid-column:span 2;grid-row:span 4}
  .pgrid>.ptile:nth-child(18n+10){grid-column:5 / span 2;grid-row:span 4}
}
@media (max-width:760px){
  .pgrid{grid-template-columns:repeat(3,1fr)!important;grid-auto-rows:calc((100vw - 40px) / 3 * .625);grid-auto-flow:dense;gap:5px!important}
  .pgrid>.ptile{aspect-ratio:auto!important;grid-row:span 2;border-radius:4px!important}
  .pgrid>.ptile:nth-child(6n+1){grid-column:span 2;grid-row:span 4}
}
.reel video.pv{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .5s ease}
.reel video.pv.on{opacity:1}
@media (prefers-reduced-motion:reduce){.hsig{animation:none}}
"""
if '--rose:#E9CFC8' not in h:
    h = h.replace('</style>', CSS + '</style>', 1)
open("project/Main.dc.html", "w").write(h)
print("v6 ok", len(h))
exec(open("build5.py").read())
