// Signed-in employee changes their own password.
const T = require('./_team');

module.exports = async (req, res) => {
  if (req.method !== 'POST' || !T.configured()) return T.json(res, 400, { ok: false, error: 'Not available.' });
  try {
    const emp = await T.currentEmp(req);
    if (!emp) return T.json(res, 401, { ok: false, error: 'Please sign in again.' });
    const body = await T.readBody(req);
    const current = String(body.current || ''), next = String(body.next || '');
    if (!T.checkPassword(current, emp.salt, emp.hash)) return T.json(res, 400, { ok: false, error: 'Your current password is not right.' });
    if (next.length < 8) return T.json(res, 400, { ok: false, error: 'Use at least 8 characters.' });
    Object.assign(emp, T.hashPassword(next), { mustChange: false });
    await T.saveEmp(emp); // same session version, so they stay signed in
    return T.json(res, 200, { ok: true });
  } catch (e) {
    return T.json(res, 500, { ok: false, error: 'Something went wrong. Try again.' });
  }
};
