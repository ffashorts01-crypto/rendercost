// Host-based redirects are not supported in Pages _redirects, so www → apex lives here.
export async function onRequest(context) {
  const url = new URL(context.request.url);
  if (url.hostname === 'www.rendercost.com') {
    url.hostname = 'rendercost.com';
    return Response.redirect(url.toString(), 301);
  }
  return context.next();
}
