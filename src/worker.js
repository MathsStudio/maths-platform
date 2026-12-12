import { page, json, redirect, withHeaders, sameOrigin, validEmail, randomToken, sha256, safeEqual, parseCookies, cookie, hashPassword, checkPassword } from './util.js';
import * as db from './db.js';
import { sendMail, sendBatch, adminResetMail, newsletterMail, personalMail, purchaseMail, cancelMail, verifyMail, loginMail, resetMail } from './mail.js';
import * as pg from './pages.js';
import { parseMail, readRaw } from './inbound.js';

const SESSION_SEC = 30 * 86400, VERIFY_SEC = 86400, LOGIN_SEC = 1800;
const ROLES = ['parent', 'teacher'];

async function readForm(request) {
  const ct = request.headers.get('Content-Type') || '';
  if (ct.includes('application/json')) { try { return await request.json(); } catch (e) { return {}; } }
  const o = {}; try { new URLSearchParams(await request.text()).forEach((v, k) => { o[k] = v; }); } catch (e) {}
  return o;
}
/* Progress from the browser is checked and merged: finished steps only ever add up, and best scores keep the higher value. */
/* Strengths Check data (key "sc"): plain JSON kept small and simple. Short keys, short strings,
   finite numbers, at most 5 levels deep and 60 KB; anything else is dropped. */
function cleanJson(v, d) {
  if (typeof v === 'number') return isFinite(v) ? v : undefined;
  if (typeof v === 'boolean') return v;
  if (typeof v === 'string') return v.slice(0, 80);
  if (d > 5 || !v || typeof v !== 'object') return undefined;
  if (Array.isArray(v)) { const a = []; for (const x of v.slice(0, 100)) { const c = cleanJson(x, d + 1); if (c !== undefined) a.push(c); } return a; }
  const o = {}; let n = 0;
  for (const k of Object.keys(v)) { if (!/^[A-Za-z0-9_]{1,8}$/.test(k) || ++n > 60) continue; const c = cleanJson(v[k], d + 1); if (c !== undefined) o[k] = c; }
  return o;
}
function cleanSc(v) { const c = cleanJson(v, 0); return c && !Array.isArray(c) && typeof c === 'object' && JSON.stringify(c).length <= 60000 ? c : undefined; }
/* skill tallies from everyday practice (key "sk"): { "skill name": [right, asked] } */
function cleanSk(v) {
  if (!v || typeof v !== 'object' || Array.isArray(v)) return undefined; const o = {}; let n = 0;
  for (const k of Object.keys(v)) { const x = v[k]; if (k.length > 60 || ++n > 400 || !Array.isArray(x) || x.length !== 2) continue; const a = Math.max(0, Math.min(1e6, Math.floor(+x[0] || 0))), b = Math.max(0, Math.min(1e6, Math.floor(+x[1] || 0))); o[k] = [Math.min(a, b), b]; }
  return o;
}
/* answers of finished sets (key "rv"): { "t404|medium|practise|2": { u: time, h: fingerprint of the questions, r: "1011…" right/wrong, a: [what was answered] } }.
   Only the newest 60 sets are kept so the saved progress stays small. */
