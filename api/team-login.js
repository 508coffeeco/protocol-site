// Employee sign-in: email + personal password.
const T = require('./_team');

module.exports = async (req, res) => {
  if (req.method !== 'POST') return T.redirect(res, '/team-login');
  if (!T.configured()) return T.redirect(res, '/team-login?setup=1');

  const body = await T.readBody(req);
  const email = String(body.email || '').trim().toLowerCase().slice(0, 120);
  const password = String(body.password || '');
  await new Promise(r => setTimeout(r, 500));

  try {
    if (await T.tooManyTries(email)) return T.redirect(res, '/team-login?locked=1');
    const id = email ? await T.redis('GET', 'pfs:email:' + email) : null;
    const emp = await T.getEmp(id);
    if (!emp || !emp.active || !password || !T.checkPassword(password, emp.salt, emp.hash)) {
      await T.noteFailure(email || 'blank');
      return T.redirect(res, '/team-login?error=1');
    }
    await T.clearFailures(email);
    emp.lastLogin = new Date().toISOString();
    await T.saveEmp(emp);
    return T.redirect(res, emp.mustChange ? '/team?newpw=1' : '/team', [
      `pfs_team=${T.sessionValue(emp)}; Path=/; Max-Age=${T.WEEK}; HttpOnly; Secure; SameSite=Lax`,
      `pfs_name=${encodeURIComponent(emp.name)}; Path=/; Max-Age=${T.WEEK}; Secure; SameSite=Lax`
    ]);
  } catch (e) {
    return T.redirect(res, '/team-login?error=2');
  }
};
