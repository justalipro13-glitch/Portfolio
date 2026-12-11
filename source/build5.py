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
    h = h[:_sune] + '\n<div class="cstrip" aria-hidden="true"><sc-for list="{{cstrip}}" as="g" hint-placeholder-count="6"><img src="{{g.src}}" alt="" loading="lazy"></sc-for></div>' + h[_sune:]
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
# --- « Ce que j'ai déjà vécu » : bande de cartes photo défilantes, pleine largeur ---
h = open("project/Main.dc.html").read()
_k = h.index("Ce que j'ai déjà vécu (clique pour voir)</p>")
_bs = h.rindex('<div class="reveal" style="display: flex; flex-direction: column; gap: 12px; margin-top: 10px">', 0, _k)
_be = h.index('</sc-for>\n</div>\n</div>', _k) + len('</sc-for>\n</div>\n</div>')
_moi_end = h.index('</section>', _be)
_xp = ('<div class="xwrap reveal">'
 '<div class="xhead"><h3 class="xtitle">Ce que j\'ai <em>déjà vécu</em></h3><p class="xhint">Faites glisser · cliquez pour voir</p></div>'
 '<div class="xstrip">'
 '<sc-for list="{{exps}}" as="e" hint-placeholder-count="10">'
 '<button class="xcard" onClick="{{e.open}}" aria-label="Voir : {{e.label}}"><img src="{{e.src}}" alt="" loading="lazy"><span class="xnum">{{e.num}}</span><span class="xlab">{{e.label}}</span></button>'
 '</sc-for></div></div>\n')
h = h[:_bs] + h[_be:]  # bloc « Ce que j'ai déjà vécu » supprimé à la demande d'Alicia
_x = """
.xwrap{max-width:1240px;margin:70px auto 0;padding:0 24px;position:relative;z-index:1}
.xhead{display:flex;align-items:flex-end;justify-content:space-between;gap:16px;flex-wrap:wrap;margin-bottom:22px}
.xtitle{margin:0;font-family:'Oswald',sans-serif;font-weight:500;text-transform:uppercase;font-size:clamp(28px,3.2vw,42px);line-height:1;color:#2A211C}
.xtitle em{font-family:'Pinyon Script',cursive;font-style:normal;text-transform:none;font-weight:400;font-size:1.25em;color:var(--wine)}
.xhint{margin:0;font-size:12px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--wine);opacity:.8}
.xstrip{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding:4px 24px 18px;margin:0 -24px;scrollbar-width:none;-webkit-overflow-scrolling:touch}
.xstrip::-webkit-scrollbar{display:none}
.xcard{position:relative;flex:0 0 clamp(150px,17vw,220px);aspect-ratio:3/4.2;border:0;padding:0;border-radius:14px;overflow:hidden;cursor:pointer;scroll-snap-align:start;background:#E6D9C7;box-shadow:0 18px 40px -26px rgba(42,33,28,.7);transition:transform .5s cubic-bezier(.2,.7,.2,1)}
.xcard img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .8s cubic-bezier(.2,.7,.2,1)}
.xcard::before{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(0deg,rgba(30,18,16,.72),rgba(30,18,16,0) 55%)}
.xcard:hover{transform:translateY(-6px)}.xcard:hover img{transform:scale(1.07)}
.xnum{position:absolute;top:12px;left:14px;z-index:2;font-family:'Oswald',sans-serif;font-size:13px;letter-spacing:.14em;color:#FBF8F3;opacity:.9}
.xlab{position:absolute;left:14px;right:14px;bottom:14px;z-index:2;text-align:left;font-family:'Cormorant Garamond',Georgia,serif;font-style:italic;font-size:clamp(17px,1.6vw,21px);line-height:1.15;color:#FBF8F3}
"""
h = h.replace('</style>', _x + '</style>', 1)
open("project/Main.dc.html", "w").write(h)
# --- Galerie : deux bandes de photos éditoriales qui défilent (remplace l'anneau 3D) ---
h = open("project/Main.dc.html").read()
_rs = h.index('<div class="ring-stage"'); _re = h.index('</p>', h.index('<p class="ring-hint">', _rs)) + 4
def _row(lst, cls):
    return ('<div class="gmarq ' + cls + '"><div class="gtrack">'
            '<sc-for list="{{' + lst + '}}" as="g" hint-placeholder-count="10">'
            '<button class="gitem" onClick="{{g.open}}" aria-label="Agrandir : {{g.label}}"><img src="{{g.src}}" alt="{{g.label}}" loading="lazy"><span>{{g.label}}</span></button>'
            '</sc-for></div></div>')