function cleanRv(v) {
  if (!v || typeof v !== 'object' || Array.isArray(v)) return undefined; const o = {};
  for (const k of Object.keys(v)) {
    const x = v[k]; if (!/^t\d{1,4}\|(low|medium|high)\|(practise|practical)\|\d{1,2}$/.test(k) || !x || typeof x !== 'object' || !Array.isArray(x.a)) continue;
    if (typeof x.r !== 'string' || !/^[01]{1,20}$/.test(x.r) || !Number.isInteger(x.h) || !Number.isFinite(x.u)) continue;
    o[k] = { u: Math.floor(x.u), h: x.h, r: x.r, a: x.a.slice(0, 20).map(i => Number.isInteger(i) && i >= 0 && i < 12 ? i : String(i).slice(0, 30)) };
  }
  return pruneRv(o);
}
function pruneRv(o) { const ks = Object.keys(o).sort((a, b) => o[b].u - o[a].u); for (const k of ks.slice(60)) delete o[k]; return o; }
function cleanProgress(p) {
  const out = {}; if (!p || typeof p !== 'object') return out; let n = 0;
  if (p.sc !== undefined) { const c = cleanSc(p.sc); if (c) out.sc = c; }
  if (p.sk !== undefined) { const c = cleanSk(p.sk); if (c) out.sk = c; }
  if (p.rv !== undefined) { const c = cleanRv(p.rv); if (c && Object.keys(c).length) out.rv = c; }
  for (const k of Object.keys(p)) {
    if (!/^t\d{1,4}$/.test(k) || ++n > 400) continue;
    const v = p[k]; if (!v || typeof v !== 'object') continue;
    const steps = {}; let c = 0;
    if (v.steps && typeof v.steps === 'object') for (const s of Object.keys(v.steps)) { if (++c > 80) break; if (v.steps[s] === true && /^[\w:.\-]{1,40}$/.test(s)) steps[s] = true; }
    const o = { steps }; if (typeof v.best === 'number' && isFinite(v.best)) o.best = Math.max(0, Math.min(100000, v.best));
    if (v.sets && typeof v.sets === 'object') {   /* finished sets of Practice and Real-life: { 'level|step': [set numbers] } */
      const sets = {}; let kc = 0;
      for (const key of Object.keys(v.sets)) {
        if (++kc > 12 || !/^(low|medium|high)\|(practise|practical)$/.test(key) || !Array.isArray(v.sets[key])) continue;
        sets[key] = [...new Set(v.sets[key].filter(i => Number.isInteger(i) && i >= 0 && i < 20))].sort((x, y) => x - y);
      }
      if (Object.keys(sets).length) o.sets = sets;
    }
    out[k] = o;
  }
  return out;
}
function mergeProgress(a, b) {
  const out = cleanProgress(a);
  for (const [k, v] of Object.entries(cleanProgress(b))) {
    if (k === 'sc') { if (!out.sc || !((out.sc.u || 0) > (v.u || 0))) out.sc = v; continue; }   /* the newer save wins */
    if (k === 'rv') { out.rv = out.rv || {}; for (const [q, x] of Object.entries(v)) if (!out.rv[q] || out.rv[q].u <= x.u) out.rv[q] = x; pruneRv(out.rv); continue; }   /* the latest attempt of a set wins */
    if (k === 'sk') { out.sk = out.sk || {}; for (const [t, x] of Object.entries(v)) if (!out.sk[t] || out.sk[t][1] <= x[1]) out.sk[t] = x; continue; }
    const o = out[k] = out[k] || { steps: {} }; Object.assign(o.steps, v.steps);
    if (v.sets) { o.sets = o.sets || {}; for (const [key, arr] of Object.entries(v.sets)) o.sets[key] = [...new Set([...(o.sets[key] || []), ...arr])].sort((x, y) => x - y); }
    if (typeof v.best === 'number' && !(o.best >= v.best)) o.best = v.best;
  }
  return out;
}
async function progressApi(request, env, user, url) {
  if (!user) return json({ error: 'Sign in first.' }, 401);
  /* With ?learner=ID the progress belongs to that child's profile; without it, to the account (older behaviour). */
  const lid = url && url.searchParams.get('learner');
  let learner = 0;
  if (lid) {
    learner = /^\d{1,9}$/.test(lid) ? Number(lid) : 0;
    if (!learner || !(await db.ownsLearner(env, user.id, learner))) return json({ error: 'Profile not found.' }, 404);
  }
  const read = () => learner ? db.getLearnerProgress(env, learner) : db.getProgress(env, user.id);
  const write = (o) => learner ? db.putLearnerProgress(env, user.id, learner, o) : db.putProgress(env, user.id, o);
  if (request.method === 'GET') return json({ progress: await read() });
  if (!(request.headers.get('Content-Type') || '').includes('application/json')) return json({ error: 'Bad request.' }, 400);
  const text = await request.text(); if (text.length > 200000) return json({ error: 'Too large.' }, 413);
  let b; try { b = JSON.parse(text); } catch (e) { return json({ error: 'Bad request.' }, 400); }
  const next = b && b.replace === true ? cleanProgress(b.progress) : mergeProgress(await read(), b && b.progress);
  await write(next);
  return json({ progress: next });
}
/* Child profiles: first name or nickname plus an avatar, up to four per account. Every change is a POST, so it is origin-checked. */
const LEARNER_NAME = /^[\p{L}\p{N}][\p{L}\p{N} .'\-]{0,19}$/u;
async function learnersApi(request, env, user) {
  if (!user) return json({ error: 'Sign in first.' }, 401);
  if (request.method === 'GET') return json({ learners: await db.listLearners(env, user.id), avatars: db.AVATARS, max: db.MAX_LEARNERS });
  const b = await readForm(request), action = String(b.action || '');
  const name = String(b.name || '').trim().replace(/\s+/g, ' '), avatar = String(b.avatar || '');
  const id = /^\d{1,9}$/.test(String(b.id || '')) ? Number(b.id) : 0;
  if (action === 'add' || action === 'update') {
    if (!LEARNER_NAME.test(name)) return json({ error: 'Use a first name or nickname, up to 20 letters or numbers.' }, 400);
    if (!db.AVATARS.includes(avatar)) return json({ error: 'Choose one of the avatars.' }, 400);
  }
  if (action === 'add') {
    if ((await db.listLearners(env, user.id)).length >= db.MAX_LEARNERS) return json({ error: 'You can add up to ' + db.MAX_LEARNERS + ' children on one account.' }, 400);
    await db.addLearner(env, user.id, name, avatar);
  } else if (action === 'update' || action === 'delete') {
    if (!id || !(await db.ownsLearner(env, user.id, id))) return json({ error: 'Profile not found.' }, 404);
    if (action === 'update') await db.updateLearner(env, user.id, id, name, avatar); else await db.deleteLearner(env, user.id, id);
  } else return json({ error: 'Bad request.' }, 400);
  return json({ learners: await db.listLearners(env, user.id) });
}
function ip(request) { return request.headers.get('CF-Connecting-IP') || 'local'; }
async function currentUser(env, request) {
  const t = parseCookies(request).ms_session; if (!t) return null;
  const u = await db.sessionUser(env, await sha256(t));
  if (u && isOwner(env, u.email)) u.plan = 'owner';              // owners always have full access
  return u;
}
export function isOwner(env, email) {
  return String(env.OWNER_EMAILS || '').toLowerCase().split(/[\s,;]+/).filter(Boolean).includes(String(email || '').toLowerCase());
}
async function emailLink(env, request, user, marketing) {
  const verified = !!user.verified_at, purpose = verified ? 'login' : 'verify', token = randomToken();
  await db.saveToken(env, await sha256(token), user.id, purpose, marketing, verified ? LOGIN_SEC : VERIFY_SEC);
  const link = new URL(request.url).origin + (verified ? '/auth/verify?t=' : '/welcome/?t=') + token;
  const m = verified ? loginMail(link) : verifyMail(link);
  await sendMail(env, user.email, m.subject, m.text, m.html);
}
async function startSession(env, request, userId) {
  const t = randomToken();
  await db.saveSession(env, await sha256(t), userId, SESSION_SEC);
  return cookie('ms_session', t, request, SESSION_SEC);
}

async function signup(request, env) {
  const b = await readForm(request);
  if (b.website) return json({ ok: true });                       // hidden field: bots fill it in
  const email = String(b.email || '').trim().toLowerCase();
  if (!validEmail(email)) return json({ error: 'Please enter a valid email address.' }, 400);
  const role = ROLES.includes(b.role) ? b.role : null, year = pg.YEARS.includes(b.year) ? b.year : null;
  if (!role || !year) return json({ error: 'Please choose parent or teacher, and a year group.' }, 400);
  if (!env.RESEND_API_KEY || !env.FROM_EMAIL) return json({ error: 'Sign-up is not open yet. Please try again soon.' }, 503);
  const marketing = b.marketing === true || b.marketing === 'on' || b.marketing === '1' || b.marketing === 'true';
  if (!(await db.rateOk(env, 'ipS:' + ip(request), 60, 3600)) || !(await db.rateOk(env, 'em1:' + email, 1, 60)) || !(await db.rateOk(env, 'em2:' + email, 6, 86400)))
    return json({ error: 'Too many tries. Please wait a few minutes and try again.' }, 429);
  let u = await db.userByEmail(env, email);
  if (u && u.verified_at) return json({ error: 'This email is already registered. Please go to Sign in to get your sign-in link.' }, 409);
  if (!u) { const r = await db.createUser(env, email, role, year, randomToken(24)); u = await db.userById(env, r.id); }
  else if (!u.verified_at) await db.setYearRole(env, u.id, role, year);
  try { await emailLink(env, request, u, marketing); }
  catch (e) { return json({ error: 'We could not send the email. Please try again soon.' }, 502); }
  if (Math.random() < 0.02) await db.cleanup(env);
  return json({ ok: true });                                      // same answer whether or not the address already existed
}
async function login(request, env) {
  const b = await readForm(request), email = String(b.email || '').trim().toLowerCase(), pw = String(b.password || '');
  if (!validEmail(email) || !pw) return json({ error: 'Please enter your email and password.' }, 400);
  if (!(await db.rateOk(env, 'ipL:' + ip(request), 100, 3600)) || !(await db.rateOk(env, 'lg:' + email, 10, 900)))
    return json({ error: 'Too many tries. Please wait a few minutes and try again.' }, 429);
  const u = await db.userByEmail(env, email);
  if (u && !u.pw && !u.verified_at) {
    if (!env.RESEND_API_KEY || !env.FROM_EMAIL) return json({ error: 'Sign-in is not open yet. Please try again soon.' }, 503);
    if (await db.rateOk(env, 'em1:' + email, 1, 60)) { try { await emailLink(env, request, u, false); } catch (e) { return json({ error: 'We could not send the email. Please try again soon.' }, 502); } }
    return json({ error: 'Please confirm your email first. We have sent you a new link, and you will choose your password there.' }, 403);
  }
  if (u && !u.pw) return json({ error: 'This account has no password yet. Press “Forgot your password?” to choose one.' }, 401);
  if (!u || !(await checkPassword(pw, u.pw))) return json({ error: 'That email and password do not match. Check them, or press “Forgot your password?”.' }, 401);
  if (!u.verified_at) {
    if (!env.RESEND_API_KEY || !env.FROM_EMAIL) return json({ error: 'Sign-in is not open yet. Please try again soon.' }, 503);
    if (await db.rateOk(env, 'em1:' + email, 1, 60)) { try { await emailLink(env, request, u, false); } catch (e) { return json({ error: 'We could not send the email. Please try again soon.' }, 502); } }
    return json({ error: 'Please confirm your email first. We have sent you a new confirmation link.' }, 403);
  }
  await db.markLogin(env, u.id);
  return json({ ok: true, next: '/app/' }, 200, { 'Set-Cookie': await startSession(env, request, u.id) });
}
async function forgot(request, env) {
  const b = await readForm(request), email = String(b.email || '').trim().toLowerCase();
  if (!validEmail(email)) return json({ error: 'Please enter a valid email address.' }, 400);
  if (!env.RESEND_API_KEY || !env.FROM_EMAIL) return json({ error: 'This is not open yet. Please try again soon.' }, 503);
  if (!(await db.rateOk(env, 'ipF:' + ip(request), 40, 3600)) || !(await db.rateOk(env, 'em1:' + email, 1, 60)) || !(await db.rateOk(env, 'em2:' + email, 6, 86400)))
    return json({ error: 'Too many tries. Please wait a few minutes and try again.' }, 429);
  const u = await db.userByEmail(env, email);
  if (u) {
    try {
      const token = randomToken(); await db.saveToken(env, await sha256(token), u.id, 'reset', false, LOGIN_SEC);
      const m = resetMail(new URL(request.url).origin + '/reset/?t=' + token);
      await sendMail(env, u.email, m.subject, m.text, m.html);
    } catch (e) { return json({ error: 'We could not send the email. Please try again soon.' }, 502); }
  }
  return json({ ok: true });
}
async function reset(request, env) {
  const b = await readForm(request), tok = String(b.t || ''), pw = String(b.password || '');
  if (pw.length < 8) return json({ error: 'Please choose a password with at least 8 characters.' }, 400);
  if (pw.length > 200) return json({ error: 'That password is too long.' }, 400);
  const row = tok ? await db.useToken(env, await sha256(tok)) : null;
  if (!row || (row.purpose !== 'reset' && row.purpose !== 'verify')) return json({ error: 'This link has already been used or has run out. Please ask for a new one.' }, 400);
  await db.setPassword(env, row.user_id, await hashPassword(pw));
  await db.confirmUser(env, row.user_id, !!row.marketing);        // the link went to their inbox, so the email is confirmed too
  return json({ ok: true, next: '/app/' }, 200, { 'Set-Cookie': await startSession(env, request, row.user_id) });
}
async function verifyPost(request, env) {
  const b = await readForm(request), tok = String(b.t || '');
  const row = tok ? await db.useToken(env, await sha256(tok)) : null;
  if (!row) return page(pg.message('Link not valid', 'This link has already been used or has run out. <a href="/login/">Sign in</a> and we will send you a new confirmation link if you still need one.'), 400);
  await db.confirmUser(env, row.user_id, !!row.marketing);
  return redirect('/app/', { 'Set-Cookie': await startSession(env, request, row.user_id) });
}

/* sign-ups plus the paid or gifted years each person can open right now (owners get everything) */
/* Request a lesson: subscribers (anyone with a paid or gifted year) ask for help with a topic.
   Saved for the admin page and emailed to the support inbox, with Reply going straight to the parent. */
async function lessonRequest(request, env, user) {
  if (!user) return json({ error: 'Please sign in first.' }, 401);
  const years = (await passesOf(env, user)).map(x => x.year), owner = user.plan === 'owner';
  if (!years.length && !owner) return json({ error: 'Request a lesson is for subscribers. Unlock a year to use it.' }, 403);
  const b = await readForm(request), clean = v => String(v || '').replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f]/g, '').trim();
  const year = clean(b.year).slice(0, 3), topic = clean(b.topic).replace(/\s+/g, ' ').slice(0, 100), details = clean(b.details).slice(0, 500);
  if (!(owner ? pg.YEARS.includes(year) : years.includes(year))) return json({ error: 'Please choose one of your year groups.' }, 400);
  if (topic.length < 2) return json({ error: 'Please write the topic you need help with.' }, 400);
  if (!(await db.rateOk(env, 'lessonreq:' + user.id, 5, 86400))) return json({ error: 'You have sent a few requests today already. Please try again tomorrow, or email info@mathsstudio.co.uk.' }, 429);
  await db.addLessonRequest(env, user.id, user.email, year, topic, details);
  const to = env.SUPPORT_EMAIL || 'info@mathsstudio.co.uk';
  const body = 'Lesson request from the Request a lesson page.\n\nAccount email: ' + user.email + '\nYear group: ' + year + '\nTopic: ' + topic + '\nPaid years: ' + (years.join(', ') || (owner ? 'owner' : 'none')) + '\n\nDetails:\n' + (details || '(none)') + '\n\nReply to this email to write to them. All requests are listed on the admin page.';
  try { await sendMail(env, to, 'Lesson request: ' + year + ' · ' + topic, body, undefined, user.email); } catch (e) { /* saved already; it still shows on the admin page */ }
  return json({ ok: true, email: user.email, year, topic });
}

