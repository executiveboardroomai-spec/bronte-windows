(function () {
"use strict";
var S = window.BR || {}, Q = S.pricing, $ = function (s, r) { return (r || document).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
var gbp = function (n) { return "£" + Math.round(n).toLocaleString("en-GB"); };
var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };

/* events: Google Ads / GA4 if consented and configured */
function track(name, params) { try { if (window.gtag) window.gtag("event", name, params || {}); if (window.dataLayer) window.dataLayer.push({ event: name }); } catch (e) {} }
document.addEventListener("click", function (e) {
  var a = e.target.closest("a"); if (!a) return;
  if (a.href.indexOf("tel:") === 0) track("click_call", { location: a.dataset.loc || "" });
  if (a.href.indexOf("wa.me") > -1) track("click_whatsapp", { location: a.dataset.loc || "" });
});

/* header */
var hd = $(".hd"), menu = $(".menu"), bg = $(".burger");
addEventListener("scroll", function () { hd && hd.classList.toggle("sc", scrollY > 8); }, { passive: true });
if (bg) bg.addEventListener("click", function () { var o = bg.getAttribute("aria-expanded") !== "true"; bg.setAttribute("aria-expanded", o); menu.classList.toggle("open", o); document.body.style.overflow = o ? "hidden" : ""; });
if (menu) menu.addEventListener("click", function (e) { if (e.target.closest("a")) { bg.setAttribute("aria-expanded", "false"); menu.classList.remove("open"); document.body.style.overflow = ""; } });

/* reveal */
if ("IntersectionObserver" in window) {
  var io = new IntersectionObserver(function (es) { es.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add("in"); io.unobserve(x.target); } }); }, { rootMargin: "0px 0px -8% 0px" });
  $$(".rv,.clip").forEach(function (el) { io.observe(el); });
} else $$(".rv,.clip").forEach(function (el) { el.classList.add("in"); });

/* before / after */
function bindBA(el) {
  var r = $("input", el); if (!r) return;
  var set = function () { el.style.setProperty("--p", r.value + "%"); };
  r.addEventListener("input", set); set();
}
$$(".ba").forEach(bindBA);

