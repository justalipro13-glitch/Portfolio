var SLOGAN = 'I live my life';
var PINNED = ['monkeyforest-0', 'wlm-0'];
var WORDS = ['hôtels', 'villas', 'restaurants', 'spas', 'activités', 'marques'];
var CATS = {
  hotels: { label: 'Hôtels & hébergements' },
  lieux: { label: 'Lieux & ambiances' },
  restos: { label: 'Restaurants' },
  spas: { label: 'Spas, bien-être & beauté' },
  activites: { label: 'Activités & aventures' },
  marques: { label: 'Marques' },
  modele: { label: 'Modèle photo' }
};

var IMMERSION = [
  { ch: 'Logements', sub: 'Des lieux où l\u2019on a envie de poser ses valises', items: [['selina', 'v', 0], ['selina', 'i', 0], ['scape', 'i', 5], ['scape', 'i', 3], ['lexus', 'i', 1], ['bleumathis', 'i', 5], ['oliveraie', 'i', 0]] },
  { ch: 'Spas & bien-être', sub: 'La parenthèse qui se ressent jusqu\u2019à l\u2019écran', items: [['minimes', 'v', 0], ['minimes', 'i', 2], ['begude', 'i', 0], ['seaesta', 'i', 1], ['okuta', 'i', 0]] },
  { ch: 'Restaurants & bars', sub: 'Des tables qui se goûtent avec les yeux', items: [['aquabella', 'i', 0], ['foodrepublic', 'v', 0], ['aquabella', 'i', 1], ['okuta', 'i', 3], ['nobu', 'i', 0], ['lemajorelle', 'i', 0]] },
  { ch: 'Activités & découvertes', sub: 'L\u2019expérience vécue, racontée de l\u2019intérieur', items: [['kanha', 'v', 2], ['kanha', 'i', 0], ['kanha', 'i', 1], ['cavaliers', 'i', 0], ['dromadaire', 'i', 1], ['ouzoud', 'i', 0], ['cretya', 'i', 2], ['tukadcepung', 'i', 0]] }
];

