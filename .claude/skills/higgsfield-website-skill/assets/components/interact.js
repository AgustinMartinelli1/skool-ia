/* Small interactions, each switched on by a data attribute. No dependencies.

   Before / after:   <div data-compare><img src="after.webp" alt="After"><img src="before.webp" alt="Before"></div>
   Mixer (build a set, an outfit, a routine, a bundle):
     <section data-mixer>
       <div data-slot="Top"><button data-pick='{"id":"tee","name":"Tee","price":48,"img":"p/tee.webp"}'>Tee</button> ...</div>
       <div data-slot="Bottom"> ... <button data-pick="none">Skip</button></div>   (data-pick="none" leaves a slot empty)
       <output data-mixer-total></output> <button data-mixer-remix>Remix</button> <button data-mixer-add>Add all to bag</button>
     </section>
   Quiz:             Interact.quiz(el, { questions: [{ q, options: [{ label, tags: ["dry"] }] }], results: [{ tags: ["dry"], title, text, url }] })
   Hotspots:         <figure data-hotspots><img ...><button data-spot data-x="40" data-y="30" aria-expanded="false">+</button><p hidden>Text</p> ...</figure>
                     (data-x / data-y are percentages; an inline style="left:40%;top:30%" works too where the page allows inline styles)
   Sizes in a mixer: buttons with data-size="M" inside a slot set the size of that slot's item.
   Reveal on scroll: any element with data-reveal gets the class "is-in" when it enters the screen. */
