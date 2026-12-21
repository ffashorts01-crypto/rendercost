// POST /api/unsubscribe { token }: deletes the subscriber record that owns the token.
const json = (obj, status = 200) => new Response(JSON.stringify(obj), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
export async function onRequestPost({ request, env }) {
  if (!env.DB) return json({ ok: false, message: 'Temporarily unavailable. Please try again later.' }, 503);
  let t = '';
  try { const b = await request.json(); t = String(b.token || ''); } catch { return json({ ok: false, message: 'Could not read the request.' }, 400); }
  if (!/^[a-f0-9]{48}$/.test(t)) return json({ ok: false, message: 'This unsubscribe link is not valid.' }, 422);
  try {
    await env.DB.prepare('DELETE FROM subscribers WHERE unsub_token = ?').bind(t).run();
    return json({ ok: true });
  } catch { return json({ ok: false, message: 'Something went wrong. Please try again later.' }, 500); }
}
export const onRequest = () => json({ ok: false, message: 'Use POST.' }, 405);
