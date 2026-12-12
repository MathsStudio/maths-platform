import { DatabaseSync } from 'node:sqlite';
import worker from '../src/worker.js';
const sqlite = new DatabaseSync(':memory:');
function stmt(sql, args = []) {
  return {
    bind(...a) { return stmt(sql, a); },
    async first() { const r = sqlite.prepare(sql).get(...args); return r ? { ...r } : null; },
    async all() { return { results: sqlite.prepare(sql).all(...args).map(r => ({ ...r })) }; },
    async run() { const r = sqlite.prepare(sql).run(...args); return { success: true, meta: { changes: r.changes } }; },
    _run() { sqlite.prepare(sql).run(...args); }
  };
}
const DB = { prepare: s => stmt(s), async batch(list) { for (const s of list) s._run(); return []; } };
const sent = [];
globalThis.fetch = async (u, o) => { if (String(u).includes('api.resend.com')) { sent.push(JSON.parse(o.body)); return new Response('{}', { status: 200 }); } throw new Error('unexpected fetch ' + u); };
const env = { DB, RESEND_API_KEY: 'k', FROM_EMAIL: 'MathsStudio <info@mathsstudio.co.uk>', ADMIN_PASSWORD: 'pw',
  ASSETS: { fetch: async r => new Response('STATIC ' + new URL(r.url).pathname, { headers: { 'Content-Type': 'text/html' } }) } };
const B = 'https://x.test';
let cookieJar = '';
async function call(path, { method = 'GET', body, json, headers = {}, auth } = {}) {
  const h = { Origin: B, 'CF-Connecting-IP': '1.1.1.1', ...headers };
  if (cookieJar) h.Cookie = cookieJar;
  if (auth) h.Authorization = 'Basic ' + btoa('a:' + auth);
  let b;
  if (json) { h['Content-Type'] = 'application/json'; b = JSON.stringify(json); }
  else if (body) { h['Content-Type'] = 'application/x-www-form-urlencoded'; b = new URLSearchParams(body).toString(); }
  const r = await worker.fetch(new Request(B + path, { method, headers: h, body: b, redirect: 'manual' }), env);
  const sc = r.headers.get('Set-Cookie'); if (sc) cookieJar = sc.split(';')[0].endsWith('=') ? '' : sc.split(';')[0];
  return { status: r.status, loc: r.headers.get('Location'), text: await r.text(), r };
}
let fails = 0; const ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) fails++; };
let r;

