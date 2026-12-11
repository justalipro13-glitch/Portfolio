(function(){
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var root = document.documentElement, fine = window.matchMedia && matchMedia('(pointer: fine)').matches;
  // --- Anneau 3D de la galerie ---
  var ang = 0, vel = 0, drag = false, lastX = 0, moved = 0, hover = false, visible = false, raf = 0;
  function stage(){ return document.querySelector('.ring-stage'); }
  function loop(){
    raf = 0;
    if (!drag) { if (Math.abs(vel) > 0.01) { ang += vel; vel *= 0.95; } else if (!hover && !reduce) ang -= 0.1; }
    root.style.setProperty('--ringA', ang.toFixed(2) + 'deg');
    if (visible || drag || Math.abs(vel) > 0.01) raf = requestAnimationFrame(loop);
  }
  function kick(){ if (!raf) raf = requestAnimationFrame(loop); }
  function down(e){ var s = stage(); if (!s || !s.contains(e.target)) return; drag = true; moved = 0; lastX = e.clientX; vel = 0; window.__ringDragged = false; kick(); }
  function move(e){ if (!drag) return; var dx = e.clientX - lastX; lastX = e.clientX; moved += Math.abs(dx); if (moved > 6) window.__ringDragged = true; var k = window.innerWidth < 760 ? 0.35 : 0.22; ang += dx * k; vel = dx * k; }
  function up(){ if (!drag) return; drag = false; setTimeout(function(){ window.__ringDragged = false; }, 60); kick(); }
  window.addEventListener('pointerdown', down, { passive: true });
  window.addEventListener('pointermove', move, { passive: true });
  window.addEventListener('pointerup', up); window.addEventListener('pointercancel', up);
  document.addEventListener('pointerover', function(e){ var s = stage(); hover = !!(s && fine && s.contains(e.target)); });
  var io = new IntersectionObserver(function(es){ es.forEach(function(en){ visible = en.isIntersecting; if (visible) kick(); }); });
  (function watch(){ var s = stage(); if (s && !s.__w) { s.__w = 1; io.observe(s); } setTimeout(watch, 1500); })();
  // --- Menu transparent sur l'accueil, crème ensuite ---
  function onScroll(){ var on = window.scrollY > 40; if (on !== root.hasAttribute('data-scrolled')) root.toggleAttribute('data-scrolled', on); }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  // --- Inclinaison 3D des cartes et parallaxe de l'accueil (souris) ---
  if (!fine || reduce) return;
  var px = 0, py = 0, pend = false;
  window.addEventListener('pointermove', function(e){
    px = e.clientX; py = e.clientY;
    if (pend) return; pend = true;
    requestAnimationFrame(function(){
      pend = false;
      var cx = px / window.innerWidth - .5, cy = py / window.innerHeight - .5;
      if (window.scrollY < window.innerHeight) { root.style.setProperty('--hx', (cx * 14).toFixed(2) + 'deg'); root.style.setProperty('--hy', (-cy * 10).toFixed(2) + 'deg'); }
      var c = document.elementFromPoint(px, py); c = c && c.closest ? c.closest('.tilt3d') : null;
      document.querySelectorAll('.tilt3d[data-on]').forEach(function(el){ if (el !== c) { el.removeAttribute('data-on'); el.style.setProperty('--rx', '0deg'); el.style.setProperty('--ry', '0deg'); } });
      if (c) { var r = c.getBoundingClientRect(); var x = (px - r.left) / r.width - .5, y = (py - r.top) / r.height - .5; c.setAttribute('data-on', ''); c.style.setProperty('--rx', (-y * 10).toFixed(2) + 'deg'); c.style.setProperty('--ry', (x * 12).toFixed(2) + 'deg'); }
    });
  }, { passive: true });
})();
// --- Aperçu vidéo au survol des vignettes (une seule vidéo à la fois) ---
(function(){
  if (!(window.matchMedia && matchMedia('(hover: hover) and (pointer: fine)').matches)) return;
  var cur = null;
  function stop(){ if (cur) { var v = cur.querySelector('video.pv'); if (v) { v.pause(); v.remove(); } cur = null; } }
  document.addEventListener('pointerover', function(e){
    var r = e.target.closest ? e.target.closest('.reel[data-src]') : null;
    if (r === cur) { if (r && !r.querySelector('video.pv')) cur = null; else return; }
    stop(); if (!r) return;
    cur = r;
    var v = document.createElement('video');
    v.className = 'pv'; v.muted = true; v.loop = true; v.playsInline = true; v.setAttribute('playsinline', ''); v.setAttribute('muted', '');
    v.preload = 'auto'; v.src = r.getAttribute('data-src');
    v.addEventListener('playing', function(){ v.classList.add('on'); });
    r.appendChild(v); var p = v.play(); if (p && p.catch) p.catch(function(){});
  }, { passive: true });
  document.addEventListener('pointerleave', stop);
})();
// --- Accueil : la photo se resserre en cadre au défilement ---
(function(){
  var root = document.documentElement, t = false;
  function upd(){ t = false; var p = Math.max(0, Math.min(1, window.scrollY / (window.innerHeight * .9))); root.style.setProperty('--hp', p.toFixed(3)); }
  window.addEventListener('scroll', function(){ if (!t) { t = true; requestAnimationFrame(upd); } }, { passive: true }); upd();
})();
