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
  function gAmPm() {
    var h = rnd(1, 11), k = pick(['pm24', 'am24', 'which']);
    if (k === 'pm24') return Q({ tag: 'am and pm', text: 'Write <b>' + h + ':00 pm</b> as a 24-hour time (like 14:00).', answer: (h + 12) + ':00', hints: ['For pm times after 12 noon, add 12 hours.'], explain: h + ' + 12 = ' + (h + 12) + ', so ' + (h + 12) + ':00.' });
    if (k === 'am24') return Q({ tag: 'am and pm', text: 'Write <b>' + (h + 12) + ':00</b> as a time using am or pm (like 3 pm).', answer: h + ' pm', hints: ['Take away 12 from a time after 12:00.'], explain: (h + 12) + ' \u2212 12 = ' + h + ', so ' + h + ' pm.' });
    var E = [['Waking up', 'am'], ['Eating dinner', 'pm'], ['Going to school in the morning', 'am'], ['Going to bed', 'pm']], e = pick(E);
    return mk({ tag: 'am and pm', text: 'Which fits best: <b>' + e[0] + '</b> at 7:00 ...?', hints: ['am is from midnight to noon, pm is from noon to midnight.'], explain: e[0] + ' is usually in the ' + (e[1] === 'am' ? 'morning (am)' : 'evening (pm)') + '.' }, mcStr(e[1], [e[1] === 'am' ? 'pm' : 'am']));
  }
  try { if (window.FL && FL.GENS && FL.GENS[406]) { ['low', 'medium', 'high'].forEach(function (l) { (FL.GENS[406][l] = FL.GENS[406][l] || []).push(gAmPm); }); } } catch (e) { }
  try { if (window.FL && FL.GENS && FL.GENS[407]) { ['low', 'medium', 'high'].forEach(function (l) { (FL.GENS[407][l] = FL.GENS[407][l] || []).push(gMmKm); }); } } catch (e) { }
})();
