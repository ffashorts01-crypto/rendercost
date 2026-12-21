// POST /api/subscribe: store a price-alert signup in Cloudflare D1 (binding DB). No third-party service.
const EMAIL_RE = /^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]{1,64}@[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?)+$/;
const SLUG_RE = /^[a-z0-9][a-z0-9-]{0,59}$/;
const TOPICS = new Set(['all', 'video', 'voice', 'image', 'shutdowns']);
const ORIGINS = new Set(['rendercost.com', 'www.rendercost.com', 'rendercost.pages.dev', 'localhost', '127.0.0.1']);
const PER_IP = 5;      // signups per IP per 10 minutes
const GLOBAL = 120;    // signups per 10 minutes overall (blunt flood guard)
const json = (obj, status = 200) => new Response(JSON.stringify(obj), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });

async function sha256(s) {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, '0')).join('');
}
function token() {
  const a = crypto.getRandomValues(new Uint8Array(24));
  return [...a].map((b) => b.toString(16).padStart(2, '0')).join('');
}
const uniq = (a) => [...new Set(a)];
const parseList = (s) => { try { const v = JSON.parse(s); return Array.isArray(v) ? v : []; } catch { return []; } };

export async function onRequestPost({ request, env }) {
  if (!env.DB) return json({ ok: false, error: 'not_configured', message: 'Alerts are temporarily unavailable. Please try again later.' }, 503);
  const origin = request.headers.get('origin');
  if (origin) { let h = ''; try { h = new URL(origin).hostname; } catch {} if (!ORIGINS.has(h)) return json({ ok: false, error: 'origin', message: 'Request not allowed.' }, 403); }

  let body = {};
  const ct = request.headers.get('content-type') || '';
  try {
    if (ct.includes('application/json')) body = await request.json();
    else if (ct.includes('form')) body = Object.fromEntries(await request.formData());
    else return json({ ok: false, error: 'type', message: 'Unsupported request.' }, 415);
  } catch { return json({ ok: false, error: 'parse', message: 'Could not read the request.' }, 400); }

  // honeypot: bots fill it. Pretend success, store nothing.
  if (body.company_website) return json({ ok: true });

  const email = String(body.email || '').trim();
  if (email.length > 254 || !EMAIL_RE.test(email)) return json({ ok: false, error: 'email', message: 'Please enter a valid email address.' }, 422);
  if (!(body.consent === true || body.consent === 'true' || body.consent === 'on' || body.consent === '1')) return json({ ok: false, error: 'consent', message: 'Please tick the box to agree that we store your email for price alerts.' }, 422);

  const rawTools = Array.isArray(body.tools) ? body.tools : body.tool ? [body.tool] : [];
  const tools = uniq(rawTools.map((x) => String(x).trim().toLowerCase()).filter((x) => SLUG_RE.test(x))).slice(0, 10);
  const topicIn = String(body.topic || 'all').toLowerCase();
  const topics = tools.length && !body.topic ? [] : [TOPICS.has(topicIn) ? topicIn : 'all'];
  let source = String(body.source || '').slice(0, 200);
  if (!source.startsWith('/') || source.startsWith('//')) { try { source = new URL(request.headers.get('referer') || '/').pathname.slice(0, 200); } catch { source = '/'; } }

  const now = Date.now();
  const iso = new Date(now).toISOString();
  const bucket = Math.floor(now / 600000);
  const ip = request.headers.get('cf-connecting-ip') || 'unknown';
  const ipKey = 'ip:' + (await sha256('rendercost-rl:' + ip));
  try {
    const hit = async (k) => (await env.DB.prepare('INSERT INTO rate_limit (k, bucket, n) VALUES (?, ?, 1) ON CONFLICT(k, bucket) DO UPDATE SET n = n + 1 RETURNING n').bind(k, bucket).first())?.n || 1;
    const [nIp, nAll] = [await hit(ipKey), await hit('global')];
    if (nIp > PER_IP || nAll > GLOBAL) return json({ ok: false, error: 'rate', message: 'Too many attempts. Please try again in a few minutes.' }, 429);
    if (now % 20 === 0) await env.DB.prepare('DELETE FROM rate_limit WHERE bucket < ?').bind(bucket - 144).run();

    const lower = email.toLowerCase();
    const row = await env.DB.prepare('SELECT id, tools, topics FROM subscribers WHERE email_lower = ?').bind(lower).first();
    if (row) {
      const mt = uniq([...parseList(row.tools), ...tools]).slice(0, 30);
      const mp = uniq([...parseList(row.topics), ...topics]);
      await env.DB.prepare('UPDATE subscribers SET tools = ?, topics = ?, updated_at = ? WHERE id = ?').bind(JSON.stringify(mt), JSON.stringify(mp), iso, row.id).run();
      return json({ ok: true });
    }
    const t = token();
    await env.DB.prepare('INSERT INTO subscribers (email, email_lower, tools, topics, source_page, consent, consent_version, unsub_token, created_at, updated_at) VALUES (?, ?, ?, ?, ?, 1, ?, ?, ?, ?)')
      .bind(email, lower, JSON.stringify(tools), JSON.stringify(topics), source, 'v1', t, iso, iso).run();
    return json({ ok: true, unsubscribe: '/unsubscribe/?t=' + t });
  } catch (e) {
    return json({ ok: false, error: 'server', message: 'Something went wrong on our side. Please try again later.' }, 500);
  }
}

export const onRequest = () => json({ ok: false, error: 'method', message: 'Use POST.' }, 405);
