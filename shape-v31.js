/* V31 — Google rating badge, photo slider, reviews slider, swipe price rows, compact mobile header, clearer icons */
(function () {
  "use strict";

  var T = {
    en: {
      ratingCount: "{n} Google reviews",
      photosKicker: "📸 TOUR THE CLUB",
      photosTitle: "Where you'll train.",
      photosIntro: "HYROX area, free weights, cardio and more in central Kalkan.",
      photosMore: "See the full gallery",
      reviewsKicker: "💬 WHAT MEMBERS SAY",
      reviewsTitleA: "Rated {r}",
      reviewsTitleB: "on Google.",
      reviewsIntro: "A few of our {n} Google reviews, in the members' own words.",
      reviewsAll: "Read all reviews",
      reviewsWrite: "Write a review",
      swipe: "Swipe to see more →",
      prev: "Previous",
      next: "Next",
      slide: "Slide"
    },
    tr: {
      ratingCount: "{n} Google yorumu",
      photosKicker: "📸 SALONU GEZ",
      photosTitle: "Antrenman yapacağın yer.",
      photosIntro: "Kalkan merkezde HYROX alanı, serbest ağırlıklar, kardiyo ve daha fazlası.",
      photosMore: "Tüm galeriyi gör",
      reviewsKicker: "💬 ÜYELERİMİZ NE DİYOR",
      reviewsTitleA: "Google'da",
      reviewsTitleB: "{r} puan.",
      reviewsIntro: "{n} Google yorumumuzdan birkaçı, üyelerimizin kendi sözleriyle.",
      reviewsAll: "Tüm yorumları oku",
      reviewsWrite: "Yorum yaz",
      swipe: "Diğerleri için kaydır →",
      prev: "Önceki",
      next: "Sonraki",
      slide: "Slayt"
    },
    de: {
      ratingCount: "{n} Google-Bewertungen",
      photosKicker: "📸 CLUB-RUNDGANG",
      photosTitle: "Hier trainierst du.",
      photosIntro: "HYROX-Bereich, freie Gewichte, Cardio und mehr im Zentrum von Kalkan.",
      photosMore: "Ganze Galerie ansehen",
      reviewsKicker: "💬 DAS SAGEN MITGLIEDER",
      reviewsTitleA: "{r} Sterne",
      reviewsTitleB: "bei Google.",
      reviewsIntro: "Einige unserer {n} Google-Bewertungen, in den Worten unserer Mitglieder.",
      reviewsAll: "Alle Bewertungen lesen",
      reviewsWrite: "Bewertung schreiben",
      swipe: "Wischen für mehr →",
      prev: "Zurück",
      next: "Weiter",
      slide: "Folie"
    },
    ru: {
      ratingCount: "{n} отзывов в Google",
      photosKicker: "📸 ЗАГЛЯНИТЕ В КЛУБ",
      photosTitle: "Здесь вы тренируетесь.",
      photosIntro: "Зона HYROX, свободные веса, кардио и многое другое в центре Калкана.",
      photosMore: "Смотреть всю галерею",
      reviewsKicker: "💬 ОТЗЫВЫ УЧАСТНИКОВ",
      reviewsTitleA: "Оценка {r}",
      reviewsTitleB: "в Google.",
      reviewsIntro: "Несколько из {n} отзывов в Google — словами наших гостей.",
      reviewsAll: "Читать все отзывы",
      reviewsWrite: "Оставить отзыв",
      swipe: "Листайте дальше →",
      prev: "Назад",
      next: "Вперёд",
      slide: "Слайд"
    }
  };

  /* Real Google reviews (shortened excerpts, original wording). */
  var REVIEWS = [
    { name: "Nick C.", text: "Perfect gym in Kalkan. … The equipment is excellent and very well-maintained, the space is spotlessly clean, and both the staff and the owner are super welcoming and helpful." },
    { name: "Sahra S.", text: "I love this gym! It’s spacious, bright and really clean, with Kalkan’s only dedicated HYROX area. The group training sessions are so much fun." },
    { name: "Redmond", text: "A new gym in Kalkan with top of the range equipment, fully air conditioned. Very welcoming team." },
    { name: "Ben S.", text: "Great gym in Kalkan! … Definitely recommend if you're visiting Kalkan and want to keep training while you're away." },
    { name: "Polina V.", text: "This is a very good gym! It has enough equipment and gear to do a full workout, the staff are nice, and the atmosphere is great!" },
    { name: "John W.", text: "Fantastic gym, great people." }
  ];

  /* Icons the admin panel stores as abstract symbols → clearer emoji (display only). */
  var MENU_ICONS = { "◆": "🥤", "ϟ": "⚡", "•": "🍽️" };

  var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var MAPS_REVIEWS = "https://www.google.com/maps/search/?api=1&query=Shape+Training+Club+Kalkan";
  var WRITE_REVIEW = "https://search.google.com/local/writereview?placeid=ChIJw_Y6vGAtwBQROEuRz0soR_8";

  function lang() {
    var code = (document.documentElement.lang || "en").slice(0, 2).toLowerCase();
    return T[code] ? code : "en";
  }
  function t(key) { return (T[lang()] || T.en)[key] || T.en[key] || ""; }
  function el(tag, attrs, html) {
    var node = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) { node.setAttribute(k, attrs[k]); });
    if (html != null) node.innerHTML = html;
    return node;
  }
  function esc(value) {
    return String(value == null ? "" : value).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  /* Live Google numbers (defaults until the Google data arrives) */
  var GOOGLE = window.SHAPE_GOOGLE = window.SHAPE_GOOGLE || { rating: 5.0, count: 158, live: false };
  function fill(text) {
    var r = Number(GOOGLE.rating || 5).toFixed(1);
    if (lang() !== "en") r = r.replace(".", ",");
    return String(text).replace("{n}", String(GOOGLE.count)).replace("{r}", r);
  }
  function translateStatic(root) {
    (root || document).querySelectorAll("[data-v31]").forEach(function (node) {
      node.textContent = fill(t(node.getAttribute("data-v31")));
    });
    (root || document).querySelectorAll("[data-v31-label]").forEach(function (node) {
      node.setAttribute("aria-label", t(node.getAttribute("data-v31-label")));
    });
  }

  /* ---------- Generic slider: swipe, arrows, dots, gentle autoplay ---------- */
  function makeSlider(track, opts) {
    opts = opts || {};
    var dots = opts.dots, prev = opts.prev, next = opts.next;
    var timer = null, pausedUntil = 0, visible = false;

    function items() { return Array.prototype.slice.call(track.children); }
    function current() {
      var list = items(), left = track.scrollLeft, best = 0, bestDist = Infinity;
      if (!list.length) return 0;
      if (atEnd()) return list.length - 1;
      var base = list[0].offsetLeft;
      list.forEach(function (item, i) {
        var d = Math.abs(item.offsetLeft - base - left);
        if (d < bestDist) { bestDist = d; best = i; }
      });
      return best;
    }
    function atEnd() { return track.scrollLeft + track.clientWidth >= track.scrollWidth - 8; }
    function go(i) {
      var list = items();
      if (!list.length) return;
      i = Math.max(0, Math.min(list.length - 1, i));
      var base = list[0].offsetLeft;
      track.scrollTo({ left: list[i].offsetLeft - base, behavior: reduceMotion ? "auto" : "smooth" });
    }
    function buildDots() {
      if (!dots) return;
      dots.innerHTML = "";
      items().forEach(function (_, i) {
        var b = el("button", { type: "button", "aria-label": t("slide") + " " + (i + 1) });
        b.addEventListener("click", function () { pause(); go(i); });
        dots.appendChild(b);
      });
      sync();
    }
    function sync() {
      var i = current();
      if (dots) Array.prototype.forEach.call(dots.children, function (b, k) {
        b.classList.toggle("is-active", k === i);
        b.setAttribute("aria-current", k === i ? "true" : "false");
      });
      if (prev) prev.disabled = track.scrollLeft <= 4;
      if (next) next.disabled = atEnd();
    }
    function pause() { pausedUntil = Date.now() + 7000; }
    function tick() {
      if (!visible || document.hidden || Date.now() < pausedUntil) return;
      if (atEnd()) go(0); else go(current() + 1);
    }

    var raf = null;
    track.addEventListener("scroll", function () {
      if (raf) cancelAnimationFrame(raf);
      raf = requestAnimationFrame(sync);
    }, { passive: true });
    ["pointerdown", "touchstart", "wheel", "focusin", "mouseenter"].forEach(function (ev) {
      track.addEventListener(ev, pause, { passive: true });
    });
    if (prev) prev.addEventListener("click", function () { pause(); go(current() - 1); });
    if (next) next.addEventListener("click", function () { pause(); go(current() + 1); });

    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (entries) {
        visible = entries[0] && entries[0].isIntersecting;
      }, { threshold: 0.35 }).observe(track);
    } else { visible = true; }

    if (opts.auto && !reduceMotion) timer = setInterval(tick, opts.auto);
    buildDots();
    window.addEventListener("resize", sync);
    return { rebuild: buildDots, sync: sync, stop: function () { clearInterval(timer); } };
  }

  /* ---------- Icons in the page ---------- */
  function fixMenuIcons() {
    document.querySelectorAll("#menus .menu-icon").forEach(function (node) {
      var v = (node.textContent || "").trim();
      if (MENU_ICONS[v]) node.textContent = MENU_ICONS[v];
    });
  }

  /* ---------- Google rating badge in the hero ---------- */
  function addRatingBadge() {
    var slider = document.getElementById("shapeHeroSlider");
    if (!slider || document.querySelector(".v31-rating")) return;
    var badge = el("a", { class: "v31-rating", href: MAPS_REVIEWS, target: "_blank", rel: "noopener" },
      '<span class="v31-rating-stars" aria-hidden="true">★★★★★</span>' +
      '<span class="v31-rating-score">5,0</span>' +
      '<span class="v31-rating-count" data-v31="ratingCount"></span>');
    slider.parentNode.insertBefore(badge, slider);
    translateStatic(badge);
  }

  /* ---------- Photo slider (photos come from the admin panel's gallery) ---------- */
  function loadConfig() {
    if (window.__SHAPE_CONFIG_PROMISE) {
      return Promise.resolve(window.__SHAPE_CONFIG_PROMISE).then(function (rows) {
        return Array.isArray(rows) && rows[0] && rows[0].content;
      }).catch(function () { return null; });
    }
    var cfg = window.SHAPE_SUPABASE;
    if (!cfg || !cfg.url || !cfg.publishableKey) return Promise.resolve(null);
    return fetch(String(cfg.url).replace(/\/$/, "") + "/rest/v1/site_config?id=eq.1&select=content", {
      headers: { apikey: cfg.publishableKey, Authorization: "Bearer " + cfg.publishableKey, Accept: "application/json" }
    }).then(function (r) { return r.ok ? r.json() : null; })
      .then(function (rows) { return Array.isArray(rows) && rows[0] && rows[0].content; })
      .catch(function () { return null; });
  }

  var photoCategories = [];
  function categoryName(cat) {
    var names = cat.names || {};
    return names[lang()] || names.en || "";
  }
  function pickPhotos(content) {
    var defaults = (window.SHAPE_DEFAULTS && window.SHAPE_DEFAULTS.gallery && window.SHAPE_DEFAULTS.gallery.categories) || [];
    var cats = ((content && content.gallery && content.gallery.categories) || defaults)
      .filter(function (c) { return c && c.active !== false && !/restroom|toilet|wc/i.test(c.id || "") && (c.photos || []).length; });
    photoCategories = cats;
    /* Round-robin so neighbouring slides show different areas */
    var out = [], round = 0, added = true;
    while (added && out.length < 14) {
      added = false;
      cats.forEach(function (c) {
        var p = (c.photos || []).filter(function (x) { return x && x.url; })[round];
        if (p && out.length < 14) { out.push({ cat: c, photo: p }); added = true; }
      });
      round++;
    }
    return out;
  }

  var photoSection = null;
  function renderPhotoCaptions() {
    if (!photoSection) return;
    photoSection.querySelectorAll("figure[data-cat]").forEach(function (fig) {
      var cat = photoCategories.filter(function (c) { return c.id === fig.getAttribute("data-cat"); })[0];
      var name = cat ? categoryName(cat) : "";
      var cap = fig.querySelector("figcaption");
      if (cap) cap.textContent = name;
      var img = fig.querySelector("img");
      if (img) img.alt = name ? "Shape Training Club Kalkan – " + name : "Shape Training Club Kalkan";
    });
  }
  function buildPhotoSlider(content) {
    var items = pickPhotos(content);
    var membership = document.getElementById("membership");
    if (!items.length || !membership || document.getElementById("club-photos")) return;
    photoSection = el("section", { class: "content v31-photos", id: "club-photos" });
    photoSection.innerHTML =
      '<div class="shell">' +
        '<div class="heading"><p class="kicker" data-v31="photosKicker"></p><h2 data-v31="photosTitle"></h2><p class="intro" data-v31="photosIntro"></p></div>' +
        '<div class="v31-slider">' +
          '<div class="v31-track" tabindex="0" data-v31-label="photosTitle">' +
            items.map(function (it, i) {
              return '<figure class="v31-photo" data-cat="' + esc(it.cat.id) + '"><img src="' + esc(it.photo.url) + '" loading="' + (i < 2 ? "eager" : "lazy") + '" decoding="async" alt=""><figcaption></figcaption></figure>';
            }).join("") +
          '</div>' +
          '<div class="v31-controls"><a class="v31-more" href="gallery.html"><span data-v31="photosMore"></span> →</a>' +
          '<div class="v31-arrows"><button type="button" class="v31-prev" data-v31-label="prev">←</button><button type="button" class="v31-next" data-v31-label="next">→</button></div></div>' +
          '<div class="v31-dots" style="margin-top:12px"></div>' +
        '</div>' +
      '</div>';
    membership.parentNode.insertBefore(photoSection, membership);
    translateStatic(photoSection);
    renderPhotoCaptions();
    makeSlider(photoSection.querySelector(".v31-track"), {
      auto: 3800,
      dots: photoSection.querySelector(".v31-dots"),
      prev: photoSection.querySelector(".v31-prev"),
      next: photoSection.querySelector(".v31-next")
    });
  }

  /* ---------- Reviews slider ---------- */
  var reviewsSlider = null;
  function reviewCard(r) {
    var stars = Math.max(1, Math.min(5, Math.round(r.rating || 5)));
    var name = r.authorUri
      ? '<a href="' + esc(r.authorUri) + '" target="_blank" rel="noopener nofollow" style="color:inherit;text-decoration:none"><b>' + esc(r.name) + '</b></a>'
      : '<b>' + esc(r.name) + '</b>';
    var meta = r.relative ? esc(r.relative) + ' · Google' : 'Google';
    return '<figure class="v31-review"><div class="v31-review-stars" aria-label="' + stars + '/5">' + "★★★★★".slice(0, stars) + '</div>' +
      '<blockquote' + (r.lang ? ' lang="' + esc(r.lang) + '"' : '') + '>' + esc(r.text) + '</blockquote>' +
      '<figcaption><span class="v31-avatar" aria-hidden="true">' + esc(r.name.charAt(0)) + '</span><span>' + name + '<br>' + meta + '</span></figcaption></figure>';
  }

  /* ---------- Live Google reviews via the site's Supabase function ---------- */
  var LIVE_KEY = "shape-google-reviews-v1";
  function loadGoogle() {
    try {
      var cached = JSON.parse(localStorage.getItem(LIVE_KEY) || "null");
      if (cached && cached.savedAt && Date.now() - cached.savedAt < 6 * 3600 * 1000) return Promise.resolve(cached.data);
    } catch (e) {}
    var cfg = window.SHAPE_SUPABASE;
    if (!cfg || !cfg.url || !window.fetch) return Promise.resolve(null);
    return fetch(String(cfg.url).replace(/\/$/, "") + "/functions/v1/google-reviews", { headers: { Accept: "application/json" } })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (data) {
        if (data && data.ok) { try { localStorage.setItem(LIVE_KEY, JSON.stringify({ savedAt: Date.now(), data: data })); } catch (e) {} }
        return data;
      })
      .catch(function () { return null; });
  }
  function applyGoogle(data) {
    if (!data || !data.ok) return;
    if (typeof data.rating === "number") GOOGLE.rating = data.rating;
    if (typeof data.count === "number" && data.count > 0) GOOGLE.count = data.count;
    GOOGLE.live = true;
    var live = (data.reviews || []).filter(function (r) { return r && r.text && r.rating >= 4; }).map(function (r) {
      return { name: r.author, authorUri: r.authorUri, rating: r.rating, relative: r.relative, text: r.text.length > 320 ? r.text.slice(0, 317).replace(/\s+\S*$/, "") + "…" : r.text, lang: r.lang };
    });
    var track = document.querySelector("#reviews .v31-track");
    if (track && live.length >= 3) {
      track.innerHTML = live.map(reviewCard).join("");
      if (reviewsSlider) reviewsSlider.rebuild();
    }
    translateStatic(document);
    try { document.dispatchEvent(new CustomEvent("shape:google", { detail: { rating: GOOGLE.rating, count: GOOGLE.count } })); } catch (e) {}
  }

  function buildReviews() {
    var contact = document.getElementById("contact");
    if (!contact || document.getElementById("reviews")) return;
    var section = el("section", { class: "content v31-reviews", id: "reviews" });
    section.innerHTML =
      '<div class="shell">' +
        '<div class="heading"><p class="kicker" data-v31="reviewsKicker"></p>' +
        '<h2><span data-v31="reviewsTitleA"></span> <span class="v31-gold">★</span> <span data-v31="reviewsTitleB"></span></h2>' +
        '<p class="intro" data-v31="reviewsIntro"></p></div>' +
        '<div class="v31-slider">' +
          '<div class="v31-track" tabindex="0" data-v31-label="reviewsKicker">' +
            REVIEWS.map(function (r) {
              return reviewCard(r);
            }).join("") +
          '</div>' +
          '<div class="v31-controls"><div class="v31-dots"></div>' +
          '<div class="v31-arrows"><button type="button" class="v31-prev" data-v31-label="prev">←</button><button type="button" class="v31-next" data-v31-label="next">→</button></div></div>' +
        '</div>' +
        '<div class="v31-review-actions">' +
          '<a class="btn primary" target="_blank" rel="noopener" href="' + MAPS_REVIEWS + '"><span data-v31="reviewsAll"></span> ↗</a>' +
          '<a class="btn" target="_blank" rel="noopener" href="' + WRITE_REVIEW + '">⭐ <span data-v31="reviewsWrite"></span></a>' +
        '</div>' +
      '</div>';
    contact.parentNode.insertBefore(section, contact);
    translateStatic(section);
    reviewsSlider = makeSlider(section.querySelector(".v31-track"), {
      auto: 5500,
      dots: section.querySelector(".v31-dots"),
      prev: section.querySelector(".v31-prev"),
      next: section.querySelector(".v31-next")
    });
  }

  /* ---------- Price rows: swipe hint + dots on mobile ---------- */
  function addSwipeHint(container) {
    if (!container || container.nextElementSibling && container.nextElementSibling.classList.contains("v31-swipe")) return;
    var hint = el("div", { class: "v31-swipe" }, '<span data-v31="swipe"></span><div class="v31-dots"></div>');
    container.parentNode.insertBefore(hint, container.nextSibling);
    translateStatic(hint);
    var slider = makeSlider(container, { dots: hint.querySelector(".v31-dots") });
    new MutationObserver(function () { slider.rebuild(); }).observe(container, { childList: true });
  }

  /* ---------- Compact header on mobile while scrolling down ---------- */
  function compactHeader() {
    var lastY = window.scrollY, ticking = false;
    window.addEventListener("scroll", function () {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(function () {
        var y = window.scrollY;
        if (y > 260 && y > lastY + 4) document.body.classList.add("v31-compact");
        else if (y < lastY - 4 || y <= 260) document.body.classList.remove("v31-compact");
        lastY = y;
        ticking = false;
      });
    }, { passive: true });
  }

  function init() {
    addRatingBadge();
    fixMenuIcons();
    var menus = document.getElementById("menus");
    if (menus) new MutationObserver(fixMenuIcons).observe(menus, { childList: true });
    buildReviews();
    loadGoogle().then(applyGoogle);
    addSwipeHint(document.getElementById("plans"));
    addSwipeHint(document.getElementById("coachCards"));
    compactHeader();
    loadConfig().then(buildPhotoSlider);

    /* Follow the site's language switch (it updates <html lang>) */
    new MutationObserver(function () {
      translateStatic(document);
      renderPhotoCaptions();
    }).observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