(function () {
  "use strict";
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var reduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  function parse(s) { try { return JSON.parse(s); } catch (e) { return null; } }

  function compare(box) {
    var imgs = box.querySelectorAll("img");
    if (imgs.length < 2 || box.querySelector("input")) return;
    var top = imgs[1], range = document.createElement("input");
    range.type = "range"; range.min = "0"; range.max = "100"; range.value = "50";
    range.setAttribute("aria-label", "Show more of before or after");
    function set() { top.style.clipPath = "inset(0 " + (100 - range.value) + "% 0 0)"; box.style.setProperty("--at", range.value + "%"); }
    range.addEventListener("input", set);
    box.appendChild(range); set();
  }

  function mixer(root) {
    var slots = $$("[data-slot]", root), chosen = {};
    var out = root.querySelector("[data-mixer-total]");
    function pick(slot, btn) {
      var raw = btn.getAttribute("data-pick"), item = raw === "none" ? null : parse(raw);
      if (!item && raw !== "none") return;
      $$("[data-pick]", slot).forEach(function (b) { b.setAttribute("aria-pressed", b === btn ? "true" : "false"); });
      if (item && slot.getAttribute("data-chosen-size")) item.variant = slot.getAttribute("data-chosen-size");
      if (item) chosen[slot.getAttribute("data-slot")] = item; else delete chosen[slot.getAttribute("data-slot")];
      var stage = slot.querySelector("[data-slot-img]");
      if (stage) { stage.hidden = !item || !item.img; if (item && item.img) { stage.src = item.img; stage.alt = item.name || ""; } }
      total();
    }
    function total() {
      var sum = 0, k;
      for (k in chosen) sum += Number(chosen[k].price) || 0;
      if (out) out.textContent = (root.getAttribute("data-currency") || "$") + sum.toFixed(2);
      root.dispatchEvent(new CustomEvent("mixer:change", { detail: { items: chosen, total: sum } }));
    }
    slots.forEach(function (slot) {
      slot.addEventListener("click", function (e) {
        var b = e.target.closest("[data-pick]"), sz = e.target.closest("[data-size]"), name = slot.getAttribute("data-slot");
        if (b) pick(slot, b);
        else if (sz) {
          $$("[data-size]", slot).forEach(function (x) { x.setAttribute("aria-pressed", x === sz ? "true" : "false"); });
          slot.setAttribute("data-chosen-size", sz.getAttribute("data-size"));
          if (chosen[name]) { chosen[name].variant = sz.getAttribute("data-size"); total(); }
        }
      });
      var first = slot.querySelector('[data-pick][aria-pressed="true"]') || slot.querySelector("[data-pick]");
      if (first) pick(slot, first);
    });
    var remix = root.querySelector("[data-mixer-remix]");
    if (remix) remix.addEventListener("click", function () {
      slots.forEach(function (slot) {
        var opts = $$("[data-pick]", slot);
        if (opts.length) pick(slot, opts[Math.floor(Math.random() * opts.length)]);
      });
    });
    var add = root.querySelector("[data-mixer-add]");
    if (add) add.addEventListener("click", function () {
      if (!window.Store) return;
      for (var k in chosen) window.Store.add(chosen[k]);
      window.Store.openBag();
    });
    return { chosen: function () { return chosen; } };
  }

  function quiz(root, data) {
    var step = 0, score = {};
    function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
    function done() {
      var best = null, bestN = -1;
      data.results.forEach(function (r) {
        var n = (r.tags || []).reduce(function (a, t) { return a + (score[t] || 0); }, 0);
        if (n > bestN) { bestN = n; best = r; }
      });
      root.textContent = "";
      root.appendChild(el("h3", "quiz-title", best.title));
      root.appendChild(el("p", "quiz-text", best.text));
      if (best.url) { var a = el("a", "btn", best.cta || "See it"); a.href = best.url; root.appendChild(a); }
      var again = el("button", "quiz-again", "Start again"); again.type = "button";
      again.addEventListener("click", function () { step = 0; score = {}; draw(); });
      root.appendChild(again);
      root.dispatchEvent(new CustomEvent("quiz:done", { detail: best }));
    }
    function draw() {
      var q = data.questions[step];
      root.textContent = "";
      root.appendChild(el("p", "quiz-step", (step + 1) + " / " + data.questions.length));
      root.appendChild(el("h3", "quiz-q", q.q));
      var list = el("div", "quiz-options");
      q.options.forEach(function (o) {
        var b = el("button", "quiz-option", o.label); b.type = "button";
        b.addEventListener("click", function () {
          (o.tags || []).forEach(function (t) { score[t] = (score[t] || 0) + 1; });
          step += 1;
          if (step < data.questions.length) draw(); else done();
        });
        list.appendChild(b);
      });
      root.appendChild(list);
    }
    draw();
  }

  function hotspots(fig) {
    $$("[data-spot]", fig).forEach(function (btn) {
      if (btn.dataset.x) btn.style.left = btn.dataset.x + "%";
      if (btn.dataset.y) btn.style.top = btn.dataset.y + "%";
      var note = btn.nextElementSibling;
      btn.addEventListener("click", function () {
        var open = btn.getAttribute("aria-expanded") === "true";
        $$("[data-spot]", fig).forEach(function (b) {
          b.setAttribute("aria-expanded", "false");
          if (b.nextElementSibling) b.nextElementSibling.hidden = true;
        });
        if (!open && note) {
          btn.setAttribute("aria-expanded", "true");
          note.hidden = false;
          note.style.left = btn.style.left; note.style.top = btn.style.top;
        }
      });
    });
  }

  function reveal() {
    var els = $$("[data-reveal]:not(.is-in)");
    if (reduced || !("IntersectionObserver" in window)) return els.forEach(function (e) { e.classList.add("is-in"); });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("is-in"); io.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -10% 0px" });
    els.forEach(function (e) { io.observe(e); });
  }

  function init(root) {
    $$("[data-compare]", root).forEach(compare);
    $$("[data-mixer]", root).forEach(function (m) { if (!m.mixerOn) { m.mixerOn = true; (window.Interact.mixers = window.Interact.mixers || []).push(mixer(m)); } });
    $$("[data-hotspots]", root).forEach(function (h) { if (!h.spotsOn) { h.spotsOn = true; hotspots(h); } });
    reveal();
  }
  document.documentElement.classList.add("has-reveal");
  window.Interact = { compare: compare, mixer: mixer, quiz: quiz, hotspots: hotspots, reveal: reveal, init: init };
  document.addEventListener("DOMContentLoaded", function () { init(document); });
})();