/* ---------- price calculator ---------- */
var by = function (l, id) { return l.filter(function (x) { return x.id === id; })[0]; };
function winSell(z, y, col) { var F = Q.rate; return F.base + F.perM2 * z.w * z.h / 1e6 + F.opener * y.op + F.pane * (y.panes - 1) + (col ? F.colour : 0) + Q.fitWindow; }
function baySell(col) { return Q.bay.base + (col ? Q.rate.colour * Q.bay.frames : 0) + Q.fitWindow * Q.bay.frames; }
var doorBase = Q ? Q.door.base + Q.fitDoor : 0;
var r10 = function (n) { return Math.round(n / 10) * 10; };
var range = function (t) { return [r10(t * Q.spread[0]), r10(t * Q.spread[1])]; };
var calc = $("#calc");
var state = null;
if (calc && Q) {
  var preset = calc.dataset.preset || "home";
  state = { col: false, door: false, opts: {}, rear: "none", bays: 0, rows: Q.rows.map(function (r) { return { size: r.size, style: r.style, n: r.n }; }) };
  if (preset === "door") { state.rows = []; state.door = true; }
  if (preset === "garden") { state.rows = []; state.rear = "bifold"; }
  var icon = function (s) { return '<svg viewBox="0 0 48 32" aria-hidden="true"><rect x="2" y="2" width="44" height="28" rx="2"/>' + (s.svg ? '<path d="' + s.svg + '"/>' : "") + "</svg>"; };
  var chip = function (v, on, t, g) { return '<button type="button" class="chip" data-g="' + g + '" data-v="' + v + '" aria-pressed="' + on + '">' + esc(t) + "</button>"; };
  var step = function (k, n, name) { return '<div class="step" role="group" aria-label="' + esc(name) + '"><button type="button" data-step="-1" data-k="' + k + '" aria-label="One fewer">&minus;</button><output aria-live="polite">' + n + '</output><button type="button" data-step="1" data-k="' + k + '" aria-label="One more">+</button></div>'; };
  var rowHtml = function (r, i) {
    return '<div class="wrow"><div class="wtop"><select data-size="' + i + '" aria-label="Window size">' + Q.sizes.map(function (z) { return '<option value="' + z.id + '"' + (z.id === r.size ? " selected" : "") + ">" + esc(z.label) + "</option>"; }).join("") + "</select>" + step("r" + i, r.n, "How many windows like this") + '<button type="button" class="wx" data-del="' + i + '" aria-label="Remove this window">&times;</button></div>' +
      '<div class="styles" role="group" aria-label="How it opens">' + Q.styles.map(function (y) { return '<button type="button" class="sty" data-sty="' + y.id + '" data-i="' + i + '" aria-pressed="' + (y.id === r.style) + '">' + icon(y) + "<span>" + esc(y.label) + "</span></button>"; }).join("") + "</div></div>";
  };
  var form = $("#calcForm"), out = $("#priceOut"), lines = $("#priceLines");
  var draw = function () {
    form.innerHTML = '<button type="button" class="reset" data-reset="1">Clear the example and start from scratch</button>' +
      '<div class="fld"><span class="lab">Your windows</span><p class="hint">Pick a size and how each window opens. Add a line for each different window.</p><div class="wrows">' + state.rows.map(rowHtml).join("") + '</div><button type="button" class="add" data-add="1">+ Add a window</button></div>' +
      '<div class="fld"><div class="bayrow"><div><b>Bay windows</b><span>Three sections, priced as one bay</span></div>' + step("bays", state.bays, "Bay windows") + "</div></div>" +
      '<div class="fld"><span class="lab">Frame colour</span><div class="chips">' + chip(0, !state.col, "White", "col") + chip(1, state.col, "Grey, black, green or woodgrain", "col") + "</div></div>" +
      '<div class="fld"><span class="lab">Front door</span><div class="chips">' + chip(0, !state.door, "No front door", "door") + chip(1, state.door, "Composite front door", "door") + '</div><div class="optl"' + (state.door ? "" : " hidden") + ">" + Q.door.options.map(function (o) { return '<label class="opt"><input type="checkbox" data-opt="' + o.id + '"' + (state.opts[o.id] ? " checked" : "") + "> " + esc(o.label) + "<span>+" + gbp(o.price) + "</span></label>"; }).join("") + "</div></div>" +
      '<div class="fld"><span class="lab">Doors to the garden</span><div class="chips">' + Object.keys(S.rear).map(function (k) { return chip(k, k === state.rear, S.rear[k].label, "rear"); }).join("") + "</div></div>";
    if (preset !== "home") { var fl = $$(".fld", form), want = preset === "door" ? 3 : 4; if (fl[want]) form.insertBefore(fl[want], fl[0]); }
    price();
  };
  var summary = [], touched = false;
  var price = function () {
    var L = [], t = 0;
    state.rows.forEach(function (r) { if (!r.n) return; var z = by(Q.sizes, r.size), y = by(Q.styles, r.style), v = winSell(z, y, state.col) * r.n; t += v; L.push([r.n + " × " + z.label.split(",")[0].toLowerCase() + ", " + y.label.toLowerCase(), v]); });
    if (state.bays) { var v = baySell(state.col) * state.bays; t += v; L.push([state.bays + " × bay window" + (state.bays > 1 ? "s" : ""), v]); }
    if (state.door) { var d = doorBase; Q.door.options.forEach(function (o) { if (state.opts[o.id]) d += o.price; }); t += d; L.push(["Composite front door", d]); }
    var g = S.rear[state.rear], lo = 0, hi = 0;
    if (t) { var rr = range(t); lo = rr[0]; hi = rr[1]; }
    var LO = lo + g.lo, HI = hi + g.hi;
    out.textContent = (LO || HI) ? gbp(LO) + " to " + gbp(HI) : "£0";
    summary = L.map(function (x) { return x[0]; }); if (g.hi) summary.push(g.label);
    lines.innerHTML = L.map(function (x) { var q = range(x[1]); return "<li><span>" + esc(x[0]) + "</span><span>" + gbp(q[0]) + " to " + gbp(q[1]) + "</span></li>"; }).join("") + (g.hi ? "<li><span>" + esc(g.label) + "</span><span>" + gbp(g.lo) + " to " + gbp(g.hi) + "</span></li>" : "") || "<li><span>Add a window or a door to see a price</span><span></span></li>";
    if (touched) try { sessionStorage.setItem("br_quote", JSON.stringify({ price: out.textContent, items: summary, colour: state.col ? "Coloured frames" : "White frames" })); } catch (e) {}
    var w = $(".out a.wa"); if (w) w.href = "https://wa.me/" + (S.wa || "") + "?text=" + encodeURIComponent("Hi Bronte, my guide price is " + out.textContent + " for " + (summary.join(", ") || "my windows") + ". Can you book me a survey?");
    tagForms();
  };
  form.addEventListener("click", function (e) {
    var b = e.target.closest("button"); if (!b) return;
    if (b.dataset.step) { var k = b.dataset.k, d = +b.dataset.step; if (k === "bays") state.bays = Math.max(0, Math.min(5, state.bays + d)); else { var r = state.rows[+k.slice(1)]; r.n = Math.max(0, Math.min(30, r.n + d)); } }
    else if (b.dataset.sty) state.rows[+b.dataset.i].style = b.dataset.sty;
    else if (b.dataset.del) state.rows.splice(+b.dataset.del, 1);
    else if (b.dataset.add) state.rows.push({ size: "medium", style: "side", n: 1 });
    else if (b.dataset.reset) { state.rows = []; state.bays = 0; state.door = false; state.opts = {}; state.rear = "none"; state.col = false; }
    else if (b.dataset.g) { var g = b.dataset.g, v = b.dataset.v; if (g === "col") state.col = v === "1"; if (g === "door") state.door = v === "1"; if (g === "rear") state.rear = v; }
    else return;
    touched = true; draw(); track("price_calculator_used");
  });
  form.addEventListener("change", function (e) { var t = e.target; if (t.dataset.opt) state.opts[t.dataset.opt] = t.checked; else if (t.dataset.size) state.rows[+t.dataset.size].size = t.value; else return; touched = true; price(); });
  var mini = document.createElement("a"); mini.className = "mini"; mini.href = "#"; mini.innerHTML = '<span>Your guide price</span><b></b>';
  document.body.appendChild(mini);
  mini.addEventListener("click", function (e) { e.preventDefault(); $(".out").scrollIntoView({ behavior: "smooth", block: "start" }); });
  var panel = $(".panel", calc), outEl = $(".out", calc);
  if ("IntersectionObserver" in window) {
    var vis2 = { p: false, o: false }, upd = function () { mini.classList.toggle("on", vis2.p && !vis2.o); };
    new IntersectionObserver(function (es) { es.forEach(function (x) { vis2[x.target === panel ? "p" : "o"] = x.isIntersecting; }); upd(); }).observe(panel);
    new IntersectionObserver(function (es) { es.forEach(function (x) { vis2.o = x.isIntersecting; }); upd(); }).observe(outEl);
  }
  var _p = price; price = function () { _p(); $("b", mini).textContent = out.textContent; };
  draw();
}

