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
    var slow = num(getComputedStyle(doc).getPropertyValue("--m-slow"), 1);
    var t0 = performance.now(), dur = num(el.dataset.duration, 1.6) * 1000 * slow;
    (function tick(t) {
      var p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3);
      el.textContent = fmt(+(to * e).toFixed(dec));
      if (p < 1) requestAnimationFrame(tick);
    })(t0);
  }
  $$("[data-count]").forEach(function (el) { if (!el.textContent.trim()) el.textContent = (el.dataset.prefix || "") + "0" + (el.dataset.suffix || ""); });

  /* ---------- in view: reveal, split, sweep, draw, count ---------- */
  var watched = "[data-reveal],[data-split],[data-sweep],[data-draw],[data-count],[data-mark],[data-in]";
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

  var ARROW_L = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6l-6 6 6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  var ARROW_R = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  function dots(n, label, onPick) {
    var d = document.createElement("div"); d.className = "m-dots";
    for (var i = 0; i < n; i++) (function (i) {
      var b = document.createElement("button"); b.type = "button"; b.setAttribute("aria-label", label + " " + (i + 1));
      b.addEventListener("click", function () { onPick(i); }); d.appendChild(b);
    })(i);
    return d;
  }
  function setDot(d, i) { Array.prototype.forEach.call(d.children, function (b, j) { b.setAttribute("aria-current", j === i); }); }

  /* ---------- M27 rotating words: <span data-words="buy|sell|invest" data-interval="2.4">buy</span> ---------- */
  $$("[data-words]").forEach(function (el) {
    var words = el.dataset.words.split("|").map(function (w) { return w.trim(); }).filter(Boolean);
    if (words.length < 2 || el.dataset.wordsDone) return; el.dataset.wordsDone = "1";
    el.classList.add("m-words"); el.setAttribute("aria-label", words.join(", "));
    el.innerHTML = words.map(function (w, i) { return '<span aria-hidden="true"' + (i ? ' class="m-next"' : "") + ">" + w.replace(/[&<>]/g, "") + "</span>"; }).join("");
    if (reduce) return;
    var spans = el.children, cur = 0;
    setInterval(function () {
      if (document.hidden) return;
      var nx = (cur + 1) % spans.length;
      spans[cur].className = "m-out"; spans[nx].className = "";
      var old = cur; setTimeout(function () { spans[old].className = "m-next"; }, 750 * num(getComputedStyle(doc).getPropertyValue("--m-slow"), 1));
      cur = nx;
    }, num(el.dataset.interval, 2.4) * 1000);
  });

  /* ---------- M29 image slider: <div data-slider data-autoplay="5"> one child per slide </div> ---------- */
  $$("[data-slider]").forEach(function (el) {
    if (el.dataset.sliderDone) return; el.dataset.sliderDone = "1";
    el.classList.add("m-slider"); el.setAttribute("role", "region"); el.setAttribute("aria-roledescription", "carousel");
    if (!el.getAttribute("aria-label")) el.setAttribute("aria-label", "Slides");
    var track = document.createElement("div"); track.className = "m-slides"; track.tabIndex = 0;
    while (el.firstChild) track.appendChild(el.firstChild);
    var slides = Array.prototype.filter.call(track.children, function (c) { return c.nodeType === 1; });
    el.appendChild(track);
    var arrows = document.createElement("div"); arrows.className = "m-arrows";
    arrows.innerHTML = '<button type="button" aria-label="Previous slide">' + ARROW_L + '</button><button type="button" aria-label="Next slide">' + ARROW_R + "</button>";
    el.appendChild(arrows);
    var go = function (i) { i = (i + slides.length) % slides.length; track.scrollTo({ left: i * track.clientWidth, behavior: reduce ? "auto" : "smooth" }); };
    var d = dots(slides.length, "Go to slide", go); el.appendChild(d);
    var at = function () { return Math.round(track.scrollLeft / Math.max(1, track.clientWidth)); };
    track.addEventListener("scroll", function () { setDot(d, at()); }, { passive: true });
    arrows.children[0].addEventListener("click", function () { go(at() - 1); });
    arrows.children[1].addEventListener("click", function () { go(at() + 1); });
    track.addEventListener("keydown", function (e) { if (e.key === "ArrowRight") { e.preventDefault(); go(at() + 1); } if (e.key === "ArrowLeft") { e.preventDefault(); go(at() - 1); } });
    setDot(d, 0);
    var auto = num(el.dataset.autoplay, 0), paused = false;
    if (auto && !reduce) {
      el.addEventListener("mouseenter", function () { paused = true; }); el.addEventListener("mouseleave", function () { paused = false; });
      el.addEventListener("focusin", function () { paused = true; }); el.addEventListener("focusout", function () { paused = false; });
      setInterval(function () { if (!paused && !document.hidden) go(at() + 1); }, auto * 1000);
    }
  });

  /* ---------- M30 before / after: <div data-compare> before image, after image </div> ---------- */
  $$("[data-compare]").forEach(function (el) {
    if (el.dataset.compareDone) return; el.dataset.compareDone = "1";
    el.classList.add("m-compare");
    var h = document.createElement("span"); h.className = "m-handle"; el.appendChild(h);
    var l = document.createElement("span"); l.className = "m-tag l"; l.textContent = el.dataset.before || "Before"; el.appendChild(l);
    var r = document.createElement("span"); r.className = "m-tag r"; r.textContent = el.dataset.after || "After"; el.appendChild(r);
    var input = document.createElement("input"); input.type = "range"; input.min = 0; input.max = 100; input.value = 50;
    input.setAttribute("aria-label", "Drag to compare before and after");
    input.addEventListener("input", function () { el.style.setProperty("--pos", input.value + "%"); });
    el.appendChild(input);
  });

  /* ---------- M31 quote rotator: <div data-rotate data-interval="6"> one child per quote </div> ---------- */
  $$("[data-rotate]").forEach(function (el) {
    if (el.dataset.rotateDone) return; el.dataset.rotateDone = "1";
    el.classList.add("m-rotate");
    var items = Array.prototype.filter.call(el.children, function (c) { return c.nodeType === 1; }), cur = 0, paused = false;
    var show1 = function (i) { cur = (i + items.length) % items.length; items.forEach(function (x, j) { x.classList.toggle("m-on", j === cur); x.setAttribute("aria-hidden", j !== cur); }); setDot(d, cur); };
    var d = dots(items.length, "Show quote", show1); el.appendChild(d);
    show1(0);
    el.addEventListener("mouseenter", function () { paused = true; }); el.addEventListener("mouseleave", function () { paused = false; });
    el.addEventListener("focusin", function () { paused = true; }); el.addEventListener("focusout", function () { paused = false; });
    if (!reduce) setInterval(function () { if (!paused && !document.hidden) show1(cur + 1); }, num(el.dataset.interval, 6) * 1000);
  });

  /* ---------- M33 stacking cards and M36 orbit: number the children ---------- */
  $$("[data-stack]").forEach(function (el) { Array.prototype.forEach.call(el.children, function (c, i) { c.style.setProperty("--i", i); }); });
  $$(".m-orbit").forEach(function (el) {
    var sats = el.querySelectorAll(":scope > .m-sat");
    Array.prototype.forEach.call(sats, function (c, i) { c.style.setProperty("--i", i); });
    el.style.setProperty("--n", sats.length || 1);
  });

  /* ---------- M34 words light up as you scroll: <p data-scrub>…</p> ---------- */
  var scrubWords = [];
  $$("[data-scrub]").forEach(function (p) {
    if (p.dataset.scrubDone) return; p.dataset.scrubDone = "1";
    var label = p.textContent.replace(/\s+/g, " ").trim(), out = [];
    Array.prototype.forEach.call(p.childNodes, function (n) {
      if (n.nodeType !== 3) { if (n.outerHTML) out.push('<span class="m-sw" aria-hidden="true">' + n.outerHTML + "</span>"); return; }
      n.textContent.split(/(\s+)/).forEach(function (t) { if (!t) return; out.push(/^\s+$/.test(t) ? " " : '<span class="m-sw" aria-hidden="true">' + t.replace(/[&<>]/g, "") + "</span>"); });
    });
    p.setAttribute("aria-label", label); p.innerHTML = out.join("");
    scrubWords.push({ el: p, words: $$(".m-sw", p) });
  });
  function scrub() {
    var vh = window.innerHeight;
    scrubWords.forEach(function (s) {
      var r = s.el.getBoundingClientRect(), start = vh * 0.85, end = vh * 0.35;
      var prog = Math.max(0, Math.min(1, (start - r.top) / ((start - end) + r.height * 0.4)));
      var lit = Math.round(prog * s.words.length);
      s.words.forEach(function (w, i) { w.classList.toggle("lit", i < lit); });
    });
  }
  if (scrubWords.length) {
    if (reduce) scrubWords.forEach(function (s) { s.words.forEach(function (w) { w.classList.add("lit"); }); });
    else { window.addEventListener("scroll", function () { requestAnimationFrame(scrub); }, { passive: true }); scrub(); }
  }

  /* ---------- replay: Motion.replay(element) plays an element's effect again (used by the motion menu) ---------- */
  window.Motion = {
    replay: function (el) {
      var all = [el].concat($$(watched, el));
      // jump straight back to the start (no reverse animation), then play forward again
      all.forEach(function (x) { x.classList.add("m-reset"); x.classList.remove("is-in");
        if (x.hasAttribute("data-count")) { delete x.dataset.counted; x.textContent = (x.dataset.prefix || "") + "0" + (x.dataset.suffix || ""); } });
      void el.offsetWidth;
      all.forEach(function (x) { x.classList.remove("m-reset"); });
      setTimeout(function () { all.forEach(function (x) { if (x.matches(watched)) show(x); }); }, 120);
    }
  };

  /* ---------- year: <span data-year></span> shows the current year ---------- */
  $$("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
