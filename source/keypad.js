/* MathsStudio on-screen answer keypad (touch screens only).
   Replaces the phone's decimal keypad, which has no minus key on many Android phones.
   data-kp: 'num' = 0-9 - . ; 'frac' = adds / space : */
(function () {
  if (window.__msKeypad) return; window.__msKeypad = 1;
  var coarse = window.matchMedia && window.matchMedia('(pointer: coarse)').matches;
  if (!coarse) return;
  var pad = null, cur = null;
  function mode(el) {
    if (!el || el.tagName !== 'INPUT' || el.disabled || el.readOnly) return '';
    if (el.dataset.kp) return el.dataset.kp;
    var im = el.getAttribute('inputmode');
    if (im === 'decimal') return 'num';
    if (el.id === 'tyIn') return 'frac';
    return '';
  }
  function prep(root) {
    var list = root.querySelectorAll ? root.querySelectorAll('input[inputmode="decimal"],#tyIn') : [];
    for (var i = 0; i < list.length; i++) {
      var el = list[i], m = mode(el); if (!m) continue;
      el.dataset.kp = m; el.setAttribute('inputmode', 'none');
    }
  }
  function put(s) {
    if (!cur) return; var a = cur.selectionStart, b = cur.selectionEnd;
    if (a == null) { cur.value += s; } else { cur.setRangeText(s, a, b, 'end'); }
    cur.dispatchEvent(new Event('input', { bubbles: true }));
  }
  function back() {
    if (!cur) return; var a = cur.selectionStart, b = cur.selectionEnd;
    if (a == null) { cur.value = cur.value.slice(0, -1); }
    else if (a !== b) { cur.setRangeText('', a, b, 'end'); }
    else if (a > 0) { cur.setRangeText('', a - 1, a, 'end'); }
    cur.dispatchEvent(new Event('input', { bubbles: true }));
  }
  function go() {
    if (!cur) return; var f = cur.form;
    if (f) { if (f.requestSubmit) f.requestSubmit(); else f.dispatchEvent(new Event('submit', { cancelable: true, bubbles: true })); return; }
    var p = cur.parentElement, btn = null;
    while (p && !btn) { btn = p.querySelector('button.btn:not([disabled])'); p = p.parentElement; }
    if (btn) btn.click();
  }
  function goLabel() {
    var f = cur && (cur.form || cur.parentElement); var b = f && f.querySelector('button.btn');
    return (b && b.textContent.trim()) || 'Check';
  }
  function css() {
    if (document.getElementById('msKpCss')) return;
    var s = document.createElement('style'); s.id = 'msKpCss';
    s.textContent = '#msKp{position:fixed;left:0;right:0;bottom:0;z-index:99999;padding:10px max(10px,env(safe-area-inset-right)) calc(10px + env(safe-area-inset-bottom,0px)) max(10px,env(safe-area-inset-left));background:#0a1c54;border-top:2px solid #2c4a9a;box-shadow:0 -6px 20px rgba(5,15,50,.45);touch-action:manipulation;user-select:none;-webkit-user-select:none}' +
      '#msKp .g{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;max-width:520px;margin:0 auto}' +
      '#msKp button{font:800 1.5rem system-ui,sans-serif;min-height:54px;border-radius:14px;border:0;background:#28407f;color:#fff;cursor:pointer}' +
      '#msKp button.f{background:#1c3270}#msKp button:active{filter:brightness(1.3)}' +
      '#msKp button.go{background:#6eebe4;color:#0a1c54;font-size:1.15rem}#msKp .w2{grid-column:span 2}';
    document.head.appendChild(s);
  }
  function K(l, c, act, v) { return '<button type="button" class="' + (c || '') + '" data-a="' + act + '" data-v="' + (v || l) + '" aria-label="' + (l === '-' ? 'minus' : l) + '">' + (l === '-' ? '−' : l) + '</button>'; }
  function build(m) {
    var go = '<button type="button" class="go" data-a="g">' + goLabel() + '</button>';
    var h = '<div class="g">' + K('7', '', 'k') + K('8', '', 'k') + K('9', '', 'k') + K('\u232B', 'f', 'b');
    if (m === 'frac') {
      h += K('4', '', 'k') + K('5', '', 'k') + K('6', '', 'k') + K('/', 'f', 'k') +
        K('1', '', 'k') + K('2', '', 'k') + K('3', '', 'k') + K('space', 'f', 'k', ' ') +
        K('0', '', 'k') + K(':', 'f', 'k') + K('-', 'f', 'k', '-') + go;
    } else {
      h += K('4', '', 'k') + K('5', '', 'k') + K('6', '', 'k') + K('-', 'f', 'k', '-') +
        K('1', '', 'k') + K('2', '', 'k') + K('3', '', 'k') + K('.', 'f', 'k') +
        K('0', 'w2', 'k') + go.replace('class="go"', 'class="go w2"');
    }
    return h + '</div>';
  }
  function show(el) {
    css(); var m = mode(el); if (!m) return; cur = el;
    if (!pad) {
      pad = document.createElement('div'); pad.id = 'msKp'; pad.setAttribute('role', 'group'); pad.setAttribute('aria-label', 'Answer keypad');
      pad.addEventListener('pointerdown', function (e) { if (e.target.closest('button')) e.preventDefault(); });
      pad.addEventListener('click', function (e) {
        var b = e.target.closest('button'); if (!b) return; var a = b.dataset.a;
        if (a === 'k') put(b.dataset.v); else if (a === 'b') back(); else if (a === 'g') go();
      });
      document.body.appendChild(pad);
    }
    pad.innerHTML = build(m); pad.hidden = false;
    document.body.style.paddingBottom = (pad.offsetHeight + 12) + 'px';
    setTimeout(function () {
      try {
        var r = el.getBoundingClientRect(), f = (el.form || el.parentElement || el).getBoundingClientRect(), top = pad.getBoundingClientRect().top;
        var bottom = Math.max(r.bottom, f.bottom) + 16;
        if (bottom > top) window.scrollBy({ top: bottom - top, behavior: 'smooth' });
        else if (r.top < 8) window.scrollBy({ top: r.top - 80, behavior: 'smooth' });
      } catch (e) {}
    }, 60);
  }
  function hide() {
    cur = null; if (pad) pad.hidden = true; document.body.style.paddingBottom = '';
  }
  document.addEventListener('focusin', function (e) { prep(document); if (mode(e.target)) show(e.target); });
  document.addEventListener('focusout', function (e) {
    setTimeout(function () { var a = document.activeElement; if (!(a && mode(a)) ) hide(); }, 120);
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') hide(); });
  var mo = new MutationObserver(function (muts) {
    for (var i = 0; i < muts.length; i++) for (var j = 0; j < muts[i].addedNodes.length; j++) { var n = muts[i].addedNodes[j]; if (n.nodeType === 1) { if (n.matches && n.matches('input')) prep({ querySelectorAll: function () { return [n]; } }); else prep(n); } }
    if (cur && !cur.isConnected) hide();
  });
  function start() { prep(document); mo.observe(document.body, { childList: true, subtree: true }); }
  if (document.body) start(); else document.addEventListener('DOMContentLoaded', start);
})();
