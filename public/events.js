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

  function pastCard(ev) {
    const card = el(ev.recap ? "a" : "div", "past");
    if (ev.recap) card.href = ev.recap;
    if (ev.image) { const img = el("img"); img.src = ev.image; img.alt = ev.title; img.loading = "lazy"; card.append(img); }
    const body = el("div", "body");
    body.append(el("h3", "", ev.title));
    body.append(el("div", "meta", [fmt(ev.date, { day: "numeric", month: "short", year: "numeric" }), ev.location].filter(Boolean).join(" · ")));
    if (ev.description) body.append(el("p", "", ev.description));
    if (ev.recap) body.append(el("span", "more", "Learn more →"));
    card.append(body);
    return card;
  }

  fetch("/events.json", { cache: "no-cache" })
    .then(r => r.json())
    .then(events => {
      const today = new Date().toISOString().slice(0, 10);
      const upcoming = events.filter(e => e.date >= today).sort((a, b) => a.date.localeCompare(b.date));
      const past = events.filter(e => e.date < today).sort((a, b) => b.date.localeCompare(a.date));
      const up = document.getElementById("upcoming");
      up.innerHTML = "";
      if (!upcoming.length) up.append(el("p", "empty", "New events are coming soon. Sign up below to be the first to hear about them."));
      upcoming.forEach(e => up.append(upcomingCard(e)));
      past.forEach(e => document.getElementById("past").append(pastCard(e)));
    })
    .catch(() => { document.getElementById("upcoming").innerHTML = '<p class="empty">Events could not be loaded.</p>'; });
})();
