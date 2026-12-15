/* Portfolio v4 — interactions (vanilla, lightweight)
   Motion model per design-taste-frontend / product-motion-design:
   no scroll fade-ins, no tilt; hover handled in CSS; hero enters on load. */
(function () {
  "use strict";
  var doc = document.documentElement;
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- theme ---------- */
  var THEME_KEY = "portfolio-theme";
  function applyTheme(t) {
    doc.setAttribute("data-theme", t);
    try { localStorage.setItem(THEME_KEY, t); } catch (e) {}
    var metas = document.querySelectorAll('meta[name="theme-color"]');
    metas.forEach(function (m) { m.remove(); });
    var meta = document.createElement("meta");
    meta.name = "theme-color";
    meta.content = t === "dark" ? "#0a1016" : "#f6f3ee";
    document.head.appendChild(meta);
  }
  var themeBtn = document.getElementById("themeToggle");
  if (themeBtn) {
    themeBtn.addEventListener("click", function () {
      applyTheme(doc.getAttribute("data-theme") === "dark" ? "light" : "dark");
    });
  }

  /* ---------- header shrink ---------- */
  var header = document.getElementById("siteHeader");
  function onScroll() {
    if (header) header.classList.toggle("scrolled", window.scrollY > 24);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ---------- full-screen mobile nav ---------- */
  var burger = document.getElementById("burger");
  var mobileNav = document.getElementById("mobileNav");
  function closeMobile() {
    if (mobileNav) mobileNav.classList.remove("open");
    if (burger) burger.setAttribute("aria-expanded", "false");
    document.body.style.overflow = "";
  }
  if (burger && mobileNav) {
    burger.addEventListener("click", function () {
      var open = mobileNav.classList.toggle("open");
      burger.setAttribute("aria-expanded", open ? "true" : "false");
      document.body.style.overflow = open ? "hidden" : "";
    });
    mobileNav.addEventListener("click", function (e) {
      if (e.target.closest("a")) closeMobile();
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") closeMobile();
    });
  }

  /* ---------- scrollspy ---------- */
  var sections = Array.prototype.slice.call(document.querySelectorAll("section[id]"));
  var navLinks = Array.prototype.slice.call(document.querySelectorAll(".main-nav a, .mobile-nav a"));
  if ("IntersectionObserver" in window && sections.length) {
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          var id = en.target.getAttribute("id");
          navLinks.forEach(function (a) {
            a.classList.toggle("active", a.getAttribute("href") === "#" + id);
          });
        }
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    sections.forEach(function (s) { spy.observe(s); });
  }

  /* ---------- keep anchor hash when switching language ---------- */
  document.querySelectorAll("a[data-lang-alt]").forEach(function (a) {
    a.addEventListener("click", function () {
      var h = window.location.hash;
      if (h) a.setAttribute("href", a.getAttribute("data-target") + h);
    });
  });

  /* ---------- project image lightbox ---------- */
  var box = document.getElementById("lightbox");
  if (box) {
    var lbImg = box.querySelector("img");
    var lbOpen = function (src, alt) {
      lbImg.src = src;
      lbImg.alt = alt || "";
      box.hidden = false;
      box.setAttribute("aria-hidden", "false");
      document.body.style.overflow = "hidden";
      void box.offsetWidth; /* force reflow: transition runs from display:none, .show applies instantly (no rAF dependency) */
      box.classList.add("show");
    };
    var lbClose = function () {
      box.classList.remove("show");
      document.body.style.overflow = "";
      window.setTimeout(function () {
        box.hidden = true;
        box.setAttribute("aria-hidden", "true");
        lbImg.src = "";
      }, 260);
    };
    document.querySelectorAll("[data-lightbox]").forEach(function (el) {
      var act = function (e) {
        e.preventDefault();
        var im = el.querySelector("img");
        lbOpen(el.getAttribute("data-lightbox"), im ? im.alt : "");
      };
      el.addEventListener("click", act);
      el.addEventListener("keydown", function (e) {
        if (e.key === "Enter" || e.key === " ") act(e);
      });
    });
    box.addEventListener("click", function (e) {
      if (e.target === box || e.target.closest(".lb-close")) lbClose();
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && !box.hidden) lbClose();
    });
  }
})();
