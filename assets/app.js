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

  var OS_KEY = "ml-os";
  var OS_LIST = ["windows", "macos", "android", "chromeos", "linux", "ios"];

  function detectOS() {
    var ua = navigator.userAgent || "";
    var platform = navigator.platform || "";
    if (/CrOS/.test(ua)) return "chromeos";
    if (/android/i.test(ua)) return "android";
    if (
      /iPad|iPhone|iPod/.test(ua) ||
      (platform === "MacIntel" && navigator.maxTouchPoints > 1)
    ) {
      return "ios";
    }
    if (/windows/i.test(ua)) return "windows";
    if (/mac/i.test(ua)) return "macos";
    if (/linux|x11/i.test(ua)) return "linux";
    return "web";
  }

  function storedOS() {
    try {
      var value = localStorage.getItem(OS_KEY);
      return OS_LIST.indexOf(value) >= 0 ? value : null;
    } catch (error) {
      return null;
    }
  }

  function rememberOS(value) {
    try {
      if (value) localStorage.setItem(OS_KEY, value);
      else localStorage.removeItem(OS_KEY);
    } catch (error) {
      /* La scelta vale comunque per questa visita. */
    }
  }

  /* Aggiorna i pulsanti di download per il sistema scelto (null = rilevato). */
  function paintDownloads(chosen, announce) {
    var os = chosen || detectOS();
    var firstLabel = "";
    var cards = document.querySelectorAll("[data-dl-card]");

    Array.prototype.forEach.call(cards, function (card) {
      var button = card.querySelector("[data-dl-primary]");
      if (!button) return;

      var label = button.querySelector(".btn-label");
      if (label && !card.getAttribute("data-dl-default")) {
        card.setAttribute("data-dl-default", label.textContent);
      }

      var href = card.getAttribute("data-dl-href-" + os);
      var buttonText = card.getAttribute("data-dl-btn-" + os);
      var hintText = card.getAttribute("data-dl-hint-" + os);
      var hint = card.querySelector("[data-dl-hint]");

      if (href) button.href = href;
      else if (card.getAttribute("data-dl-page")) {
        button.href = card.getAttribute("data-dl-page");
      }

      if (label) {
        label.textContent =
          buttonText || card.getAttribute("data-dl-default") || label.textContent;
      }
      if (hint) hint.textContent = hintText || "";
      if (!firstLabel) firstLabel = buttonText || "";
    });

    Array.prototype.forEach.call(
      document.querySelectorAll("[data-os-pick]"),
      function (button) {
        var value = button.getAttribute("data-os-pick");
        var pressed = chosen ? value === chosen : value === "auto";
        button.setAttribute("aria-pressed", pressed ? "true" : "false");
        button.classList.toggle("is-active", pressed);
      }
    );

    var status = document.querySelector("[data-os-status]");
    if (status) {
      if (announce && firstLabel) status.textContent = firstLabel;
    }
  }

  var currentOS = storedOS();

  if (document.querySelector("[data-dl-card]")) {
    paintDownloads(currentOS, false);

    Array.prototype.forEach.call(
      document.querySelectorAll("[data-os-pick]"),
      function (button) {
        button.addEventListener("click", function () {
          var value = button.getAttribute("data-os-pick");
          var os = value === "auto" ? null : value;
          currentOS = os;
          rememberOS(os);
          paintDownloads(os, true);
        });
      }
    );
  }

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
