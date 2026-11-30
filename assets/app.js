/* Piccole migliorie progressive: nessuna dipendenza esterna. */
(function () {
  "use strict";

  window.__mlRevealReady = true;

  var header = document.querySelector(".site-header");
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  var root = document.documentElement;

  /* ------------------------------------------------------ header allo scroll */

  function onScroll() {
    if (!header) return;
    header.classList.toggle("scrolled", window.scrollY > 8);
  }

  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  /* --------------------------------------------------------- reveal on scroll */

  var revealItems = Array.prototype.slice.call(document.querySelectorAll(".reveal"));

  if (!reduceMotion.matches && "IntersectionObserver" in window) {
    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          entry.target.classList.remove("is-hidden");
          observer.unobserve(entry.target);
        });
      },
      { rootMargin: "0px 0px -6% 0px", threshold: 0.12 }
    );

    revealItems.forEach(function (item) {
      /* Nasconde solo ciò che è fuori schermo: senza JS i contenuti restano visibili. */
      if (item.getBoundingClientRect().top > window.innerHeight * 0.92) {
        item.classList.add("is-hidden");
        observer.observe(item);
      }
    });
  }

  /* ------------------------------------------------------------------- anno */

  var year = document.getElementById("year");
  if (year) {
    year.textContent = String(new Date().getFullYear());
  }

  /* ---------------------------------------------- preferenza di lingua manuale */

  function rememberLanguage(target) {
    try {
      localStorage.setItem("ml-lang", target);
    } catch (error) {
      /* La memoria locale può essere disattivata: il link funziona comunque. */
    }
  }

  /* ------------------------------------------------------- sistema operativo */

  function detectOS() {
    var ua = navigator.userAgent || "";
    if (/android/i.test(ua)) return "android";
    if (/iPad|iPhone|iPod/.test(ua) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1)) {
      return "ios";
    }
    if (/windows/i.test(ua)) return "windows";
    if (/mac/i.test(ua)) return "macos";
    if (/linux/i.test(ua)) return "linux";
    return "web";
  }

  function recommendOS() {
    var os = detectOS();
    var map = {
      windows: "win-card",
      macos: "mac-card",
      linux: "linux-card",
      ios: "ios-card",
      android: "android-card"
    };
    var card = document.getElementById(map[os]);
    var grid = document.querySelector(".download-grid");

    if (card) {
      card.classList.add("recommended");
      if (!card.querySelector(".rec-badge")) {
        var badge = document.createElement("span");
        badge.className = "rec-badge";
        badge.textContent = (grid && grid.getAttribute("data-reco-label")) || "Consigliato per te";
        card.appendChild(badge);
      }
    }

    var reco = document.querySelector("[data-os-reco]");
    if (reco) {
      var textEl = reco.querySelector("[data-os-reco-text]") || reco;
      var message = reco.getAttribute("data-os-" + os) || reco.getAttribute("data-os-web");
      if (message) textEl.textContent = message;
    }
  }

  recommendOS();

  /* -------------------------------------------------------- pausa animazioni */

  var motionToggle = document.querySelector("[data-motion-toggle]");
  var MOTION_KEY = "ml-motion";

  function setPaused(paused) {
    root.classList.toggle("motion-paused", paused);
    if (!motionToggle) return;
    motionToggle.setAttribute("aria-pressed", paused ? "true" : "false");
    var label = paused
      ? motionToggle.getAttribute("data-label-play")
      : motionToggle.getAttribute("data-label-pause");
    if (label) motionToggle.textContent = label;
  }

  if (motionToggle) {
    if (reduceMotion.matches) {
      motionToggle.hidden = true;
    } else {
      var savedMotion = null;
      try {
        savedMotion = localStorage.getItem(MOTION_KEY);
      } catch (error) {
        savedMotion = null;
      }
      setPaused(savedMotion === "paused");

      motionToggle.addEventListener("click", function () {
        var paused = !root.classList.contains("motion-paused");
        setPaused(paused);
        try {
          localStorage.setItem(MOTION_KEY, paused ? "paused" : "on");
        } catch (error) {
          /* Nessun problema: la scelta vale per questa visita. */
        }
      });
    }
  }

  /* --------------------------------------------------------------- coriandoli */

  var CONFETTI_COLORS = ["#ff6fa5", "#ffd166", "#4aa3ff", "#3ddc97", "#9b7bff", "#ff9f45"];

  function burst(x, y) {
    if (reduceMotion.matches || root.classList.contains("motion-paused")) return;

    for (var i = 0; i < 20; i++) {
      var piece = document.createElement("span");
      var angle = Math.random() * Math.PI * 2;
      var distance = 70 + Math.random() * 130;

      piece.className = "confetti-piece";
      piece.style.left = x + "px";
      piece.style.top = y + "px";
      piece.style.background = CONFETTI_COLORS[i % CONFETTI_COLORS.length];
      piece.style.setProperty("--dx", (Math.cos(angle) * distance).toFixed(1) + "px");
      piece.style.setProperty("--dy", (Math.sin(angle) * distance - 50).toFixed(1) + "px");
      piece.style.setProperty("--rot", (Math.random() * 720 - 360).toFixed(0) + "deg");
      piece.style.setProperty("--dur", (700 + Math.random() * 500).toFixed(0) + "ms");
      if (Math.random() > 0.5) piece.style.borderRadius = "50%";

      document.body.appendChild(piece);

      (function (el) {
        window.setTimeout(function () {
          if (el.parentNode) el.parentNode.removeChild(el);
        }, 1400);
      })(piece);
    }
  }

  document.addEventListener("click", function (event) {
    var target = event.target;
    if (!target || !target.closest) return;

    var langLink = target.closest("a[data-set-lang]");
    if (langLink) {
      rememberLanguage(langLink.getAttribute("data-set-lang"));
    }

    var trigger = target.closest("[data-confetti]");
    if (trigger) {
      var rect = trigger.getBoundingClientRect();
      burst(rect.left + rect.width / 2, rect.top + rect.height / 2);
    }
  });

  /* --------------------------------------------------- service worker (PWA) */

  function serviceWorkerUrl() {
    var scripts = document.getElementsByTagName("script");
    for (var i = 0; i < scripts.length; i++) {
      var src = scripts[i].src;
      if (src && /\/assets\/app\.js(\?|$)/.test(src)) {
        return new URL("../sw.js", src).href;
      }
    }
    return new URL("sw.js", location.href).href;
  }

  if (
    "serviceWorker" in navigator &&
    (window.location.protocol === "https:" || window.location.hostname === "localhost")
  ) {
    window.addEventListener("load", function () {
      navigator.serviceWorker.register(serviceWorkerUrl()).catch(function () {
        /* La registrazione è un miglioramento, non un requisito. */
      });
    });
  }
})();