var GROUP_ORDER = ['hotels', 'spas', 'activites', 'restos', 'videos'];
var GROUP_DEF = {
  hotels: { label: 'Logements', cats: ['hotels'], videosFirst: false },
  spas: { label: 'Spas & bien-être', cats: ['spas'], videosFirst: false },
  activites: { label: 'Activités & découvertes', cats: ['activites', 'lieux', 'marques'] },
  restos: { label: 'Restaurants', cats: ['restos'], videosFirst: false },
  // toutes les vidéos montées réunies (pas rangées par catégorie)
  videos: { label: 'Mes vidéos', cats: ['hotels', 'spas', 'activites', 'lieux', 'marques', 'restos'], onlyVideos: true }
};
function isExp(p) { return p.cat !== 'modele' && !p.hidden; }
var PLACES = __PLACES__;
var GALLERY = __GALLERY__;
var HERO = __HERO__;
var HEROBG = __HEROBG__;
var COUNTRIES = ['France', 'Maroc', 'Indonésie', 'Malaisie', 'Singapour', 'Sénégal', 'Croatie', 'Grèce', 'Italie', 'Portugal', 'Espagne', 'Angleterre', 'Albanie'];
var SOCIAL_IMGS = __SOCIAL__;
var TK_TILES = [{"src": "/_blob/8b4f47130c06968053f456726bf65211", "v": "18,6k"}, {"src": "/_blob/c8cc9b9cfe1853fcb716296fbeb15c97", "v": "5 042"}, {"src": "/_blob/f78f6188814354375add4c9da8cc64db", "v": "967"}, {"src": "/_blob/679f38774898683abcfaf66b5b1b5acc", "v": "3 060"}, {"src": "/_blob/de77f657b84a06e5cfdf26851ae0be71", "v": "873"}, {"src": "/_blob/1e741f1b2f12804ab3e761331281cfd8", "v": "792"}, {"src": "/_blob/255e3dd49de6fac6dc66fafdf8fd4c66", "v": "801"}, {"src": "/_blob/287c65a17b2e4641bb77f6734a06e5e8", "v": "936"}, {"src": "/_blob/0f33329d6798be268f53145a550171f6", "v": "49,9k"}, {"src": "/_blob/27a7193ff8bddfe376ac870e5c3c3b35", "v": "1 557"}, {"src": "/_blob/d03508188836409fe5f76af7e78d98de", "v": "4 696"}, {"src": "/_blob/3cdac3e2f9ba722c9d5e8547877ef0ac", "v": "1 462"}];
var IG_TILES = [{"src": "/_blob/a8cb0dd118ca1c9cc96b722afe383b68", "v": "17,6k"}, {"src": "/_blob/f657ee9e9dd8d10996fabe9122dd1abd", "v": "2 328"}, {"src": "/_blob/e364f0703cdcb1e2b8544102430d59d9", "v": "11,4k"}, {"src": "/_blob/6a5844526b4624c0414fe14f145c3704", "v": "2 911"}, {"src": "/_blob/4fe563da76c8fc4ec9e180197d367a17", "v": "597"}, {"src": "/_blob/f929555b5d24df01097b7014e069f82b", "v": "15,9k"}, {"src": "/_blob/34acac695e487686cf6a8b1a2fef8323", "v": "14,3k"}, {"src": "/_blob/09e2640510b1bdc5c3b1fe9a0ef33f2f", "v": "1 333"}, {"src": "/_blob/1f5fcb00a23bd5624252927b2174228c", "v": "20,2k"}, {"src": "/_blob/62ad5e5c3dac334d92b6520857cb2d2f", "v": "10,4k"}, {"src": "/_blob/1d9e48533c4625bb043ebeb8db8bbbc6", "v": "14,6k"}, {"src": "/_blob/565efef07745947751f352f4c2300d67", "v": "2 533"}];
var EXPS = [
  ['Nuit dans le désert', 'selina'], ['Snorkeling avec les raies manta', 'kanha'], ['Balade à cheval', 'cavaliers'], ['Balade à dos de dromadaire', 'dromadaire'],
  ['Spa L\u2019Occitane', 'minimes'], ['Spa au château', 'begude'], ['Buggy dans la palmeraie', 'wlm'], ['Baignade aux cascades', 'ouzoud'], ['Croisière à Komodo', 'kanha'],
  ['Piscine face aux tours Petronas', 'lexus'], ['Villa dans la jungle', 'scape'], ['Rizières de Bali', 'cretya'], ['Studios de cinéma', 'atlas'],
  ['Paddle dans une crique', 'hana'], ['Île secrète', 'bleumathis'], ['Dîner face au volcan', 'okuta'], ['Nager avec une tortue', 'kanha']
];
var EXP_BG = ['#9FDCD5', '#CDE5C4', '#F2D9A6', '#B8E0C2', '#DCEEE6', '#F6C9B4'];
var SECTIONS = [['top', 'Accueil'], ['moi', 'Qui suis-je'], ['experiences', 'Expériences'], ['services', 'Ce que j\u2019apporte'], ['alitravel', 'Ali Travel'], ['modele', 'Modèle photo'], ['impact', 'Mes chiffres'], ['reseaux', 'Mes réseaux'], ['contact', 'Contact']];
var PORTRAIT = __PORTRAIT__;

class Component extends DCLogic {
  constructor(props) {
    super(props);
    this.state = { legal: '', mtab: 'all', tab: 'all', more: {}, imm: -1, immPause: false, open: null, mi: 0, typed: 0, word: 0, ig: 0, tt: 0, music: false, sec: 0, tick: 0, mvMuted: false };
    this.heroVids = [];
    var self = this;
    this.heroRefs = [0, 1, 2].map(function (i) {
      return function (el) { if (el && self.heroVids[i] !== el) { self.heroVids[i] = el; self.forcePlay(el); } };
    });
    this.heroBgRef = function (el) { if (el && self._hb !== el) { self._hb = el; self.forcePlay(el); } };
    this.modalRef = function (el) { if (el && self._mv !== el) { self._mv = el; self.playModal(el); } };
    this.vlogRefs = [0,1,2,3,4,5].map(function (i) { return function (el) { if (el && self['_vl' + i] !== el) { self['_vl' + i] = el; self.forcePlay(el); } }; });
    this.statsRef = function (el) { if (el) self.statsEl = el; };
  }

