import re, json, os, shutil
h = open("project/Main.dc.html").read()
loc = json.load(open("blobmap.json"))
out = ".."
os.makedirs(out + "/media", exist_ok=True)
used = {}
import time
VER = time.strftime("%m%d%H%M")
def sub(m):
    bid = m.group(1); src = loc[bid]; name = os.path.basename(src)
    base, ext = os.path.splitext(name); final = name; k = 1
    while final in used.values() and used.get(bid) != final: final = f"{base}-{k}{ext}"; k += 1
    if bid not in used:
        used[bid] = final
        dst = f"{out}/media/{final}"
        if os.path.abspath(src) != os.path.abspath(dst): shutil.copy(src, dst)
    return "media/" + used[bid] + "?v=" + VER
h = re.sub(r"/_blob/([0-9a-f]{32})", sub, h)
# LAZYIMG
h = re.sub(r"<img(?![^>]*loading=)(?![^>]*heroBg)(?![^>]*h\.poster)", "<img loading=\"lazy\" decoding=\"async\"", h)
helmet = re.search(r"<helmet>(.*?)</helmet>", h, re.S).group(1)
body = re.search(r"<x-dc>(.*?)</x-dc>", h, re.S).group(1)
body = re.sub(r"<helmet>.*?</helmet>", "", body, flags=re.S)
intro = re.sub(r"/_blob/([0-9a-f]{32})", sub, open("project/intro.html").read()) if os.path.exists("project/intro.html") else ""
script = re.search(r'<script type="text/x-dc"[^>]*>(.*?)</script>', h, re.S).group(1)
page = f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>(function(){{var p=location.pathname;if(!/\/$/.test(p)&&!/\.[a-z0-9]+$/i.test(p)){{location.replace(p+"/"+location.search+location.hash);}}}})();</script>
<title>Alicia Bedu – Portfolio UGC</title>
<meta name="description" content="Alicia Bedu, créatrice de contenu voyage & lifestyle : UGC, photo, vidéo. Hôtels, villas, restaurants, spas, activités.">
<meta property="og:title" content="Alicia Bedu – Portfolio UGC">
<meta property="og:description" content="Créatrice de contenu voyage & lifestyle · UGC · Photo · Vidéo">
<meta property="og:image" content="media/portrait.jpg">
<link rel="icon" href="media/portrait.jpg">
{helmet}
<style>*{{-webkit-backdrop-filter:none!important;backdrop-filter:none!important}}.herobg{{animation:none!important}}[class*=shade] img,[class*=shade]{{will-change:transform}}</style>
<script>(function(){{var io=new IntersectionObserver(function(es){{es.forEach(function(e){{var v=e.target;if(e.isIntersecting){{if(v.paused&&v.autoplay&&!v.ended&&!v.closest("[role=dialog]")){{v.muted=true;var p=v.play();if(p&&p.catch)p.catch(function(){{}});}}}}else if(!v.closest("[role=dialog]")){{v.pause();}}}});}},{{threshold:0.05}});function scan(){{document.querySelectorAll("video").forEach(function(v){{if(!v.__io){{v.__io=1;io.observe(v);}}}});}}function kick(){{document.querySelectorAll("video[autoplay]").forEach(function(v){{var r=v.getBoundingClientRect();if(v.closest("[role=dialog]")){{v.loop=false;return;}}if(v.paused&&!v.ended&&r.bottom>0&&r.top<innerHeight){{v.muted=true;var p=v.play();if(p&&p.catch)p.catch(function(){{}});}}}});}}new MutationObserver(scan).observe(document.documentElement,{{childList:true,subtree:true}});window.addEventListener("load",scan);scan();["pointerdown","touchstart","keydown"].forEach(function(e){{window.addEventListener(e,kick,{{passive:true}});}});}})();</script>
</head>
<body>
{intro}<div id="app"></div>
<template id="tpl">{body}</template>
<script src="runtime.js"></script>
<script>
{script}
__startPortfolio(Component);
</script>
<script src="fx3d.js"></script>
</body>
</html>
"""
open(f"{out}/index.html", "w").write(page)
shutil.copy("export/runtime.js", f"{out}/runtime.js")
shutil.copy("export/fx3d.js", f"{out}/fx3d.js")
print(len(used), "médias")
