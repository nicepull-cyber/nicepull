// nicepull.io/quick: the same page as the homepage, with Quick Pull's own title, description and link preview.
// index.html sees the /quick path and opens the Quick Pull screen.
const TITLE = "Quick Pull: Daily 5-Question Sports Trivia Quiz | Nice Pull";
const DESC = "Five sports trivia questions a day. Tap 1 of 4, 15 seconds each, and the faster you answer the more you score. Free, from Nice Pull.";
const CARD = "Five sports trivia questions a day. Tap 1 of 4, 15 seconds each, and the faster you answer the more you score.";   // text-message preview: no Nice Pull (Austin, Dec 29)
const URL_Q = "https://nicepull.io/quick";
const set = (attr, val) => ({ element(e) { e.setAttribute(attr, val); } });
export async function onRequest({ request, env }) {
  const home = new URL(request.url); home.pathname = "/"; home.search = "";
  const res = await env.ASSETS.fetch(new Request(home.toString(), { headers: request.headers }));
  if (!res.ok || !(res.headers.get("content-type") || "").includes("text/html")) return res;
  return new HTMLRewriter()
    .on("title", { element(e) { e.setInnerContent(TITLE); } })
    .on('meta[name="description"]', set("content", DESC))
    .on('link[rel="canonical"]', set("href", URL_Q))
    .on('meta[property="og:url"]', set("content", URL_Q))
    .on('meta[property="og:title"]', set("content", "Quick Pull"))
    .on('meta[property="og:description"]', set("content", CARD))
    .on('meta[name="twitter:title"]', set("content", "Quick Pull"))
    .on('meta[name="twitter:description"]', set("content", CARD))
    .transform(res);
}