function adminCookie(v, request, maxAge) { return 'ms_admin=' + v + '; Path=/admin; HttpOnly; SameSite=Strict; Max-Age=' + maxAge + (new URL(request.url).protocol === 'https:' ? '; Secure' : ''); }
async function adminHtml(env, rows, o) { o = o || {}; o.mails = await db.listMails(env); o.mails.inbox = await db.listInbox(env); return pg.admin(rows, o); }
async function adminRows(env) { return (await db.adminList(env)).map(r => Object.assign(r, { owner: isOwner(env, r.email) })); }

/* the admin password: the one chosen through "Forgot password" if there is one, otherwise the ADMIN_PASSWORD secret from Cloudflare */
async function adminPwOk(env, pw) {
  const stored = await db.adminPwHash(env);
  return stored ? await checkPassword(pw, stored) : safeEqual(pw, env.ADMIN_PASSWORD);
}
/* where the reset link goes: the owner accounts that have verified their email, else the address mail is forwarded to */
async function ownerEmails(env) {
  const owners = String(env.OWNER_EMAILS || '').toLowerCase().split(/[\s,;]+/).filter(Boolean), ok = owners.length ? await db.verifiedUserEmails(env, owners) : [];
  return ok.length ? ok : (env.FORWARD_TO ? [String(env.FORWARD_TO).trim()] : []);
}
async function adminForgot(request, env, url) {
  if (request.method === 'GET') return page(pg.adminForgot());
  if (!sameOrigin(request)) return json({ error: 'Not allowed' }, 403);
  const same = 'If an owner email address is set up, a reset link is on its way. It works once and lasts 30 minutes.';
  if (!(await db.rateOk(env, 'adminforgot', 3, 3600))) return page(pg.adminForgot(same));
  const to = await ownerEmails(env);
  if (to.length) { const t = randomToken(); await db.addAdminReset(env, await sha256(t), Math.floor(Date.now() / 1000) + 1800); const m = adminResetMail(new URL(request.url).origin + '/admin/reset?t=' + t); try { await sendMail(env, to, m.subject, m.text, m.html); } catch (e) { console.error('admin reset mail failed', e && e.stack || e); } }
  return page(pg.adminForgot(same));
}
async function adminReset(request, env, url) {
  if (request.method === 'GET') { const t = String(url.searchParams.get('t') || ''); return (t && await db.adminResetOk(env, await sha256(t))) ? page(pg.adminReset(t)) : page(pg.adminForgot('That link has expired or was already used. Ask for a new one.')); }
  if (!sameOrigin(request)) return json({ error: 'Not allowed' }, 403);
  const b = await readForm(request), t = String(b.t || ''), pw = String(b.password || '');
  if (!t || !(await db.adminResetOk(env, await sha256(t)))) return page(pg.adminForgot('That link has expired or was already used. Ask for a new one.'));
  if (pw.length < 10) return page(pg.adminReset(t, 'Please use at least 10 characters.'));
  if (pw !== String(b.password2 || '')) return page(pg.adminReset(t, 'The two passwords are not the same.'));
  await db.setAdminPw(env, await hashPassword(pw));
  return page(pg.message('Password changed', 'Your new admin password is saved and you are signed out everywhere. <a href="/admin">Sign in</a>.'));
}
async function admin(request, env, url) {
  if (!env.ADMIN_PASSWORD) return page(pg.message('Admin locked', 'The admin password has not been set yet.'), 503);
  const h = request.headers.get('Authorization') || '', ok0 = await (async () => { try { if (!h.startsWith('Basic ')) return false; const s = atob(h.slice(6)), i = s.indexOf(':'); return await adminPwOk(env, s.slice(i + 1)); } catch (e) { return false; } })();
  if (!(await db.rateOkPeek(env, 'adminfail:' + ip(request), 10, 900))) return new Response('Too many wrong tries. Wait 15 minutes.', { status: 429, headers: { 'Cache-Control': 'no-store' } });
  /* the admin sign-in page: a normal form (no browser pop-up); a right password sets a 12-hour admin cookie */
  if (url.pathname === '/admin/login' && request.method === 'POST') {
    if (!sameOrigin(request)) return json({ error: 'Not allowed' }, 403);
    const b = await readForm(request);
    if (!(await adminPwOk(env, String(b.password || '')))) { await db.rateOk(env, 'adminfail:' + ip(request), 1000, 900); return page(pg.adminLogin('That password is not right. Please try again.'), 401); }
    const t = randomToken(); await db.addAdminSession(env, await sha256(t), Math.floor(Date.now() / 1000) + 12 * 3600);
    return redirect('/admin/', { 'Set-Cookie': adminCookie(t, request, 12 * 3600) });
  }
  if (url.pathname === '/admin/forgot') return await adminForgot(request, env, url);
  if (url.pathname === '/admin/reset') return await adminReset(request, env, url);
  const at = parseCookies(request).ms_admin, ok = ok0 || (!!at && await db.adminSessionOk(env, await sha256(at)));
  const out = (() => { try { return h.startsWith('Basic ') && atob(h.slice(6)).startsWith('logged-out:'); } catch (e) { return false; } })();   // the dummy login left by Log out is not a wrong try
  if (!ok && h && !out) await db.rateOk(env, 'adminfail:' + ip(request), 1000, 900);   // only wrong passwords count
  if (!ok) return page(pg.adminLogin(), 401);
  if (url.pathname === '/admin/newsletter' && request.method === 'POST') return await newsletter(request, env);
  if (url.pathname === '/admin/email' && request.method === 'POST') return await directEmail(request, env);
  if (url.pathname === '/admin/email/delete' && request.method === 'POST') return await deleteDraft(request, env);
  if (url.pathname === '/admin/email/delete-sent' && request.method === 'POST') return await deleteSent(request, env);
  if (url.pathname === '/admin/inbox' && request.method === 'POST') return await inboxAction(request, env);
  if (url.pathname === '/admin/revoke' && request.method === 'POST') return await revoke(request, env);
  if (url.pathname === '/admin/grant' && request.method === 'POST') return await grant(request, env);
  if (url.pathname === '/admin/reply' && request.method === 'POST') return await replyRequest(request, env);
  const rows = await adminRows(env);
  if (url.pathname === '/admin/export.csv')
    return withHeaders(new Response(pg.csv(rows), { headers: { 'Content-Type': 'text/csv; charset=utf-8', 'Content-Disposition': 'attachment; filename="mathsstudio-signups.csv"', 'Cache-Control': 'no-store', 'X-Robots-Tag': 'noindex' } }));
  return page(await adminHtml(env, rows, { note: String(url.searchParams.get('note') || '').slice(0, 300), hl: String(url.searchParams.get('hl') || '').slice(0, 200), emNote: String(url.searchParams.get('em') || '').slice(0, 300), em: (await draftToForm(env, url.searchParams.get('draft'))) || (await replyToForm(env, url.searchParams.get('reply'))), log: await db.recentNewsletters(env), reqs: await db.recentLessonRequests(env) }));
}


