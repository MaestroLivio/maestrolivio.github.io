/* Piccole migliorie progressive: nessuna dipendenza esterna. */
(function () {
  "use strict";

  var header = document.querySelector(".site-header");
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  function onScroll() {
    if (!header) return;
    header.classList.toggle("scrolled", window.scrollY > 8);
  }

  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  var revealItems = Array.prototype.slice.call(document.querySelectorAll(".reveal"));

  if (!reduceMotion.matches && "IntersectionObserver" in window) {
    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;

          var item = entry.target;
          item.classList.remove("is-hidden");
          observer.unobserve(item);

          if (typeof item.animate === "function" && !reduceMotion.matches) {
            item.animate(
              [
                { opacity: 0, transform: "translateY(18px)" },
                { opacity: 1, transform: "none" }
              ],
              { duration: 700, easing: "cubic-bezier(0.2, 0.7, 0.2, 1)" }
            );
          }
        });
      },
      { rootMargin: "0px 0px -6% 0px", threshold: 0.12 }
    );

    revealItems.forEach(function (item) {
      // Nasconde solo ciò che è fuori schermo: se il JS non parte,
      // i contenuti restano comunque visibili.
      if (item.getBoundingClientRect().top > window.innerHeight * 0.9) {
        item.classList.add("is-hidden");
        observer.observe(item);
      }
    });
  }

  var year = document.getElementById("year");
  if (year) {
    year.textContent = String(new Date().getFullYear());
  }

  if (
    "serviceWorker" in navigator &&
    (window.location.protocol === "https:" || window.location.hostname === "localhost")
  ) {
    window.addEventListener("load", function () {
      navigator.serviceWorker.register("./sw.js").catch(function () {
        /* La registrazione è un miglioramento, non un requisito. */
      });
    });
  }
})();
