// Checks the team password and sets the signed-in cookie for the employee portal.
const crypto = require('crypto');

function token(password, secret) {
  return crypto.createHmac('sha256', secret).update('pfs-team-v1:' + password).digest('hex');
}

function readBody(req) {
  return new Promise(resolve => {
    if (req.body && typeof req.body === 'object') return resolve(req.body);
    let data = '';
    req.on('data', c => { data += c; if (data.length > 1e4) req.destroy(); });
    req.on('end', () => {
      try { resolve(Object.fromEntries(new URLSearchParams(data))); } catch (e) { resolve({}); }
    });
  });
}

module.exports = async (req, res) => {
  if (req.method !== 'POST') {
    res.statusCode = 303; res.setHeader('Location', '/team-login'); return res.end();
  }
  const password = process.env.TEAM_PORTAL_PASSWORD;
  const secret = process.env.TEAM_PORTAL_SECRET;
  const body = await readBody(req);
  const given = String(body.password || '');
  const name = String(body.name || '').trim().slice(0, 80);

  // Slow every attempt a little to make guessing impractical.
  await new Promise(r => setTimeout(r, 600));

  const ok = password && secret && given.length > 0 &&
    crypto.timingSafeEqual(Buffer.from(token(given, secret)), Buffer.from(token(password, secret)));

  if (!ok) {
    res.statusCode = 303;
    res.setHeader('Location', password && secret ? '/team-login?error=1' : '/team-login?setup=1');
    return res.end();
  }

  const week = 60 * 60 * 24 * 7;
  res.setHeader('Set-Cookie', [
    `pfs_team=${token(password, secret)}; Path=/; Max-Age=${week}; HttpOnly; Secure; SameSite=Lax`,
    `pfs_name=${encodeURIComponent(name)}; Path=/; Max-Age=${week}; Secure; SameSite=Lax`
  ]);
  res.setHeader('Cache-Control', 'no-store');
  res.statusCode = 303;
  res.setHeader('Location', '/team');
  res.end();
};