async function replyToForm(env, id) {
  const n = parseInt(id, 10); if (!n) return undefined;
  const m = await db.getInbox(env, n); if (!m) return undefined;
  const q = String(m.body || '').split('\n').map(l => '> ' + l).join('\n');
  return { id: 0, replyId: m.id, subject: /^re:/i.test(m.subject) ? m.subject : 'Re: ' + m.subject, body: '\n\n\nOn ' + String(m.received_at).slice(0, 10) + ', ' + (m.from_name ? m.from_name + ' <' + m.from_email + '>' : m.from_email) + ' wrote:\n' + q, to: [], other: m.from_email, cc: '', bcc: '' };
}
async function inboxAction(request, env) {
  if (!sameOrigin(request)) return json({ error: 'Not allowed' }, 403);
  const b = await readForm(request), what = ['read', 'unread', 'delete'].includes(b.what) ? b.what : 'read';
  await db.setInbox(env, parseInt(b.id, 10) || 0, what);
  return redirect('/admin?em=' + encodeURIComponent(what === 'delete' ? 'Message deleted.' : what === 'read' ? 'Marked as read.' : 'Marked as unread.') + '#inbox');
}
async function draftToForm(env, id) {
  const n = parseInt(id, 10); if (!n) return undefined;
  const d = await db.getMail(env, n); if (!d || d.kind !== 'draft') return undefined;
  return { id: d.id, subject: d.subject, body: d.body, to: [], other: d.to_list, cc: d.cc_list, bcc: d.bcc_list };
}
async function newsletter(request, env) {
  if (!sameOrigin(request)) return json({ error: 'Not allowed' }, 403);
  const b = await readForm(request), origin = new URL(request.url).origin;
  const subject = String(b.subject || '').trim().slice(0, 150), body = String(b.body || '').trim().slice(0, 20000);
  const audience = pg.YEARS.includes(b.audience) ? b.audience : '';
  const rows = await adminRows(env), done = async note => page(await adminHtml(env, rows, { note, subject, body, audience, log: await db.recentNewsletters(env) }));
  if (!subject || !body) return done('Please write a subject and a message first.');
  if (b.action === 'test') {
    const to = String(b.test_to || '').trim().toLowerCase();
    if (!validEmail(to)) return done('Please type the email address to send the test to.');
    const m = newsletterMail('[Test] ' + subject, body, origin + '/unsubscribe');
    try { await sendMail(env, to, m.subject, m.text, m.html); } catch (e) { return done('The test email could not be sent. Check that email sending is set up.'); }
    return done('Test sent to ' + to + '. Check your inbox, then send to everyone.');
  }
  if (b.action !== 'send' || b.confirm !== '1') return done('Tick the box to confirm before sending to everyone.');
  if (!(await db.rateOk(env, 'newsletter', 4, 3600))) return done('Too many sends in the last hour. Please wait a little.');
  const list = (await db.marketingList(env, audience)).slice(0, 4000);
  if (!list.length) return done('Nobody has opted in for that group yet, so nothing was sent.');
  let sent = 0, failed = 0;
  for (let i = 0; i < list.length; i += 100) {
    const chunk = list.slice(i, i + 100), items = chunk.map(u => {
      const link = origin + '/unsubscribe?t=' + encodeURIComponent(u.unsub_token), m = newsletterMail(subject, body, link);
      return { to: u.email, subject: m.subject, text: m.text, html: m.html, headers: { 'List-Unsubscribe': '<' + link + '>' } };
    });
    let ok = false; try { ok = await sendBatch(env, items); } catch (e) {}
    if (ok) sent += chunk.length; else failed += chunk.length;
  }
  await db.logNewsletter(env, subject, audience || 'everyone', sent, failed);
  return page(await adminHtml(env, rows, { note: 'Sent to ' + sent + ' people' + (failed ? ', ' + failed + ' could not be sent (try again later for them).' : '.'), log: await db.recentNewsletters(env) }));
}