/* attach the guide price / design to booking forms */
function saved(k) { try { return JSON.parse(sessionStorage.getItem(k) || "null"); } catch (e) { return null; } }
function tagForms() {
  var q = saved("br_quote"), d = saved("br_design");
  $$(".design-tag").forEach(function (t) {
    var bits = [];
    if (q && q.price && q.price !== "£0") bits.push("Your guide price: <b>" + esc(q.price) + "</b>" + (q.items && q.items.length ? " (" + esc(q.items.join(", ")) + ")" : ""));
    if (d) bits.push("Your visualiser design: " + esc(d.frame) + " frames, " + esc(d.door) + " front door");
    t.innerHTML = bits.join("<br>"); t.classList.toggle("on", !!bits.length);
  });
}
tagForms();

/* ---------- booking form ---------- */
$$("form.form").forEach(function (f) {
  var need = $$("[data-need],[name=email]", f);
  $$(".chips[data-name]", f).forEach(function (c) {
    c.addEventListener("click", function (e) { var b = e.target.closest(".chip"); if (!b) return; $$(".chip", c).forEach(function (x) { x.setAttribute("aria-pressed", x === b); }); $("input[name=" + c.dataset.name + "]", f).value = b.dataset.v; });
  });
  f.addEventListener("submit", function (e) {
    e.preventDefault();
    var ok = true;
    need.forEach(function (i) {
      var v = (i.value || "").trim(), bad = !v;
      if (i.name === "phone") bad = v.replace(/\D/g, "").length < 10;
      if (i.name === "name") bad = v.split(/\s+/).filter(Boolean).length < 2;
      if (i.name === "email") bad = !!v && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v);
      if (i.name === "postcode") bad = !/^[A-Za-z]{1,2}\d[A-Za-z\d]?\s*\d[A-Za-z]{2}$/.test(v);
      i.closest(".f").classList.toggle("bad", bad); if (bad) ok = false;
    });
    if (!ok) { var first = $(".f.bad input,.f.bad select", f); if (first) first.focus(); return; }
    var data = {}; new FormData(f).forEach(function (v, k) { data[k] = v; });
    data.quote = saved("br_quote"); data.design = saved("br_design");
    data.page = location.pathname; data.ref = document.referrer; data.utm = location.search;
    if (data.website) return; // honeypot
    var btn = $("button[type=submit]", f), was = btn.innerHTML; btn.disabled = true; btn.innerHTML = "Sending…";
    var fail = $(".fail", f); if (fail) fail.style.display = "none";
    if (!S.leadApi || S.preview) {
      setTimeout(function () { done(true); }, 500); return;
    }
    fetch(S.leadApi, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(data) })
      .then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (j) { if (!j || !(j.ok || j.id)) throw 0; done(false); })
      .catch(function () { btn.disabled = false; btn.innerHTML = was; if (fail) fail.style.display = "block"; });
    function done(preview) {
      track("generate_lead", { form: f.dataset.form || "survey" });
      if (!preview && S.ads && S.ads.awId && S.ads.leadLabel && window.gtag) window.gtag("event", "conversion", { send_to: S.ads.awId + "/" + S.ads.leadLabel });
      try { sessionStorage.setItem("br_sent", JSON.stringify({ name: data.name.split(" ")[0], preview: preview })); } catch (e) {}
      location.href = (S.root || "") + "thank-you.html";
    }
  });
});
var ty = $("[data-ty]");
if (ty) { var s = saved("br_sent"); if (s && s.name) ty.textContent = "Thank you, " + s.name + "."; if (s && s.preview) { var p = $(".prev"); if (p) p.hidden = false; } }

