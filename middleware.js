// Vercel Routing Middleware: keeps the employee portal (/team) behind the team login.
// The password lives only in Vercel's environment variables (TEAM_PORTAL_PASSWORD,
// TEAM_PORTAL_SECRET), never in this repo. Changing the password signs everyone out.

export const config = { matcher: ['/team', '/team.html', '/team/:path*'] };

async function teamToken(password, secret) {
  const enc = new TextEncoder();
  const key = await crypto.subtle.importKey('raw', enc.encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const sig = await crypto.subtle.sign('HMAC', key, enc.encode('pfs-team-v1:' + password));
  return Array.from(new Uint8Array(sig), b => b.toString(16).padStart(2, '0')).join('');
}

function readCookie(header, name) {
  const m = (header || '').match(new RegExp('(?:^|;\\s*)' + name + '=([^;]+)'));
  return m ? decodeURIComponent(m[1]) : '';
}

export default async function middleware(request) {
  const password = process.env.TEAM_PORTAL_PASSWORD;
  const secret = process.env.TEAM_PORTAL_SECRET;
  const loginUrl = new URL('/team-login', request.url);

  // Until both variables are set, the portal stays locked for everyone.
  if (!password || !secret) {
    loginUrl.searchParams.set('setup', '1');
    return Response.redirect(loginUrl, 307);
  }

  const cookie = readCookie(request.headers.get('cookie'), 'pfs_team');
  if (cookie && cookie === (await teamToken(password, secret))) {
    return; // signed in: serve the portal
  }
  return Response.redirect(loginUrl, 307);
}
