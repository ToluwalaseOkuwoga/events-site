// Decides what visitors see.
//
// COMING_SOON = true  -> whataboutisms.org shows the "We'll be back soon" page,
//                        while the test address (*.workers.dev) shows the full site.
// COMING_SOON = false -> everyone sees the full site.
//
// To launch the full site on whataboutisms.org, change true to false below.
const COMING_SOON = false;

// Files the holding page itself needs (its styles, logo and pictures).
const ALWAYS_ALLOWED = ["/style.css", "/images/", "/favicon"];

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const isTestAddress = url.hostname.endsWith(".workers.dev");
    const previewHoldingPage = url.searchParams.get("preview") === "coming-soon";

    const showHoldingPage = (COMING_SOON && !isTestAddress) || previewHoldingPage;
    if (showHoldingPage && !ALWAYS_ALLOWED.some(p => url.pathname.startsWith(p))) {
      const page = await env.ASSETS.fetch(new Request(new URL("/coming-soon", url), request));
      return new Response(page.body, {
        status: 503, // tells search engines "temporarily away", so the domain's search ranking is kept
        headers: { "content-type": "text/html; charset=utf-8", "retry-after": "86400", "cache-control": "no-store" },
      });
    }
    return env.ASSETS.fetch(request);
  },
};