/* ---------- visualiser ---------- */
var vis = $("#vis");
if (vis) {
  var stage = $(".stage", vis), file = $("#visFile"), go = $("#visGo"), msg = $("#visMsg");
  var pick = { frame: "Anthracite Grey", door: "Anthracite Grey", style: "Keep my style" };
  var src = null;
  $$("[data-vf]", vis).forEach(function (b) { b.addEventListener("click", function () { $$("[data-vf]", vis).forEach(function (x) { x.setAttribute("aria-pressed", x === b); }); pick.frame = b.dataset.vf; $("#vfName").textContent = pick.frame; }); });
  $$("[data-vd]", vis).forEach(function (b) { b.addEventListener("click", function () { $$("[data-vd]", vis).forEach(function (x) { x.setAttribute("aria-pressed", x === b); }); pick.door = b.dataset.vd; $("#vdName").textContent = pick.door; }); });
  $$("[data-vs]", vis).forEach(function (b) { b.addEventListener("click", function () { $$("[data-vs]", vis).forEach(function (x) { x.setAttribute("aria-pressed", x === b); }); pick.style = b.dataset.vs; }); });
  var load = function (f) {
    if (!f || !/^image\//.test(f.type)) return;
    var img = new Image(), url = URL.createObjectURL(f);
    img.onload = function () {
      var max = 1536, sc = Math.min(1, max / Math.max(img.width, img.height)), c = document.createElement("canvas");
      c.width = Math.round(img.width * sc); c.height = Math.round(img.height * sc);
      c.getContext("2d").drawImage(img, 0, 0, c.width, c.height);
      src = c.toDataURL("image/jpeg", .88);
      stage.classList.add("has"); $$(".stage>img,.stage .ba", vis).forEach(function (x) { x.remove(); });
      var im = document.createElement("img"); im.src = src; im.alt = "Your house as it is now"; stage.prepend(im);
      go.disabled = false; msg.textContent = "Now choose your colours and press Show my house.";
      URL.revokeObjectURL(url);
    };
    img.src = url;
  };
  file.addEventListener("change", function () { load(file.files[0]); });
  stage.addEventListener("dragover", function (e) { e.preventDefault(); });
  stage.addEventListener("drop", function (e) { e.preventDefault(); load(e.dataTransfer.files[0]); });
  go.addEventListener("click", function () {
    if (!src) { file.click(); return; }
    stage.classList.add("working"); go.disabled = true; msg.textContent = "";
    fetch(S.visApi, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ image: src, frame: pick.frame, door: pick.door, style: pick.style }) })
      .then(function (r) { return r.json().then(function (j) { if (!r.ok) throw j; return j; }); })
      .then(function (j) {
        stage.classList.remove("working"); go.disabled = false;
        $$(".stage>img", vis).forEach(function (x) { x.remove(); });
        var ba = document.createElement("div"); ba.className = "ba";
        ba.innerHTML = '<img src="' + src + '" alt="Your house now"><div class="aft"><img src="' + j.image + '" alt="Your house with new windows and doors"></div><span class="bar"></span><span class="knob"><svg viewBox="0 0 24 24" fill="none" stroke="#212528" stroke-width="2"><path d="M9 6l-6 6 6 6M15 6l6 6-6 6"/></svg></span><span class="t l">Now</span><span class="t r">With new windows</span><input type="range" min="0" max="100" value="50" aria-label="Drag to compare">';
        stage.prepend(ba); bindBA(ba);
        try { sessionStorage.setItem("br_design", JSON.stringify(pick)); } catch (e) {}
        tagForms(); track("visualiser_used");
        msg.innerHTML = 'Drag the line to compare. Happy with it? <a href="#book">Book your free survey</a> and your design comes with you.';
      })
      .catch(function (e) { stage.classList.remove("working"); go.disabled = false; msg.textContent = (e && e.error) || "Sorry, that did not work. Try another photo, or send it to us on WhatsApp and we will do it for you."; });
  });
}

/* ---------- consent ---------- */
var cc = $(".cc");
function consent(v) { try { localStorage.setItem("br_cc", v); } catch (e) {} if (window.gtag) window.gtag("consent", "update", { ad_storage: v === "all" ? "granted" : "denied", ad_user_data: v === "all" ? "granted" : "denied", ad_personalization: v === "all" ? "granted" : "denied", analytics_storage: v === "all" ? "granted" : "denied" }); if (cc) cc.classList.remove("on"); }
var cur = null; try { cur = localStorage.getItem("br_cc"); } catch (e) {}
if (cc) { if (!cur) cc.classList.add("on"); else consent(cur); $$("[data-cc]").forEach(function (b) { b.addEventListener("click", function () { consent(b.dataset.cc); }); }); }
$$("[data-cc-open]").forEach(function (b) { b.addEventListener("click", function () { cc && cc.classList.add("on"); }); });
})();
