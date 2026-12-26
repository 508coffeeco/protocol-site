// Brenna's admin actions: sign in, list, add, reset password, remove access.
const crypto = require('crypto');
const T = require('./_team');

module.exports = async (req, res) => {
  if (req.method !== 'POST') return T.json(res, 405, { ok: false });
  if (!T.configured() || !process.env.ADMIN_PASSWORD) {
    return T.json(res, 503, { ok: false, error: 'The portal is not set up yet. Add the database and the TEAM_PORTAL_SECRET and ADMIN_PASSWORD settings in Vercel.' });
  }
  const body = await T.readBody(req);
  const action = String(body.action || '');

  try {
    if (action === 'login') {
      if (await T.tooManyTries('admin')) return T.json(res, 429, { ok: false, error: 'Too many tries. Wait 15 minutes.' });
      await new Promise(r => setTimeout(r, 500));
      const given = Buffer.from(String(body.password || ''));
      const want = Buffer.from(process.env.ADMIN_PASSWORD);
      if (given.length !== want.length || !crypto.timingSafeEqual(given, want)) {
        await T.noteFailure('admin');
        return T.json(res, 401, { ok: false, error: 'That password is not right.' });
      }
      await T.clearFailures('admin');
      res.setHeader('Set-Cookie', `pfs_admin=${T.adminToken()}; Path=/; Max-Age=43200; HttpOnly; Secure; SameSite=Strict`);
      return T.json(res, 200, { ok: true });
    }
    if (action === 'logout') {
      res.setHeader('Set-Cookie', 'pfs_admin=; Path=/; Max-Age=0; HttpOnly; Secure; SameSite=Strict');
      return T.json(res, 200, { ok: true });
    }

    if (!T.isAdmin(req)) return T.json(res, 401, { ok: false, error: 'signin' });

    if (action === 'list') {
      const ids = (await T.redis('SMEMBERS', 'pfs:emps')) || [];
      const emps = (await Promise.all(ids.map(T.getEmp))).filter(Boolean)
        .map(e => ({ id: e.id, name: e.name, email: e.email, phone: e.phone, active: e.active, created: e.created,
          lastLogin: e.lastLogin || null, ackAt: e.ackAt || null, mustChange: !!e.mustChange, removed: e.removed || null }))
        .sort((a, b) => (b.active - a.active) || a.name.localeCompare(b.name));
      return T.json(res, 200, { ok: true, employees: emps });
    }

    if (action === 'add') {
      const name = String(body.name || '').trim().slice(0, 80);
      const email = String(body.email || '').trim().toLowerCase().slice(0, 120);
      const phone = String(body.phone || '').trim().slice(0, 20);
      if (!name || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return T.json(res, 400, { ok: false, error: 'Enter a name and a valid email.' });
      const existing = await T.getEmp(await T.redis('GET', 'pfs:email:' + email));
      if (existing && existing.active) return T.json(res, 400, { ok: false, error: 'Someone with that email already has access.' });
      const temp = T.tempPassword();
      const emp = Object.assign(existing || { id: crypto.randomBytes(8).toString('hex'), ver: 0 }, {
        name, email, phone, active: true, mustChange: true, created: new Date().toISOString(), removed: null, ackAt: null, lastLogin: null
      }, T.hashPassword(temp));
      emp.ver += 1;
      await T.saveEmp(emp);
      await T.redis('SET', 'pfs:email:' + email, emp.id);
      await T.redis('SADD', 'pfs:emps', emp.id);
      return T.json(res, 200, { ok: true, name, email, tempPassword: temp });
    }

    const emp = await T.getEmp(String(body.id || ''));
    if (!emp) return T.json(res, 404, { ok: false, error: 'Employee not found.' });

    if (action === 'reset') {
      const temp = T.tempPassword();
      Object.assign(emp, T.hashPassword(temp), { mustChange: true, active: true, removed: null });
      emp.ver += 1; // signs them out everywhere
      await T.saveEmp(emp);
      return T.json(res, 200, { ok: true, name: emp.name, email: emp.email, tempPassword: temp });
    }
    if (action === 'remove') {
      emp.active = false;
      emp.removed = new Date().toISOString();
      emp.ver += 1; // signs them out immediately
      await T.saveEmp(emp);
      return T.json(res, 200, { ok: true });
    }
    return T.json(res, 400, { ok: false, error: 'Unknown action.' });
  } catch (e) {
    return T.json(res, 500, { ok: false, error: 'Something went wrong talking to the database.' });
  }
};