h = h[:_rs] + '<div class="gfilm">' + _row('galA', 'gleft') + _row('galB', 'gright') + '</div><p class="ghint">Cliquez sur une photo pour l\'agrandir</p>' + h[_re:]
_g = """
.gfilm{display:flex;flex-direction:column;gap:18px;margin:10px 0 0;-webkit-mask-image:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent);mask-image:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent)}
.gmarq{overflow:hidden}
.gtrack{display:flex;align-items:flex-end;gap:16px;width:max-content;animation:gscroll 70s linear infinite}
.gright .gtrack{align-items:flex-start;animation-direction:reverse;animation-duration:80s}
.gmarq:hover .gtrack{animation-play-state:paused}
@keyframes gscroll{from{transform:translateX(0)}to{transform:translateX(-50%)}}
.gitem{position:relative;flex:0 0 auto;width:clamp(150px,15vw,210px);aspect-ratio:3/4;border:0;padding:0;border-radius:4px;overflow:hidden;cursor:pointer;background:#E6D9C7}
.gitem:nth-child(3n+2){width:clamp(130px,12vw,170px)}
.gitem:nth-child(4n+3){aspect-ratio:4/5.6}
.gitem img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .9s cubic-bezier(.2,.7,.2,1)}
.gitem:hover img{transform:scale(1.06)}
.gitem span{position:absolute;left:0;right:0;bottom:0;padding:26px 12px 10px;text-align:left;font-family:'Cormorant Garamond',Georgia,serif;font-style:italic;font-size:16px;color:#FBF8F3;background:linear-gradient(0deg,rgba(30,18,16,.6),transparent);opacity:0;transition:opacity .4s}
.gitem:hover span{opacity:1}
@media (hover:none){.gitem span{opacity:1;font-size:14px}}
.ghint{margin:14px 0 0;text-align:center;font-size:12px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--wine);opacity:.75}
@media (max-width:760px){.gtrack{gap:10px}.gitem{width:128px}.gitem:nth-child(3n+2){width:108px}}
@media (prefers-reduced-motion:reduce){.gtrack{animation:none}}
"""
h = h.replace('</style>', _g + '</style>', 1)
open("project/Main.dc.html", "w").write(h)
# --- Bloc unique « chiffres » : impact + mes chiffres + mes réseaux ---
h = open("project/Main.dc.html").read()
_is = h.index('<section id="impact"'); _isb = h.rfind('<!--', 0, _is)
_isb = _isb if h[h.index('-->', _isb)+3:_is].strip() == '' else _is
_ie = h.index('</section>', _is) + len('</section>')
_new = open('p_proof.html').read()
h = h[:_isb] + h[_ie:]
_ms = h.index('<section aria-label="Mes chiffres"'); _msb = h.rfind('<!--', 0, _ms)
_msb = _msb if h[h.index('-->', _msb)+3:_ms].strip() == '' else _ms
h = h[:_msb] + _new + '\n' + h[_msb:]
_p = """
.proof2{background:#F4EEE6;padding:clamp(90px,10vw,140px) 0 50px;position:relative}
.pwrap{max-width:1240px;margin:0 auto;padding:0 24px;display:flex;flex-direction:column;gap:40px}
.phead{max-width:780px;display:flex;flex-direction:column;gap:14px}
.pkick{margin:0;font-size:13px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:var(--wine)}
.phead h2{margin:0;font-size:clamp(40px,5vw,68px)!important;color:#2A211C}
.pintro{margin:0;font-size:18px;line-height:1.6;color:#4A3F37}
.pgrid2{display:grid;grid-template-columns:1.25fr 1fr;gap:18px}
.pc{background:#FBF8F3;border:1px solid rgba(42,33,28,.1);border-radius:22px;padding:28px 26px;display:flex;flex-direction:column;gap:14px}
.pc-main{grid-row:span 2;background:#3E1A21;color:#FBF8F3;border:0}
.pc p{margin:0}
.plab{font-family:'Oswald',sans-serif;text-transform:uppercase;font-weight:500;font-size:clamp(20px,1.9vw,26px);line-height:1.1;letter-spacing:.01em}
.ptxt{font-size:16px;line-height:1.6;color:#4A3F37}.pc-main .ptxt{color:#EBD8D3}
.ptxt strong{color:var(--wine)}.pc-main .ptxt strong{color:#F1CFC6}
.pdef{font-size:14px;font-style:italic;opacity:.85}
.pplat{font-size:12px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;color:var(--wine);margin-top:4px!important}
.psrc2{margin-top:auto!important;font-size:11px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;opacity:.55}
.pbars{display:flex;flex-direction:column;gap:14px;margin:8px 0}
.pbars-sm{gap:8px;margin:0}
.pbar{position:relative;display:flex;align-items:baseline;gap:10px;padding-bottom:12px}
.pbar i{position:absolute;left:0;bottom:0;height:6px;border-radius:6px;background:rgba(42,33,28,.18);transform-origin:left;animation:pgrow 1.4s cubic-bezier(.2,.7,.2,1) both}
.pc-main .pbar i{background:rgba(251,248,243,.25)}
.pbar-hi i{background:var(--wine)}.pc-main .pbar-hi i{background:#F1CFC6}
@keyframes pgrow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.pbn{font-family:'Oswald',sans-serif;font-weight:500;font-size:clamp(26px,2.6vw,38px);line-height:1}
.pc-main .pbn{font-size:clamp(34px,4vw,56px)}
.pbars-sm .pbn{font-size:22px}
.pbt{font-size:14px;opacity:.85}
.ppeople{display:flex;gap:8px;flex-wrap:wrap}
.ppeople i{width:22px;height:30px;border-radius:11px 11px 6px 6px;background:rgba(42,33,28,.15);position:relative}
.ppeople i::before{content:"";position:absolute;left:5px;top:-14px;width:12px;height:12px;border-radius:50%;background:inherit}
.ppeople i{margin-top:14px}.ppeople i.on{background:var(--wine)}
section[aria-label="Mes chiffres"]{padding:30px 0 40px!important;background:#F4EEE6}
#reseaux{background:#F4EEE6;padding-top:60px!important}
@media (max-width:860px){.pgrid2{grid-template-columns:1fr}.pc-main{grid-row:auto}}
"""
h = h.replace('</style>', _p + '</style>', 1)
open("project/Main.dc.html", "w").write(h)
h = open("project/Main.dc.html").read()
_z = """
#contact a.clink[href*="instagram.com"],#contact a.clink[href*="tiktok.com"]{display:none!important}
.pbn{white-space:nowrap}
"""
h = h.replace('</style>', _z + '</style>', 1)
open("project/Main.dc.html", "w").write(h)
# --- pas de cadre intérieur sur les photos (demande d'Alicia) ---
h = open("project/Main.dc.html").read()
h = h.replace('</style>', '.ptile::after,.reel::after{display:none!important;content:none!important}</style>', 1)
# l'accueil ne commence son zoom qu'après l'animation d'ouverture (raccord parfait)
h = h.replace('</style>', 'html.intro-on .hmedia img{animation-play-state:paused}</style>', 1)
open("project/Main.dc.html", "w").write(h)

