// Builds the Upcoming and Past event lists on /events from events.json.
// Events dated today or later show under "Upcoming"; older ones move to "Past" automatically.
(function () {
  const fmt = (iso, opts) => new Date(iso + "T00:00:00").toLocaleDateString("en-GB", opts);
  const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; };

  function upcomingCard(ev) {
    const card = el("div", "event");
    if (ev.image) { const img = el("img"); img.src = ev.image; img.alt = ev.title; card.append(img); }
    const body = el("div", "body");
    body.append(el("div", "when", [fmt(ev.date, { weekday: "long", day: "numeric", month: "long", year: "numeric" }), ev.time].filter(Boolean).join(" · ")));
    body.append(el("h3", "", ev.title));
    if (ev.location) body.append(el("div", "where", ev.location));
    if (ev.description) body.append(el("p", "", ev.description));
    if (ev.link) {
      const a = el("a", "btn dark", ev.linkText || "Get tickets");
      a.href = ev.link; a.target = "_blank"; a.rel = "noopener";
      body.append(a);
    }
    card.append(body);
    return card;
  }

  // Past event card for the sliding row: image, title, date (dd-mm-yy), description, "Learn more".
  function pastCard(ev) {
    const card = el("article", "past-card");
    if (ev.image) { const img = el("img"); img.src = ev.image; img.alt = ev.title; img.loading = "lazy"; card.append(img); }
    card.append(el("h3", "", ev.title));
    const [y, m, d] = ev.date.split("-");
    card.append(el("div", "past-date", `${+d}-${m}-${y.slice(2)}`));
    if (ev.description) card.append(el("p", "", ev.description));
    if (ev.recap) { const a = el("a", "past-more", "Learn more"); a.href = ev.recap; card.append(a); }
    return card;
  }

  // Arrow buttons scroll the past-events row by roughly one card.
  function setUpCarousel() {
    const track = document.getElementById("past");
    if (!track) return;
    const step = () => (track.querySelector(".past-card")?.getBoundingClientRect().width || 300) + (parseFloat(getComputedStyle(track).columnGap) || 0);
    document.querySelector(".carousel-btn.prev")?.addEventListener("click", () => track.scrollBy({ left: -step(), behavior: "smooth" }));
    document.querySelector(".carousel-btn.next")?.addEventListener("click", () => track.scrollBy({ left: step(), behavior: "smooth" }));
  }

  fetch("/events.json", { cache: "no-cache" })
    .then(r => r.json())
    .then(events => {
      const today = new Date().toISOString().slice(0, 10);
      const upcoming = events.filter(e => e.date >= today).sort((a, b) => a.date.localeCompare(b.date));
      const past = events.filter(e => e.date < today).sort((a, b) => b.date.localeCompare(a.date)); // newest first
      const up = document.getElementById("upcoming");
      up.innerHTML = "";
      if (!upcoming.length) up.append(el("p", "empty", "New events are coming soon. Sign up below to be the first to hear about them."));
      upcoming.forEach(e => up.append(upcomingCard(e)));
      past.forEach(e => document.getElementById("past").append(pastCard(e)));
      setUpCarousel();
    })
    .catch(() => { document.getElementById("upcoming").innerHTML = '<p class="empty">Events could not be loaded.</p>'; });
})();
