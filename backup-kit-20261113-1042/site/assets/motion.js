/* Website Made Easy: motion library. No other files or downloads needed.
   Add to any page, just before </body>:   <script src="library/motion/motion.js"></script>
   Then switch effects on with data- attributes. The full list with examples is in library/motion/README.md.
   Visitors who turn on "reduce motion" on their device see everything still and fully visible. */
(function () {
  "use strict";
  var doc = document.documentElement;
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var finePointer = window.matchMedia && matchMedia("(hover: hover) and (pointer: fine)").matches;
  doc.classList.add("js");
  if (reduce) doc.classList.add("reduce-motion");

  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  function num(v, d) { var n = parseFloat(v); return isNaN(n) ? d : n; }

  /* ---------- split: letters or words rise one by one (data-split or data-split="words") ---------- */
  $$("[data-split]").forEach(function (el) {
    if (el.dataset.splitDone) return;
    el.dataset.splitDone = "1";
    var byWord = el.dataset.split === "words", i = 0, label = el.textContent.replace(/\s+/g, " ").trim();
    var html = [];
    Array.prototype.forEach.call(el.childNodes, function (n) {
      // an element inside (a coloured word, a link) rises as one piece with the words around it
      if (n.nodeType !== 3) { if (n.outerHTML) html.push('<span class="m-w"><span style="--i:' + (i++) + '">' + n.outerHTML + "</span></span>"); return; }
      n.textContent.split(/(\s+)/).forEach(function (w) {
        if (!w) return;
        if (/^\s+$/.test(w)) { html.push(" "); return; }
        var safe = function (t) { return t.replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
        if (byWord) { html.push('<span class="m-w"><span style="--i:' + (i++) + '">' + safe(w) + "</span></span>"); return; }
        html.push('<span class="m-w">' + w.split("").map(function (ch) { return '<span style="--i:' + (i++) + '">' + safe(ch) + "</span>"; }).join("") + "</span>");
      });
    });
    el.setAttribute("aria-label", label);
    el.innerHTML = html.join("");
    $$(".m-w", el).forEach(function (w) { w.setAttribute("aria-hidden", "true"); });
  });

  /* ---------- stagger: children of [data-stagger] reveal one after another ---------- */
  $$("[data-stagger]").forEach(function (box) {
    var step = num(box.dataset.stagger, 0.08);
    Array.prototype.forEach.call(box.children, function (c, i) {
      if (!c.hasAttribute("data-reveal")) c.setAttribute("data-reveal", box.dataset.revealType || "up");
      c.style.setProperty("--d", (i * step).toFixed(2) + "s");
    });
  });

  /* ---------- count: numbers count up (data-count="250" data-prefix="$" data-suffix="+") ---------- */
  function runCount(el) {
    if (el.dataset.counted) return; el.dataset.counted = "1";
    var to = num(el.dataset.count, 0), dec = (String(el.dataset.count).split(".")[1] || "").length;
    var pre = el.dataset.prefix || "", suf = el.dataset.suffix || "";
    var fmt = function (v) { return pre + v.toLocaleString("en-US", { minimumFractionDigits: dec, maximumFractionDigits: dec }) + suf; };
    if (reduce) { el.textContent = fmt(to); return; }
    var t0 = performance.now(), dur = num(el.dataset.duration, 1.6) * 1000;
    (function tick(t) {
      var p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3);
      el.textContent = fmt(+(to * e).toFixed(dec));
      if (p < 1) requestAnimationFrame(tick);
    })(t0);
  }
  $$("[data-count]").forEach(function (el) { if (!el.textContent.trim()) el.textContent = (el.dataset.prefix || "") + "0" + (el.dataset.suffix || ""); });

  /* ---------- in view: reveal, split, sweep, draw, count ---------- */
  var watched = "[data-reveal],[data-split],[data-sweep],[data-draw],[data-count],[data-in]";
  function show(el) { el.classList.add("is-in"); if (el.hasAttribute("data-count")) runCount(el); }
  if (reduce || !("IntersectionObserver" in window)) {
    $$(watched).forEach(show);
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { show(e.target); io.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -10% 0px", threshold: 0.12 });
    $$(watched).forEach(function (el) { io.observe(el); });
  }
  // draw: SVG lines draw themselves. Measure each path once.
  $$("[data-draw] path, [data-draw] line, [data-draw] polyline, [data-draw] circle, [data-draw] rect").forEach(function (p) {
    try { var L = Math.ceil(p.getTotalLength()); p.style.setProperty("--len", L); } catch (e) {}
  });

  /* ---------- marquee: a row that scrolls forever (data-marquee, data-speed seconds) ---------- */
  $$("[data-marquee]").forEach(function (el) {
    if (el.dataset.mqDone) return; el.dataset.mqDone = "1";
    var track = document.createElement("div"); track.className = "m-track";
    while (el.firstChild) track.appendChild(el.firstChild);
    var copy = track.cloneNode(true); copy.setAttribute("aria-hidden", "true");
    $$("a,button", copy).forEach(function (x) { x.tabIndex = -1; });
    var row = document.createElement("div"); row.className = "m-row";
    row.style.setProperty("--speed", num(el.dataset.speed, 30) + "s");
    if (el.dataset.marquee === "reverse") row.classList.add("m-rev");
    row.appendChild(track); row.appendChild(copy); el.appendChild(row);
  });

  /* ---------- scroll effects: parallax, progress bar, header (one frame per scroll) ---------- */
  var par = reduce ? [] : $$("[data-parallax]");
  var bars = $$("[data-progress]");
  var header = document.querySelector("[data-header]");
  var lastY = window.scrollY, ticking = false;
  function onScroll() {
    ticking = false;
    var y = window.scrollY, vh = window.innerHeight, max = doc.scrollHeight - vh;
    bars.forEach(function (b) { b.style.transform = "scaleX(" + (max > 0 ? Math.min(1, y / max) : 0) + ")"; });
    par.forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (r.bottom < -200 || r.top > vh + 200) return;
      var mid = r.top + r.height / 2 - vh / 2;
      el.style.transform = "translate3d(0," + (mid * -num(el.dataset.parallax, 0.15)).toFixed(1) + "px,0)";
    });
    if (header) {
      header.classList.toggle("is-scrolled", y > 24);
      if (header.dataset.header === "hide") header.classList.toggle("is-hidden", y > lastY && y > 300 && !doc.classList.contains("menu-open"));
    }
    lastY = y;
  }
  window.addEventListener("scroll", function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  window.addEventListener("resize", onScroll);
  onScroll();

  /* ---------- tilt: cards lean toward the mouse (data-tilt). Mouse only, never on phones ---------- */
  if (finePointer && !reduce) {
    $$("[data-tilt]").forEach(function (c) {
      var amt = num(c.dataset.tilt, 6);
      c.addEventListener("mousemove", function (e) {
        var r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
        c.style.transform = "perspective(900px) rotateX(" + (-y * amt * 0.8).toFixed(2) + "deg) rotateY(" + (x * amt).toFixed(2) + "deg) translateY(-4px)";
        c.style.setProperty("--mx", ((x + 0.5) * 100).toFixed(1) + "%"); c.style.setProperty("--my", ((y + 0.5) * 100).toFixed(1) + "%");
      });
      c.addEventListener("mouseleave", function () { c.style.transform = ""; });
    });
    /* magnetic: buttons lean toward the cursor (data-magnetic) */
    $$("[data-magnetic]").forEach(function (b) {
      var pull = num(b.dataset.magnetic, 0.25);
      b.addEventListener("mousemove", function (e) {
        var r = b.getBoundingClientRect();
        b.style.transform = "translate(" + ((e.clientX - r.left - r.width / 2) * pull).toFixed(1) + "px," + ((e.clientY - r.top - r.height / 2) * pull).toFixed(1) + "px)";
      });
      b.addEventListener("mouseleave", function () { b.style.transform = ""; });
    });
  }

  /* ---------- menu: phone menu open/close (data-menu-toggle on the button, data-menu on the panel) ---------- */
  var tog = document.querySelector("[data-menu-toggle]"), panel = document.querySelector("[data-menu]");
  if (tog && panel) {
    var setMenu = function (open) {
      doc.classList.toggle("menu-open", open);
      tog.setAttribute("aria-expanded", open);
      panel.toggleAttribute("inert", !open);
    };
    setMenu(false);
    tog.addEventListener("click", function () { setMenu(!doc.classList.contains("menu-open")); });
    panel.addEventListener("click", function (e) { if (e.target.closest("a")) setMenu(false); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") setMenu(false); });
  }

  /* ---------- year: <span data-year></span> shows the current year ---------- */
  $$("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
