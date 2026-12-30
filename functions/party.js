// nicepull.io/party: the same page as the homepage, with Pull Party's own title, description and link preview.
// index.html sees the /party path and opens the Pull Party screen.
const TITLE = "Pull Party: Name as Many Players as You Can in 60 Seconds | Nice Pull";
const DESC = "One sports category a day. 60 seconds to name as many as you can. Free, from Nice Pull.";
const CARD = "One category. 60 seconds. Go.";   // text-message preview: no Nice Pull (Austin, Dec 29)
const URL_Q = "https://nicepull.io/party";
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
    .on('meta[property="og:title"]', set("content", "Pull Party"))
    .on('meta[property="og:description"]', set("content", CARD))
    .on('meta[name="twitter:title"]', set("content", "Pull Party"))
    .on('meta[name="twitter:description"]', set("content", CARD))
    .transform(res);
}
