/* Bag, one discount code, totals and an offer popup. No dependencies, no network.
   Store.init({ key: "brand", currency: "$", taxRate: 0, shipping: 0,
                promo: { code: "WELCOME10", rate: 0.10 },
                mode: "demo",            // "demo": nothing is charged or sent.  "handoff": onCheckout gets the bag.
                onEmail: null,           // function (email) -> true when YOUR service accepted it
                onCheckout: null });     // function (bag, totals) for mode "handoff"
   Markup hooks:
     <button data-add='{"id":"tee-black","name":"Tee","price":48,"variant":"M","img":"p/tee.webp"}'>Add to bag</button>
     <button data-bag-open>Bag <i data-bag-count>0</i></button>
     <aside data-bag hidden></aside>      (the bag redraws itself on every change and has its own discount code field;
                                          add your own content around it, not inside it)
     <dialog data-offer> ... <form data-offer-form><input type="email" name="email" required> ... </form></dialog>
   All sums come from Store.totals(), so the bag and any checkout view can never disagree. */
(function () {
  "use strict";
  var cfg = { key: "store", currency: "$", taxRate: 0, shipping: 0, promo: null, mode: "demo", onEmail: null, onCheckout: null, offerDelay: 1300,
    note: "",   // a line that always shows at the bottom of the bag, e.g. "Demo store: nothing is charged, nothing ships."
    labels: {} };
  var L = { bag: "Bag", close: "Close", empty: "Your bag is empty.", remove: "Remove", subtotal: "Subtotal", discount: "Discount", shipping: "Shipping",
    taxes: "Taxes", total: "Total", checkout: "Checkout", code: "Discount code", apply: "Apply", applied: "applied", badCode: "Code not recognised.",
    noCode: "Enter a code.", more: "One more", fewer: "One fewer", demo: "This is a demo store. Nothing is charged and nothing ships.",
    badEmail: "Check the address and try again.", codeOn: "Code {code} is on. ", listed: "You are on the list.", notStored: "Demo: your address was not sent or stored." };
  function t(k) { return (cfg.labels && cfg.labels[k]) || L[k]; }
  var items = [], promoOn = false, subs = [];

  function get(k, tab) { try { return (tab ? sessionStorage : localStorage).getItem(cfg.key + "." + k); } catch (e) { return null; } }
  function set(k, v, tab) { try { (tab ? sessionStorage : localStorage).setItem(cfg.key + "." + k, v); } catch (e) {} }
  function money(n) { return cfg.currency + (Math.round(n * 100) / 100).toFixed(2); }
  function keyOf(it) { return it.id + "|" + (it.variant || ""); }
  function clean(it) {
    if (!it || typeof it.id !== "string" || typeof it.price !== "number" || !(it.price >= 0)) return null;
    return {
      id: it.id.slice(0, 80), name: String(it.name || it.id).slice(0, 120), price: it.price,
      variant: String(it.variant || "").slice(0, 40), img: String(it.img || "").slice(0, 300),
      qty: Math.max(1, Math.min(9, Math.floor(it.qty || 1)))
    };
  }
  function load() {
    try {
      var raw = JSON.parse(get("bag") || "[]");
      items = Array.isArray(raw) ? raw.map(clean).filter(Boolean) : [];
    } catch (e) { items = []; }
    promoOn = !!cfg.promo && get("promo") === cfg.promo.code;
  }
  function emit(why) { set("bag", JSON.stringify(items)); render(); subs.forEach(function (fn) { fn(why); }); }

  var Store = (window.Store = {
    init: function (o) { for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) cfg[k] = o[k]; load(); wire(); render(); return Store; },
    on: function (fn) { subs.push(fn); },
    items: function () { return items.slice(); },
    count: function () { return items.reduce(function (a, x) { return a + x.qty; }, 0); },
    add: function (it) {
      it = clean(it); if (!it) return;
      var ex = items.filter(function (x) { return keyOf(x) === keyOf(it); })[0];
      if (ex) ex.qty = Math.min(9, ex.qty + it.qty); else items.push(it);
      emit("add");
    },
    setQty: function (key, q) { items.forEach(function (x) { if (keyOf(x) === key) x.qty = Math.max(1, Math.min(9, q)); }); emit("qty"); },
    remove: function (key) { items = items.filter(function (x) { return keyOf(x) !== key; }); emit("remove"); },
    clear: function () { items = []; emit("clear"); },
    applyCode: function (code) {
      if (!cfg.promo || String(code).trim().toUpperCase() !== cfg.promo.code) return false;
      promoOn = true; set("promo", cfg.promo.code); emit("promo"); return true;
    },
    dropCode: function () { promoOn = false; set("promo", ""); emit("promo"); },
    promoOn: function () { return promoOn; },
    totals: function () {
      var sub = items.reduce(function (a, x) { return a + x.price * x.qty; }, 0);
      var cut = promoOn ? Math.round(sub * cfg.promo.rate * 100) / 100 : 0;
      var ship = items.length ? cfg.shipping : 0;
      var tax = Math.round((sub - cut) * cfg.taxRate * 100) / 100;
      return { sub: sub, cut: cut, ship: ship, tax: tax, total: Math.round((sub - cut + ship + tax) * 100) / 100 };
    },
    money: money,
    openBag: function () { var b = document.querySelector("[data-bag]"); if (b) { b.hidden = false; b.classList.add("is-open"); } },
    closeBag: function () { var b = document.querySelector("[data-bag]"); if (b) { b.classList.remove("is-open"); b.hidden = true; } },
    openOffer: function () { var d = document.querySelector("[data-offer]"); if (d && d.showModal && !d.open) d.showModal(); }
  });

  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function row(label, value) { var r = el("div", "bag-line"); r.appendChild(el("span", "", label)); r.appendChild(el("span", "", value)); return r; }

  function render() {
    Array.prototype.forEach.call(document.querySelectorAll("[data-bag-count]"), function (n) { n.textContent = String(Store.count()); });
    var bag = document.querySelector("[data-bag]");
    if (!bag) return;
    bag.textContent = "";
    var head = el("div", "bag-head");
    head.appendChild(el("h3", "", t("bag")));
    var x = el("button", "bag-x", t("close")); x.type = "button"; x.setAttribute("data-bag-close", ""); head.appendChild(x);
    bag.appendChild(head);
    if (!items.length) { bag.appendChild(el("p", "bag-empty", t("empty"))); if (cfg.note) bag.appendChild(el("p", "bag-fixed-note", cfg.note)); return; }
    items.forEach(function (it) {
      var li = el("div", "bag-item");
      if (it.img) { var im = el("img"); im.src = it.img; im.alt = ""; im.loading = "lazy"; li.appendChild(im); }
      var info = el("div", "bag-info");
      info.appendChild(el("strong", "", it.name));
      if (it.variant) info.appendChild(el("span", "", it.variant));
      info.appendChild(el("span", "", money(it.price)));
      var q = el("div", "bag-qty");
      [["−", -1], ["+", 1]].forEach(function (b, i) {
        var btn = el("button", "", b[0]); btn.type = "button"; btn.setAttribute("aria-label", i ? t("more") : t("fewer"));
        btn.addEventListener("click", function () { Store.setQty(keyOf(it), it.qty + b[1]); });
        if (i) q.appendChild(el("i", "", String(it.qty)));
        q.appendChild(btn);
      });
      var rm = el("button", "bag-rm", t("remove")); rm.type = "button";
      rm.addEventListener("click", function () { Store.remove(keyOf(it)); });
      info.appendChild(q); info.appendChild(rm); li.appendChild(info); bag.appendChild(li);
    });
    var tt = Store.totals(), sum = el("div", "bag-sum");
    sum.appendChild(row(t("subtotal"), money(tt.sub)));
    if (tt.cut) sum.appendChild(row(t("discount") + " · " + cfg.promo.code, "−" + money(tt.cut)));
    if (cfg.shipping) sum.appendChild(row(t("shipping"), money(tt.ship)));
    if (cfg.taxRate) sum.appendChild(row(t("taxes"), money(tt.tax)));
    var total = row(t("total"), money(tt.total)); total.className += " bag-total"; sum.appendChild(total);
    bag.appendChild(sum);
    if (cfg.promo) {
      var codeRow = el("form", "bag-code");
      if (promoOn) {
        codeRow.appendChild(el("span", "", cfg.promo.code + " " + t("applied")));
        var off = el("button", "bag-rm", t("remove")); off.type = "button";
        off.addEventListener("click", function () { Store.dropCode(); });
        codeRow.appendChild(off);
      } else {
        var inp = el("input"); inp.name = "code"; inp.placeholder = t("code"); inp.setAttribute("aria-label", t("code"));
        inp.autocomplete = "off"; inp.maxLength = 24;
        var ap = el("button", "", t("apply")); ap.type = "submit";
        var cm = el("span", "bag-code-msg"); cm.setAttribute("role", "status");
        codeRow.appendChild(inp); codeRow.appendChild(ap); codeRow.appendChild(cm);
        codeRow.addEventListener("submit", function (e) {
          e.preventDefault();
          if (!Store.applyCode(inp.value)) cm.textContent = inp.value.trim() ? t("badCode") : t("noCode");
        });
      }
      bag.appendChild(codeRow);
    }
    var go = el("button", "btn bag-go", t("checkout")); go.type = "button";
    go.addEventListener("click", function () {
      if (cfg.mode === "handoff" && typeof cfg.onCheckout === "function") return cfg.onCheckout(Store.items(), Store.totals());
      var note = bag.querySelector(".bag-note") || bag.appendChild(el("p", "bag-note"));
      note.textContent = t("demo");
    });
    bag.appendChild(go);
    if (cfg.note) bag.appendChild(el("p", "bag-fixed-note", cfg.note));
  }

  var wired = false;
  function wire() {
    if (wired) return; wired = true;
    document.addEventListener("click", function (e) {
      var t = e.target.closest ? e.target.closest("[data-add],[data-bag-open],[data-bag-close],[data-offer-open],[data-offer-close]") : null;
      if (!t) return;
      if (t.hasAttribute("data-add")) {
        try { Store.add(JSON.parse(t.getAttribute("data-add"))); Store.openBag(); } catch (err) {}
      } else if (t.hasAttribute("data-bag-open")) Store.openBag();
      else if (t.hasAttribute("data-bag-close")) Store.closeBag();
      else if (t.hasAttribute("data-offer-open")) Store.openOffer();
      else if (t.hasAttribute("data-offer-close")) { var d = t.closest("dialog"); if (d) d.close(); set("offer", "1", true); }
    });
    document.addEventListener("submit", function (e) {
      var f = e.target;
      if (!f.matches || !f.matches("[data-offer-form]")) return;
      e.preventDefault();
      var input = f.querySelector('input[type="email"]'), v = input ? input.value.trim() : "";
      var msg = f.querySelector("[data-offer-msg]") || f.appendChild(el("p", "offer-msg"));
      msg.setAttribute("data-offer-msg", "");
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) { msg.textContent = t("badEmail"); return; }
      var kept = typeof cfg.onEmail === "function" ? cfg.onEmail(v) === true : false;
      if (cfg.promo) Store.applyCode(cfg.promo.code);
      msg.textContent = (cfg.promo ? t("codeOn").replace("{code}", cfg.promo.code) : "") + (kept ? t("listed") : t("notStored"));
      set("offer", "1", true);
    });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") Store.closeBag(); });
    var d = document.querySelector("[data-offer][data-auto]");
    if (d && !get("offer", true) && !promoOn) setTimeout(function () { if (!document.querySelector("dialog[open]")) Store.openOffer(); }, cfg.offerDelay);
  }
})();