r = await call('/'); ok(r.status === 200 && r.text.startsWith('STATIC'), 'static page passes through');
r = await call('/app/'); ok(r.status === 200, 'app is open while REQUIRE_LOGIN is off');
env.REQUIRE_LOGIN = '1'; r = await call('/learn/'); ok(r.status === 303 && r.loc === '/login/', '/learn/ needs sign-in when REQUIRE_LOGIN is on'); r = await call('/app/'); ok(r.status === 303 && r.loc === '/login/', 'app needs sign-in when REQUIRE_LOGIN is on'); delete env.REQUIRE_LOGIN;
r = await call('/account/'); ok(r.status === 303, 'account needs sign-in');
r = await call('/api/signup', { method: 'POST', json: { email: 'bad', role: 'parent', year: 'P6' } }); ok(r.status === 400, 'bad email rejected');
r = await call('/api/signup', { method: 'POST', json: { email: 'a@b.com', role: 'kid', year: 'P6' } }); ok(r.status === 400, 'bad role rejected');
r = await call('/api/signup', { method: 'POST', headers: { Origin: 'https://evil.test' }, json: { email: 'a@b.com', role: 'parent', year: 'P6' } }); ok(r.status === 403, 'other origin blocked');
r = await call('/api/signup', { method: 'POST', json: { email: 'Parent@Example.com ', role: 'parent', year: 'P6', marketing: true, password: 'Passw0rd!x' } });
ok(r.status === 200 && sent.length === 1, 'signup sends one email');
ok(sent[0].to[0] === 'parent@example.com' && /\/welcome\/\?t=/.test(sent[0].text), 'email has a link to choose a password');
const tok = sent[0].text.match(/\/welcome\/\?t=([^\s]+)/)[1];
let u = sqlite.prepare('SELECT * FROM users').get();
ok(u.verified_at === null && u.marketing === 0, 'not verified and no marketing consent before the link is used');
r = await call('/api/signup', { method: 'POST', json: { email: 'parent@example.com', role: 'parent', year: 'P6' } }); ok(r.status === 429, 'second try within a minute is limited');
r = await call('/welcome/?t=' + tok); ok(r.status === 200 && r.text.startsWith('STATIC /welcome/'), 'welcome page is a plain page (an email scanner opening it uses nothing)');
u = sqlite.prepare('SELECT * FROM users').get(); ok(u.verified_at === null && u.pw === null, 'scanner visit does not use the link');
r = await call('/api/reset', { method: 'POST', json: { t: tok, password: 'abc' } }); ok(r.status === 400, 'short password refused');
r = await call('/api/reset', { method: 'POST', json: { t: tok, password: 'Passw0rd!x' } });
ok(r.status === 200 && cookieJar.startsWith('ms_session=') && sqlite.prepare('SELECT pw FROM users').get().pw.startsWith('p1$'), 'choosing a password confirms the email and signs in');
u = sqlite.prepare('SELECT * FROM users').get(); ok(u.verified_at && u.marketing === 1 && u.marketing_at && u.marketing_text.startsWith('v1'), 'verified, consent saved with date and wording');
const jar = cookieJar;
cookieJar = ''; r = await call('/api/reset', { method: 'POST', json: { t: tok, password: 'Another1234' } }); ok(r.status === 400, 'link cannot be used twice');
cookieJar = jar;
r = await call('/account/'); ok(r.status === 200 && r.text.includes('parent@example.com') && r.text.includes('P6'), 'account page shows details');
r = await call('/app/'); ok(r.status === 200 && r.text.startsWith('STATIC /app/') && /no-store/.test(r.r.headers.get('Cache-Control')), 'app opens when signed in');
r = await call('/learn/?year=P5'); ok(r.status === 200 && r.text.startsWith('STATIC /app/') && /no-store/.test(r.r.headers.get('Cache-Control')), '/learn/ opens the app');
r = await call('/learn'); ok(r.status === 200 && r.text.startsWith('STATIC /app/'), '/learn without slash opens the app');
r = await call('/account/marketing', { method: 'POST', body: { on: '0' } }); u = sqlite.prepare('SELECT * FROM users').get(); ok(u.marketing === 0 && u.unsub_at, 'stop news from account');
// login for existing verified user
cookieJar = ''; sent.length = 0;
r = await call('/api/login', { method: 'POST', json: { email: 'nobody@example.com', password: 'whatever123' } }); ok(r.status === 401 && sent.length === 0 && cookieJar === '', 'login for unknown email is refused, no email');
sqlite.prepare('DELETE FROM rate').run();
r = await call('/api/login', { method: 'POST', json: { email: 'parent@example.com', password: 'wrong-password' } }); ok(r.status === 401 && cookieJar === '', 'wrong password refused');
r = await call('/api/login', { method: 'POST', json: { email: 'parent@example.com', password: 'Passw0rd!x' } }); ok(r.status === 200 && r.r.headers.get('Set-Cookie').startsWith('ms_session=') && sent.length === 0, 'right password signs in with no email');
ok(!/pw/.test(sqlite.prepare('SELECT unsub_token FROM users').get().unsub_token) && sqlite.prepare('SELECT pw FROM users').get().pw.startsWith('p1$'), 'password is stored hashed');
r = await call('/api/signup', { method: 'POST', json: { email: 'PARENT@example.com', role: 'parent', year: 'P6' }, headers: { 'CF-Connecting-IP': '3.3.3.3' } }); ok(r.status === 409 && /already registered/i.test(r.text), 'signing up again with a registered email says so');
// forgot / reset
sqlite.prepare('DELETE FROM rate').run(); cookieJar = ''; sent.length = 0;
r = await call('/api/forgot', { method: 'POST', json: { email: 'nobody@example.com' } }); ok(r.status === 200 && sent.length === 0, 'forgot for unknown email: same answer, no email');
r = await call('/api/forgot', { method: 'POST', json: { email: 'parent@example.com' } }); ok(r.status === 200 && sent.length === 1 && /password/i.test(sent[0].subject) && /\/reset\/\?t=/.test(sent[0].text), 'reset email sent');
const rt = sent[0].text.match(/\/reset\/\?t=([^\s]+)/)[1];
r = await call('/api/reset', { method: 'POST', json: { t: rt, password: 'short' } }); ok(r.status === 400, 'reset refuses a short password');
r = await call('/api/reset', { method: 'POST', json: { t: rt, password: 'NewPassw0rd!y' } }); ok(r.status === 200 && cookieJar.startsWith('ms_session='), 'reset sets the new password and signs in');
cookieJar = ''; r = await call('/api/reset', { method: 'POST', json: { t: rt, password: 'Another1234' } }); ok(r.status === 400, 'reset link works once');
sqlite.prepare('DELETE FROM rate').run();
r = await call('/api/login', { method: 'POST', json: { email: 'parent@example.com', password: 'Passw0rd!x' } }); ok(r.status === 401, 'old password no longer works');
r = await call('/api/login', { method: 'POST', json: { email: 'parent@example.com', password: 'NewPassw0rd!y' } }); ok(r.status === 200, 'new password works');
// account created before passwords existed
sqlite.prepare("INSERT INTO users (email, unsub_token, created_at, verified_at) VALUES ('old@example.com','t2','2026-01-01','2026-01-01')").run();
cookieJar = ''; r = await call('/api/login', { method: 'POST', json: { email: 'old@example.com', password: 'anything123' } }); ok(r.status === 401 && /no password/i.test(r.text), 'old account is told to set a password');
// unverified account: right password sends a fresh confirmation link instead of signing in
sqlite.prepare('DELETE FROM rate').run(); sent.length = 0;
await call('/api/signup', { method: 'POST', json: { email: 'new@example.com', role: 'teacher', year: 'S1' }, headers: { 'CF-Connecting-IP': '4.4.4.4' } });
sqlite.prepare('DELETE FROM rate').run(); sent.length = 0;
r = await call('/api/login', { method: 'POST', json: { email: 'new@example.com', password: 'Passw0rd!z' } }); ok(r.status === 403 && sent.length === 1 && /confirm/i.test(sent[0].subject) && /\/welcome\//.test(sent[0].text) && cookieJar === '', 'unverified account: new confirmation email, no sign-in');
sqlite.prepare('DELETE FROM rate').run(); await call('/api/login', { method: 'POST', json: { email: 'parent@example.com', password: 'NewPassw0rd!y' } });
r = await call('/api/me'); ok(r.status === 200 && JSON.parse(r.text).signedIn === true, 'api/me reports signed in');
cookieJar = ''; r = await call('/api/me'); ok(JSON.parse(r.text).signedIn === false, 'api/me reports signed out');
env.OWNER_EMAILS = 'Someone@x.com, PARENT@example.com'; await call('/api/login', { method: 'POST', json: { email: 'parent@example.com', password: 'NewPassw0rd!y' } });
r = await call('/account/'); ok(r.status === 200 && /Owner · full access/.test(r.text), 'owner email shows the owner plan'); delete env.OWNER_EMAILS;
r = await call('/account/'); ok(/>Free</.test(r.text) || /Free/.test(r.text), 'without the owner list it is the normal plan');
// unsubscribe link
sqlite.prepare('UPDATE users SET marketing = 1').run();
const ut = sqlite.prepare('SELECT unsub_token FROM users').get().unsub_token;
r = await call('/unsubscribe?t=' + ut); ok(r.status === 200 && /<form/.test(r.text) && sqlite.prepare('SELECT marketing m FROM users').get().m === 1, 'unsubscribe link shows confirm button, no change yet');
r = await call('/unsubscribe', { method: 'POST', body: { t: ut } }); ok(r.status === 200 && sqlite.prepare('SELECT marketing m FROM users').get().m === 0, 'unsubscribe works');
// admin
r = await call('/admin'); ok(r.status === 401, 'admin asks for password');
r = await call('/admin', { auth: 'wrong' }); ok(r.status === 401, 'admin rejects wrong password');
r = await call('/admin', { auth: 'pw' }); ok(r.status === 200 && r.text.includes('parent@example.com'), 'admin list');
{ const lg = (pw, origin = B) => worker.fetch(new Request(B + '/admin/login', { method: 'POST', headers: { Origin: origin, 'CF-Connecting-IP': '7.7.7.7', 'Content-Type': 'application/x-www-form-urlencoded' }, body: 'password=' + encodeURIComponent(pw), redirect: 'manual' }), env);
  let x = await call('/admin'); ok(x.status === 401 && /Admin sign in/.test(x.text) && !x.r.headers.get('WWW-Authenticate'), 'admin shows its own sign-in page, not the browser pop-up');
  let y = await lg('wrong'); ok(y.status === 401 && /not right/.test(await y.text()), 'admin sign-in rejects a wrong password');
  y = await lg('pw', 'https://evil.test'); ok(y.status === 403, 'admin sign-in blocks other sites');
  y = await lg('pw'); const ck = (y.headers.get('Set-Cookie') || '').split(';')[0];
  ok(y.status === 303 && /^ms_admin=.{20,}/.test(ck) && /Path=\/admin; HttpOnly; SameSite=Strict/.test(y.headers.get('Set-Cookie')), 'admin sign-in sets a strict admin-only cookie');
  let z = await worker.fetch(new Request(B + '/admin', { headers: { Cookie: ck } }), env); ok(z.status === 200 && /Who signed up/.test(await z.text()), 'admin cookie opens the admin page');
  z = await worker.fetch(new Request(B + '/admin/logout', { headers: { Cookie: ck } }), env); ok(/Max-Age=0/.test(z.headers.get('Set-Cookie') || ''), 'admin log out clears the cookie');
  z = await worker.fetch(new Request(B + '/admin', { headers: { Cookie: ck } }), env); ok(z.status === 401, 'old admin cookie no longer works after log out'); }
sqlite.prepare("INSERT INTO users (email, unsub_token, created_at, verified_at, marketing) VALUES ('=cmd@x.com','t','2026-01-01','2026-01-01',1)").run();
r = await call('/admin/export.csv', { auth: 'pw' }); ok(r.status === 200 && /text\/csv/.test(r.r.headers.get('Content-Type')) && r.text.includes("\"'=cmd@x.com\""), 'csv export guards formulas');
const env2 = { ...env, ADMIN_PASSWORD: undefined }; const r2 = await worker.fetch(new Request(B + '/admin', { headers: { Authorization: 'Basic ' + btoa('a:') } }), env2); ok(r2.status === 503, 'admin fails closed without a password');
for (let i = 0; i < 11; i++) await call('/admin', { auth: 'wrong' + i, headers: { 'CF-Connecting-IP': '9.9.9.9' } });
r = await call('/admin', { auth: 'pw', headers: { 'CF-Connecting-IP': '9.9.9.9' } }); ok(r.status === 429, 'admin locks out after repeated wrong passwords, even for the right one');
r = await call('/admin', { auth: 'pw' }); ok(r.status === 200, 'other connections are not affected');
r = await call('/account/', { headers: { 'Sec-Fetch-Site': 'same-origin' } }); ok(/Content-Security-Policy/i.test([...r.r.headers.keys()].join(',')) || r.r.headers.get('Content-Security-Policy'), 'CSP header present');
r = await call('/api/forgot', { method: 'POST', json: { email: 'x@y.com' }, headers: { 'Sec-Fetch-Site': 'cross-site' } }); ok(r.status === 403, 'cross-site POST blocked');
// no email service => no signup
const env3 = { ...env, RESEND_API_KEY: undefined }; const r3 = await worker.fetch(new Request(B + '/api/signup', { method: 'POST', headers: { 'Content-Type': 'application/json', Origin: B }, body: JSON.stringify({ email: 'z@z.com', role: 'parent', year: 'P5' }) }), env3); ok(r3.status === 503, 'signup closed until email is set up');
// delete account
cookieJar = ''; sent.length = 0;
await call('/api/login', { method: 'POST', json: { email: 'parent@example.com' }, headers: { 'CF-Connecting-IP': '2.2.2.2' } }).catch(() => {});
r = await call('/api/signup', { method: 'POST', json: { email: 'bot@example.com', role: 'parent', year: 'P5', website: 'http://spam' } }); ok(r.status === 200 && !sqlite.prepare("SELECT 1 FROM users WHERE email='bot@example.com'").get(), 'honeypot ignored silently');
// payments (Stripe Checkout + webhook)
import { createHmac } from 'node:crypto';
const realFetch = globalThis.fetch; let stripeBody = null;
globalThis.fetch = async (u, o) => { if (String(u).includes('api.stripe.com')) { stripeBody = String(o.body); return new Response(JSON.stringify({ url: 'https://checkout.stripe.test/s1' }), { status: 200 }); } return realFetch(u, o); };
cookieJar = ''; sqlite.prepare('DELETE FROM rate').run();
await call('/api/login', { method: 'POST', json: { email: 'parent@example.com', password: 'NewPassw0rd!y' }, headers: { 'CF-Connecting-IP': '7.7.7.7' } });
r = await call('/api/checkout', { method: 'POST', json: { year: 'P6' } }); ok(r.status === 503, 'checkout closed until Stripe key is set');
env.STRIPE_SECRET_KEY = 'sk_test_x'; env.STRIPE_WEBHOOK_SECRET = 'whsec_x';
r = await call('/api/checkout', { method: 'POST', json: { year: 'XX' } }); ok(r.status === 400, 'checkout rejects unknown year');
r = await call('/api/checkout', { method: 'POST', json: { year: 'P6' } }); ok(r.status === 200 && JSON.parse(r.text).url.startsWith('https://checkout.stripe.test') && /unit_amount%5D=2000/.test(stripeBody) && /gbp/.test(stripeBody) && /metadata%5Byear%5D=P6/.test(stripeBody), 'checkout makes a 15 GBP Stripe session for the year');
const uid = sqlite.prepare("SELECT id FROM users WHERE email='parent@example.com'").get().id;
const evt = { id: 'evt_1', type: 'checkout.session.completed', data: { object: { payment_status: 'paid', metadata: { user_id: String(uid), year: 'P6' } } } };
async function hook(e, secret = 'whsec_x', t = Math.floor(Date.now() / 1000)) { const raw = JSON.stringify(e); const sig = createHmac('sha256', secret).update(t + '.' + raw).digest('hex'); return worker.fetch(new Request(B + '/api/stripe-webhook', { method: 'POST', headers: { 'Stripe-Signature': 't=' + t + ',v1=' + sig }, body: raw }), env); }
r = await hook(evt, 'wrong'); ok(r.status === 400, 'webhook with a bad signature is refused');
r = await call('/api/me'); ok(JSON.parse(r.text).years.length === 0 && JSON.parse(r.text).pay === true, 'before paying: no years, payments on');
evt.data.object.id = 'cs_test_mailyear1234'; sent.length = 0;
r = await hook(evt); ok(r.status === 200, 'webhook accepted');
const mailY = sent.filter(m => /Payment received/.test(m.subject));
ok(mailY.length === 1 && mailY[0].to[0] === 'parent@example.com' && /full access to every topic in P6/.test(mailY[0].html) && /\/learn\/\?year=P6/.test(mailY[0].text) && /Your access lasts until/.test(mailY[0].text), 'yearly payment sends one confirmation email with the year and link');
await hook(evt); ok(sent.filter(m => /Payment received/.test(m.subject)).length === 1, 'repeat webhook does not send a second email');
r = await call('/api/me'); ok(JSON.stringify(JSON.parse(r.text).years) === '["P6"]', 'after paying: P6 unlocked');
const u1 = sqlite.prepare('SELECT until FROM purchases WHERE user_id=?').get(uid).until; await hook(evt);
ok(sqlite.prepare('SELECT until FROM purchases WHERE user_id=?').get(uid).until === u1, 'repeated webhook is not counted twice');
ok(u1 - Math.floor(Date.now() / 1000) > 364 * 86400, 'pass lasts 12 months');
// confirm on return from Stripe
const sess = { id: 'cs_test_abc1234567890', payment_status: 'paid', metadata: { user_id: String(uid), year: 'S1' } };
globalThis.fetch = async (u, o) => String(u).includes('/checkout/sessions/cs_') ? new Response(JSON.stringify(sess), { status: 200 }) : realFetch(u, o);
env.STRIPE_SECRET_KEY = 'sk_test_x';
r = await call('/api/confirm', { method: 'POST', json: { session_id: 'bad' } }); ok(r.status === 400, 'confirm rejects a bad session id');
r = await call('/api/confirm', { method: 'POST', json: { session_id: 'cs_test_abc1234567890' } }); ok(JSON.parse(r.text).ok === true, 'confirm grants the year after Stripe says paid');
r = await call('/api/me'); ok(JSON.parse(r.text).years.includes('S1'), 'S1 unlocked by confirm');
const u2 = sqlite.prepare("SELECT until FROM purchases WHERE user_id=? AND year='S1'").get(uid).until; await call('/api/confirm', { method: 'POST', json: { session_id: 'cs_test_abc1234567890' } });
ok(sqlite.prepare("SELECT until FROM purchases WHERE user_id=? AND year='S1'").get(uid).until === u2, 'confirming twice does not add time');
sess.metadata.user_id = '99999'; sess.id = 'cs_test_other1234567'; r = await call('/api/confirm', { method: 'POST', json: { session_id: 'cs_test_other1234567' } }); ok(JSON.parse(r.text).ok === false, 'confirm refuses a session that belongs to someone else');
sess.metadata.user_id = String(uid); sess.id = 'cs_test_unpaid123456'; sess.payment_status = 'unpaid'; r = await call('/api/confirm', { method: 'POST', json: { session_id: 'cs_test_unpaid123456' } }); ok(JSON.parse(r.text).ok === false, 'confirm refuses an unpaid session');
globalThis.fetch = realFetch; delete env.STRIPE_SECRET_KEY; delete env.STRIPE_WEBHOOK_SECRET;
// newsletter from the admin page
const sentB = []; const rf = globalThis.fetch;
globalThis.fetch = async (u, o) => { if (String(u).includes('api.resend.com/emails/batch')) { sentB.push(...JSON.parse(o.body)); return new Response('{}', { status: 200 }); } return rf(u, o); };
sqlite.prepare("UPDATE users SET marketing=1, unsub_at=NULL, verified_at='2026-01-01' WHERE email='parent@example.com'").run();
sqlite.prepare("UPDATE users SET marketing=0 WHERE email<>'parent@example.com'").run();
sqlite.prepare('DELETE FROM rate').run();
async function adminPost(body, authPw = 'pw') { return worker.fetch(new Request(B + '/admin/newsletter', { method: 'POST', headers: { Authorization: 'Basic ' + btoa('a:' + authPw), Origin: B, 'Content-Type': 'application/x-www-form-urlencoded', 'CF-Connecting-IP': '8.8.8.8' }, body: new URLSearchParams(body).toString() }), env); }
r = await adminPost({ action: 'send', subject: 'Hi', body: 'x', confirm: '1' }, 'wrong'); ok(r.status === 401, 'newsletter needs the admin password');
r = await adminPost({ action: 'send', subject: 'Hi', body: 'Hello\n\nSee https://x.test', audience: '' }); ok(/Tick the box/.test(await r.text()) && sentB.length === 0, 'newsletter will not send without the confirm tick');
r = await adminPost({ action: 'send', subject: 'News', body: 'Hello\n\nSee https://x.test', confirm: '1' }); ok(/Sent to 1 people/.test(await r.text()) && sentB.length === 1, 'newsletter goes only to opted-in people');
ok(/unsubscribe\?t=/.test(sentB[0].text) && /List-Unsubscribe/.test(JSON.stringify(sentB[0].headers)) && /<a href="https:\/\/x.test"/.test(sentB[0].html), 'each copy has its own unsubscribe link and clickable links');
ok(sqlite.prepare('SELECT COUNT(*) c FROM newsletters').get().c === 1, 'send is logged');
r = await adminPost({ action: 'send', subject: 'P5 news', body: 'x', confirm: '1', audience: 'P5' }); ok(/nothing was sent|Nobody/.test(await r.text()), 'year filter only reaches that year');
// admin: a normal email from info@ to chosen people
{ const one = []; const rf2 = globalThis.fetch; globalThis.fetch = async (u, o) => { if (String(u).endsWith('api.resend.com/emails')) { one.push(JSON.parse(o.body)); return new Response('{}', { status: 200 }); } return rf2(u, o); };
  const em = (body, pw = 'pw') => { const f = new URLSearchParams(); for (const [k, v] of body) f.append(k, v); return worker.fetch(new Request(B + '/admin/email', { method: 'POST', headers: { Authorization: 'Basic ' + btoa('a:' + pw), Origin: B, 'Content-Type': 'application/x-www-form-urlencoded', 'CF-Connecting-IP': '8.8.8.8' }, body: f.toString() }), env); };
  const follow = async r => r.status === 303 ? worker.fetch(new Request(B + r.headers.get('Location'), { headers: { Authorization: 'Basic ' + btoa('a:pw') } }), env) : r;
  let q = await em([['to', 'parent@example.com'], ['subject', 'Hi'], ['body', 'x']], 'wrong'); ok(q.status === 401 && one.length === 0, 'admin email needs the admin password');
  q = await em([['subject', 'Hi'], ['body', 'x']]); ok(/Choose at least one person/.test(await q.text()) && one.length === 0, 'admin email needs someone to send to');
  q = await em([['to_other', 'not-an-email'], ['subject', 'Hi'], ['body', 'x']]); ok(/does not look like an email/.test(await q.text()) && one.length === 0, 'admin email checks typed addresses');
  q = await em([['to', 'parent@example.com'], ['to_other', 'someone@else.test, parent@example.com'], ['subject', 'About your account'], ['body', 'Hello\n\nThanks']]); ok(q.status === 303 && /#sent$/.test(q.headers.get('Location')), 'after sending, the page opens the Sent list'); const t = await (await follow(q)).text();
  ok(/Sent from info@mathsstudio.co.uk to 2 people/.test(t) && one.length === 1 && one[0].to.length === 2 && one[0].from === 'MathsStudio <info@mathsstudio.co.uk>' && one[0].reply_to === 'info@mathsstudio.co.uk', 'admin email is one normal email from info@, replies to info@');
  ok(!/unsubscribe/i.test(one[0].text) && /<p[^>]*>Hello<\/p>/.test(one[0].html), 'admin email is a normal letter, not a newsletter');
  ok(/Write an email/.test(t) && /name="to" value="parent@example.com"/.test(t), 'admin page lists accounts to tick');
  ok(/About your account/.test(t) && /To: parent@example.com, someone@else.test/.test(t) && /Sent \(1\)/.test(t), 'sent email appears in the Sent list with its recipients');
  { one.length = 0; const f = new FormData(); f.append('to', 'parent@example.com'); f.append('cc', 'boss@x.test'); f.append('bcc', 'hidden@x.test, hidden2@x.test'); f.append('subject', 'With file'); f.append('body', 'See attached'); f.append('files', new File(['hello pdf'], 'plan.pdf', { type: 'application/pdf' }));
    q = await worker.fetch(new Request(B + '/admin/email', { method: 'POST', headers: { Authorization: 'Basic ' + btoa('a:pw'), Origin: B }, body: f }), env); const t2 = await (await follow(q)).text();
    ok(one.length === 1 && one[0].to.join() === 'parent@example.com' && one[0].cc.join() === 'boss@x.test' && one[0].bcc.length === 2, 'CC and BCC go in one email, BCC separate from To');
    ok(one[0].attachments && one[0].attachments.length === 1 && one[0].attachments[0].filename === 'plan.pdf' && atob(one[0].attachments[0].content) === 'hello pdf', 'attached file is sent');
    ok(/to 4 people/.test(t2) && /1 attachment/.test(t2), 'admin sees how many were sent with the file');
    one.length = 0; const g = new FormData(); g.append('to', 'parent@example.com'); g.append('subject', 'x'); g.append('body', 'y'); g.append('files', new File(['x'], 'virus.exe'));
    q = await worker.fetch(new Request(B + '/admin/email', { method: 'POST', headers: { Authorization: 'Basic ' + btoa('a:pw'), Origin: B }, body: g }), env); ok(/cannot be attached/.test(await q.text()) && one.length === 0, 'program files cannot be attached');
    one.length = 0; const h = new FormData(); h.append('to', 'parent@example.com'); h.append('cc', 'bad'); h.append('subject', 'x'); h.append('body', 'y');
    q = await worker.fetch(new Request(B + '/admin/email', { method: 'POST', headers: { Authorization: 'Basic ' + btoa('a:pw'), Origin: B }, body: h }), env); ok(/does not look like an email/.test(await q.text()) && one.length === 0, 'CC addresses are checked'); }
  { const dr = async (fields) => { const f = new FormData(); for (const [k, v] of fields) f.append(k, v); return worker.fetch(new Request(B + '/admin/email', { method: 'POST', headers: { Authorization: 'Basic ' + btoa('a:pw'), Origin: B }, body: f }), env); };
    one.length = 0; q = await dr([['action', 'draft'], ['subject', 'Later'], ['body', 'half written'], ['to_other', 'x@y.test']]); ok(q.status === 303 && one.length === 0, 'a draft can be saved without sending');
    const t3 = await (await follow(q)).text(); ok(/Drafts \(1\)/.test(t3) && /Later/.test(t3) && /half written|x@y.test/.test(t3), 'draft is listed');
    const id = sqlite.prepare("SELECT id FROM mails WHERE kind='draft'").get().id; q = await worker.fetch(new Request(B + '/admin?draft=' + id, { headers: { Authorization: 'Basic ' + btoa('a:pw') } }), env);
    ok(/value="x@y.test"/.test(await q.text()), 'opening a draft fills the form again');
    q = await dr([['action', 'send'], ['draft_id', String(id)], ['to_other', 'x@y.test'], ['subject', 'Later'], ['body', 'finished']]); ok(one.length === 1 && sqlite.prepare("SELECT COUNT(*) c FROM mails WHERE kind='draft'").get().c === 0, 'sending a draft removes it from Drafts');
    q = await dr([['action', 'draft'], ['subject', 'Bin me'], ['body', 'x']]); const id2 = sqlite.prepare("SELECT id FROM mails WHERE kind='draft'").get().id; const df = new URLSearchParams({ id: String(id2) });
    q = await worker.fetch(new Request(B + '/admin/email/delete', { method: 'POST', headers: { Authorization: 'Basic ' + btoa('a:pw'), Origin: B, 'Content-Type': 'application/x-www-form-urlencoded' }, body: df.toString() }), env); ok(sqlite.prepare("SELECT COUNT(*) c FROM mails WHERE kind='draft'").get().c === 0, 'a draft can be deleted'); }
  { const dr = async (fields) => { const f = new FormData(); for (const [k, v] of fields) f.append(k, v); return worker.fetch(new Request(B + '/admin/email', { method: 'POST', headers: { Authorization: 'Basic ' + btoa('a:pw'), Origin: B }, body: f }), env); };
    const fwd = []; env.FORWARD_TO = 'me@gmail.test'; const rawMail = 'From: =?UTF-8?B?TWlzcyBZb3VuZw==?= <young@school.test>\r\nTo: info@mathsstudio.co.uk\r\nSubject: Parent council\r\nMessage-ID: <abc@school.test>\r\nContent-Type: text/plain; charset=utf-8\r\n\r\nYes, please come on Tuesday.\r\n';
    await worker.email({ raw: new Response(rawMail).body, forward: async a => { fwd.push(a); } }, env);
    ok(fwd.length === 1 && fwd[0] === 'me@gmail.test', 'incoming mail is still forwarded to Gmail');
    const ib = sqlite.prepare('SELECT * FROM inbox').get(); ok(ib && ib.from_email === 'young@school.test' && ib.from_name === 'Miss Young' && /come on Tuesday/.test(ib.body) && ib.unread === 1, 'incoming mail is saved in the Inbox, unread');
    q = await worker.fetch(new Request(B + '/admin', { headers: { Authorization: 'Basic ' + btoa('a:pw') } }), env); ok(/Inbox \(1 new\)/.test(await q.text()), 'admin shows the unread count');
    q = await worker.fetch(new Request(B + '/admin?reply=' + ib.id, { headers: { Authorization: 'Basic ' + btoa('a:pw') } }), env); const rt = await q.text();
    ok(/value="Re: Parent council"/.test(rt) && /value="young@school.test"/.test(rt) && /&gt; Yes, please come on Tuesday/.test(rt), 'Reply fills in To, Subject and the quoted message');
    one.length = 0; q = await dr([['action', 'send'], ['reply_id', String(ib.id)], ['to_other', 'young@school.test'], ['subject', 'Re: Parent council'], ['body', 'Thank you, see you Tuesday.']]);
    ok(one.length === 1 && one[0].headers && one[0].headers['In-Reply-To'] === '<abc@school.test>', 'a reply is threaded under the original message');
    ok(sqlite.prepare('SELECT unread FROM inbox').get().unread === 0, 'the message is marked read after replying');
    await worker.email({ raw: new Response('Subject: x\r\n\r\nhi').body, forward: async () => { throw new Error('x'); } }, env); ok(sqlite.prepare('SELECT COUNT(*) c FROM inbox').get().c === 2, 'a forwarding problem does not lose the saved copy');
    q = await worker.fetch(new Request(B + '/admin/inbox', { method: 'POST', headers: { Authorization: 'Basic ' + btoa('a:pw'), Origin: B, 'Content-Type': 'application/x-www-form-urlencoded' }, body: 'id=' + ib.id + '&what=delete' }), env); ok(sqlite.prepare('SELECT COUNT(*) c FROM inbox').get().c === 1, 'an Inbox message can be deleted'); delete env.FORWARD_TO; }
  { const ids = sqlite.prepare("SELECT id FROM mails WHERE kind='sent' ORDER BY id").all().map(r => r.id), before = ids.length; ok(before >= 2, 'there are sent emails to tidy');
    const f = new FormData(); f.append('ids', String(ids[0])); f.append('ids', String(ids[1])); f.append('ids', 'abc'); q = await worker.fetch(new Request(B + '/admin/email/delete-sent', { method: 'POST', headers: { Authorization: 'Basic ' + btoa('a:pw'), Origin: B }, body: f }), env);
    ok(q.status === 303 && sqlite.prepare("SELECT COUNT(*) c FROM mails WHERE kind='sent'").get().c === before - 2, 'selected sent emails are deleted, others stay');
    q = await worker.fetch(new Request(B + '/admin/email/delete-sent', { method: 'POST', headers: { Origin: B }, body: new FormData() }), env); ok(q.status === 401, 'deleting sent emails needs the admin password'); }
  globalThis.fetch = rf2; }
// admin: forgot password
{ const sent = []; const rf3 = globalThis.fetch; globalThis.fetch = async (u, o) => { if (String(u).endsWith('api.resend.com/emails')) { sent.push(JSON.parse(o.body)); return new Response('{}', { status: 200 }); } return rf3(u, o); };
  const post = (path, body) => worker.fetch(new Request(B + path, { method: 'POST', headers: { Origin: B, 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(body).toString() }), env);
  sqlite.prepare('DELETE FROM rate').run();
  let q = await worker.fetch(new Request(B + '/admin'), env); ok(/Forgot password\?/.test(await q.text()), 'admin sign-in page has a Forgot password link');
  q = await post('/admin/forgot', {}); ok(/on its way/.test(await q.text()) && sent.length === 0, 'with no owner email set up, nothing is sent and nothing is revealed');
  sqlite.prepare('DELETE FROM rate').run(); env.FORWARD_TO = 'owner@gmail.test';
  q = await post('/admin/forgot', {}); ok(/on its way/.test(await q.text()) && sent.length === 1 && sent[0].to.join() === 'owner@gmail.test', 'reset link goes only to the owner email');
  const link = (sent[0].text.match(/\/admin\/reset\?t=[a-f0-9A-Za-z_-]+/) || [''])[0]; ok(!!link, 'the email holds a reset link');
  const tok = link.split('t=')[1];
  q = await worker.fetch(new Request(B + link), env); ok(/Choose a new admin password/.test(await q.text()), 'the link opens the new password form');
  q = await post('/admin/reset', { t: tok, password: 'short', password2: 'short' }); ok(/at least 10/.test(await q.text()), 'a short new password is refused');
  q = await post('/admin/reset', { t: tok, password: 'a-long-new-pass', password2: 'different-pass-1' }); ok(/not the same/.test(await q.text()), 'two different passwords are refused');
  q = await post('/admin/reset', { t: 'wrongtoken', password: 'a-long-new-pass', password2: 'a-long-new-pass' }); ok(/expired or was already used/.test(await q.text()), 'a made-up link does not work');
  q = await post('/admin/reset', { t: tok, password: 'a-long-new-pass', password2: 'a-long-new-pass' }); ok(/Password changed/.test(await q.text()), 'a good new password is saved');
  q = await worker.fetch(new Request(B + link), env); ok(/expired or was already used/.test(await q.text()), 'the link works only once');
  q = await post('/admin/login', { password: 'a-long-new-pass' }); ok(q.status === 303 && /ms_admin=/.test(q.headers.get('Set-Cookie') || ''), 'the new password signs in');
  q = await post('/admin/login', { password: 'pw' }); ok(q.status === 401, 'the old password no longer works');
  sqlite.prepare("DELETE FROM admin_settings").run(); sqlite.prepare('DELETE FROM rate').run(); delete env.FORWARD_TO; globalThis.fetch = rf3; }
// admin log out
{ let q = await worker.fetch(new Request(B + '/admin/logout'), env); const t = await q.text(); ok(q.status === 200 && /logged out of admin/.test(t) && /\/admin\/bye/.test(t), 'admin log out page works without the password');
  q = await worker.fetch(new Request(B + '/admin/bye'), env); ok(q.status === 401 && /MathsStudio admin/.test(q.headers.get('WWW-Authenticate') || ''), 'log out replaces the saved admin password');
  sqlite.prepare('DELETE FROM rate').run();
  for (let i = 0; i < 12; i++) await worker.fetch(new Request(B + '/admin', { headers: { Authorization: 'Basic ' + btoa('logged-out:x'), 'CF-Connecting-IP': '9.9.9.9' } }), env);
  q = await worker.fetch(new Request(B + '/admin', { headers: { Authorization: 'Basic ' + btoa('a:pw'), 'CF-Connecting-IP': '9.9.9.9' } }), env); ok(q.status === 200 && /href="\/admin\/logout"/.test(await q.text()), 'after log out the right password still works, and the page has a Log out button'); }
globalThis.fetch = rf;
// monthly subscription
const nowS = () => Math.floor(Date.now() / 1000); let subState = { object: 'subscription', id: 'sub_test_1', status: 'active', customer: 'cus_test_1', current_period_end: nowS() + 30 * 86400 }; let portalBody = null; let subPost = null;
globalThis.fetch = async (u, o) => {
  u = String(u);
  if (u.includes('api.stripe.com/v1/checkout/sessions/cs_')) return new Response(JSON.stringify(sess), { status: 200 });
  if (u.includes('api.stripe.com/v1/checkout/sessions')) { stripeBody = String(o.body); return new Response(JSON.stringify({ url: 'https://checkout.stripe.test/s2' }), { status: 200 }); }
  if (u.includes('api.stripe.com/v1/subscriptions/')) { if (o && o.method === 'POST') { subPost = String(o.body); subState.cancel_at_period_end = /cancel_at_period_end=true/.test(subPost); } return new Response(JSON.stringify(subState), { status: 200 }); }
  if (u.includes('api.stripe.com/v1/billing_portal/sessions')) { portalBody = String(o.body); return new Response(JSON.stringify({ url: 'https://billing.stripe.test/p1' }), { status: 200 }); }
  return realFetch(u, o);
};
env.STRIPE_SECRET_KEY = 'sk_test_x';
r = await call('/api/checkout', { method: 'POST', json: { year: 'S2', plan: 'month' } });
ok(r.status === 200 && /mode=subscription/.test(stripeBody) && /unit_amount%5D=299/.test(stripeBody) && /recurring%5D%5Binterval%5D=month/.test(stripeBody) && /subscription_data%5Bmetadata%5D%5Byear%5D=S2/.test(stripeBody), 'monthly checkout is a 2.99 GBP monthly subscription');
r = await call('/api/checkout', { method: 'POST', json: { year: 'S2' } }); ok(/mode=payment/.test(stripeBody) && /unit_amount%5D=2000/.test(stripeBody), 'yearly checkout is still the 20 GBP one-off');
Object.assign(sess, { id: 'cs_test_sub1234567890', mode: 'subscription', subscription: 'sub_test_1', customer: 'cus_test_1', payment_status: 'paid', metadata: { user_id: String(uid), year: 'S2' } });
r = await call('/api/confirm', { method: 'POST', json: { session_id: 'cs_test_sub1234567890' } }); ok(JSON.parse(r.text).ok === true, 'confirm grants the monthly plan');
let row = sqlite.prepare("SELECT until, sub_id, cust_id FROM purchases WHERE user_id=? AND year='S2'").get(uid);
{ const mm = sent.filter(m => /Payment received/.test(m.subject) && /S2/.test(m.subject)); ok(mm.length === 1 && /renews each month/.test(mm[0].text) && /year=S2/.test(mm[0].text), 'monthly payment sends a confirmation email that mentions renewal'); }
ok(row.sub_id === 'sub_test_1' && row.cust_id === 'cus_test_1' && Math.abs(row.until - (subState.current_period_end + 2 * 86400)) < 5, 'monthly access runs to period end plus 2 days grace');
r = await call('/account/'); ok(/S2 unlocked · until/.test(r.text) && /Manage subscription/.test(r.text), 'account shows the end date and the manage button');
ok(/href="\/account\/subscription"/.test(r.text) && !/receipts/i.test(r.text), 'the button is called Manage subscription and links to the in-site page');
r = await call('/account/portal', { method: 'POST', body: {} }); ok(r.status === 303 && r.loc === '/account/subscription', 'the old billing-portal link goes to the in-site page');
sqlite.prepare("INSERT INTO purchases (user_id, year, until, created_at) VALUES (?, 'P7', ?, ?)").run(uid, nowS() + 300 * 86400, new Date().toISOString());
r = await call('/account/subscription'); ok(/P7 · 12-month pass/.test(r.text) && /does not renew/.test(r.text) && !/name="year" value="P7"/.test(r.text), 'subscription page also lists a one-off 12-month pass, with no cancel button');
r = await call('/account/subscription'); ok(r.status === 200 && /S2 · £2.99 a month/.test(r.text) && /Active\./.test(r.text) && /Cancel subscription/.test(r.text) && /different from a refund/.test(r.text), 'subscription page shows the monthly plan with a cancel option');
sent.length = 0; r = await call('/account/subscription/cancel', { method: 'POST', body: { year: 'S2' } }); ok(r.status === 303 && subPost === null, 'cancelling without ticking the box changes nothing');
r = await call('/account/subscription/cancel', { method: 'POST', body: { year: 'S2', sure: '1' } }); ok(r.status === 303 && /done=cancelled/.test(r.loc) && /cancel_at_period_end=true/.test(subPost), 'cancel stops the subscription at the end of the paid month through Stripe');
ok(sent.length === 1 && sent[0].to[0] !== 'info@mathsstudio.co.uk' && /cancelled/i.test(sent[0].subject) && /No more payments/.test(sent[0].text), 'cancel emails only the customer, not the owner');
r = await call('/account/subscription?done=cancelled'); ok(/No more payments will be taken/.test(r.text) && /Keep my subscription/.test(r.text) && !/Cancel subscription<\/button>/.test(r.text), 'after cancelling the page shows the end date and a keep button');
r = await call('/account/subscription/resume', { method: 'POST', body: { year: 'S2' } }); ok(r.status === 303 && /done=kept/.test(r.loc) && /cancel_at_period_end=false/.test(subPost), 'keep my subscription undoes the cancel');
r = await call('/account/subscription/cancel', { method: 'POST', body: { year: 'P5', sure: '1' } }); ok(/done=error/.test(r.loc), 'cannot cancel a year that has no subscription');
r = await call('/account/subscription/cancel', { method: 'POST', headers: { Origin: 'https://evil.test' }, body: { year: 'S2', sure: '1' } }); ok(r.status === 400 || r.status === 403, 'cancel from another website is refused');
{ env.STRIPE_WEBHOOK_SECRET = 'whsec_t'; const pl = JSON.stringify({ type: 'customer.subscription.deleted', data: { object: { id: 'sub_test_1' } } }), t = String(nowS());
  const key = await crypto.subtle.importKey('raw', new TextEncoder().encode('whsec_t'), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']), sig = [...new Uint8Array(await crypto.subtle.sign('HMAC', key, new TextEncoder().encode(t + '.' + pl)))].map(x => x.toString(16).padStart(2, '0')).join('');
  const wr = await worker.fetch(new Request(B + '/api/stripe-webhook', { method: 'POST', headers: { 'Stripe-Signature': 't=' + t + ',v1=' + sig, 'CF-Connecting-IP': '2.2.2.2' }, body: pl }), env);
  const ru = sqlite.prepare("SELECT until FROM purchases WHERE user_id=? AND year='S2'").get(uid); ok(wr.status === 200 && ru.until <= nowS(), 'when Stripe says the subscription ended, access stops by itself'); sqlite.prepare("UPDATE purchases SET until=? WHERE user_id=? AND year='S2'").run(nowS() + 30 * 86400, uid); sqlite.prepare("DELETE FROM purchases WHERE user_id=? AND year='P7'").run(uid); }
// refund request button
{ const em = sqlite.prepare('SELECT email FROM users WHERE id=?').get(uid).email;
  r = await call('/account/'); ok(/Request a refund/.test(r.text) && /<option>S2<\/option>/.test(r.text), 'account shows the refund request button for a paid year');
  sent.length = 0; r = await call('/account/refund', { method: 'POST', body: { year: 'P5', reason: 'x' } }); ok(r.status === 400 && sent.length === 0, 'refund request for a year they have not paid for is refused');
  r = await call('/account/refund', { method: 'POST', body: { year: 'S2', reason: 'Not right for us <b>' } });
  ok(r.status === 200 && sent.length === 2 && sent[0].to[0] === 'info@mathsstudio.co.uk' && sent[0].reply_to === em && /Within 14 days: yes/.test(sent[0].text) && /Not right for us/.test(sent[0].text) && sent[1].to[0] === em, 'refund request emails the owner (reply goes to the customer) and confirms to the customer');
  await call('/account/refund', { method: 'POST', body: { year: 'S2' } }); r = await call('/account/refund', { method: 'POST', body: { year: 'S2' } }); ok(r.status === 429, 'refund requests are limited to two a day');
  const keep = cookieJar; cookieJar = ''; r = await call('/account/refund', { method: 'POST', body: { year: 'S2' } }); ok(r.status === 303 && r.loc === '/login/', 'refund request needs sign-in'); cookieJar = keep; }
// Request a lesson (subscribers only)
{ const em = sqlite.prepare('SELECT email FROM users WHERE id=?').get(uid).email;
  const keep = cookieJar; cookieJar = ''; r = await call('/api/request', { method: 'POST', json: { year: 'S2', topic: 'Fractions' } }); ok(r.status === 401, 'request a lesson needs sign-in'); cookieJar = keep;
  sqlite.prepare('UPDATE purchases SET user_id = -user_id WHERE user_id=?').run(uid);
  r = await call('/api/request', { method: 'POST', json: { year: 'S2', topic: 'Fractions' } }); ok(r.status === 403, 'request a lesson is locked without a paid year');
  sqlite.prepare('UPDATE purchases SET user_id = -user_id WHERE user_id=?').run(-uid);
  r = await call('/api/request', { method: 'POST', json: { year: 'P5', topic: 'Fractions' } }); ok(r.status === 400, 'request a lesson only for a paid year');
  r = await call('/api/request', { method: 'POST', json: { year: 'S2', topic: ' ' } }); ok(r.status === 400, 'request a lesson needs a topic');
  r = await call('/api/request', { method: 'POST', headers: { Origin: 'https://evil.test' }, json: { year: 'S2', topic: 'Fractions' } }); ok(r.status === 403, 'request a lesson blocks other sites');
  sent.length = 0; r = await call('/api/request', { method: 'POST', json: { year: 'S2', topic: 'Long division', details: 'Gets stuck with remainders <b>' } });
  ok(r.status === 200 && JSON.parse(r.text).ok && sent.length === 1 && sent[0].to[0] === 'info@mathsstudio.co.uk' && sent[0].reply_to === em && /Lesson request: S2 · Long division/.test(sent[0].subject) && /Gets stuck with remainders/.test(sent[0].text), 'request a lesson emails the owner with reply-to the parent');
  r = await call('/admin', { auth: 'pw' }); ok(/Lesson requests/.test(r.text) && /Long division/.test(r.text) && /&lt;b&gt;/.test(r.text) && /Most asked:/.test(r.text), 'admin lists lesson requests safely');
  { const rid = sqlite.prepare('SELECT id FROM lesson_requests ORDER BY id DESC').get().id; sent.length = 0;
    const rp = await worker.fetch(new Request(B + '/admin/reply', { method: 'POST', headers: { Authorization: 'Basic ' + btoa('a:pw'), Origin: B, 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ id: String(rid), body: 'Hello, here is a new lesson.' }).toString() }), env);
    const rt = await rp.text(); ok(rp.status === 200 && /Reply sent to/.test(rt) && sent.length === 1 && sent[0].to[0] === em && /Re: your lesson request: S2/.test(sent[0].subject) && sqlite.prepare('SELECT replied_at FROM lesson_requests WHERE id=?').get(rid).replied_at && /Replied /.test(rt), 'admin can reply to a lesson request and it is marked replied');
    const rp2 = await worker.fetch(new Request(B + '/admin/reply', { method: 'POST', headers: { Authorization: 'Basic ' + btoa('a:wrong'), Origin: B, 'Content-Type': 'application/x-www-form-urlencoded' }, body: 'id=' + rid + '&body=x' }), env); ok(rp2.status === 401, 'replying needs the admin password'); }
  for (let i = 0; i < 4; i++) await call('/api/request', { method: 'POST', json: { year: 'S2', topic: 'Topic ' + i } });
  r = await call('/api/request', { method: 'POST', json: { year: 'S2', topic: 'One more' } }); ok(r.status === 429, 'lesson requests are limited to five a day'); }
// renewal is picked up near the end of the period
sqlite.prepare("UPDATE purchases SET until=?, synced_at=NULL WHERE user_id=? AND year='S2'").run(nowS() + 86400, uid);
subState.current_period_end = nowS() + 30 * 86400;
r = await call('/api/me'); row = sqlite.prepare("SELECT until FROM purchases WHERE user_id=? AND year='S2'").get(uid);
ok(row.until > nowS() + 29 * 86400, 'a paid renewal extends access');
// cancelled plan is not extended
sqlite.prepare("UPDATE purchases SET until=?, synced_at=NULL WHERE user_id=? AND year='S2'").run(nowS() + 86400, uid);
subState.status = 'canceled'; r = await call('/api/me'); row = sqlite.prepare("SELECT until FROM purchases WHERE user_id=? AND year='S2'").get(uid);
ok(row.until < nowS() + 2 * 86400, 'a cancelled plan is not extended');
// checkout shows the consent wording; admin can remove a paid year after a refund
ok(/custom_text%5Bsubmit%5D%5Bmessage%5D=/.test(stripeBody || '') && /14-day/.test(decodeURIComponent(stripeBody || '')) && /terms/.test(decodeURIComponent(stripeBody || '')), 'checkout shows terms and 14-day wording');
/* the admin forms answer with a redirect back to /admin; follow it the way a browser would */
const afterPost = async (pw, p) => { const res = await p; if (res.status !== 303) return res; const loc = res.headers.get('Location'); ok(/^\/admin\?note=/.test(loc), 'admin change goes back to a fresh admin page'); return worker.fetch(new Request(B + loc.replace(/#.*$/, ''), { headers: { Authorization: 'Basic ' + btoa('a:' + pw), 'CF-Connecting-IP': '8.8.8.8' } }), env); };
const revPost = (body, pw = 'pw') => afterPost(pw, worker.fetch(new Request(B + '/admin/revoke', { method: 'POST', headers: { Authorization: 'Basic ' + btoa('a:' + pw), Origin: B, 'Content-Type': 'application/x-www-form-urlencoded', 'CF-Connecting-IP': '8.8.8.8' }, body: new URLSearchParams(body).toString() }), env));
r = await revPost({ email: 'parent@example.com', year: 'S2' }, 'wrong'); ok(r.status === 401, 'revoke needs the admin password');
const had = sqlite.prepare("SELECT COUNT(*) c FROM purchases WHERE user_id=? AND year='S2'").get(uid).c;
r = await revPost({ email: 'parent@example.com', year: 'S2' }); const revTxt = await r.text();
ok(had === 1 && /Removed S2 access/.test(revTxt) && sqlite.prepare("SELECT COUNT(*) c FROM purchases WHERE user_id=? AND year='S2'").get(uid).c === 0, 'admin can remove a paid year');
r = await revPost({ email: 'nobody@example.com', year: 'S2' }); ok(/No account found/.test(await r.text()), 'revoke reports unknown email');
// admin can give access
const grantPost = (body, pw = 'pw') => afterPost(pw, worker.fetch(new Request(B + '/admin/grant', { method: 'POST', headers: { Authorization: 'Basic ' + btoa('a:' + pw), Origin: B, 'Content-Type': 'application/x-www-form-urlencoded', 'CF-Connecting-IP': '8.8.8.8' }, body: new URLSearchParams(body).toString() }), env));
r = await grantPost({ email: 'parent@example.com', year: 'ALL', months: '12' }, 'wrong'); ok(r.status === 401, 'give access needs the admin password');
r = await grantPost({ email: 'nobody@example.com', year: 'ALL', months: '12' }); ok(/No account found/.test(await r.text()), 'give access reports unknown email');
r = await grantPost({ email: 'parent@example.com', year: 'ALL', months: '12' }); const gTxt = await r.text(); ok(/all years access for 12 months/.test(gTxt), 'give access to all years works');
ok(/<td>All years<br><small class="note">until \d{4}-\d\d-\d\d( or later)?<\/small><\/td>/.test(gTxt) && /background:#fff6d6/.test(gTxt), 'the sign-ups table shows All years and the end date straight away, with the row highlighted');
ok(sqlite.prepare("SELECT COUNT(*) c FROM purchases WHERE user_id=? AND until>?").get(uid, nowS()).c === 7, 'all seven paid years (P4 to S3) are open after giving all years');
await grantPost({ email: 'parent@example.com', year: 'P5', months: '60' });
ok(sqlite.prepare("SELECT until FROM purchases WHERE user_id=? AND year='P5'").get(uid).until > nowS() + 365 * 86400 * 5, 'a further grant extends the time');
// progress is saved to the account and follows the email
r = await call('/api/me'); ok(JSON.parse(r.text).signedIn === true, 'still signed in for progress tests');
const jarP = cookieJar; cookieJar = ''; r = await call('/api/progress'); ok(r.status === 401, 'progress needs sign-in'); cookieJar = jarP;
r = await call('/api/progress', { method: 'POST', json: { progress: { t5: { steps: { learn1: true }, best: 3 } } } }); ok(r.status === 200 && JSON.parse(r.text).progress.t5.steps.learn1 === true, 'progress is saved');
r = await call('/api/progress', { method: 'POST', json: { progress: { t5: { steps: {}, sets: { 'medium|practise': [2, 0, 0, 99, -1, 'x'], 'bad|key': [1], 'low|practical': [0] } } } } }); { const pr = JSON.parse(r.text).progress.t5; ok(JSON.stringify(pr.sets['medium|practise']) === '[0,2]' && JSON.stringify(pr.sets['low|practical']) === '[0]' && !pr.sets['bad|key'], 'finished sets are saved and cleaned'); }
r = await call('/api/progress', { method: 'POST', json: { progress: { t5: { steps: {}, sets: { 'medium|practise': [1] } } } } }); ok(JSON.stringify(JSON.parse(r.text).progress.t5.sets['medium|practise']) === '[0,1,2]', 'finished sets from two devices are joined');
r = await call('/api/progress', { method: 'POST', json: { progress: { rv: { 't5|medium|practise|2': { u: 100, h: 123, r: '1011', a: [0, 'x', 2, 'bad'.repeat(30)] }, 'bad key': { u: 1, h: 1, r: '1', a: [] }, 't5|low|practise|3': { u: 1, h: 1, r: 'xyz', a: [] } } } } }); { const rv = JSON.parse(r.text).progress.rv; ok(r.status === 200 && rv['t5|medium|practise|2'].r === '1011' && rv['t5|medium|practise|2'].a[3].length === 30 && Object.keys(rv).length === 1, 'answers of a finished set are saved and cleaned'); }
r = await call('/api/progress', { method: 'POST', json: { progress: { rv: { 't5|medium|practise|2': { u: 50, h: 9, r: '0000', a: [] } } } } }); ok(JSON.parse(r.text).progress.rv['t5|medium|practise|2'].r === '1011', 'an older attempt does not replace a newer one');
r = await call('/api/progress', { method: 'POST', json: { progress: { rv: { 't5|medium|practise|2': { u: 200, h: 10, r: '1111', a: [] } } } } }); ok(JSON.parse(r.text).progress.rv['t5|medium|practise|2'].r === '1111', 'the latest attempt of a set is kept');
r = await call('/api/progress', { method: 'POST', json: { progress: { t201: { steps: { watch: true, fl1: true } }, t305: { steps: { fl4: true } }, t401: { steps: { practise: true }, best: 17 } } } }); { const pr = JSON.parse(r.text).progress; ok(r.status === 200 && pr.t201.steps.watch && pr.t201.steps.fl1 && pr.t305.steps.fl4 && pr.t401.best === 17 && pr.t5.steps.learn1, 'First level progress (P2, P3, P4) is saved like the other years'); }
r = await call('/api/progress', { method: 'POST', json: { progress: { t5: { steps: { warm: true }, best: 2 }, t6: { steps: { learn1: true } } } } });
let pj = JSON.parse(r.text).progress; ok(pj.t5.steps.learn1 && pj.t5.steps.warm && pj.t5.best === 3 && pj.t6.steps.learn1, 'progress from two devices is added together, best score kept');
r = await call('/api/progress'); pj = JSON.parse(r.text).progress; ok(pj.t5.steps.warm === true && pj.t6.steps.learn1 === true, 'progress loads back on another device');
r = await call('/api/progress', { method: 'POST', json: { progress: { t7: { steps: { 'bad id': true, ok_1: true, nope: 'x' } }, __proto__: { x: 1 }, evil: { steps: { a: true } } } } });
pj = JSON.parse(r.text).progress; ok(pj.t7.steps.ok_1 === true && !pj.t7.steps['bad id'] && !pj.t7.steps.nope && !pj.evil, 'odd progress data is cleaned');
r = await call('/api/progress', { method: 'POST', json: { replace: true, progress: { t6: { steps: { learn1: true } } } } }); pj = JSON.parse(r.text).progress; ok(!pj.t5 && pj.t6.steps.learn1, 'a reset replaces saved progress');
r = await call('/api/progress', { method: 'POST', body: 'x=1', headers: { 'Content-Type': 'application/x-www-form-urlencoded' } }); ok(r.status === 400, 'progress only accepts JSON');
// Strengths Check results and skill tallies are kept, cleaned, and the newer check wins
r = await call('/api/progress', { method: 'POST', json: { progress: { sc: { u: 5, checks: [{ y: 'P6', at: 1, a: [[1, 0, 1, 'Place value']] }], bad: 'x'.repeat(500), 'no way': 1, f: () => 1 }, sk: { 'Place value': [3, 4], Fractions: [9, 2], bad: 'x' } } } });
pj = JSON.parse(r.text).progress; ok(pj.sc && pj.sc.u === 5 && pj.sc.checks[0].a[0][3] === 'Place value' && pj.sc.bad.length === 80 && !pj.sc['no way'] && pj.sk['Place value'][1] === 4 && pj.sk.Fractions[0] === 2 && !pj.sk.bad && pj.t6.steps.learn1, 'strengths check data is saved and cleaned');
r = await call('/api/progress', { method: 'POST', json: { progress: { sc: { u: 3, checks: [] }, sk: { 'Place value': [1, 2] } } } });
pj = JSON.parse(r.text).progress; ok(pj.sc.u === 5 && pj.sc.checks.length === 1 && pj.sk['Place value'][1] === 4, 'an older strengths check save does not overwrite a newer one');
r = await call('/api/progress', { method: 'POST', json: { progress: { sc: { u: 9, big: Array(100).fill('y'.repeat(80)).map(x => [x, x, x, x, x, x, x, x, x, x]) } } } });
pj = JSON.parse(r.text).progress; ok(pj.sc.u === 5, 'an oversized strengths check save is refused');
// child profiles: separate progress for each child, saved on the server
const jarL = cookieJar; cookieJar = ''; r = await call('/api/learners'); ok(r.status === 401, 'profiles need sign-in'); cookieJar = jarL;
r = await call('/api/learners'); let lj = JSON.parse(r.text); ok(r.status === 200 && lj.learners.length === 0 && lj.avatars.includes('fox') && lj.max === 4, 'a new account has no profiles yet');
r = await call('/api/learners', { method: 'POST', json: { action: 'add', name: 'Amira', avatar: 'fox' } }); lj = JSON.parse(r.text);
const amira = lj.learners[0] && lj.learners[0].id; ok(r.status === 200 && lj.learners.length === 1 && lj.learners[0].name === 'Amira', 'a first profile can be added');
r = await call('/api/progress?learner=' + amira); pj = JSON.parse(r.text).progress; ok(pj.t6 && pj.t6.steps.learn1 === true, 'the first profile keeps the progress already saved to the account');
r = await call('/api/learners', { method: 'POST', json: { action: 'add', name: 'Zayn', avatar: 'rocket' } }); const zayn = JSON.parse(r.text).learners[1].id;
r = await call('/api/progress?learner=' + zayn); ok(Object.keys(JSON.parse(r.text).progress).length === 0, 'a second child starts with no progress');
r = await call('/api/progress?learner=' + zayn, { method: 'POST', json: { progress: { t9: { steps: { warm: true } } } } }); ok(r.status === 200 && JSON.parse(r.text).progress.t9.steps.warm, 'progress is saved to the chosen child');
// cancelling or letting a plan lapse keeps the child's progress; coming back later carries on from the same place
r = await call('/api/progress?learner=' + zayn, { method: 'POST', json: { progress: { t404: { steps: {}, sets: { 'medium|practical': [0, 1] } } } } });
sqlite.prepare('UPDATE purchases SET until = ? WHERE user_id = ?').run(Math.floor(Date.now() / 1000) - 86400, uid);
ok(sqlite.prepare('SELECT until FROM purchases WHERE user_id=?').get(uid).until < Math.floor(Date.now() / 1000), 'plan has run out (cancelled)');
r = await call('/api/progress?learner=' + zayn); { const pr = JSON.parse(r.text).progress; ok(r.status === 200 && JSON.stringify(pr.t404.sets['medium|practical']) === '[0,1]' && pr.t9.steps.warm, 'after cancelling, the saved progress is still there'); }
sqlite.prepare('DELETE FROM purchases WHERE user_id = ?').run(uid);
sqlite.prepare('DELETE FROM rate').run(); cookieJar = ''; r = await call('/api/progress?learner=' + zayn); ok(r.status === 401, 'signed out with no plan: progress is private');
r = await call('/api/login', { method: 'POST', json: { email: 'parent@example.com', password: 'NewPassw0rd!y' } }); ok(r.status === 200, 'same email signs in again later');
r = await call('/api/progress?learner=' + zayn); { const pr = JSON.parse(r.text).progress; ok(JSON.stringify(pr.t404.sets['medium|practical']) === '[0,1]' && pr.t9.steps.warm, 'signed back in with no plan: progress is still there'); }
env.STRIPE_SECRET_KEY = 'sk_test_x'; env.STRIPE_WEBHOOK_SECRET = 'whsec_x';
r = await hook({ id: 'evt_resub', type: 'checkout.session.completed', data: { object: { id: 'cs_test_resub1234', payment_status: 'paid', metadata: { user_id: String(uid), year: 'P6' } } } }); ok(r.status === 200 && sqlite.prepare('SELECT until FROM purchases WHERE user_id=?').get(uid).until > Math.floor(Date.now() / 1000), 'subscribing again gives access');
r = await call('/api/progress?learner=' + zayn); { const pr = JSON.parse(r.text).progress; ok(JSON.stringify(pr.t404.sets['medium|practical']) === '[0,1]' && pr.t9.steps.warm, 'after subscribing again, the child carries on where they left off'); }

r = await call('/api/progress?learner=' + amira); pj = JSON.parse(r.text).progress; ok(!pj.t9 && pj.t6, 'one child\'s progress does not appear on the other');
r = await call('/api/progress'); pj = JSON.parse(r.text).progress; ok(!pj.t9, 'account-level progress is untouched by a child profile');
r = await call('/api/learners', { method: 'POST', json: { action: 'add', name: '<script>', avatar: 'fox' } }); ok(r.status === 400, 'odd characters in a name are refused');
r = await call('/api/learners', { method: 'POST', json: { action: 'add', name: 'Maya', avatar: 'dragon' } }); ok(r.status === 400, 'only listed avatars are accepted');
r = await call('/api/learners', { method: 'POST', json: { action: 'add', name: 'A'.repeat(21), avatar: 'fox' } }); ok(r.status === 400, 'a name over 20 characters is refused');
r = await call('/api/learners', { method: 'POST', json: { action: 'update', id: zayn, name: 'Zayn B', avatar: 'robot' } }); lj = JSON.parse(r.text); ok(lj.learners.some(x => x.id === zayn && x.name === 'Zayn B' && x.avatar === 'robot'), 'a profile can be renamed and its avatar changed');
await call('/api/learners', { method: 'POST', json: { action: 'add', name: 'Maya', avatar: 'owl' } });
await call('/api/learners', { method: 'POST', json: { action: 'add', name: 'Ola', avatar: 'cat' } });
r = await call('/api/learners', { method: 'POST', json: { action: 'add', name: 'Fifth', avatar: 'dino' } }); ok(r.status === 400 && /up to 4/.test(JSON.parse(r.text).error), 'no more than four children per account');
sqlite.prepare("INSERT INTO learners (id, user_id, name, avatar, created_at) VALUES (9001, 987654, 'Other', 'fox', 'x')").run();
r = await call('/api/progress?learner=9001'); ok(r.status === 404, 'another account\'s child cannot be read');
r = await call('/api/progress?learner=9001', { method: 'POST', json: { progress: { t1: { steps: { a: true } } } } }); ok(r.status === 404, 'another account\'s child cannot be written to');
r = await call('/api/learners', { method: 'POST', json: { action: 'delete', id: 9001 } }); ok(r.status === 404, 'another account\'s child cannot be deleted');
r = await call('/api/learners', { method: 'POST', json: { action: 'add', name: 'Evil', avatar: 'fox' }, headers: { Origin: 'https://evil.example' } }); ok(r.status === 403, 'profile changes from another site are refused');
r = await call('/api/learners', { method: 'POST', json: { action: 'delete', id: zayn } }); lj = JSON.parse(r.text);
ok(!lj.learners.some(x => x.id === zayn) && sqlite.prepare('SELECT COUNT(*) c FROM learner_progress WHERE learner_id=?').get(zayn).c === 0, 'deleting a profile deletes its progress');
r = await call('/api/me'); ok(/font-src 'self'/.test(r.r.headers.get('Content-Security-Policy') || ''), 'pages may load fonts from our own site (maths fractions)');
globalThis.fetch = realFetch; delete env.STRIPE_SECRET_KEY;
console.log(fails ? fails + ' FAILED' : 'ALL PASSED');