# --- Nouvelle animation d'ouverture : nom manuscrit + fenêtre photo qui s'ouvre sur l'accueil ---
_cut = ["selina-0", "kanha-0", "cavaliers-0", "okuta-0", "aquabella-1"]
_imgs = "".join('<img class="i2c" src="%s" alt="" style="--d: %.2fs">' % (ids[k], 0.75 + i * 0.36) for i, k in enumerate(_cut) if k in ids)
_imgs += '<img class="i2c i2hero" src="/_blob/%s" alt="" style="--d: %.2fs">' % (HERO_ID, 0.75 + len(_cut) * 0.36)
_name = '<span class="i2name">Alicia Bedu</span>'
intro2 = ('<div id="intro" aria-hidden="true">'
  '<div class="i2stage">' + _name + '<p class="i2kick">Créatrice de contenu · Voyage &amp; lifestyle</p></div>'
  '<div class="i2win">' + _imgs + '<div class="i2shade"></div><div class="i2stage">' + _name.replace('i2name', 'i2name i2light') + '</div></div>'
  '</div>\n'
  '<script>(function(){var d=document.documentElement,el=document.getElementById("intro"),t;'
  'try{if(sessionStorage.getItem("introSeen")||(window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches)){return;}sessionStorage.setItem("introSeen","1");}catch(e){}'
  'd.classList.add("intro-on");'
  'function end(){if(d.classList.contains("intro-out"))return;clearTimeout(t);d.classList.add("intro-out");setTimeout(function(){d.classList.remove("intro-on");d.classList.remove("intro-out");},700);}'
  't=setTimeout(end,4300);el.addEventListener("click",end);window.addEventListener("keydown",end);})();</script>\n')