  componentDidMount() {
    var self = this;
    this._esc = function (e) { if (self.state.imm >= 0) { if (e.key === 'Escape') self.immClose(); else if (e.key === 'ArrowRight') self.immGo(self.state.imm + 1); else if (e.key === 'ArrowLeft') self.immGo(self.state.imm - 1); else if (e.key === ' ') { e.preventDefault(); self.setState({ immPause: !self.state.immPause }, function () { if (!self.state.immPause) self.immGo(self.state.imm); else clearTimeout(self._immT); }); } return; } if (e.key === 'Escape' && (self.state.open || self.state.legal)) self.setState({ open: null, mi: 0, legal: '' }); };
    document.addEventListener('keydown', this._esc);
    this.t1 = setInterval(function () {
      if (self.state.typed < SLOGAN.length) self.setState({ typed: self.state.typed + 1 });
      else clearInterval(self.t1);
    }, 120);
    this.t2 = setInterval(function () {
      self.setState({ word: (self.state.word + 1) % WORDS.length });
    }, 2200);
    var start = function () {
      if (self.counting) return;
      self.counting = true;
      var t0 = performance.now();
      var step = function (t) {
        var p = Math.min(1, (t - t0) / 2200);
        var e = 1 - Math.pow(1 - p, 3);
        self.setState({ ig: Math.round(600 * e), tt: Math.round(5000 * e) });
        if (p < 1) self.raf = requestAnimationFrame(step);
      };
      self.raf = requestAnimationFrame(step);
    };
    if (this.statsEl && typeof IntersectionObserver !== 'undefined') {
      this.io = new IntersectionObserver(function (entries) {
        if (entries.some(function (x) { return x.isIntersecting; })) { start(); self.io.disconnect(); }
      }, { threshold: 0.3 });
      this.io.observe(this.statsEl);
    } else {
      start();
    }
    this.heroVids.forEach(function (v) { self.forcePlay(v); });
    this.onScroll = function () {
      var best = 0, y = window.innerHeight * 0.4;
      SECTIONS.forEach(function (s, i) { var el = document.getElementById(s[0]); if (el && el.getBoundingClientRect().top <= y) best = i; });
      if (best !== self.state.sec) self.setState({ sec: best });
    };
    window.addEventListener('scroll', this.onScroll, { passive: true });
    this.t3 = setInterval(function () { self.setState({ tick: self.state.tick + 1 }); }, 2600);
  }

  componentWillUnmount() {
    clearInterval(this.t1);
    clearInterval(this.t2);
    clearInterval(this.t3);
    window.removeEventListener('scroll', this.onScroll);
    if (this.raf) cancelAnimationFrame(this.raf);
    if (this.io) this.io.disconnect();
    
  }

  playModal(v) {
    var self = this;
    try {
      v.loop = false; v.removeAttribute('loop');
      v.muted = !!this.state.mvMuted || !this._curHasSound;
      var p = v.play();
      if (p && p.catch) p.catch(function () { v.muted = true; self.setState({ mvMuted: true }); var q = v.play(); if (q && q.catch) q.catch(function () {}); });
    } catch (e) {}
  }

  forcePlay(v) {
    if (!v) return;
    try { v.muted = true; v.playsInline = true; var p = v.play(); if (p && p.catch) p.catch(function () {}); } catch (e) {}
  }

  /* ---------- Données ---------- */
  mediaOf(p) {
    var m = p.img.map(function (u) { return { src: u, thumb: u, poster: '', isVideo: false, isImg: true }; });
    p.vid.forEach(function (v) { m.push({ src: v.src, thumb: v.poster, poster: v.poster, isVideo: true, isImg: false, hasSound: !!v.sound }); });
    return m;
  }

  decorate(p) {
    var self = this;
    return Object.assign({}, p, {
      catLabel: p.shootCat || CATS[p.cat].label, hasName: !!p.name,
      cover: p.img[0],
      nImg: p.img.length, hasImg: p.img.length > 0,
      nVid: p.vid.length,
      hasVid: p.vid.length > 0,
      hasHandle: !!p.handle,
      nAll: p.img.length + p.vid.length,
      hasVlog: !!p.vlog,
      slides: p.img.map(function (u, k) { var on = k === ((self.state.tick + p.img.length) % p.img.length); return { src: u, op: on ? 1 : 0, sc: on ? '1.06' : '1' }; }),
      dots: p.img.length > 1 ? p.img.map(function (u, k) { var on = k === (self.state.tick % p.img.length); return { w: on ? '18px' : '6px', a: on ? '1' : '.6' }; }) : [],
      open: function () { self.openPlace(p.id, 0); }
    });
  }

