// Loads the Substack sign-up boxes only when they scroll into view, and stops
// them from jumping the page when they load (they can pull focus on phones).
(function () {
  var frames = document.querySelectorAll("iframe.lazy-embed[data-src]");
  if (!frames.length) return;
  var userMovedAt = 0;
  ["wheel", "touchstart", "touchmove", "keydown", "mousedown"].forEach(function (ev) {
    window.addEventListener(ev, function () { userMovedAt = Date.now(); }, { passive: true });
  });
  function guard(frame) {
    var y = window.scrollY;
    var until = Date.now() + 2500;
    function hold() {
      if (Date.now() > until) return;
      // If the page moved without the visitor doing anything, put it back.
      if (Date.now() - userMovedAt > 400 && Math.abs(window.scrollY - y) > 40) window.scrollTo(0, y);
      else y = window.scrollY;
      requestAnimationFrame(hold);
    }
    frame.addEventListener("load", function () { y = window.scrollY; until = Date.now() + 2500; requestAnimationFrame(hold); }, { once: true });
  }
  function load(frame) { guard(frame); frame.src = frame.getAttribute("data-src"); frame.removeAttribute("data-src"); }
  if (!("IntersectionObserver" in window)) { frames.forEach(load); return; }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) { if (e.isIntersecting) { io.unobserve(e.target); load(e.target); } });
  }, { rootMargin: "150px 0px" });
  frames.forEach(function (f) { io.observe(f); });
})();