INTRO2_CSS = """<style>
#intro{position:fixed;inset:0;z-index:9999;display:none;overflow:hidden;background:#F4EEE6;cursor:pointer}
html.intro-on #intro{display:block}
html.intro-on body{overflow:hidden}
html.intro-out #intro{opacity:0;transition:opacity .65s ease}
.i2stage{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;pointer-events:none}
.i2name{display:block;font-family:'Pinyon Script',cursive;font-weight:400;font-size:clamp(70px,13vw,210px);line-height:1.1;color:#7B2D3B;white-space:nowrap;padding:0 .2em;clip-path:inset(-20% 100% -20% 0);animation:i2write 1.5s .15s cubic-bezier(.45,.05,.2,1) forwards,i2fade .7s 3.05s ease forwards}
.i2light{color:#FBF8F3;text-shadow:0 6px 30px rgba(0,0,0,.35)}
@keyframes i2write{to{clip-path:inset(-20% -5% -20% 0)}}
@keyframes i2fade{to{opacity:0;transform:translateY(-18px) scale(1.04);filter:blur(6px)}}
.i2kick{position:absolute;top:calc(50% + clamp(56px,8vw,130px));left:0;right:0;margin:0;font-family:'Oswald',sans-serif;font-size:clamp(11px,1vw,14px);letter-spacing:.32em;text-transform:uppercase;color:#7B2D3B;opacity:0;animation:i2k .9s 1.1s ease forwards,i2fade .6s 2.9s ease forwards}
@keyframes i2k{from{opacity:0;letter-spacing:.6em}to{opacity:.85;letter-spacing:.32em}}
.i2win{position:absolute;inset:0;clip-path:inset(50% calc(50vw - min(15vh,140px)) 50% calc(50vw - min(15vh,140px)) round 16px);animation:i2win 4.2s cubic-bezier(.76,0,.24,1) forwards}
@keyframes i2win{
 0%,12%{clip-path:inset(50% calc(50vw - min(15vh,140px)) 50% calc(50vw - min(15vh,140px)) round 16px)}
 30%,68%{clip-path:inset(calc(50vh - min(20vh,187px)) calc(50vw - min(15vh,140px)) calc(50vh - min(20vh,187px)) calc(50vw - min(15vh,140px)) round 16px)}
 100%{clip-path:inset(0 0 0 0 round 0)}}
.i2c{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 42%;opacity:0;transform:scale(1.22);animation:i2cut 2.2s var(--d) cubic-bezier(.2,.7,.2,1) forwards}
@keyframes i2cut{0%{opacity:1;transform:scale(1.3)}100%{opacity:1;transform:scale(1.18)}}
.i2hero{animation:i2heroin 3s var(--d) cubic-bezier(.2,.7,.2,1) forwards}
@keyframes i2heroin{0%{opacity:1;transform:scale(1.3)}100%{opacity:1;transform:scale(1.12)}}
.i2shade{position:absolute;inset:0;opacity:0;background:linear-gradient(180deg,rgba(24,18,14,.6) 0%,rgba(24,18,14,.12) 26%,rgba(24,18,14,.3) 55%,rgba(24,18,14,.82) 100%),radial-gradient(ellipse at center,rgba(24,18,14,.35),transparent 65%);animation:i2sh .9s 3.1s ease forwards}
@keyframes i2sh{to{opacity:1}}
@media (max-width:760px){.i2name{font-size:clamp(58px,17vw,90px)}}
</style>
"""
exec(open("intro3.py").read())
open("project/intro.html", "w").write(INTRO3_CSS + intro3)
# --- badges « Modèle photo » / « Passionnée de voyage » retirés du portrait (demande d'Alicia) ---
h = open("project/Main.dc.html").read()
for _lab in ["Modèle photo</span>", "Passionnée de voyage</span>"]:
    _e = h.find(_lab)
    while _e >= 0:
        _s = h.rfind('<span class="float', 0, _e)
        if _s >= 0 and _e - _s < 800:
            h = h[:_s] + h[_e + len(_lab):]
            _e = h.find(_lab, _s)
        else:
            _e = h.find(_lab, _e + 1)
open("project/Main.dc.html", "w").write(h)
DIP_ID = "fa6db7042f32ce40139d3d34116df45c"
# --- Texte « Qui suis-je » réécrit avec Alicia (11 déc. 2026) ---
h = open("project/Main.dc.html").read()
_a = h.index('<p style="margin: 0">Depuis toute petite')
_b = h.index('naturelle et sincère.</p>', _a) + len('naturelle et sincère.</p>')
_dev = '<strong class="serif" style="font-style: italic; font-weight: 500; color: #7B2D3B; font-size: 1.1em">I live my life</strong>'
h = h[:_a] + ('<p style="margin: 0">Depuis toute petite, la photo fait partie de ma vie. Je suis devenue modèle photo, d\'abord par passion, puis pour des marques et des projets professionnels. Aujourd\'hui, je mets cette expérience au service des lieux que je découvre.</p>\n'
  '<p style="margin: 0">En voyage, je réunis mes deux passions : poser et raconter. Hôtels, spas, restaurants, activités… Je vis chaque expérience pleinement, puis je la fais vivre à travers mes photos et mes vidéos. Je montre ce qu\'on ressent vraiment en arrivant chez vous : la chambre, la vue, le service, les détails qui donnent envie de réserver.</p>\n'
  '<p style="margin: 0">Ma force, c\'est la sincérité. Je montre l\'expérience telle que je l\'ai vécue, sans en faire trop. C\'est pour ça que ma communauté me fait confiance, et que mes contenus donnent envie de vivre la même chose.</p>\n'
  '<p style="margin: 0">Ma devise ? ' + _dev + ', tout simplement.</p>') + h[_b:]
