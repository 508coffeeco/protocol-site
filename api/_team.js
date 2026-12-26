// Shared helpers for the employee portal: database, password hashing, sessions.
// Files starting with "_" in /api are not public routes on Vercel.
//
// Environment variables (set in Vercel):
//   TEAM_PORTAL_SECRET   long random string used to sign logins
//   ADMIN_PASSWORD       Brenna's password for /team-admin
//   KV_REST_API_URL / KV_REST_API_TOKEN  (added automatically when Upstash Redis is connected)
const crypto = require('crypto');

const SECRET = () => process.env.TEAM_PORTAL_SECRET || '';
const DB_URL = () => process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL || '';
const DB_TOKEN = () => process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN || '';

function configured() { return !!(SECRET() && DB_URL() && DB_TOKEN()); }

async function redis(...cmd) {
  const r = await fetch(DB_URL(), {
    method: 'POST',
    headers: { Authorization: 'Bearer ' + DB_TOKEN(), 'Content-Type': 'application/json' },
    body: JSON.stringify(cmd)
  });
  const j = await r.json();
  if (j.error) throw new Error(j.error);
  return j.result;
}

async function getEmp(id) {
  const raw = id && /^[a-f0-9]{16}$/.test(id) ? await redis('GET', 'pfs:emp:' + id) : null;
  return raw ? JSON.parse(raw) : null;
}
async function saveEmp(emp) { await redis('SET', 'pfs:emp:' + emp.id, JSON.stringify(emp)); }

function hashPassword(pw, salt) {
  salt = salt || crypto.randomBytes(16).toString('hex');
  const hash = crypto.scryptSync(String(pw), salt, 32).toString('hex');
  return { salt, hash };
}
function checkPassword(pw, salt, hash) {
  const h = crypto.scryptSync(String(pw), salt, 32);
  const want = Buffer.from(hash, 'hex');
  return h.length === want.length && crypto.timingSafeEqual(h, want);
}

const WORDS = ['teal', 'shine', 'mop', 'clear', 'fresh', 'polish', 'glass', 'spark', 'bright', 'crisp', 'shield', 'tidy', 'buff', 'gleam', 'wave', 'coast', 'palm', 'bay', 'sun', 'harbor'];
function tempPassword() {
  const w = () => WORDS[crypto.randomInt(WORDS.length)];
  return `${w()}-${w()}-${crypto.randomInt(1000, 10000)}`;
}

function sign(text) { return crypto.createHmac('sha256', SECRET()).update(text).digest('hex'); }
const WEEK = 60 * 60 * 24 * 7;
function sessionValue(emp) {
  const payload = `${emp.id}.${emp.ver}.${Math.floor(Date.now() / 1000) + WEEK}`;
  return payload + '.' + sign('pfs-team-v2:' + payload);
}
function readSession(req) {
  const v = cookie(req, 'pfs_team');
  const parts = v.split('.');
  if (parts.length !== 4) return null;
  const payload = parts.slice(0, 3).join('.');
  const sig = Buffer.from(parts[3]);
  const good = Buffer.from(sign('pfs-team-v2:' + payload));
  if (sig.length !== good.length || !crypto.timingSafeEqual(sig, good)) return null;
  if (Number(parts[2]) < Date.now() / 1000) return null;
  return { id: parts[0], ver: Number(parts[1]) };
}
async function currentEmp(req) {
  const s = readSession(req);
  if (!s) return null;
  const emp = await getEmp(s.id);
  return emp && emp.active && emp.ver === s.ver ? emp : null;
}

function adminToken() { return sign('pfs-admin-v1:' + (process.env.ADMIN_PASSWORD || '')); }
function isAdmin(req) {
  if (!process.env.ADMIN_PASSWORD) return false;
  const v = Buffer.from(cookie(req, 'pfs_admin'));
  const good = Buffer.from(adminToken());
  return v.length === good.length && crypto.timingSafeEqual(v, good);
}

function cookie(req, name) {
  const m = (req.headers.cookie || '').match(new RegExp('(?:^|;\\s*)' + name + '=([^;]+)'));
  return m ? decodeURIComponent(m[1]) : '';
}

function readBody(req) {
  return new Promise(resolve => {
    if (req.body && typeof req.body === 'object') return resolve(req.body);
    if (typeof req.body === 'string') return resolve(parse(req.body));
    let data = '';
    req.on('data', c => { data += c; if (data.length > 2e4) req.destroy(); });
    req.on('end', () => resolve(parse(data)));
  });
  function parse(s) {
    try { return JSON.parse(s); } catch (e) {}
    try { return Object.fromEntries(new URLSearchParams(s)); } catch (e) { return {}; }
  }
}

function redirect(res, to, cookies) {
  if (cookies) res.setHeader('Set-Cookie', cookies);
  res.setHeader('Cache-Control', 'no-store');
  res.statusCode = 303;
  res.setHeader('Location', to);
  res.end();
}
function json(res, code, obj) {
  res.statusCode = code;
  res.setHeader('Content-Type', 'application/json');
  res.setHeader('Cache-Control', 'no-store');
  res.end(JSON.stringify(obj));
}

// Simple lockout: too many failed attempts on one key waits 15 minutes.
async function tooManyTries(key) { return Number(await redis('GET', 'pfs:fail:' + key) || 0) >= 8; }
async function noteFailure(key) { await redis('INCR', 'pfs:fail:' + key); await redis('EXPIRE', 'pfs:fail:' + key, 900); }
async function clearFailures(key) { await redis('DEL', 'pfs:fail:' + key); }

module.exports = {
  configured, redis, getEmp, saveEmp, hashPassword, checkPassword, tempPassword,
  sessionValue, currentEmp, adminToken, isAdmin, readBody, redirect, json,
  tooManyTries, noteFailure, clearFailures, WEEK
};
