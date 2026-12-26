// Vercel Routing Middleware: only signed-in, active employees can open the portal (/team).
// Each employee has their own login. Removing someone on /team-admin bumps their
// session version, so their next page load sends them back to the login page.

export const config = { matcher: ['/team', '/team.html', '/team/:path*'] };

function readCookie(header, name) {
  const m = (header || '').match(new RegExp('(?:^|;\\s*)' + name + '=([^;]+)'));
  return m ? decodeURIComponent(m[1]) : '';
}

async function hmacHex(secret, text) {
  const enc = new TextEncoder();
  const key = await crypto.subtle.importKey('raw', enc.encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const sig = await crypto.subtle.sign('HMAC', key, enc.encode(text));
  return Array.from(new Uint8Array(sig), b => b.toString(16).padStart(2, '0')).join('');
}

export default async function middleware(request) {
  const secret = process.env.TEAM_PORTAL_SECRET;
  const dbUrl = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL;
  const dbToken = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN;
  const login = new URL('/team-login', request.url);

  if (!secret || !dbUrl || !dbToken) {
    login.searchParams.set('setup', '1');
    return Response.redirect(login, 307);
  }

  const parts = readCookie(request.headers.get('cookie'), 'pfs_team').split('.');
  if (parts.length === 4 && /^[a-f0-9]{16}$/.test(parts[0]) && Number(parts[2]) > Date.now() / 1000) {
    const payload = parts.slice(0, 3).join('.');
    if (parts[3] === (await hmacHex(secret, 'pfs-team-v2:' + payload))) {
      try {
        const r = await fetch(dbUrl, {
          method: 'POST',
          headers: { Authorization: 'Bearer ' + dbToken, 'Content-Type': 'application/json' },
          body: JSON.stringify(['GET', 'pfs:emp:' + parts[0]])
        });
        const j = await r.json();
        const emp = j.result ? JSON.parse(j.result) : null;
        if (emp && emp.active && String(emp.ver) === parts[1]) return; // allowed: serve the portal
      } catch (e) { /* fall through to login */ }
    }
  }
  return Response.redirect(login, 307);
}
