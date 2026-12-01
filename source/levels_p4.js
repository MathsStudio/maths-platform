/* levels_p4.js: P4 407 mm, m and km conversions added to the topic's own Low, Medium and High lists. */
(function () {
  'use strict';
  var S = window.Studio; if (!S || !S.kit || !window.FL) return;
  var H = S.h, Q = S.kit.Q, rnd = H.rnd, pick = H.pick, shuffle = H.shuffle;
  function mcStr(ans, wrong) { var out = [ans]; wrong.forEach(function (w) { if (out.length < 4 && out.indexOf(w) < 0) out.push(w); }); var i = 1; while (out.length < 4) { var f = String(ans) + String(i++); if (out.indexOf(f) < 0) out.push(f); } return { options: shuffle(out), answer: ans }; }
  function mk(o, m) { o.type = 'mc'; o.options = m.options; o.answer = m.answer; return Q(o); }
  /* P4 mm to km: added to the topic's own Low, Medium and High lists */
  function gMmKm() {
    var k = pick(['mm', 'm', 'km']);
    if (k === 'mm') { var m = rnd(2, 9); return Q({ tag: 'Length units', text: 'Convert <b>' + m * 1000 + ' mm</b> to metres.', answer: String(m), hints: ['1000 mm = 1 m.'], explain: m * 1000 + ' ÷ 1000 = ' + m + ' m.' }); }
    if (k === 'm') { var km = rnd(2, 9); return Q({ tag: 'Length units', text: 'Convert <b>' + km + ' km</b> to metres.', answer: String(km * 1000), hints: ['1 km = 1000 m.'], explain: km + ' × 1000 = ' + km * 1000 + ' m.' }); }
    return mk({ tag: 'Length units', text: 'Which is the best unit to measure the distance from London to Glasgow?', hints: ['Think about how long the distance is.'], explain: 'A very long distance is measured in kilometres (km).' }, mcStr('km', ['mm', 'cm', 'm']));
  }
  try { if (window.FL && FL.GENS && FL.GENS[407]) { ['low', 'medium', 'high'].forEach(function (l) { (FL.GENS[407][l] = FL.GENS[407][l] || []).push(gMmKm); }); } } catch (e) { }
})();