/* an email from info@ to people the owner picks (accounts ticked on the list, or any typed address), with optional CC, BCC and attachments */
const MAIL_BLOCKED = /\.(exe|bat|cmd|com|scr|js|jar|msi|vbs|ps1|dll|apk)$/i, MAIL_MAX_FILES = 5, MAIL_MAX_BYTES = 10 * 1024 * 1024;
function b64(buf) { const a = new Uint8Array(buf); let s = ''; for (let i = 0; i < a.length; i += 0x8000) s += String.fromCharCode.apply(null, a.subarray(i, i + 0x8000)); return btoa(s); }
async function directEmail(request, env) {
  if (!sameOrigin(request)) return json({ error: 'Not allowed' }, 403);
  const fd = await request.formData(), get = k => String(fd.get(k) || '');
  const subject = get('subject').trim().slice(0, 150), body = get('body').trim().slice(0, 20000), draftId = parseInt(get('draft_id'), 10) || 0, replyId = parseInt(get('reply_id'), 10) || 0, asDraft = get('action') === 'draft';
  const list = k => get(k).split(/[\s,;]+/).map(x => x.trim().toLowerCase()).filter(Boolean);
  const picked = fd.getAll('to').map(x => String(x).trim().toLowerCase());
  const typed = list('to_other'), cc = list('cc'), bcc = list('bcc');
  const rows = await adminRows(env);
  const back = async (note, keep) => page(await adminHtml(env, rows, Object.assign({ emNote: note }, keep ? { em: { id: draftId, replyId, subject, body, to: picked, other: get('to_other'), cc: get('cc'), bcc: get('bcc') } } : {})));
  const done = (note, tab) => redirect('/admin?em=' + encodeURIComponent(note) + '#' + tab);
  const files = fd.getAll('files').filter(f => f && typeof f === 'object' && f.size > 0), names = files.map(f => String(f.name || 'file').replace(/[\r\n"\\/]/g, '_').slice(0, 120));
  const toAll = Array.from(new Set(picked.filter(validEmail).concat(typed.filter(validEmail))));
  if (asDraft) {
    /* a draft keeps the words and the people, not the attached files */
    await db.saveMail(env, { id: draftId || 0, kind: 'draft', to: toAll.concat(typed.filter(x => !validEmail(x))).join(', '), cc: cc.join(', '), bcc: bcc.join(', '), subject, body });
    return done('Draft saved.' + (files.length ? ' Files are not kept in drafts, so attach them again when you send.' : ''), 'drafts');
  }
  const bad = typed.concat(cc, bcc).filter(x => !validEmail(x));
  if (bad.length) return back('This does not look like an email address: ' + bad[0], true);
  const to = toAll;
  const ccs = Array.from(new Set(cc.filter(x => !to.includes(x)))), bccs = Array.from(new Set(bcc.filter(x => !to.includes(x) && !ccs.includes(x))));
  if (!to.length) return back('Choose at least one person for To, or type an email address.', true);
  if (to.length + ccs.length + bccs.length > 50) return back('Please send to 50 people or fewer at a time. For everyone, use the newsletter.', true);
  if (!subject || !body) return back('Please write a subject and a message first.', true);
  const total = files.reduce((n, f) => n + f.size, 0);
  if (files.length > MAIL_MAX_FILES) return back('Please attach ' + MAIL_MAX_FILES + ' files or fewer.', true);
  if (files.some(f => MAIL_BLOCKED.test(f.name))) return back('This type of file cannot be attached: ' + files.find(f => MAIL_BLOCKED.test(f.name)).name, true);
  if (total > MAIL_MAX_BYTES) return back('The attachments are too big (' + (total / 1048576).toFixed(1) + ' MB). The limit is ' + (MAIL_MAX_BYTES / 1048576) + ' MB in total.', true);
  if (!(await db.rateOk(env, 'direct', 200, 3600))) return back('Too many emails in the last hour. Please wait a little.', true);
  const attachments = []; for (let i = 0; i < files.length; i++) attachments.push({ filename: names[i], content: b64(await files[i].arrayBuffer()) });
  const m = personalMail(subject, body), reply = 'info@mathsstudio.co.uk';
  let sent = 0, failed = [];
  /* one normal email, like Gmail: To and CC people can see each other, BCC people are hidden */
  const orig = replyId ? await db.getInbox(env, replyId) : null, headers = orig && orig.message_id ? { 'In-Reply-To': orig.message_id, References: orig.message_id } : undefined;
  try { await sendMail(env, to, m.subject, m.text, m.html, reply, { cc: ccs, bcc: bccs, attachments, headers }); sent = to.length + ccs.length + bccs.length; } catch (e) { failed = to.concat(ccs, bccs); }
  if (sent) { await db.saveMail(env, { kind: 'sent', to: to.join(', '), cc: ccs.join(', '), bcc: bccs.join(', '), subject, body, files: names.join('\n'), sent }); if (draftId) await db.deleteDraft(env, draftId); if (orig) await db.setInbox(env, orig.id, 'read'); }
  else return back('Nothing was sent. Could not send to: ' + failed.join(', ') + '. Your message is kept here, so you can try again.', true);
  return done('Sent from info@mathsstudio.co.uk to ' + sent + (sent === 1 ? ' person' : ' people') + (ccs.length || bccs.length ? ' (' + to.length + ' To' + (ccs.length ? ', ' + ccs.length + ' CC' : '') + (bccs.length ? ', ' + bccs.length + ' BCC' : '') + ')' : '') + (attachments.length ? ' with ' + attachments.length + ' attachment' + (attachments.length === 1 ? '' : 's') : '') + '.', 'sent');
}
async function deleteSent(request, env) {
  if (!sameOrigin(request)) return json({ error: 'Not allowed' }, 403);
  const fd = await request.formData(), n = await db.deleteSent(env, fd.getAll('ids').map(x => parseInt(x, 10)));
  return redirect('/admin?em=' + encodeURIComponent(n ? 'Deleted ' + n + ' sent email' + (n === 1 ? '' : 's') + '.' : 'Nothing was selected.') + '#sent');
}
async function deleteDraft(request, env) {
  if (!sameOrigin(request)) return json({ error: 'Not allowed' }, 403);
  const b = await readForm(request); await db.deleteDraft(env, parseInt(b.id, 10) || 0);
  return redirect('/admin?em=' + encodeURIComponent('Draft deleted.') + '#drafts');
}

/* answers a lesson request from the admin page: emails the parent from info@ and marks the request as replied */
async function replyRequest(request, env) {
  if (!sameOrigin(request)) return json({ error: 'Not allowed' }, 403);
  const b = await readForm(request), id = Number(b.id), body = String(b.body || '').trim().slice(0, 20000);
  const back = async note => page(await adminHtml(env, await adminRows(env), { log: await db.recentNewsletters(env), reqs: await db.recentLessonRequests(env), reqNote: note, reqOpen: id, reqBody: body }));
  const rq = id ? await db.lessonRequest(env, id) : null;
  if (!rq) return await back('That request could not be found.');
  if (!body) return await back('Please write your reply first.');
  if (!(await db.rateOk(env, 'direct', 200, 3600))) return await back('Too many emails in the last hour. Please wait a little.');
  const m = personalMail('Re: your lesson request: ' + rq.year + ' · ' + rq.topic, body);
  try { await sendMail(env, rq.email, m.subject, m.text, m.html, 'info@mathsstudio.co.uk'); } catch (e) { return await back('The reply could not be sent. Check that email sending is set up, then try again.'); }
  await db.markLessonReplied(env, id, body);
  return page(await adminHtml(env, await adminRows(env), { log: await db.recentNewsletters(env), reqs: await db.recentLessonRequests(env), reqNote: 'Reply sent to ' + rq.email + '.' }));
}

/* gives free access (one year group or all) to an existing account, for a chosen length of time */
async function grant(request, env) {
  if (!sameOrigin(request)) return new Response('Bad request', { status: 400 });
  const b = await readForm(request), email = String(b.email || '').trim().toLowerCase(), year = String(b.year || ''), months = { '1': 31, '3': 92, '12': 365, '60': 1826 }[String(b.months || '12')];
  const rows = await adminRows(env), done = async note => redirect('/admin?note=' + encodeURIComponent(note) + (email ? '&hl=' + encodeURIComponent(email) : '') + '#people');   /* back to a fresh /admin, so a refresh never repeats the change */
  const list = year === 'ALL' ? PAY_YEARS : PAY_YEARS.includes(year) ? [year] : [];
  if (!list.length || !email || !months) return await done('Enter an email, choose a year (or All years) and a length of time.');
  const u = rows.find(r => String(r.email).toLowerCase() === email);
  if (!u) return await done('No account found for ' + email + '. They need to sign up and verify their email first.');
  for (const y of list) await db.grantPass(env, u.id, y, months);
  return await done('Gave ' + email + ' ' + (year === 'ALL' ? 'all years' : year) + ' access for ' + { 31: '1 month', 92: '3 months', 365: '12 months', 1826: '5 years' }[months] + '.');
}

/* removes a paid year from someone (after a refund). Cancelling a monthly plan itself is done in the Stripe dashboard. */
async function revoke(request, env) {
  if (!sameOrigin(request)) return new Response('Bad request', { status: 400 });
  const b = await readForm(request), email = String(b.email || '').trim().toLowerCase(), year = String(b.year || '');
  const rows = await adminRows(env), done = async note => redirect('/admin?note=' + encodeURIComponent(note) + (email ? '&hl=' + encodeURIComponent(email) : '') + '#people');   /* back to a fresh /admin, so a refresh never repeats the change */
  if (!PAY_YEARS.includes(year) || !email) return await done('Enter an email and choose a year.');
  const u = rows.find(r => String(r.email).toLowerCase() === email);
  if (!u) return await done('No account found for ' + email + '.');
  const n = await db.revokePass(env, u.id, year);
  return await done(n ? 'Removed ' + year + ' access for ' + email + '. If it was a monthly plan, also cancel it in the Stripe dashboard.' : email + ' had no paid ' + year + ' access.');
}

/* ---- Payments: Stripe Checkout (card, plus PayPal/Apple Pay/Google Pay if switched on in the Stripe dashboard) ---- */
const PRICE_PENCE = 2000, MONTH_PENCE = 299, GRACE = 2 * 86400, PAY_YEARS = ['P4', 'P5', 'P6', 'P7', 'S1', 'S2', 'S3'];   /* P2 and P3 are free for everyone */
async function checkout(request, env, user) {
  if (!env.STRIPE_SECRET_KEY) return json({ error: 'Payments are not open yet.' }, 503);
  if (!user) return json({ error: 'Please sign in first.' }, 401);
  const b = await readForm(request), year = String(b.year || ''), monthly = b.plan === 'month';
  if (!PAY_YEARS.includes(year)) return json({ error: 'Unknown year group.' }, 400);
  const origin = new URL(request.url).origin, f = new URLSearchParams();
  f.set('mode', monthly ? 'subscription' : 'payment'); f.set('client_reference_id', String(user.id)); f.set('customer_email', user.email);
  f.set('metadata[user_id]', String(user.id)); f.set('metadata[year]', year);
  f.set('line_items[0][quantity]', '1'); f.set('line_items[0][price_data][currency]', 'gbp'); f.set('line_items[0][price_data][unit_amount]', String(monthly ? MONTH_PENCE : PRICE_PENCE));
  if (monthly) { f.set('line_items[0][price_data][recurring][interval]', 'month'); f.set('subscription_data[metadata][user_id]', String(user.id)); f.set('subscription_data[metadata][year]', year); }
  f.set('line_items[0][price_data][product_data][name]', 'MathsStudio ' + year + (monthly ? ' – all topics, monthly (cancel any time)' : ' – all topics, 12 months'));
  f.set('custom_text[submit][message]', 'Access to MathsStudio starts straight away. By paying you agree to our [Terms](' + origin + '/terms/) and [Refund policy](' + origin + '/refunds/), and that you lose your legal 14-day right to cancel once you start using it. Our own 14-day money-back promise still applies.');
  f.set('success_url', origin + '/learn/?year=' + year + '&paid=1&sid={CHECKOUT_SESSION_ID}'); f.set('cancel_url', origin + '/learn/?year=' + year);
  const r = await fetch('https://api.stripe.com/v1/checkout/sessions', { method: 'POST', headers: { Authorization: 'Bearer ' + env.STRIPE_SECRET_KEY, 'Content-Type': 'application/x-www-form-urlencoded' }, body: f });
  const j = await r.json().catch(() => ({}));
  if (!r.ok || !j.url) return json({ error: 'We could not start the payment. Please try again.' }, 502);
  return json({ url: j.url });
}
const periodEnd = sub => Number(sub && (sub.current_period_end || (sub.items && sub.items.data && sub.items.data[0] && sub.items.data[0].current_period_end))) || 0;
async function stripeGet(env, path) {
  const r = await fetch('https://api.stripe.com' + path, { headers: { Authorization: 'Bearer ' + env.STRIPE_SECRET_KEY } });
  const j = await r.json().catch(() => ({})); return r.ok ? j : null;
}
/* gives the year to the user a paid Checkout Session belongs to (one-off year pass or monthly plan) */
async function grantFromSession(env, o, uid, year) {
  const ok = await grantCore(env, o, uid, year);
  if (ok) await receipt(env, o, uid, year);
  return ok;
}
/* one confirmation email per payment, even if the return page and the webhook both arrive */
async function receipt(env, o, uid, year) {
  const key = 'mail:' + o.id;
  try {
    if (!env.RESEND_API_KEY || !o.id || await db.seenEvent(env, key)) return;
    const u = await db.userById(env, uid), pass = (await db.userPasses(env, uid)).find(x => x.year === year);
    if (!u || !pass) { await db.forgetEvent(env, key); return; }
    const monthly = o.mode === 'subscription', m = purchaseMail({ site: env.SITE_URL || 'https://mathsstudio.co.uk', year, monthly, until: pass.until });
    try { await sendMail(env, u.email, m.subject, m.text, m.html); } catch (e) { await db.forgetEvent(env, key); }
  } catch (e) { /* never let an email problem undo a payment */ }
}
async function grantCore(env, o, uid, year) {
  if (o.mode === 'subscription' && o.subscription) {
    const sub = await stripeGet(env, '/v1/subscriptions/' + encodeURIComponent(typeof o.subscription === 'string' ? o.subscription : o.subscription.id));
    const end = periodEnd(sub); if (!sub || !end) return false;
    await db.addSub(env, uid, year, end + GRACE, sub.id, typeof o.customer === 'string' ? o.customer : (sub.customer || null)); return true;
  }
  if (!(await db.seenEvent(env, 'cs:' + o.id))) await db.addPurchase(env, uid, year);
  return true;
}
/* renews monthly access when the next payment has gone through (checked when the person opens the site near the end of their period) */
async function syncSubs(env, userId) {
  if (!env.STRIPE_SECRET_KEY) return;
  for (const row of await db.subsDue(env, userId)) {
    const sub = await stripeGet(env, '/v1/subscriptions/' + encodeURIComponent(row.sub_id)), end = periodEnd(sub);
    await db.setSynced(env, userId, row.year, sub && (sub.status === 'active' || sub.status === 'trialing') && end ? end + GRACE : 0);
  }
}
async function passesOf(env, user) {
  if (user.plan === 'owner') return [];
  await syncSubs(env, user.id).catch(() => {});
  return await db.userPasses(env, user.id);
}
/* the Manage subscription page: shows each monthly plan with its live state from Stripe, and lets the customer cancel or keep it */
async function monthlyPlans(env, user) {
  const passes = await passesOf(env, user), out = [];
  for (const x of passes) {
    if (!x.sub_id) { out.push({ year: x.year, until: x.until || 0, oneoff: true }); continue; }   /* a 12-month pass paid once: shown, but nothing to cancel */
    const sub = env.STRIPE_SECRET_KEY ? await stripeGet(env, '/v1/subscriptions/' + encodeURIComponent(x.sub_id)) : null, end = periodEnd(sub);
    if (sub && (sub.status === 'canceled' || sub.status === 'incomplete_expired')) continue;
    const cancelling = !!(sub && (sub.cancel_at_period_end || sub.cancel_at));
    out.push({ year: x.year, until: end || (x.until ? x.until - GRACE : 0), next: end || 0, cancelling, unknown: !sub, status: sub ? sub.status : '' });
  }
  return out;
}
async function subscriptionPage(request, env, user) {
  if (!user) return redirect('/login/');
  const flash = new URL(request.url).searchParams.get('done') || '';
  return page(pg.subscription(await monthlyPlans(env, user), flash, new URL(request.url).searchParams.get('why') || ''), 200, { 'Cache-Control': 'private, no-store' });
}
/* cancel (stops payments from now on, keeps the month already paid for) or keep a monthly plan. Automatic: nothing for the owner to do. */
async function changeSubscription(request, env, user, cancel) {
  if (!user) return redirect('/login/');
  if (!sameOrigin(request)) return new Response('Bad request', { status: 400 });
  const b = await readForm(request), year = String(b.year || ''), back = (d, why) => redirect('/account/subscription?done=' + d + (why ? '&why=' + encodeURIComponent(String(why).slice(0, 160)) : ''));
  if (cancel && b.sure !== '1') return back('');
  const pass = (await passesOf(env, user)).find(x => x.year === year && x.sub_id);
  if (!pass) return back('error', 'There is no monthly subscription for ' + year + ' on this account.');
  if (!env.STRIPE_SECRET_KEY) return back('error', 'Payments are not set up on the server.');
  if (!(await db.rateOk(env, 'subchange:' + user.id, 20, 3600))) return back('error');
  const f = new URLSearchParams(); f.set('cancel_at_period_end', cancel ? 'true' : 'false');
  const r = await fetch('https://api.stripe.com/v1/subscriptions/' + encodeURIComponent(pass.sub_id), { method: 'POST', headers: { Authorization: 'Bearer ' + env.STRIPE_SECRET_KEY, 'Content-Type': 'application/x-www-form-urlencoded' }, body: f });
  const sub = await r.json().catch(() => ({}));
  if (!r.ok || sub.object !== 'subscription') { console.error('subscription change failed', year, r.status, JSON.stringify(sub && sub.error || sub).slice(0, 300)); return back('error', (sub && sub.error && sub.error.message) || ('Stripe answered with status ' + r.status)); }
  const end = periodEnd(sub);
  try { const m = cancelMail({ site: env.SITE_URL || new URL(request.url).origin, year, kept: !cancel, until: end }); await sendMail(env, user.email, m.subject, m.text, m.html); } catch (e) { /* the change is done even if the email fails */ }
  return back(cancel ? 'cancelled' : 'kept');
}
async function confirmPay(request, env, user) {
  if (!env.STRIPE_SECRET_KEY) return json({ error: 'Payments are not open yet.' }, 503);
  if (!user) return json({ error: 'Please sign in first.' }, 401);
  const b = await readForm(request), sid = String(b.session_id || '');
  if (!/^cs_[A-Za-z0-9_]{10,200}$/.test(sid)) return json({ error: 'Bad session.' }, 400);
  const r = await fetch('https://api.stripe.com/v1/checkout/sessions/' + sid, { headers: { Authorization: 'Bearer ' + env.STRIPE_SECRET_KEY } });
  const o = await r.json().catch(() => ({})), md = o.metadata || {}, year = String(md.year || '');
  if (!r.ok || o.payment_status !== 'paid' || String(md.user_id) !== String(user.id) || !PAY_YEARS.includes(year)) return json({ ok: false }, 200);
  if (!(await grantFromSession(env, o, user.id, year))) return json({ ok: false }, 200);
  return json({ ok: true, year });
}
async function hmacHex(key, msg) {
  const k = await crypto.subtle.importKey('raw', new TextEncoder().encode(key), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return [...new Uint8Array(await crypto.subtle.sign('HMAC', k, new TextEncoder().encode(msg)))].map(x => x.toString(16).padStart(2, '0')).join('');
}
async function stripeWebhook(request, env) {
  if (!env.STRIPE_WEBHOOK_SECRET) return json({ error: 'Not configured' }, 503);
  const raw = await request.text(), h = request.headers.get('Stripe-Signature') || '';
  const parts = Object.fromEntries(h.split(',').map(x => x.split('=')).filter(x => x.length === 2).map(x => [x[0].trim(), x[1]]));
  const sigs = h.split(',').filter(x => x.trim().startsWith('v1=')).map(x => x.trim().slice(3));
  if (!parts.t || Math.abs(Date.now() / 1000 - Number(parts.t)) > 600) return json({ error: 'Bad signature' }, 400);
  const want = await hmacHex(env.STRIPE_WEBHOOK_SECRET, parts.t + '.' + raw);
  if (!sigs.some(s => safeEqual(s, want))) return json({ error: 'Bad signature' }, 400);
  let ev; try { ev = JSON.parse(raw); } catch (e) { return json({ error: 'Bad body' }, 400); }
  if (ev.type === 'checkout.session.completed' || ev.type === 'checkout.session.async_payment_succeeded') {
    const o = ev.data && ev.data.object || {}, md = o.metadata || {}, uid = Number(md.user_id), year = String(md.year || '');
    if (o.payment_status === 'paid' && uid && PAY_YEARS.includes(year)) await grantFromSession(env, o, uid, year);
  }
  if (ev.type === 'customer.subscription.deleted') {   /* the plan is over (period ended after a cancel, or cancelled in Stripe): stop access, no action needed from the owner */
    const o = ev.data && ev.data.object || {}; if (o.id) await db.endSub(env, o.id);
  }
  return json({ received: true });
}

export default {
  async scheduled(event, env) { await db.init(env); await db.cleanup(env); },
  /* mail sent to info@ (Cloudflare Email Routing > send to this Worker): keep a copy in the admin Inbox, then forward it to Gmail as before */
  async email(message, env) {
    try { await db.init(env); await db.saveInbox(env, parseMail(await readRaw(message.raw, 8 * 1024 * 1024))); } catch (e) { console.error('inbox save failed', e && e.stack || e); }
    if (env.FORWARD_TO) { try { await message.forward(env.FORWARD_TO); } catch (e) { console.error('forward failed', e && e.stack || e); } }
  },
  async fetch(request, env) {
    const url = new URL(request.url), p = url.pathname, m = request.method;
    try {
      /* log out of admin: the browser keeps the admin password until it is replaced, so the page swaps it for a dummy one */
      if (p === '/admin/logout') {
        const at = parseCookies(request).ms_admin; if (at) { await db.init(env); await db.dropAdminSession(env, await sha256(at)); }
        return page(pg.adminOut(), 200, { 'Set-Cookie': adminCookie('', request, 0) });
      }
      if (p === '/admin/bye') return new Response('Logged out.', { status: 401, headers: { 'WWW-Authenticate': 'Basic realm="MathsStudio admin", charset="UTF-8"', 'Cache-Control': 'no-store', 'X-Robots-Tag': 'noindex' } });
      if (p === '/admin' || p === '/admin/' || p === '/admin/export.csv' || p === '/admin/newsletter' || p === '/admin/email' || p === '/admin/email/delete' || p === '/admin/email/delete-sent' || p === '/admin/inbox' || p === '/admin/revoke' || p === '/admin/grant' || p === '/admin/reply' || p === '/admin/login' || p === '/admin/forgot' || p === '/admin/reset') { await db.init(env); return await admin(request, env, url); }
      const dynamic = p.startsWith('/api/') || p.startsWith('/auth/') || p === '/logout' || p === '/unsubscribe' || p === '/account' || p.startsWith('/account/') || p === '/app' || p.startsWith('/app/') || p === '/learn' || p.startsWith('/learn/');
      if (!dynamic) return withHeaders(await env.ASSETS.fetch(request));
      /* the lessons themselves do not need the database: if it has a hiccup, a child can still open them (the database is only for sign-in and saved progress) */
      if (p.startsWith('/app') || p === '/learn' || p.startsWith('/learn/')) {
        let who = null;
        if (env.REQUIRE_LOGIN === '1') { await db.init(env); who = await currentUser(env, request); if (!who) return redirect('/login/'); }
        else { try { await db.init(env); } catch (e) { console.error('db.init failed on ' + p, e && e.stack || e); } }
        const isL = p === '/learn' || p.startsWith('/learn/'), req = isL ? new Request(new URL('/app/' + url.search, url), request) : request;
        let res; try { res = await env.ASSETS.fetch(req); } catch (e) { console.error('assets fetch failed on ' + p + ', trying again', e && e.stack || e); res = await env.ASSETS.fetch(req); }
        return withHeaders(res, { 'Cache-Control': 'private, no-store, no-transform', 'X-Robots-Tag': 'noindex' });
      }
      await db.init(env);
      if (p === '/api/stripe-webhook' && m === 'POST') return await stripeWebhook(request, env);
      if (m === 'POST' && !sameOrigin(request)) return json({ error: 'Not allowed' }, 403);

      if (p === '/api/signup' && m === 'POST') return await signup(request, env);
      if (p === '/api/login' && m === 'POST') return await login(request, env);
      if (p === '/api/forgot' && m === 'POST') return await forgot(request, env);
      if (p === '/api/reset' && m === 'POST') return await reset(request, env);
      if (p === '/auth/verify') return m === 'POST' ? await verifyPost(request, env) : verifyGetPage(url);
      if (p === '/unsubscribe') {
        if (m === 'POST') { const b = await readForm(request); const ok = await db.unsubscribe(env, String(b.t || '')); return page(pg.message(ok ? 'You are unsubscribed' : 'Link not valid', ok ? 'You will not get news, tips or offers from us any more.' : 'This unsubscribe link is not valid.'), ok ? 200 : 400); }
        const t = url.searchParams.get('t') || ''; const row = t && await db.unsubUser(env, t);
        return row ? page(pg.unsubPage(t)) : page(pg.message('Link not valid', 'This unsubscribe link is not valid.'), 400);
      }
      const user = await currentUser(env, request);
      if (p === '/api/me' && m === 'GET') return json(user ? { signedIn: true, email: user.email, year: user.year || '', owner: user.plan === 'owner', years: (await passesOf(env, user)).map(x => x.year), pay: !!env.STRIPE_SECRET_KEY } : { signedIn: false, owner: false, years: [], pay: !!env.STRIPE_SECRET_KEY }, 200, { 'Cache-Control': 'private, no-store' });
      if (p === '/api/progress' && (m === 'GET' || m === 'POST')) return await progressApi(request, env, user, url);
      if (p === '/api/learners' && (m === 'GET' || m === 'POST')) return await learnersApi(request, env, user);
      if (p === '/api/confirm' && m === 'POST') return await confirmPay(request, env, user);
      if (p === '/api/checkout' && m === 'POST') return await checkout(request, env, user);
      if (p === '/api/request' && m === 'POST') return await lessonRequest(request, env, user);
      if (p === '/logout' && m === 'POST') {
        const t = parseCookies(request).ms_session; if (t) await db.dropSession(env, await sha256(t));
        return redirect('/', { 'Set-Cookie': cookie('ms_session', '', request, 0) });
      }
      if (p.startsWith('/app') || p === '/learn' || p.startsWith('/learn/')) {
        if (!user && env.REQUIRE_LOGIN === '1') return redirect('/login/');
        const isLearn = p === '/learn' || p.startsWith('/learn/');
        const res = await env.ASSETS.fetch(isLearn ? new Request(new URL('/app/' + url.search, url), request) : request);
        return withHeaders(res, { 'Cache-Control': 'private, no-store, no-transform', 'X-Robots-Tag': 'noindex' });
      }
      if (p === '/account' || p === '/account/') return user ? page(pg.account(user, await passesOf(env, user), !!(await db.customerId(env, user.id)))) : redirect('/login/');
      if (p === '/account/portal') return redirect('/account/subscription');   /* old link, now the in-site page */
      if (p === '/account/subscription' && m === 'GET') return await subscriptionPage(request, env, user);
      if (p === '/account/subscription/cancel' && m === 'POST') return await changeSubscription(request, env, user, true);
      if (p === '/account/subscription/resume' && m === 'POST') return await changeSubscription(request, env, user, false);
      if (p === '/account/marketing' && m === 'POST') {
        if (!user) return redirect('/login/'); const b = await readForm(request), on = b.on === '1';
        if (on) await env.DB.prepare('UPDATE users SET marketing = 1, marketing_at = ?, marketing_text = ?, unsub_at = NULL WHERE id = ?').bind(new Date().toISOString(), db.MARKETING_TEXT, user.id).run();
        else await env.DB.prepare('UPDATE users SET marketing = 0, unsub_at = ? WHERE id = ?').bind(new Date().toISOString(), user.id).run();
        return redirect('/account/');
      }
      if (p === '/account/refund' && m === 'POST') {
        if (!user) return redirect('/login/');
        const b = await readForm(request), year = String(b.year || '').slice(0, 3), reason = String(b.reason || '').replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f]/g, '').slice(0, 500);
        const passes = await passesOf(env, user), pass = passes.find(x => x.year === year);
        if (!pass) return page(pg.message('Refund request', 'We could not find a paid pass for that year group on this account. Please email us and we will help. <a href="/account/">Back to your account</a>.'), 400);
        if (!(await db.rateOk(env, 'refund:' + user.id, 2, 86400))) return page(pg.message('Refund request', 'We already have your request. We usually reply within two working days. <a href="/account/">Back to your account</a>.'), 429);
        const paid = pass.created_at ? new Date(pass.created_at) : null, days = paid && !isNaN(paid) ? Math.floor((Date.now() - paid.getTime()) / 86400000) : null;
        const to = env.SUPPORT_EMAIL || 'info@mathsstudio.co.uk', until = pass.until ? new Date(pass.until * 1000).toISOString().slice(0, 10) : '';
        const body = 'Refund request from the Account page.\n\nAccount email: ' + user.email + '\nYear group: ' + year + '\nPass runs until: ' + until + '\nPayment recorded: ' + (paid && !isNaN(paid) ? paid.toISOString().slice(0, 10) + ' (' + days + ' days ago)' : 'unknown') + '\nWithin 14 days: ' + (days === null ? 'check in Stripe' : days <= 14 ? 'yes' : 'NO, ' + days + ' days') + '\n\nTheir note: ' + (reason || '(none)') + '\n\nTo refund: Stripe, Payments, find this email, Refund. Cancel a monthly plan in Stripe, then use Remove a paid year in the admin page. Reply to this email to write to them.';
        try {
          await sendMail(env, to, 'Refund request: ' + year + ' · ' + user.email, body, undefined, user.email);
          await sendMail(env, user.email, 'We have your MathsStudio refund request', 'Hello,\n\nWe have your refund request for ' + year + '. We usually reply within two working days, and if you are inside our 14-day promise we will refund the payment to the card you paid with.\n\nYou do not need to do anything else. You can reply to this email if you want to add anything.\n\nMathsStudio\n' + new URL(request.url).origin + '/refunds/').catch(() => {});
        } catch (e) { return page(pg.message('Refund request', 'We could not send your request just now. Please email info@mathsstudio.co.uk instead and we will sort it out. <a href="/account/">Back to your account</a>.'), 502); }
        return page(pg.message('Request sent', 'Thank you. We have your refund request for ' + year + ' and sent a confirmation to your email. We usually reply within two working days. <a href="/account/">Back to your account</a>.'));
      }
      if (p === '/account/delete' && m === 'POST') {
        if (!user) return redirect('/login/'); const b = await readForm(request);
        if (b.sure !== '1') return redirect('/account/');
        await db.deleteUser(env, user.id);
        return redirect('/', { 'Set-Cookie': cookie('ms_session', '', request, 0) });
      }
      return page(pg.message('Page not found', 'We could not find that page. <a href="/">Go to the home page</a>.'), 404);
    } catch (e) {
      console.error('worker error on ' + request.method + ' ' + p, e && e.stack || e);
      return page(pg.message('Something went wrong', 'Please try again in a minute.'), 500);
    }
  }
};
function verifyGetPage(url) {
  const t = url.searchParams.get('t') || '';
  return t ? page(pg.confirmLink(t)) : page(pg.message('Link not valid', 'This link is not valid. <a href="/login/">Sign in</a> to get a new one.'), 400);
}