# --- Carte diplôme cliquable ---
_c = h.index('Certifiée en community management</strong>')
_d = h.rindex('<div class="reveal"', 0, _c)
h = h[:_d] + '<div class="reveal dipcard" data-dip="1" role="button" tabindex="0" aria-label="Voir mon diplôme"' + h[_d + len('<div class="reveal"'):]
_e = h.index('sur les réseaux.</span>', _d) + len('sur les réseaux.</span>')
h = h[:_e] + '<span class="dipsee">Voir mon diplôme <span aria-hidden="true">→</span></span>' + h[_e:]
h = h.replace('</style>', '.dipcard{cursor:pointer;transition:transform .3s ease,box-shadow .3s ease}.dipcard:hover{transform:translateY(-3px)}.dipsee{display:inline-block;margin-top:6px;font-family:Oswald,sans-serif;font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:#7B2D3B}</style>', 1)
open("project/Main.dc.html", "w").write(h)

# --- Fenêtre du diplôme : le papier se défroisse ---
_C, _R = 6, 4
_t = "".join('<i class="dt" style="left: %.4f%%; top: %.4f%%; background-position: %.4f%% %.4f%%"></i>' % (c * 100 / _C, r * 100 / _R, c * 100 / (_C - 1), r * 100 / (_R - 1)) for r in range(_R) for c in range(_C))
DIP_HTML = ('<div id="dipm" aria-hidden="true" role="dialog" aria-label="Mon diplôme">'
  '<div class="dipbg"></div><div class="dipp"><img class="dipfull" src="/_blob/' + DIP_ID + '" alt="Diplôme de community management Up&amp;Com — Alicia Bedu">' + _t +
  '<div class="dipcr"></div></div><button class="dipx" type="button" aria-label="Fermer">×</button></div>\n'
  '<style>'
  '#dipm{position:fixed;inset:0;z-index:9998;display:none;align-items:center;justify-content:center;perspective:1400px}'
  '#dipm.on{display:flex}'
  '.dipbg{position:absolute;inset:0;background:rgba(30,20,18,.78);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);opacity:0;transition:opacity .4s ease}'
  '#dipm.go .dipbg{opacity:1}'
  '.dipp{position:relative;width:min(92vw,calc(84vh * 1.388));aspect-ratio:2200/1585;transform-style:preserve-3d;transform:scale(.28) rotate(-14deg);opacity:0;transition:transform 1.15s cubic-bezier(.2,.9,.25,1.05),opacity .25s ease}'
  '#dipm.go .dipp{transform:none;opacity:1}'
  '.dipfull{position:absolute;inset:0;width:100%;height:100%;display:block;border-radius:4px;opacity:0;box-shadow:0 40px 90px -30px rgba(0,0,0,.7)}'
  '#dipm.flat .dipfull{opacity:1}#dipm.flat .dt{visibility:hidden}'
  '.dt{position:absolute;width:calc(100% / 6 + 1px);height:calc(25% + 1px);background-image:url(/_blob/' + DIP_ID + ');background-size:600% 400%;backface-visibility:hidden;'
  'transform:translate3d(var(--x),var(--y),var(--z)) rotateX(var(--rx)) rotateY(var(--ry)) rotate(var(--rz));filter:brightness(var(--b));'
  'transition:transform 1.05s cubic-bezier(.22,1,.36,1) var(--dl),filter 1.05s ease var(--dl)}'
  '#dipm.go .dt{transform:none;filter:none}'
  '.dipcr{position:absolute;inset:0;pointer-events:none;mix-blend-mode:multiply;opacity:.9;transition:opacity 1.6s ease .5s;'
  'background:linear-gradient(118deg,transparent 30%,rgba(0,0,0,.13) 31%,transparent 33%),linear-gradient(64deg,transparent 52%,rgba(0,0,0,.11) 53%,transparent 55%),linear-gradient(170deg,transparent 46%,rgba(0,0,0,.1) 47%,transparent 49%),linear-gradient(15deg,transparent 70%,rgba(0,0,0,.09) 71%,transparent 73%),linear-gradient(95deg,transparent 18%,rgba(0,0,0,.08) 19%,transparent 21%)}'
  '#dipm.go .dipcr{opacity:0}'
  '.dipx{position:absolute;top:16px;right:16px;width:46px;height:46px;border-radius:50%;border:0;background:#FBF8F3;color:#2B2420;font-size:26px;line-height:1;cursor:pointer;opacity:0;transition:opacity .4s ease .6s}'
  '#dipm.go .dipx{opacity:1}'
  '@media (prefers-reduced-motion: reduce){.dipp,.dt,.dipcr{transition:none!important}}'
  '</style>\n'
  '<script>(function(){var m=document.getElementById("dipm"),tm=[];'
  'function open(){tm.forEach(clearTimeout);m.classList.remove("go","flat");'
  'var ts=m.querySelectorAll(".dt");for(var i=0;i<ts.length;i++){var c=i%6,r=(i/6)|0,dx=c-2.5,dy=r-1.5,R=function(a){return (Math.random()*2-1)*a};'
  'var s=ts[i].style;s.setProperty("--x",(-dx*18+R(14))+"%");s.setProperty("--y",(-dy*20+R(14))+"%");s.setProperty("--z",R(160)+"px");'
  's.setProperty("--rx",R(75)+"deg");s.setProperty("--ry",R(75)+"deg");s.setProperty("--rz",R(25)+"deg");s.setProperty("--b",(.55+Math.random()*.5).toFixed(2));'
  's.setProperty("--dl",((Math.abs(dx)+Math.abs(dy))*0.045+Math.random()*.08).toFixed(2)+"s");}'
  'm.classList.add("on");m.setAttribute("aria-hidden","false");document.documentElement.style.overflow="hidden";'
  'm.offsetWidth;requestAnimationFrame(function(){requestAnimationFrame(function(){m.classList.add("go");});});'
  'tm.push(setTimeout(function(){m.classList.add("flat");},1500));}'
  'function close(){tm.forEach(clearTimeout);m.classList.remove("go","flat");m.setAttribute("aria-hidden","true");document.documentElement.style.overflow="";tm.push(setTimeout(function(){m.classList.remove("on");},350));}'
  'document.addEventListener("click",function(e){var t=e.target.closest&&e.target.closest("[data-dip]");if(t){e.preventDefault();open();return;}'
  'if(m.classList.contains("on")&&(e.target.closest(".dipx")||e.target.classList.contains("dipbg")))close();});'
  'document.addEventListener("keydown",function(e){if(e.key==="Escape"&&m.classList.contains("on"))close();'
  'if((e.key==="Enter"||e.key===" ")&&e.target.closest&&e.target.closest("[data-dip]")){e.preventDefault();open();}});})();</script>\n')
