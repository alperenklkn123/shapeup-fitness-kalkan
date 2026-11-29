/* V32 — premium first impression: intro hand-off, living hero background, headline sheen, animated stats */
(function () {
  "use strict";

  var root = document.documentElement;
  var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  var T = {
    en: { rating: "Google rating", reviews: "Google reviews", days: "Days a week", hyrox: "HYROX zone", hyroxValue: "HYROX" },
    tr: { rating: "Google puanı", reviews: "Google yorumu", days: "Gün açık", hyrox: "Özel alan", hyroxValue: "HYROX" },
    de: { rating: "Google-Bewertung", reviews: "Google-Rezensionen", days: "Tage geöffnet", hyrox: "Eigene Zone", hyroxValue: "HYROX" },
    ru: { rating: "Рейтинг Google", reviews: "Отзывов в Google", days: "Дней в неделю", hyrox: "Отдельная зона", hyroxValue: "HYROX" }
  };
  function lang() {
    var c = (root.lang || "en").slice(0, 2).toLowerCase();
    return T[c] ? c : "en";
  }
  function t(k) { return (T[lang()] || T.en)[k]; }

  /* ---------- Intro hand-off: replay the hero entrance once the curtain lifts ---------- */
  var introOn = root.classList.contains("v32-intro");
  function afterIntro(fn, extra) {
    setTimeout(fn, (introOn ? 1250 : 0) + (extra || 0));
  }
  if (introOn) {
    setTimeout(function () {
      root.classList.remove("fx-intro");
      void root.offsetWidth;            /* restart the existing entrance animations */
      root.classList.add("fx-intro");
      setTimeout(function () { root.classList.remove("fx-intro"); }, 2600);
    }, 1180);
    setTimeout(function () {
      var s = document.getElementById("v32Splash");
      if (s && s.parentNode) s.parentNode.removeChild(s);
      root.classList.remove("v32-intro");
    }, 2000);
  }

  /* ---------- Headline sheen ---------- */
  function sheen() {
    if (reduceMotion) return;
    root.classList.remove("v32-sheen");
    void root.offsetWidth;
    root.classList.add("v32-sheen");
  }
  afterIntro(sheen, 650);
  if (!reduceMotion) setInterval(function () { if (!document.hidden && window.scrollY < 400) sheen(); }, 9000);

  /* ---------- Grain + living background in the hero ---------- */
  var hero = document.querySelector(".hero");
  if (hero) hero.insertBefore(Object.assign(document.createElement("div"), { className: "v32-grain" }), hero.firstChild);

  function heroPhotos(content) {
    var cats = (content && content.gallery && content.gallery.categories) || [];
    var wanted = ["hyrox-area", "free-weights-area", "treadmill-area"];
    var urls = [];
    wanted.forEach(function (id) {
      var c = cats.filter(function (x) { return x && x.id === id && x.active !== false; })[0];
      var p = c && (c.photos || []).filter(function (x) { return x && x.url; })[0];
      if (p) urls.push(p.url);
    });
    if (!urls.length) {
      cats.forEach(function (c) {
        if (urls.length >= 3 || !c || c.active === false || /restroom|toilet|wc/i.test(c.id || "")) return;
        var p = (c.photos || [])[0];
        if (p && p.url) urls.push(p.url);
      });
    }
    return urls;
  }
  function loadConfig() {
    var p = window.__SHAPE_CONFIG_PROMISE;
    if (!p) return Promise.resolve(null);
    return Promise.resolve(p).then(function (rows) { return Array.isArray(rows) && rows[0] && rows[0].content; }).catch(function () { return null; });
  }
  function startHeroShow(urls) {
    if (!hero || !urls.length || reduceMotion) return;
    var wrap = document.createElement("div");
    wrap.className = "v32-hero-bg";
    wrap.setAttribute("aria-hidden", "true");
    var layers = urls.map(function (u) {
      var d = document.createElement("div");
      d.setAttribute("data-src", u);
      wrap.appendChild(d);
      return d;
    });
    hero.insertBefore(wrap, hero.firstChild);

    function ensure(layer, cb) {
      if (layer.style.backgroundImage) return cb();
      var img = new Image();
      img.onload = function () { layer.style.backgroundImage = "url(\"" + layer.getAttribute("data-src") + "\")"; cb(); };
      img.onerror = function () { cb(true); };
      img.src = layer.getAttribute("data-src");
    }
    /* Cycle: base hero image → photo 1 → photo 2 → photo 3 → base … */
    var i = -1;
    function step() {
      if (document.hidden || window.scrollY > window.innerHeight) return;
      var nextIndex = i + 1 >= layers.length ? -1 : i + 1;
      layers.forEach(function (l) { l.classList.remove("is-on"); });
      if (nextIndex === -1) { i = -1; return; }
      ensure(layers[nextIndex], function (failed) {
        if (!failed) { void layers[nextIndex].offsetWidth; layers[nextIndex].classList.add("is-on"); }
        i = nextIndex;
      });
    }
    /* Preload the first photo quietly, then start after the hero has settled */
    ensure(layers[0], function () {});
    setInterval(step, 5200);
  }
  /* Hero photo slideshow turned off (V32.1): the admin-chosen hero image stays as the only background. */

  /* ---------- Animated stats strip ---------- */
  var STATS = [
    { key: "rating", value: 5.0, decimals: 1, suffix: "<i>★</i>" },
    { key: "reviews", value: 158, decimals: 0, suffix: "" },
    { key: "days", value: 6, decimals: 0, suffix: "" },
    { key: "hyrox", text: "hyroxValue" }
  ];
  var MAPS = "https://www.google.com/maps/search/?api=1&query=Shape+Training+Club+Kalkan";

  function fmt(v, d) {
    var s = v.toFixed(d);
    return lang() === "en" ? s : s.replace(".", ",");
  }
  function buildStats() {
    var anchor = document.querySelector(".hero-slider-meta");
    if (!anchor || document.querySelector(".v32-stats")) return;
    var box = document.createElement("a");
    box.className = "v32-stats";
    box.href = MAPS;
    box.target = "_blank";
    box.rel = "noopener";
    box.innerHTML = STATS.map(function (s) {
      return '<div class="v32-stat" data-key="' + s.key + '"><b>' + (s.text ? t(s.text) : '<em data-num>' + fmt(s.value, s.decimals) + "</em>" + s.suffix) + "</b><span>" + t(s.key) + "</span></div>";
    }).join("");
    anchor.parentNode.insertBefore(box, anchor.nextSibling);

    var done = false;
    function syncGoogle() {
      var g = window.SHAPE_GOOGLE;
      if (!g) return;
      STATS[0].value = Number(g.rating) || STATS[0].value;
      STATS[1].value = Number(g.count) || STATS[1].value;
    }
    document.addEventListener("shape:google", function () {
      syncGoogle();
      if (!done) return;
      box.querySelectorAll(".v32-stat").forEach(function (node) {
        var s = STATS.filter(function (x) { return x.key === node.getAttribute("data-key"); })[0];
        var em = node.querySelector("[data-num]");
        if (s && em && !s.text) em.textContent = fmt(s.value, s.decimals);
      });
    });
    function count() {
      syncGoogle();
      if (done) return;
      done = true;
      box.querySelectorAll(".v32-stat").forEach(function (node) {
        var s = STATS.filter(function (x) { return x.key === node.getAttribute("data-key"); })[0];
        var em = node.querySelector("[data-num]");
        if (!s || !em) return;
        if (reduceMotion) { em.textContent = fmt(s.value, s.decimals); return; }
        var start = performance.now(), dur = 1400;
        (function frame(now) {
          var p = Math.min(1, (now - start) / dur);
          var eased = 1 - Math.pow(1 - p, 3);
          em.textContent = fmt(s.value * eased, s.decimals);
          if (p < 1) requestAnimationFrame(frame);
        })(start);
      });
    }
    afterIntro(function () {
      if ("IntersectionObserver" in window) {
        var io = new IntersectionObserver(function (e) { if (e[0].isIntersecting) { count(); io.disconnect(); } }, { threshold: 0.5 });
        io.observe(box);
      } else count();
    }, 500);

    new MutationObserver(function () {
      box.querySelectorAll(".v32-stat").forEach(function (node) {
        var s = STATS.filter(function (x) { return x.key === node.getAttribute("data-key"); })[0];
        node.querySelector("span").textContent = t(s.key);
        if (s.text) node.querySelector("b").textContent = t(s.text);
        else if (done) node.querySelector("[data-num]").textContent = fmt(s.value, s.decimals);
      });
    }).observe(root, { attributes: true, attributeFilter: ["lang"] });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", buildStats);
  else buildStats();
})();
