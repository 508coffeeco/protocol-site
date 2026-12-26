// Records that the signed-in employee signed the portal acknowledgment (shown on /team-admin).
const T = require('./_team');

module.exports = async (req, res) => {
  if (req.method !== 'POST' || !T.configured()) return T.json(res, 400, { ok: false });
  try {
    const emp = await T.currentEmp(req);
    if (!emp) return T.json(res, 401, { ok: false });
    const body = await T.readBody(req);
    emp.ackAt = new Date().toISOString();
    emp.ackSignature = String(body.signature || '').slice(0, 80);
    await T.saveEmp(emp);
    return T.json(res, 200, { ok: true });
  } catch (e) {
    return T.json(res, 500, { ok: false });
  }
};