open("project/intro.html", "a").write(DIP_HTML)
# --- Galerie : 3 bandes qui défilent seules ET qu'on peut faire glisser (11 déc. 2026) ---
h = open("project/Main.dc.html").read()
_a = h.index('<div class="gfilm">'); _b = h.index('</p>', h.index('<p class="ghint">', _a)) + 4
def _row2(lst, cls):
    return ('<div class="gmarq ' + cls + '" data-gspeed="' + {'g1': '26', 'g2': '-20', 'g3': '32'}[cls] + '"><div class="gtrack">'
            '<sc-for list="{{' + lst + '}}" as="g" hint-placeholder-count="10">'
            '<button class="gitem" onClick="{{g.open}}" aria-label="Agrandir : {{g.label}}"><img src="{{g.src}}" alt="{{g.label}}" loading="lazy" draggable="false"><span>{{g.label}}</span></button>'
            '</sc-for></div></div>')
h = h[:_a] + ('<div class="gfilm g3rows">' + _row2('galA', 'g1') + _row2('galB', 'g2') + _row2('galC', 'g3') +
              '</div><p class="ghint">Faites glisser · touchez une photo pour l\'agrandir</p>') + h[_b:]
_g3 = """
.g3rows{gap:14px;padding:8px 0}
.g3rows .gmarq{overflow-x:auto;overflow-y:hidden;scrollbar-width:none;-webkit-overflow-scrolling:touch;overscroll-behavior-x:contain;cursor:grab}
.g3rows .gmarq::-webkit-scrollbar{display:none}
.g3rows .gmarq.drag{cursor:grabbing}
.g3rows .gtrack{animation:none!important;align-items:center;gap:14px;padding:4px 0}
.g3rows .gitem,.g3rows .gitem:nth-child(n){width:clamp(150px,14vw,200px);aspect-ratio:4/5;border-radius:14px;box-shadow:0 18px 34px -22px rgba(60,30,24,.55)}
.g3rows .g2 .gitem,.g3rows .g2 .gitem:nth-child(n){width:clamp(190px,19vw,270px);aspect-ratio:3/2}
.g3rows .g2 .gtrack{padding-left:60px}
.g3rows .gitem img{-webkit-user-drag:none;user-select:none;pointer-events:none}
.g3rows .gitem span{font-size:15px}
.ghint{display:flex;align-items:center;justify-content:center;gap:10px}
.gswipe{display:inline-block;width:26px;height:2px;border-radius:2px;background:var(--wine);position:relative;overflow:hidden;opacity:.8}
.gswipe::after{content:"";position:absolute;inset:0;background:#F4EEE6;animation:gsw 1.8s ease-in-out infinite}
@keyframes gsw{0%{transform:translateX(-100%)}100%{transform:translateX(100%)}}
@media (max-width:760px){.g3rows{gap:10px}.g3rows .gitem,.g3rows .gitem:nth-child(n){width:124px;border-radius:12px}.g3rows .g2 .gitem,.g3rows .g2 .gitem:nth-child(n){width:168px}.g3rows .g2 .gtrack{padding-left:40px}.g3rows .gtrack{gap:10px}}
"""
h = h.replace('</style>', _g3 + '</style>', 1)
open("project/Main.dc.html", "w").write(h)
open("project/intro.html", "a").write("""<script>(function(){
var st=new WeakMap(),last=performance.now(),RM=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;
function S(el){var s=st.get(el);if(!s){s={pos:-1,hold:0,mine:-1};st.set(el,s);
 var hold=function(){s.hold=performance.now()+2200;};
 el.addEventListener("touchstart",hold,{passive:true});el.addEventListener("touchmove",hold,{passive:true});el.addEventListener("wheel",hold,{passive:true});
 el.addEventListener("scroll",function(){if(Math.abs(el.scrollLeft-s.mine)>2){s.pos=el.scrollLeft;hold();}},{passive:true});
 var down=null;
 el.addEventListener("pointerdown",function(e){if(e.pointerType!=="mouse")return;down={x:e.clientX,l:el.scrollLeft,m:false};hold();});
 window.addEventListener("pointermove",function(e){if(!down)return;var dx=e.clientX-down.x;if(Math.abs(dx)>6){down.m=true;el.classList.add("drag");}if(down.m){el.scrollLeft=down.l-dx;s.pos=el.scrollLeft;s.mine=el.scrollLeft;hold();}});
 window.addEventListener("pointerup",function(){if(!down)return;var m=down.m;down=null;el.classList.remove("drag");if(m){window.__ringDragged=true;setTimeout(function(){window.__ringDragged=false;},60);}});
}return s;}
function tick(now){var dt=Math.min(64,now-last);last=now;var els=document.querySelectorAll(".g3rows .gmarq");
for(var i=0;i<els.length;i++){var el=els[i],s=S(el),tr=el.firstElementChild;if(!tr)continue;var W=tr.scrollWidth/4;if(W<50)continue;
 if(s.pos<0)s.pos=el.scrollLeft||W;
 if(!RM&&now>s.hold)s.pos+=(+el.getAttribute("data-gspeed")||25)*dt/1000;
 if(s.pos<W*.5)s.pos+=W;if(s.pos>W*2.5)s.pos-=W;
 if(Math.abs(el.scrollLeft-s.pos)>=1||now>s.hold){el.scrollLeft=s.pos;s.mine=el.scrollLeft;}}
requestAnimationFrame(tick);}
requestAnimationFrame(tick);})();</script>
""")
# --- Expériences : plus de texte sous le titre (demande d'Alicia, 11 déc. 2026) ---
h = open("project/Main.dc.html").read()
_k = h.index("Le bien-être se vit, se ressent et se partage.</p>")
_s = h.rindex('<div class="reveal"', 0, _k)
_e = h.index("</div>", _k) + len("</div>")
h = h[:_s] + h[_e:]
open("project/Main.dc.html", "w").write(h)
# --- Soleil du menu plus fin et élégant (demande d'Alicia) ---
h = open("project/Main.dc.html").read()
_s = h.index('<svg width="26" height="26" viewBox="0 0 26 26" aria-hidden="true" class="spin slow">')
_e = h.index('</svg>', _s) + 6
import math as _m
_rays = "".join('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f"%s></line>' % (
    14 + 7.6 * _m.cos(a), 14 + 7.6 * _m.sin(a), 14 + (12.6 if i % 2 == 0 else 10.4) * _m.cos(a), 14 + (12.6 if i % 2 == 0 else 10.4) * _m.sin(a),
    '' if i % 2 == 0 else ' opacity=".7"') for i in range(16) for a in [i * _m.pi / 8])
