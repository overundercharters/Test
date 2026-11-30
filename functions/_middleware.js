// Send www.njtunacharters.com to the bare domain with a permanent redirect,
// so Google sees one site instead of two copies.
export async function onRequest({ request, next }) {
  const url = new URL(request.url);
  if (url.hostname === "www.njtunacharters.com") {
    url.hostname = "njtunacharters.com";
    return Response.redirect(url.toString(), 301);
  }
  return next();
}
