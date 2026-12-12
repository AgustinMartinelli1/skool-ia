/* Motion library. No dependencies. Everything is switched on by data-wow="…" and adapts by itself:
   fine pointer or touch, wide or narrow screen, reduced motion. See references/wow-library.md. */
(function () {
  "use strict";
  var doc = document, root = doc.documentElement;
  var $$ = function (s, r) { return Array.prototype.slice.call((r || doc).querySelectorAll(s)); };
  var clamp = function (v, a, b) { return v < a ? a : v > b ? b : v; };
  var mq = function (q) { return !!(window.matchMedia && window.matchMedia(q).matches); };
  var force = /[?&]wow=(touch|still)/.exec(location.search);
  var still = mq("(prefers-reduced-motion: reduce)") || (force && force[1] === "still");
  var fine = mq("(hover: hover) and (pointer: fine)") && !(force && force[1] === "touch");
  var narrow = function () { return window.innerWidth < 760; };
  if (still) root.classList.add("wow-still");
  root.classList.add(fine ? "wow-fine" : "wow-touch");

  /* progress engine: writes --p (0..1) on tracked elements */
  var items = [], queued = false, lastY = window.scrollY, vel = 0;
  function measure() {
    queued = false;
    var vh = window.innerHeight, y = window.scrollY;
    vel = y - lastY; lastY = y;
    for (var i = 0; i < items.length; i++) {
      var it = items[i];
      if (!it.on) continue;
      var r = it.el.getBoundingClientRect(), p;
      if (it.mode === "pin") p = r.height - vh > 1 ? clamp(-r.top / (r.height - vh), 0, 1) : (r.top <= 0 ? 1 : 0);
      else p = clamp((vh - r.top) / (vh + r.height), 0, 1);
      if (Math.abs(p - it.p) > 0.0004) { it.p = p; it.el.style.setProperty("--p", p.toFixed(4)); if (it.fn) it.fn(p, it.el); }
    }
  }
  function queue() { if (!queued) { queued = true; requestAnimationFrame(measure); } }
  var io = "IntersectionObserver" in window ? new IntersectionObserver(function (es) {
    es.forEach(function (e) { items.forEach(function (it) { if (it.el === e.target) it.on = e.isIntersecting; }); });
    queue();
  }, { rootMargin: "25% 0px 25% 0px" }) : null;
  function track(el, mode, fn) {
    if (still) { el.style.setProperty("--p", "1"); if (fn) fn(1, el); return; }
    var it = { el: el, mode: mode || "view", fn: fn, p: -1, on: !io };
    items.push(it);
    if (io) io.observe(el);
  }
  function seen(el, fn, margin) {
    if (!("IntersectionObserver" in window)) return fn(el);
    var o = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { o.disconnect(); fn(el); } }, { rootMargin: margin || "0px 0px -12% 0px" });
    o.observe(el);
  }
  var fx = {};

  /* 1 sequence: pictures scrubbed by the scroll */
  fx.sequence = function (el) {
    var n = parseInt(el.dataset.frames, 10) || 0, pat = el.dataset.src || "", img = el.querySelector("img");
    if (!n || !pat || !img) return;
    var step = narrow() ? 2 : 1, ok = {}, cur = -1, w = parseInt(el.dataset.pad, 10) || 2;
    function url(i) { var s = String(i); while (s.length < w) s = "0" + s; return pat.replace("{i}", s); }
    function load() { for (var i = 0; i < n; i += step) (function (k) { var im = new Image(); im.onload = function () { ok[k] = 1; }; im.src = url(k); })(i); }
    seen(el, load, "100% 0px 100% 0px");
    track(el, "pin", function (p) {
      var i = Math.round(p * (n - 1)); i -= i % step;
      while (i > 0 && !ok[i]) i -= step;
      if (i !== cur && (ok[i] || i === 0)) { cur = i; img.src = url(i); }
    });
  };

  /* 2 horizontal section: vertical scroll moves a row sideways; a native swipe row on phones */
  fx.hscroll = function (el) {
    var tr = el.querySelector(".wow-track");
    if (!tr) return;
    function fit() {
      var nat = still || !fine || narrow();
      el.classList.toggle("is-native", nat);
      if (nat) { el.style.height = ""; tr.style.transform = ""; return 0; }
      var dist = Math.max(0, tr.scrollWidth - window.innerWidth);
      el.style.height = (dist + window.innerHeight) + "px";
      return dist;
    }
    var dist = fit();
    window.addEventListener("resize", function () { dist = fit(); queue(); });
    track(el, "pin", function (p) { if (!el.classList.contains("is-native")) tr.style.transform = "translate3d(" + (-p * dist).toFixed(1) + "px,0,0)"; });
  };

  /* 3 stacking cards */
  fx.stack = function (el) { el.classList.add("wow-stack"); $$(":scope > *", el).forEach(function (c, i) { c.style.setProperty("--i", i); }); };

  /* 4 words that light up as you scroll */
  fx.words = function (el) {
    var words = el.textContent.trim().split(/\s+/);
    el.setAttribute("aria-label", words.join(" "));
    el.textContent = "";
    words.forEach(function (w, i) {
      var s = doc.createElement("span"); s.className = "w"; s.textContent = w; s.style.setProperty("--i", i); s.setAttribute("aria-hidden", "true");
      el.appendChild(s); el.appendChild(doc.createTextNode(" "));
    });
    el.style.setProperty("--n", words.length);
    track(el, "view");
  };

  fx.zoom = function (el) { track(el, "pin"); };
  fx.parallax = function (el) { track(el, "view"); };

  /* 6 theme: the page takes the colours of the section in the middle of the screen */
  function themes() {
    var secs = $$("[data-paper],[data-ink]");
    if (!secs.length || !("IntersectionObserver" in window)) return;
    doc.body.classList.add("wow-theme");
    var o = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        ["paper", "ink", "accent"].forEach(function (k) { if (e.target.dataset[k]) root.style.setProperty("--" + k, e.target.dataset[k]); });
      });
    }, { rootMargin: "-50% 0px -50% 0px" });
    secs.forEach(function (s) { o.observe(s); });
  }

  /* 7 steps: a pinned picture changes as the text steps pass */
  fx.steps = function (el) {
    var media = $$(".wow-media > *", el), steps = $$("[data-step]", el);
    function on(i) { media.forEach(function (m, k) { m.classList.toggle("is-on", k === i); }); steps.forEach(function (s, k) { s.classList.toggle("is-on", k === i); }); }
    on(0);
    if (!("IntersectionObserver" in window)) return;
    var o = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) on(steps.indexOf(e.target)); }); }, { rootMargin: "-45% 0px -45% 0px" });
    steps.forEach(function (s) { o.observe(s); });
  };

  fx.curtain = function (el) { if (still) return el.classList.add("is-in"); seen(el, function () { el.classList.add("is-in"); }); };

  /* 10 marquee that speeds up with the scroll */
  fx.marquee = function (el) {
    var run = doc.createElement("span"); run.className = "wow-run";
    while (el.firstChild) run.appendChild(el.firstChild);
    el.appendChild(run);
    if (still) return;
    var copy = run.cloneNode(true); copy.setAttribute("aria-hidden", "true"); el.appendChild(copy);
    var x = 0, base = parseFloat(el.dataset.speed) || 0.6, dir = el.dataset.dir === "right" ? 1 : -1, boost = 0, visible = true;
    if ("IntersectionObserver" in window) new IntersectionObserver(function (es) { visible = es[0].isIntersecting; }).observe(el);
    (function loop() {
      if (visible) {
        boost += (Math.min(40, Math.abs(vel)) * 0.12 - boost) * 0.1;
        var wdt = run.offsetWidth || 1;
        x += dir * (base + boost);
        if (x <= -wdt) x += wdt; if (x > 0) x -= wdt;
        run.style.transform = copy.style.transform = "translate3d(" + x.toFixed(1) + "px,0,0)";
      }
      vel *= 0.9;
      requestAnimationFrame(loop);
    })();
  };

  /* 11 magnetic, 13 tilt: fine pointers only */
  function near(el, onMove, onLeave) {
    if (!fine || still) return;
    el.addEventListener("pointermove", function (e) {
      var r = el.getBoundingClientRect();
      el.classList.add("is-near");
      onMove((e.clientX - r.left) / r.width - 0.5, (e.clientY - r.top) / r.height - 0.5, r);
    });
    el.addEventListener("pointerleave", function () { el.classList.remove("is-near"); onLeave(); });
  }
  fx.magnetic = function (el) {
    var k = parseFloat(el.dataset.pull) || 0.35;
    near(el, function (x, y, r) { el.style.transform = "translate3d(" + (x * r.width * k).toFixed(1) + "px," + (y * r.height * k).toFixed(1) + "px,0)"; },
      function () { el.style.transform = ""; });
  };
  fx.tilt = function (el) {
    var max = parseFloat(el.dataset.max) || 8;
    near(el, function (x, y) { el.style.setProperty("--ry", (x * max * 2).toFixed(2) + "deg"); el.style.setProperty("--rx", (-y * max * 2).toFixed(2) + "deg"); },
      function () { el.style.setProperty("--ry", "0deg"); el.style.setProperty("--rx", "0deg"); });
  };

  /* 12 cursor with a label over [data-cursor] */
  function cursor() {
    if (!fine || still || !doc.querySelector("[data-cursor]")) return;
    var c = doc.createElement("div"); c.className = "wow-cursor"; c.setAttribute("aria-hidden", "true"); doc.body.appendChild(c);
    var x = 0, y = 0, tx = 0, ty = 0, running = false;
    function loop() { x += (tx - x) * 0.22; y += (ty - y) * 0.22; c.style.transform = "translate3d(" + x.toFixed(1) + "px," + y.toFixed(1) + "px,0)";
      if (Math.abs(tx - x) + Math.abs(ty - y) > 0.3) requestAnimationFrame(loop); else running = false; }
    doc.addEventListener("pointermove", function (e) {
      if (e.pointerType && e.pointerType !== "mouse") return;
      tx = e.clientX; ty = e.clientY; c.classList.add("is-on");
      var t = e.target.closest ? e.target.closest("[data-cursor]") : null;
      c.classList.toggle("has-label", !!t); c.textContent = t ? t.getAttribute("data-cursor") : "";
      if (!running) { running = true; requestAnimationFrame(loop); }
    });
    doc.addEventListener("pointerleave", function () { c.classList.remove("is-on"); });
  }

  /* 14 peek: a picture follows the pointer over a list; thumbnails on touch */
  fx.peek = function (el) {
    var rows = $$("[data-peek]", el);
    if (!fine || still) {
      return rows.forEach(function (r) { var t = doc.createElement("img"); t.className = "wow-peek-thumb"; t.alt = ""; t.loading = "lazy"; t.src = r.dataset.peek; r.insertBefore(t, r.firstChild); });
    }
    var img = doc.createElement("img"); img.className = "wow-peek-img"; img.alt = ""; doc.body.appendChild(img);
    var x = 0, y = 0, tx = 0, ty = 0, on = false;
    (function loop() { if (on) { x += (tx - x) * 0.16; y += (ty - y) * 0.16; img.style.transform = "translate3d(" + (x + 24).toFixed(1) + "px," + (y - 120).toFixed(1) + "px,0) rotate(" + ((tx - x) * 0.04).toFixed(2) + "deg)"; } requestAnimationFrame(loop); })();
    rows.forEach(function (r) {
      r.addEventListener("pointerenter", function () { img.src = r.dataset.peek; img.classList.add("is-on"); on = true; });
      r.addEventListener("pointermove", function (e) { tx = e.clientX; ty = e.clientY; });
    });
    el.addEventListener("pointerleave", function () { img.classList.remove("is-on"); on = false; });
  };

  /* 15 spotlight: a second picture shows through a circle under the pointer or finger */
  fx.spotlight = function (el) {
    function at(e) { var r = el.getBoundingClientRect(); el.style.setProperty("--x", ((e.clientX - r.left) / r.width * 100).toFixed(1) + "%"); el.style.setProperty("--y", ((e.clientY - r.top) / r.height * 100).toFixed(1) + "%"); }
    el.addEventListener("pointermove", at); el.addEventListener("pointerdown", at);
  };

  /* 16 drag strip: native swipe on touch, grab-and-throw with a mouse */
  fx.drag = function (el) {
    var d = null, v = 0, raf = 0, moved = 0;
    function glide() { el.scrollLeft -= v; v *= 0.94; if (Math.abs(v) > 0.4) raf = requestAnimationFrame(glide); else el.classList.remove("is-dragging"); }
    el.addEventListener("pointerdown", function (e) { if (e.pointerType !== "mouse") return; cancelAnimationFrame(raf); d = { x: e.clientX, left: el.scrollLeft, last: e.clientX }; moved = 0; v = 0; });
    window.addEventListener("pointermove", function (e) {
      if (!d) return;
      moved += Math.abs(e.clientX - d.last);
      if (moved > 4) el.classList.add("is-dragging");
      v = e.clientX - d.last; d.last = e.clientX;
      el.scrollLeft = d.left - (e.clientX - d.x);
    });
    window.addEventListener("pointerup", function () { if (!d) return; d = null; if (still) return el.classList.remove("is-dragging"); raf = requestAnimationFrame(glide); });
    el.addEventListener("click", function (e) { if (moved > 6) { e.preventDefault(); e.stopPropagation(); } }, true);
  };

  /* 17 deck: flick the top card away to see the next */
  fx.deck = function (el) {
    var cards = $$(":scope > *", el), h = null;
    function lay() { cards.forEach(function (c, i) { c.style.setProperty("--d", i); c.style.zIndex = String(cards.length - i); c.style.opacity = i > 3 ? "0" : "1"; c.style.transform = ""; }); }
    function next() {
      var top = cards.shift(); cards.push(top); lay();
      el.dispatchEvent(new CustomEvent("deck:change", { detail: { top: cards[0] } }));
    }
    lay();
    el.addEventListener("pointerdown", function (e) { if (e.target.closest("a,button")) return; h = { x: e.clientX, y: e.clientY, c: cards[0], dx: 0 }; h.c.classList.add("is-held"); try { el.setPointerCapture(e.pointerId); } catch (err) {} });
    el.addEventListener("pointermove", function (e) {
      if (!h) return;
      h.dx = e.clientX - h.x;
      h.c.style.transform = "translate3d(" + h.dx + "px," + ((e.clientY - h.y) * 0.3).toFixed(1) + "px,0) rotate(" + (h.dx * 0.05).toFixed(2) + "deg)";
    });
    function up() {
      if (!h) return;
      var c = h.c, dx = h.dx; h = null; c.classList.remove("is-held");
      if (Math.abs(dx) > el.clientWidth * 0.28) { c.style.transform = "translate3d(" + (dx > 0 ? 130 : -130) + "%,0,0) rotate(" + (dx > 0 ? 18 : -18) + "deg)"; setTimeout(next, still ? 0 : 220); }
      else c.style.transform = "";
    }
    el.addEventListener("pointerup", up); el.addEventListener("pointercancel", up);
    el.tabIndex = 0;
    el.addEventListener("keydown", function (e) { if (e.key === "ArrowRight" || e.key === "ArrowLeft") { next(); e.preventDefault(); } });
    el.wowNext = next;
  };

  /* 18 morph: view transitions. Wow.swap(fn) for changes inside a page; links with data-vt carry their picture to the next page */
  function swap(fn) { if (still || !doc.startViewTransition) { fn(); return null; } return doc.startViewTransition(fn); }
  function vtLinks() {
    doc.addEventListener("click", function (e) {
      var a = e.target.closest ? e.target.closest("a[data-vt]") : null;
      if (!a) return;
      $$("[style*='view-transition-name']").forEach(function (n) { if (n.dataset.vtAuto) n.style.viewTransitionName = ""; });
      var pic = a.querySelector("img,video") || a;
      pic.dataset.vtAuto = "1"; pic.style.viewTransitionName = a.dataset.vt || "wow-hero";
    }, true);
  }

  /* 19 loader: only when <html data-wow-loader>. Never longer than 1.6 s. */
  function loader() {
    if (still || !root.hasAttribute("data-wow-loader")) return;
    var l = doc.createElement("div"); l.className = "wow-loader"; l.setAttribute("aria-hidden", "true"); l.textContent = "0";
    doc.body.appendChild(l);
    var t0 = performance.now(), loaded = doc.readyState === "complete", done = false;
    window.addEventListener("load", function () { loaded = true; });
    (function tick(now) {
      var t = now - t0, n = Math.min(100, Math.round(t / (loaded ? 6 : 16)));
      if (t > 1600) n = 100;
      l.textContent = String(n);
      if (n < 100) return requestAnimationFrame(tick);
      if (done) return; done = true;
      l.classList.add("is-done"); root.classList.add("wow-ready");
      setTimeout(function () { l.remove(); }, 1000);
    })(t0);
  }

  /* 20 footer under the page */
  function under() {
    $$(".wow-under").forEach(function (f) {
      function fit() { f.classList.toggle("is-tall", f.offsetHeight > window.innerHeight * 0.9); }
      fit(); window.addEventListener("resize", fit);
    });
  }

  /* 21 fly: the picture travels to the bag */
  function fly(img, target) {
    if (still || !img || !target || !img.animate) return;
    var a = img.getBoundingClientRect(), b = target.getBoundingClientRect(), c = img.cloneNode(true);
    c.className = "wow-fly"; c.removeAttribute("id");
    c.style.cssText = "left:" + a.left + "px;top:" + a.top + "px;width:" + a.width + "px;height:" + a.height + "px";
    doc.body.appendChild(c);
    var dx = b.left + b.width / 2 - (a.left + a.width / 2), dy = b.top + b.height / 2 - (a.top + a.height / 2);
    c.animate([{ transform: "none", opacity: 1 }, { transform: "translate(" + dx * 0.5 + "px," + (dy * 0.5 - 60) + "px) scale(.5)", opacity: 1, offset: 0.55 },
      { transform: "translate(" + dx + "px," + dy + "px) scale(.08)", opacity: 0.2 }], { duration: 700, easing: "cubic-bezier(.4,0,.2,1)" }).onfinish = function () { c.remove(); };
  }
  function flyAuto() {
    doc.addEventListener("click", function (e) {
      var b = e.target.closest ? e.target.closest("[data-add]") : null;
      if (!b) return;
      var scope = b.closest("[data-product]") || b.parentElement;
      fly(scope && (scope.querySelector("[data-fly-img]") || scope.querySelector("img")), doc.querySelector("[data-bag-open]"));
    });
  }

  /* 22 scramble: letters settle into the text */
  fx.scramble = function (el) {
    var text = el.textContent, pool = "ABCDEFGHJKLMNPRSTUVXYZ0123456789", busy = false;
    el.setAttribute("aria-label", text);
    function play() {
      if (still || busy) return; busy = true;
      var f = 0, total = text.length + 12;
      (function tick() {
        var out = "";
        for (var i = 0; i < text.length; i++) out += text[i] === " " || i < f - 6 ? text[i] : pool[(Math.random() * pool.length) | 0];
        el.textContent = out;
        if (++f <= total) setTimeout(tick, 28); else { el.textContent = text; busy = false; }
      })();
    }
    seen(el, play);
    if (fine) el.addEventListener("pointerenter", play);
  };

  /* 23 wipe, 24 explode */
  fx.wipe = function (el) { track(el, "pin"); };
  fx.explode = function (el) {
    $$("[data-depth]", el).forEach(function (l) { l.style.setProperty("--d", l.dataset.depth); });
    track(el, "pin");
  };

  /* 25 pixel: the picture resolves out of large blocks when it enters the screen */
  fx.pixel = function (el) {
    var img = el.querySelector("img");
    if (!img || still) return;
    var c = doc.createElement("canvas"), ctx = c.getContext("2d");
    function draw(size) {
      var w = Math.max(1, Math.round(c.width / size)), h = Math.max(1, Math.round(c.height / size));
      ctx.imageSmoothingEnabled = false;
      ctx.drawImage(img, 0, 0, w, h); ctx.drawImage(c, 0, 0, w, h, 0, 0, c.width, c.height);
    }
    function ready() {
      c.width = Math.min(640, img.naturalWidth || 640); c.height = Math.round(c.width * ((img.naturalHeight || 1) / (img.naturalWidth || 1)));
      try { draw(48); } catch (e) { return; }
      el.appendChild(c);
      seen(el, function () {
        var steps = [48, 32, 20, 12, 7, 4, 2], i = 0;
        (function next() { if (i >= steps.length) return c.remove(); draw(steps[i++]); setTimeout(next, 90); })();
      });
    }
    if (img.complete && img.naturalWidth) ready(); else img.addEventListener("load", ready);
  };

  /* 27 gather: tiles start piled in the middle and travel to their places */
  fx.gather = function (el) {
    var grid = el.querySelector(".wow-grid");
    if (!grid) return;
    function fit() {
      var g = grid.getBoundingClientRect(), cx = g.left + g.width / 2, cy = g.top + g.height / 2;
      $$(":scope > *", grid).forEach(function (t, i) {
        var old = t.style.transform; t.style.transform = "none";
        var r = t.getBoundingClientRect(); t.style.transform = old;
        t.style.setProperty("--dx", (cx - (r.left + r.width / 2)).toFixed(1) + "px");
        t.style.setProperty("--dy", (cy - (r.top + r.height / 2)).toFixed(1) + "px");
        t.style.setProperty("--rot", ((i % 5) - 2) * 4 + "deg");
      });
    }
    fit(); window.addEventListener("resize", fit);
    track(el, "pin");
  };

  /* 28 buy bar: shows a compact bar once the element named in data-watch has left the screen */
  fx.buybar = function (el) {
    var target = doc.querySelector(el.dataset.watch || "[data-buy]");
    el.classList.add("wow-buybar");
    if (!target || !("IntersectionObserver" in window)) return;
    new IntersectionObserver(function (es) { el.classList.toggle("is-on", !es[0].isIntersecting && es[0].boundingClientRect.top < 0); }).observe(target);
  };

  /* 29 menu */
  function menus() {
    $$(".wow-menu").forEach(function (m) {
      $$("a", m).forEach(function (a, i) {
        if (!a.querySelector("span")) { var s = doc.createElement("span"); while (a.firstChild) s.appendChild(a.firstChild); a.appendChild(s); }
        a.style.setProperty("--i", i);
      });
      function set(open) {
        m.classList.toggle("is-open", open); m.setAttribute("aria-hidden", open ? "false" : "true");
        $$("[data-menu-toggle]").forEach(function (b) { b.setAttribute("aria-expanded", open ? "true" : "false"); });
        doc.body.style.overflow = open ? "hidden" : "";
        if (open) { var f = m.querySelector("a,button"); if (f) f.focus({ preventScroll: true }); }
      }
      set(false);
      doc.addEventListener("click", function (e) {
        if (e.target.closest && e.target.closest("[data-menu-toggle]")) set(!m.classList.contains("is-open"));
        else if (e.target.closest && e.target.closest(".wow-menu a")) set(false);
      });
      doc.addEventListener("keydown", function (e) { if (e.key === "Escape" && m.classList.contains("is-open")) set(false); });
    });
  }

  /* 30 trail: fine pointers only; data-images="a.webp,b.webp,…" */
  fx.trail = function (el) {
    var list = (el.dataset.images || "").split(",").map(function (s) { return s.trim(); }).filter(Boolean);
    if (!fine || still || !list.length) return;
    var lx = 0, ly = 0, k = 0;
    el.addEventListener("pointermove", function (e) {
      if (Math.abs(e.clientX - lx) + Math.abs(e.clientY - ly) < 90) return;
      lx = e.clientX; ly = e.clientY;
      var im = doc.createElement("img"); im.className = "wow-trail-img"; im.alt = ""; im.src = list[k++ % list.length];
      im.style.transform = "translate3d(" + (lx - 100) + "px," + (ly - 130) + "px,0)";
      doc.body.appendChild(im);
      if (im.animate) im.animate([{ opacity: 1, scale: 1 }, { opacity: 1, scale: 1, offset: 0.6 }, { opacity: 0, scale: 0.6 }], { duration: 900, easing: "ease-in" }).onfinish = function () { im.remove(); };
      else setTimeout(function () { im.remove(); }, 900);
    });
  };

  function init(scope) {
    $$("[data-wow]", scope).forEach(function (el) {
      if (el.wowOn) return; el.wowOn = true;
      el.getAttribute("data-wow").split(/\s+/).forEach(function (name) { if (fx[name]) fx[name](el); });
    });
    queue();
  }
  window.Wow = { init: init, track: track, swap: swap, fly: fly, fx: fx, fine: fine, still: still, refresh: queue,
    measure: function () { items.forEach(function (it) { it.on = true; }); measure(); } };
  window.addEventListener("scroll", queue, { passive: true });
  window.addEventListener("resize", queue);
  doc.addEventListener("DOMContentLoaded", function () { loader(); themes(); cursor(); under(); vtLinks(); flyAuto(); menus(); init(doc); });
})();
