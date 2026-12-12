/* Drag-to-rotate 360 viewer. No dependencies.
   <div class="spin" data-spin="assets/spin/hoodie/{i}.webp" data-frames="60" data-pad="2" aria-label="Hoodie, 360 view">
     <img src="assets/spin/hoodie/00.webp" alt="">
   </div>
   Frames are numbered from 0. It moves only when the visitor moves it. */
(function () {
  "use strict";
  function pad(n, w) { n = String(n); while (n.length < w) n = "0" + n; return n; }

  function Spin(el) {
    var n = parseInt(el.dataset.frames, 10) || 0;
    var pattern = el.dataset.spin || "";
    var w = parseInt(el.dataset.pad, 10) || 2;
    var img = el.querySelector("img");
    if (!n || !pattern || !img) return null;

    var frames = new Array(n), ready = new Array(n), cur = 0, pos = 0, vel = 0, raf = 0, drag = null;
    var pxPerTurn = function () { return Math.max(240, el.clientWidth * 1.4); };
    ready[0] = true; frames[0] = img.src;

    function url(i) { return pattern.replace("{i}", pad(i, w)); }
    function nearest(i) {
      for (var d = 0; d < n; d++) {
        var a = (i + d) % n, b = (i - d + n * 2) % n;
        if (ready[a]) return a;
        if (ready[b]) return b;
      }
      return 0;
    }
    function show() {
      var i = nearest(((Math.round(pos) % n) + n) % n);
      if (i !== cur) { cur = i; img.src = frames[i]; }
      el.setAttribute("aria-valuenow", String(Math.round((cur / n) * 360)));
    }
    function load(step) {
      for (var i = 0; i < n; i += step) {
        if (frames[i]) continue;
        (function (k) {
          var im = new Image();
          im.decoding = "async";
          im.onload = function () { ready[k] = true; el.classList.add("is-ready"); };
          frames[k] = url(k);
          im.src = frames[k];
        })(i);
      }
    }
    function start() { [8, 4, 2, 1].forEach(function (s, k) { setTimeout(function () { load(s); }, k * 250); }); }

    function tick() {
      raf = 0;
      if (drag) return;
      pos += vel; vel *= 0.93;
      show();
      if (Math.abs(vel) > 0.02) raf = requestAnimationFrame(tick);
    }
    el.addEventListener("pointerdown", function (e) {
      drag = { x: e.clientX, pos: pos, last: e.clientX, t: performance.now() };
      vel = 0;
      try { el.setPointerCapture(e.pointerId); } catch (err) {}
      el.classList.add("is-dragging");
    });
    el.addEventListener("pointermove", function (e) {
      if (!drag) return;
      var now = performance.now(), per = n / pxPerTurn();
      pos = drag.pos - (e.clientX - drag.x) * per;
      vel = -(e.clientX - drag.last) * per * Math.min(1, 16 / Math.max(1, now - drag.t));
      drag.last = e.clientX; drag.t = now;
      show();
    });
    function end() {
      if (!drag) return;
      drag = null;
      el.classList.remove("is-dragging");
      if (!raf) raf = requestAnimationFrame(tick);
    }
    el.addEventListener("pointerup", end);
    el.addEventListener("pointercancel", end);
    el.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") { pos -= 1; show(); e.preventDefault(); }
      if (e.key === "ArrowRight") { pos += 1; show(); e.preventDefault(); }
    });

    el.tabIndex = 0;
    el.setAttribute("role", "slider");
    el.setAttribute("aria-valuemin", "0");
    el.setAttribute("aria-valuemax", "360");
    el.setAttribute("aria-valuenow", "0");
    img.draggable = false;

    if ("IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (en) {
        if (en[0].isIntersecting) { io.disconnect(); start(); }
      }, { rootMargin: "400px" });
      io.observe(el);
    } else start();

    return {
      el: el,
      go: function (i) { pos = i; show(); },
      frame: function () { return cur; },
      loaded: function () { return ready.filter(Boolean).length; }
    };
  }

  window.Spin360 = {
    mount: Spin,
    all: function (root) {
      return Array.prototype.map.call((root || document).querySelectorAll("[data-spin]"), Spin).filter(Boolean);
    }
  };
  document.addEventListener("DOMContentLoaded", function () { window.Spin360.instances = window.Spin360.all(); });
})();