h = h[:_s] + ('<svg width="28" height="28" viewBox="0 0 28 28" aria-hidden="true" class="spin slow" fill="none" stroke="#D4A55A" stroke-linecap="round">'
              '<circle cx="14" cy="14" r="5" stroke-width="1.1"></circle><circle cx="14" cy="14" r="2.2" fill="#D4A55A" stroke="none" opacity=".55"></circle>'
              '<g stroke-width=".9">' + _rays + '</g></svg>') + h[_e:]
open("project/Main.dc.html", "w").write(h)
# --- Modèle photo : plus d'onglets ni de titres de catégorie (grille unique mélangée) ---
h = open("project/Main.dc.html").read()
h = h.replace('</style>', '#modele [role="tablist"]{display:none!important}#modele .mgrid{margin-top:8px}#modele p:has(> span.serif:empty){display:none}</style>', 1)
open("project/Main.dc.html", "w").write(h)
# --- Accroche sur une seule ligne, le mot qui change prend juste sa place (pas de trou) ---
h = open("project/Main.dc.html").read()
h = h.replace('</style>', '.iline{flex-wrap:nowrap!important;white-space:nowrap;font-size:clamp(17px,4.6vw,54px)!important}'
  '.iline .hwords{display:inline-grid;grid-template-columns:minmax(0,1fr);justify-items:start;width:var(--hw,auto);overflow-x:clip;overflow-y:visible;padding:0 .08em;transition:width .3s cubic-bezier(.4,0,.2,1)}'
  '.iline .hwords .word{transition-duration:.3s!important}.iline{display:inline-flex!important;justify-content:flex-start!important;width:var(--ilw,auto);max-width:none}.iline>*{flex:none!important}.introwrap{text-align:center}.iline .hwords .word{transition:opacity .22s ease,transform .45s ease!important;white-space:nowrap;padding:.12em .34em .2em .42em}.iline .hwords{margin:-.12em -.3em -.2em -.36em}</style>', 1)