  goTo(i) {
    var el = document.getElementById(SECTIONS[i][0]);
    if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  reelRef(key) {
    var self = this;
    this._reelRefs = this._reelRefs || {};
    if (!this._reelRefs[key]) this._reelRefs[key] = function (el) {
      if (!el || el.__obs) return; el.__obs = true;
      if (typeof IntersectionObserver === 'undefined') { self.forcePlay(el); return; }
      if (!self._vio) self._vio = new IntersectionObserver(function (es) { es.forEach(function (e) { var v = e.target; if (e.isIntersecting) self.forcePlay(v); else { try { v.pause(); } catch (x) {} } }); }, { threshold: 0.25 });
      self._vio.observe(el);
    };
    return this._reelRefs[key];
  }


  immSlides() {
    if (this._immS) return this._immS;
    var byId = {}; PLACES.forEach(function (p) { byId[p.id] = p; });
    var out = [{ kind: 'intro', dur: 3600 }];
    IMMERSION.forEach(function (c, ci) {
      out.push({ kind: 'title', ch: c.ch, sub: c.sub, num: '0' + (ci + 1), dur: 2600 });
      c.items.forEach(function (it) {
        var p = byId[it[0]]; if (!p) return;
        if (it[1] === 'v') { var v = p.vid[it[2]]; if (v) out.push({ kind: 'video', src: v.src, poster: v.poster, name: p.name, where: p.where || '', ch: c.ch, dur: 7500 }); }
        else { var u = p.img[it[2]]; if (u) out.push({ kind: 'photo', src: u, name: p.name, where: p.where || '', ch: c.ch, dur: 4300 }); }
      });
    });
    out.push({ kind: 'outro', dur: 0 });
    this._immS = out; return out;
  }
  immGo(i) {
    var self = this, sl = this.immSlides();
    clearTimeout(this._immT);
    if (i < 0) i = 0;
    if (i >= sl.length) i = sl.length - 1;
    this.setState({ imm: i });
    if (!this.state.immPause && sl[i].dur) this._immT = setTimeout(function () { if (self.state.imm === i && !self.state.immPause) self.immGo(i + 1); }, sl[i].dur);
    try { document.documentElement.style.overflow = 'hidden'; } catch (e) {}
  }
  immClose() { clearTimeout(this._immT); this.setState({ imm: -1, immPause: false }); try { document.documentElement.style.overflow = ''; } catch (e) {} }

  openPlace(id, mi) { this.setState({ open: id, mi: mi || 0 }); }

  renderVals() {
    var self = this;
    var s = this.state;
    var byId = {};
    PLACES.forEach(function (p) { byId[p.id] = p; });

    var tabIds = ['all'].concat(GROUP_ORDER);
    var tabs = tabIds.map(function (id) {
      var sel = s.tab === id;
      var count = 0;
      PLACES.forEach(function (p) { if (id === 'all' && (isExp(p) || p.hidden)) count += p.img.length + p.vid.length; else if (id !== 'all' && GROUP_DEF[id].cats.indexOf(p.cat) >= 0 && p.cat !== 'modele') count += GROUP_DEF[id].onlyVideos ? p.vid.length : p.img.length; });
      return {
        label: id === 'all' ? 'Tout voir' : GROUP_DEF[id].label, count: count,
        sel: sel ? 'true' : 'false',
        bg: sel ? '#2B2420' : 'transparent', fg: sel ? '#FBF7F0' : '#2B2420',
        bd: sel ? '#2B2420' : 'rgba(43,36,32,.25)', cbg: sel ? 'rgba(251,247,240,.18)' : 'rgba(43,36,32,.08)',
        pick: function () { self.setState({ tab: id }); }
      };
    });
    var places = PLACES.filter(function (p) { return isExp(p) && (s.tab === 'all' || p.cat === s.tab); })
      .map(function (p) { return self.decorate(p); });

    var groups = GROUP_ORDER.filter(function (g) { return s.tab === 'all' || s.tab === g; }).map(function (g) {
      var def = GROUP_DEF[g], pl = [], vl = [];
      PLACES.forEach(function (p) {
        if (p.cat === 'modele' || def.cats.indexOf(p.cat) < 0) return;
        if (!def.onlyVideos) pl.push(p.img.map(function (u, k) { return { pin: p.id + '-' + k, me: !!(p.imgMe && p.imgMe[k]), src: u, alt: p.name, open: function () { self.openPlace(p.id, k); } }; }));
        if (def.onlyVideos) vl.push(p.vid.map(function (v, k) { var key = p.id + '-' + k; return { me: !!v.me, src: v.src, poster: v.poster, ref: self.reelRef(key), open: function () { self.openPlace(p.id, p.img.length + k); } }; }));
      });
      // mélange harmonieux : on alterne les lieux (un de chaque, puis on recommence)
      // on évite qu'un même lieu soit collé à côté ou au-dessus d'une photo du même lieu
      var W = (typeof window !== 'undefined' ? window.innerWidth : 1366), inner = Math.min(1240, W) - 48;
      var pc = W <= 700 ? 3 : Math.max(2, Math.floor((inner + 14) / 224)), vc = W <= 700 ? 2 : Math.max(2, Math.floor((inner + 16) / 216));
      // voisins réels dans la mosaïque (placement « dense » simulé, mêmes règles que le CSS)
      var mosaicNb = function (count) {
        var mob = W <= 760, C = mob ? 3 : 6, grid = {}, pos = [];
        var free = function (c, r, w, h) { if (c + w > C) return false; for (var y = r; y < r + h; y++) for (var x = c; x < c + w; x++) if (grid[x + ',' + y]) return false; return true; };
        for (var k = 1; k <= count; k++) {
          var w = 1, h = 2, fixC = -1;
          if (mob ? (k % 6 === 1) : (k % 9 === 1)) { w = 2; h = 4; }
          if (!mob && k % 18 === 10) { w = 2; h = 4; fixC = 4; }
          if (k > 1 && w === 2 && k > count - (mob ? 2 : 8)) { w = 1; h = 2; fixC = -1; }
          var placed = null;
          for (var r = 0; !placed && r < 999; r++) for (var c = (fixC >= 0 ? fixC : 0); c <= (fixC >= 0 ? fixC : C - w); c++) if (free(c, r, w, h)) { placed = [c, r]; break; }
          var cells = [];
          for (var y = placed[1]; y < placed[1] + h; y++) for (var x = placed[0]; x < placed[0] + w; x++) { grid[x + ',' + y] = k; cells.push([x, y]); }
          pos.push(cells);
        }
        var touch = function (a, b) { return a.some(function (p) { return b.some(function (q) { return Math.abs(p[0] - q[0]) + Math.abs(p[1] - q[1]) === 1; }); }); };
        return pos.map(function (cells, i) { var r = []; for (var j = 0; j < i; j++) if (touch(cells, pos[j])) r.push(j); return r; });
      };
      var mixL = function (lists, cols, nbs) {
        var q = lists.map(function (l, i) { return { i: i, items: l.slice() }; }).filter(function (x) { return x.items.length; });
        var out = [], who = [];
        while (q.some(function (x) { return x.items.length; })) {
          var n = out.length, bad = nbs ? (nbs[n] || []).map(function (k) { return who[k]; }) : [who[n - 1], who[n - cols], who[n - cols - 1], who[n - cols + 1]];
          var cand = q.filter(function (x) { return x.items.length; }).sort(function (a, b) { return b.items.length - a.items.length; });
          var meN = (nbs ? (nbs[n] || []) : [n - 1, n - cols].filter(function (k) { return k >= 0 && (k !== n - 1 || n % cols !== 0); })).filter(function (k) { return out[k] && out[k].me; }).length > 0;
          var okMe = function (x) { return !(meN && x.items[0].me); };
          var pick = cand.filter(function (x) { return bad.indexOf(x.i) < 0 && okMe(x); })[0] || cand.filter(function (x) { return okMe(x) && x.i !== who[n - 1]; })[0] || cand.filter(function (x) { return bad.indexOf(x.i) < 0; })[0] || cand.filter(function (x) { return x.i !== who[n - 1] && okMe(x); })[0] || cand.filter(function (x) { return x.i !== who[n - 1]; })[0] || cand[0];
          out.push(pick.items.shift()); who.push(pick.i);
        }
        return out;
      };
      var _np = pl.reduce(function (a, l) { return a + l.length; }, 0);
      var photos = mixL(pl, pc, mosaicNb(_np)), videos = mixL(vl, vc);
      // photos mises en avant par Alicia (dans les premières, sans coller deux photos d'elle ni deux du même lieu)
      (function () {
        var nb = mosaicNb(photos.length), pid = function (x) { return x.pin.replace(/-\d+$/, ''); };
        PINNED.forEach(function (key) {
          var i = -1; photos.forEach(function (x, j) { if (x.pin === key) i = j; });
          if (i < 0 || i < 9) return;
          for (var t = 1; t < Math.min(9, photos.length); t++) {
            if (PINNED.indexOf(photos[t].pin) >= 0) continue;
            var a = photos.slice(); var tmp = a[t]; a[t] = a[i]; a[i] = tmp;
            var ok = [t, i].every(function (p) { return (nb[p] || []).concat(nb.map(function (l, q) { return l.indexOf(p) >= 0 ? q : -1; }).filter(function (q) { return q >= 0; })).every(function (q) { return pid(a[q]) !== pid(a[p]) && !(a[q].me && a[p].me); }); });
            if (ok) { photos = a; return; }
          }
          var a2 = photos.slice(); var it = a2.splice(i, 1)[0]; a2.splice(2, 0, it); photos = a2;
        });
      })();
      // les vidéos « en plus » à la fin, intercalées pour varier
      var mk = function (isP, all) {
        var key = g + (isP ? '-p' : '-v'), open = s.tab !== 'all' || !!s.more[key];
        var lim = isP ? (W <= 700 ? 6 : 9) : 10;
        var items = open ? all : all.slice(0, lim);
        return { isPhotos: isP, isVideos: !isP, title: isP ? 'Photos' : 'Vidéos', count: all.length, items: items,
          hasMore: !open && all.length > lim, hasLess: s.tab === 'all' && !!s.more[key] && all.length > lim, total: '(' + all.length + ')',
          toggle: function () { var m = Object.assign({}, self.state.more); m[key] = !m[key]; self.setState({ more: m }); } };
      };
      var ph = mk(true, photos);
      var vi = mk(false, videos);
      var blocks = (def.videosFirst ? [vi, ph] : [ph, vi]).filter(function (x) { return x.count > 0; });
      return { id: g, label: def.label, hasIntro: !!def.intro, introT: def.introT || '', intro: def.intro || '', blocks: blocks, countLabel: photos.length + ' photos · ' + videos.length + ' vidéos' };
    });
    var shoots = PLACES.filter(function (p) { return p.cat === 'modele'; }).map(function (p) { return self.decorate(p); });
    var mStyles = ['all'].concat(shoots.map(function (p) { return p.shootCat; }).filter(function (c, i, a) { return a.indexOf(c) === i; }));
    var mtabs = mStyles.map(function (c) { var on = s.mtab === c; var n = 0; shoots.forEach(function (p) { if (c === 'all' || p.shootCat === c) n += p.img.length; });
      return { label: c === 'all' ? 'Tout voir' : c, count: n, sel: on ? 'true' : 'false', bg: on ? '#0E2A22' : 'transparent', fg: on ? '#FAFCF8' : '#0E2A22', bd: on ? '#0E2A22' : 'rgba(14,42,34,.25)', pick: function () { self.setState({ mtab: c }); } }; });
    var mGroups = [];
    shoots.filter(function (p) { return s.mtab === 'all' || p.shootCat === s.mtab; }).forEach(function (p) {
      var g = mGroups.filter(function (x) { return x.label === p.shootCat; })[0];
      if (!g) { g = { label: p.shootCat, style: '', photos: [] }; mGroups.push(g); }
      p.img.forEach(function (u, k) { g.photos.push({ src: u, alt: p.name, open: function () { self.openPlace(p.id, k); } }); });
    });
    (function () {
      var W2 = (typeof window !== 'undefined' ? window.innerWidth : 1366), in2 = Math.min(1240, W2) - 48;
      var mc = W2 <= 700 ? 3 : Math.max(2, Math.floor((in2 + 14) / 224));
      mGroups.forEach(function (g) {
        var key = 'm-' + g.label, open = s.mtab !== 'all' || !!s.more[key], lim = mc * (W2 <= 700 ? 2 : 1);
        var all = g.photos; g.photos = open ? all : all.slice(0, lim);
        g.hasMore = !open && all.length > lim; g.hasLess = s.mtab === 'all' && !!s.more[key] && all.length > lim; g.total = '(' + all.length + ')';
        g.toggle = function () { var m = Object.assign({}, self.state.more); m[key] = !m[key]; self.setState({ more: m }); };
      });
    })();
    // Déc. 2026 : tous les shootings mélangés en une seule grille (plus de catégories, choix d'Alicia)
    (function () {
      var order = ['sh-aquabella', 'sh-nuno', 'sh-tennis', 'sh-beaute', 'sh-studio', 'sh-aix', 'sh-olfazeta', 'sh-bmw'];
      var lists = order.map(function (id) { var p = shoots.filter(function (x) { return x.id === id; })[0]; return p ? p.img.map(function (u, k) { return { src: u, alt: p.name, sid: p.id, open: function () { self.openPlace(p.id, k); } }; }) : []; });
      shoots.forEach(function (p) { if (order.indexOf(p.id) < 0) lists.push(p.img.map(function (u, k) { return { src: u, alt: p.name, sid: p.id, open: function () { self.openPlace(p.id, k); } }; })); });
      var mixed = [], left = true;
      while (left) { left = false; lists.forEach(function (l) { if (l.length) { var it = l.shift(); if (mixed.length && mixed[mixed.length - 1].sid === it.sid && l.length) { mixed.push(it); } else mixed.push(it); left = left || l.length > 0; } }); }
      var W3 = (typeof window !== 'undefined' ? window.innerWidth : 1366), key = 'm-tout', open = !!s.more[key], lim = W3 <= 700 ? 12 : 18;
      mGroups = [{ label: '', style: '', photos: open ? mixed : mixed.slice(0, lim), hasMore: !open && mixed.length > lim, hasLess: open && mixed.length > lim, total: '(' + mixed.length + ')',
        toggle: function () { var m = Object.assign({}, self.state.more); m[key] = !m[key]; self.setState({ more: m }); } }];
    })();
    var mPhotos = [];
    shoots.forEach(function (p) { if (s.mtab !== 'all' && p.shootCat !== s.mtab) return; p.img.forEach(function (u, k) { mPhotos.push({ src: u, alt: p.name, open: function () { self.openPlace(p.id, k); } }); }); });

    var gallery = GALLERY.map(function (g, gi) {
      var p = byId[g[0]];
      return { src: p.img[g[1]], label: p.name, tf: 'rotateY(' + (gi * 360 / GALLERY.length).toFixed(2) + 'deg) translateZ(var(--r))', open: function () { if (window.__ringDragged) return; self.openPlace(p.id, g[1]); } };
    });

    var marquee = [];
    PLACES.forEach(function (p) { if (p.name && p.cat !== 'modele' && p.id.indexOf('more-') !== 0 && marquee.every(function (m) { return m.handle !== p.name; })) marquee.push({ handle: p.name }); });
    marquee = marquee.concat(marquee);

    var POS = [
      { left: '0', top: '70px', w: '46%', rot: '-7deg', z: 1, cls: '' },
      { left: '30%', top: '0', w: '50%', rot: '4deg', z: 3, cls: 'd1' },
      { left: '60%', top: '190px', w: '40%', rot: '9deg', z: 2, cls: 'd2' }
    ];
    var hero = HERO.map(function (h, i) {
      var p = byId[h.place];
      return Object.assign({}, POS[i], {
        src: h.src, poster: h.poster, label: p.name,
        ref: self.heroRefs[i],
        open: function () { self.openPlace(p.id, p.img.length + h.vi); }
      });
    });

    var cur = { hasName: false, hasImg: false, vlog: '', hasVlog: false, name: '', handle: '', where: '', line: '', catLabel: '', nImg: 0, nVid: 0, hasVid: false, hasHandle: false };
    var media = { src: '', poster: '', isVideo: false, isImg: true, hasSound: false };
    var thumbs = [], mediaPos = '';
    this._curHasSound = false;
    if (s.open && byId[s.open]) {
      var P = byId[s.open];
      cur = this.decorate(P);
      var all = this.mediaOf(P), n = all.length, mi = ((s.mi % n) + n) % n;
      media = all[mi]; this._curHasSound = !!media.hasSound;
      mediaPos = (mi + 1) + ' / ' + n;
      thumbs = all.map(function (m, i) {
        return {
          thumb: m.thumb, isVideo: m.isVideo, label: (m.isVideo ? 'Vidéo ' : 'Photo ') + (i + 1),
          bd: i === mi ? '#EDC58F' : 'transparent', op: i === mi ? 1 : 0.6,
          pick: function () { self.setState({ mi: i }); }
        };
      });
    }

    var words = WORDS.map(function (w, i) {
      var on = i === s.word;
      return { label: w, op: on ? 1 : 0, y: on ? '0px' : '18px' };
    });

    return {
      typed: SLOGAN.slice(0, s.typed),
      untyped: SLOGAN.slice(s.typed),
      words: words, tabs: tabs, places: places, legalOpen: !!s.legal, legalMentions: s.legal === 'm', legalPrivacy: s.legal === 'p', legalRights: s.legal === 'r',
      legalTitle: s.legal === 'm' ? 'Mentions légales' : s.legal === 'p' ? 'Confidentialité & cookies' : "Droits d'auteur & droit à l'image",
      openMentions: function () { self.setState({ legal: 'm' }); }, openPrivacy: function () { self.setState({ legal: 'p' }); }, openRights: function () { self.setState({ legal: 'r' }); }, closeLegal: function () { self.setState({ legal: '' }); },
      groups: groups, shoots: shoots, mtabs: mtabs, mPhotos: mPhotos, mGroups: mGroups, shootCats: shoots.map(function (p) { return p.shootCat; }).filter(function (c, i, a) { return a.indexOf(c) === i; }), gallery: gallery, marquee: marquee, hero: hero,
      portrait: PORTRAIT, heroBg: HEROBG, setHeroBg: self.heroBgRef,
      cstrip: [0, 1, 2, 3, 5, 9].map(function (i) { return gallery[i]; }).filter(Boolean),
      galA: (function () { var g = gallery.filter(function (x, i) { return i % 3 === 0; }); return g.concat(g, g, g); })(),
      galB: (function () { var g = gallery.filter(function (x, i) { return i % 3 === 1; }); return g.concat(g, g, g); })(),
      galC: (function () { var g = gallery.filter(function (x, i) { return i % 3 === 2; }); return g.concat(g, g, g); })(),
      exps: (function () { var cnt = {}, by = {}; PLACES.forEach(function (p) { by[p.id] = p; });
        return EXPS.map(function (e, i) { var p = by[e[1]], k = cnt[e[1]] = (cnt[e[1]] === undefined ? 0 : cnt[e[1]] + 1), n = p && p.img.length ? k % p.img.length : 0;
          return { label: e[0], bg: EXP_BG[i % EXP_BG.length], delay: (-(i * 0.7) % 5) + 's', num: (i < 9 ? '0' : '') + (i + 1), src: p && p.img.length ? p.img[n] : '', open: function () { self.openPlace(e[1], n); } }; }); })(),
      igGrid: IG_TILES,
      tkGrid: TK_TILES,
      vlogs: PLACES.filter(function (p) { return !!p.vlog; }).map(function (p, i) { var v = p.vid[0]; return { name: p.name, where: p.where, src: v.src, poster: v.poster, dur: p.vlogDur || '1 min', ref: self.vlogRefs[i % 6], open: function () { self.openPlace(p.id, p.img.length); } }; }),
      navDots: SECTIONS.map(function (sx, i) { var on = i === s.sec; return { label: sx[1], cur: on ? 'true' : 'false', size: on ? '14px' : '9px', bg: on ? '#7FE0D4' : 'rgba(250,252,248,.75)', go: function () { self.goTo(i); } }; }),
      hasNext: s.sec === 0,
      nextLabel: s.sec < SECTIONS.length - 1 ? SECTIONS[s.sec + 1][1] : '',
      goNext: function () { self.goTo(Math.min(SECTIONS.length - 1, self.state.sec + 1)); },
      nCountries: COUNTRIES.length, countryList: COUNTRIES.join(' · '),
      likes: Math.round(175 * Math.min(1, s.tt / 5000)),
      mvMuted: !!s.mvMuted || !media.hasSound,
      showSound: !!(media.isVideo && media.hasSound),
      toggleSound: function () { var v = self._mv; var mu = !self.state.mvMuted; if (v) { v.muted = mu; if (!mu) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } } self.setState({ mvMuted: mu }); },
      soundLabel: s.mvMuted ? 'Activer le son' : 'Couper le son',
      soundText: s.mvMuted ? 'Activer le son' : 'Son activé',
      soundIcon: s.mvMuted ? 'M17 9 L22 14 M22 9 L17 14' : 'M16 9 a4 4 0 0 1 0 6 M18.5 6.5 a7.5 7.5 0 0 1 0 11',
      hasOpen: !!s.open, cur: cur, media: media, thumbs: thumbs, mediaPos: mediaPos,
      prev: function () { self.setState({ mi: self.state.mi - 1 }); },
      next: function () { self.setState({ mi: self.state.mi + 1 }); },
      close: function () { self.setState({ open: null, mi: 0 }); },
      openImmersion: function () { self.setState({ immPause: false }); self.immGo(0); },
      immOpen: s.imm >= 0,
      immCur: (function () { if (s.imm < 0) return []; var sl = self.immSlides(), c = sl[s.imm]; return [{ key: 'k' + s.imm, isIntro: c.kind === 'intro', isTitle: c.kind === 'title', isPhoto: c.kind === 'photo', isVideo: c.kind === 'video', isOutro: c.kind === 'outro', isMedia: c.kind === 'photo' || c.kind === 'video', src: c.src || '', poster: c.poster || '', name: c.name || '', where: c.where || '', ch: c.ch || '', sub: c.sub || '', num: c.num || '', kb: 'kb' + (s.imm % 4) }]; })(),
      immProgress: (function () { if (s.imm < 0) return '0%'; var n = self.immSlides().length - 1; return Math.round(100 * s.imm / n) + '%'; })(),
      immPauseIcon: s.immPause ? 'M7 4 L17 10 L7 16 Z' : 'M6 4 H9 V16 H6 Z M11 4 H14 V16 H11 Z',
      immPauseLabel: s.immPause ? 'Reprendre' : 'Pause',
      immNext: function () { self.immGo(self.state.imm + 1); },
      immPrev: function () { self.immGo(self.state.imm - 1); },
      immClose: function () { self.immClose(); },
      immToggle: function () { var p = !self.state.immPause; self.setState({ immPause: p }, function () { if (p) clearTimeout(self._immT); else self.immGo(self.state.imm); }); },
      immReplay: function () { self.setState({ immPause: false }); self.immGo(0); },
      immContact: function () { self.immClose(); setTimeout(function () { var el = document.getElementById('contact'); if (el) el.scrollIntoView({ behavior: 'smooth' }); }, 60); },
      immVideoRef: function (el) { if (el && self._imv !== el) { self._imv = el; self.forcePlay(el); } },
      setModalVideo: self.modalRef,
      ig: s.ig.toLocaleString('fr-FR'),
      tt: s.tt.toLocaleString('fr-FR'),
      setStatsEl: self.statsRef,
    };
  }
}
