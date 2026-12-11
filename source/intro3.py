# Animation d'ouverture v3 (11 déc. 2026) : galerie de souvenirs (polaroïds) qui défile en fond,
# « Alicia Bedu » écrit à la main par-dessus. ~6 s, une fois par visite, clic pour passer.
from places import GALLERY, PLACES
_P = {p["id"]: p for p in PLACES}
_items = [(ids["%s-%d" % (pid, i)], _P[pid]["name"]) for pid, i in GALLERY if ("%s-%d" % (pid, i)) in ids]
_rows = [_items[0::3], _items[1::3], _items[2::3]]
def _pol(src, name, k):
    return ('<figure class="i3p" style="--r: %.1fdeg"><img src="%s" alt=""><figcaption>%s</figcaption></figure>'
            % ([-3, 2, -1.5, 3, -2.5, 1.5, -1, 2.5][k % 8], src, name))
_rh = ""
for r, row in enumerate(_rows):
    cards = "".join(_pol(s, n, k + r) for k, (s, n) in enumerate(row))
    _rh += '<div class="i3row i3r%d"><div class="i3track">%s%s</div></div>' % (r, cards, cards)
intro3 = ('<div id="intro" aria-hidden="true"><div class="i3gal">' + _rh + '</div>'
  '<div class="i3veil"></div><div class="i3grain"></div>'
  '<div class="i3mark"><span class="i3name">Alicia Bedu</span><p class="i3kick">Créatrice de contenu</p></div>'
  '<p class="i3skip">Toucher pour entrer</p></div>\n'
  '<script>try{if("scrollRestoration" in history)history.scrollRestoration="manual";}catch(e){}'
  '(function(){function top(){if(!location.hash)window.scrollTo(0,0);}top();addEventListener("load",function(){top();setTimeout(top,60);});addEventListener("pageshow",top);})();</script>'
  '<script>(function(){var d=document.documentElement,el=document.getElementById("intro"),t;'
  'try{if(sessionStorage.getItem("introSeen")||(window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches)){return;}sessionStorage.setItem("introSeen","1");}catch(e){}'
  'd.classList.add("intro-on");'
  'function end(){if(d.classList.contains("intro-out"))return;clearTimeout(t);if(!location.hash)window.scrollTo(0,0);d.classList.add("intro-out");setTimeout(function(){d.classList.remove("intro-on");d.classList.remove("intro-out");},1100);}'
  't=setTimeout(end,6200);el.addEventListener("click",end);window.addEventListener("keydown",end);})();</script>\n')
INTRO3_CSS = """<style>
#intro{position:fixed;inset:0;z-index:9999;display:none;overflow:hidden;background:#EFE6DA;cursor:pointer}
html.intro-on #intro{display:block}
html.intro-on body{overflow:hidden}
html.intro-out #intro{opacity:0;transition:opacity 1s ease}
html.intro-out .i3gal{transform:scale(1.08);filter:blur(4px) sepia(.3) saturate(.8)}
.i3gal{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;gap:2.2vh;filter:sepia(.3) saturate(.8) contrast(.96);transition:transform 1.1s cubic-bezier(.3,.6,.2,1),filter 1s ease;animation:i3in 1.4s ease both}
@keyframes i3in{from{opacity:0;transform:scale(1.04)}to{opacity:1;transform:none}}
.i3row{overflow:visible;white-space:nowrap}
.i3track{display:flex;gap:2.4vh;width:max-content;animation:i3slide 46s linear infinite}
.i3r1 .i3track{animation-direction:reverse;animation-duration:54s;margin-left:-12vh}
.i3r2 .i3track{animation-duration:40s;margin-left:-6vh}
.i3r0,.i3r2{opacity:.85}
@keyframes i3slide{from{transform:translateX(0)}to{transform:translateX(-50%)}}
.i3p{flex:0 0 auto;margin:0;background:#FBF8F3;padding:1vh 1vh 0;border-radius:2px;box-shadow:0 14px 28px -16px rgba(60,35,25,.55);transform:rotate(var(--r))}
.i3p img{display:block;height:22vh;width:17.6vh;object-fit:cover;object-position:50% 40%}
.i3p figcaption{height:4.6vh;display:flex;align-items:center;justify-content:center;font-family:'Cormorant Garamond',Georgia,serif;font-style:italic;font-size:max(11px,1.55vh);color:#6B5547;max-width:17.6vh;overflow:hidden;text-overflow:ellipsis}
.i3veil{position:absolute;inset:0;background:radial-gradient(ellipse 62% 34% at 50% 50%,rgba(244,238,230,.94) 0%,rgba(244,238,230,.78) 45%,rgba(244,238,230,0) 100%),linear-gradient(180deg,rgba(239,230,218,.35),rgba(239,230,218,0) 30%,rgba(239,230,218,0) 70%,rgba(239,230,218,.35));pointer-events:none}
.i3grain{position:absolute;inset:-50%;pointer-events:none;opacity:.10;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");animation:i3gr .5s steps(3) infinite}
@keyframes i3gr{0%{transform:translate(0,0)}33%{transform:translate(-4%,3%)}66%{transform:translate(3%,-2%)}}
.i3mark{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;pointer-events:none}
.i3name{display:block;font-family:'Pinyon Script',cursive;font-size:clamp(66px,12vw,190px);line-height:1.15;color:#7B2D3B;white-space:nowrap;padding:0 .25em;clip-path:inset(-20% 100% -20% 0);animation:i3write 2.2s .7s cubic-bezier(.45,.05,.2,1) forwards}
@keyframes i3write{to{clip-path:inset(-20% -5% -20% 0)}}
.i3kick{margin:6px 0 0;font-family:'Oswald',sans-serif;font-size:clamp(11px,1vw,14px);letter-spacing:.32em;text-transform:uppercase;color:#7B2D3B;opacity:0;animation:i3k 1.2s 2.4s ease forwards}
@keyframes i3k{from{opacity:0;letter-spacing:.6em}to{opacity:.85;letter-spacing:.32em}}
.i3skip{position:absolute;left:0;right:0;bottom:28px;margin:0;text-align:center;font-family:'Oswald',sans-serif;font-size:11px;letter-spacing:.28em;text-transform:uppercase;color:#7B2D3B;opacity:0;animation:i3k 1s 3.2s ease forwards}
@media (max-width:760px){.i3p img{height:20vh;width:15vh}.i3p figcaption{max-width:15vh;font-size:11px}.i3name{font-size:clamp(56px,17vw,90px)}}
</style>
"""