open("project/Main.dc.html", "w").write(h)
open("project/intro.html", "a").write("""<script>(function(){function fit(){var hw=document.querySelectorAll('.iline .hwords');for(var i=0;i<hw.length;i++){var ws=hw[i].querySelectorAll('.word'),best=null,bo=-1;
for(var j=0;j<ws.length;j++){var o=parseFloat(ws[j].style.opacity||getComputedStyle(ws[j]).opacity);if(o>bo){bo=o;best=ws[j];}}
if(best){var r=best.offsetWidth;if(r&&window.__hw!==r){window.__hw=r;document.documentElement.style.setProperty('--hw',(r+2)+'px');}
var L=hw[i].parentNode,mx=0;for(var j=0;j<ws.length;j++)mx=Math.max(mx,ws[j].offsetWidth);var g=parseFloat(getComputedStyle(L).columnGap)||0,ml=parseFloat(getComputedStyle(hw[i]).marginLeft)||0,mr=parseFloat(getComputedStyle(hw[i]).marginRight)||0;
var tot=Math.ceil(L.children[0].offsetWidth+L.children[2].offsetWidth+mx+2+ml+mr+2*g)+2;if(window.__ilw!==tot){window.__ilw=tot;document.documentElement.style.setProperty('--ilw',tot+'px');}}}}
setInterval(fit,150);addEventListener('resize',fit);})();</script>
""")
# --- Mosaïques : pas de grande photo en toute fin de liste (sinon trou) ---
h = open("project/Main.dc.html").read()
h = h.replace('</style>', '@media (min-width:761px){.pgrid>.ptile:nth-child(9n+1):not(:first-child):nth-last-child(-n+8),.pgrid>.ptile:nth-child(18n+10):nth-last-child(-n+8){grid-column:auto / span 1;grid-row:span 2}}'
  '@media (max-width:760px){.pgrid>.ptile:nth-child(6n+1):not(:first-child):nth-last-child(-n+2){grid-column:auto / span 1;grid-row:span 2}}</style>', 1)
open("project/Main.dc.html", "w").write(h)
# --- Galerie : photos entières (plus de recadrage) + nom du lieu toujours visible ---
h = open("project/Main.dc.html").read()
_gs = h.index('<div class="gfilm g3rows">'); _ge = h.index('<p class="ghint">', _gs)
h = h[:_gs] + h[_gs:_ge].replace('loading="lazy" draggable="false"', 'loading="eager" draggable="false"') + h[_ge:]
h = h.replace('</style>', '.g3rows .gitem,.g3rows .gitem:nth-child(n),.g3rows .g2 .gitem,.g3rows .g2 .gitem:nth-child(n){width:auto!important;aspect-ratio:auto!important;height:clamp(200px,19vw,280px)}'
  '.g3rows .g2 .gitem,.g3rows .g2 .gitem:nth-child(n){height:clamp(170px,15vw,230px)}'
  '.g3rows .gitem img{width:auto!important;height:100%!important;object-fit:contain}'
  '.g3rows .gitem:hover img{transform:scale(1.04)}'
  '.g3rows .gitem span{opacity:1!important;padding:34px 12px 10px!important;font-size:15px;background:linear-gradient(0deg,rgba(30,18,16,.62),transparent)!important;white-space:normal;line-height:1.15}'
  '@media (max-width:760px){.g3rows .gitem,.g3rows .gitem:nth-child(n){height:180px}.g3rows .g2 .gitem,.g3rows .g2 .gitem:nth-child(n){height:150px}.g3rows .gitem span{font-size:13px!important;padding:26px 9px 8px!important}}</style>', 1)
open("project/Main.dc.html", "w").write(h)
# --- Pied de page : « I live my life » ne chevauche plus la ligne du dessous ---
h = open("project/Main.dc.html").read()
h = h.replace('<p class="serif" style="margin: 0; font-size: clamp(48px, 9vw, 130px); font-style: italic; line-height: 1;',
              '<p class="serif" style="margin: 0 0 .32em; padding-bottom: .08em; font-size: clamp(48px, 9vw, 130px); font-style: italic; line-height: 1.15;', 1)
open("project/Main.dc.html", "w").write(h)
