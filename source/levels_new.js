/* levels_new.js: extra practice questions that fill topics where a level was thin or a lesson part had no questions
   (millions, quadrilaterals, probability words, bar models, take-home pay, vectors, factors and multiples, cube stacks, mm to km).
   Added through S.extraMakers beside the existing makers. Nothing is removed. */
(function () {
  'use strict';
  var S = window.Studio; if (!S || !S.kit) return;
  var H = S.h, Q = S.kit.Q, rnd = H.rnd, pick = H.pick, shuffle = H.shuffle, T = H.trimNum, M = '−';
  function mcStr(ans, wrong) { var out = [ans]; wrong.forEach(function (w) { if (out.length < 4 && out.indexOf(w) < 0) out.push(w); }); var i = 1; while (out.length < 4) { var f = String(ans) + String(i++); if (out.indexOf(f) < 0) out.push(f); } return { options: shuffle(out), answer: ans }; }
  function mk(o, m) { o.type = 'mc'; o.options = m.options; o.answer = m.answer; return Q(o); }
  function comma(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ','); }
  function gbp(x) { return '£' + (Math.round(x * 100) % 100 === 0 ? String(Math.round(x)) : (Math.round(x * 100) / 100).toFixed(2)); }

  /* numbers in the millions: place value, rounding, comparing */
  function gMillions() {
    var k = pick(['digit', 'round', 'compare', 'read', 'add']), n = rnd(1000000, 9899999);
    if (k === 'digit') { var s = String(n), pos = rnd(0, s.length - 1), names = ['millions', 'hundred thousands', 'ten thousands', 'thousands', 'hundreds', 'tens', 'ones'], d = s[pos];
      return mk({ tag: 'Place value to millions', text: 'In <b>' + comma(n) + '</b>, which place does the digit <b>' + d + '</b> (the ' + (pos + 1 === 1 ? 'first' : 'one in position ' + (pos + 1) + ' from the left') + ') sit in?', hints: ['Name the places from the right: ones, tens, hundreds, thousands, ten thousands, hundred thousands, millions.'], explain: 'The digit is in the ' + names[pos] + ' place.' }, mcStr(names[pos], names.filter(function (x) { return x !== names[pos]; }))); }
    if (k === 'round') { var to = pick([10000, 100000, 1000000]), r = Math.round(n / to) * to;
      return Q({ tag: 'Rounding large numbers', text: 'Round <b>' + comma(n) + '</b> to the nearest <b>' + comma(to) + '</b>.', answer: String(r), hints: ['Look at the digit just to the right of the place you are rounding to.', '5 or more rounds up.'], explain: comma(n) + ' rounds to ' + comma(r) + '.' }); }
    if (k === 'compare') { var m2 = n + pick([-1, 1]) * rnd(1, 9) * pick([1000, 10000, 100000]);
      return mk({ tag: 'Comparing large numbers', text: 'Which is <b>bigger</b>: <b>' + comma(n) + '</b> or <b>' + comma(m2) + '</b>?', hints: ['Compare digits from the left, one place at a time.'], explain: 'The bigger number is ' + comma(Math.max(n, m2)) + '.' }, mcStr(comma(Math.max(n, m2)), [comma(Math.min(n, m2)), 'They are equal', 'Cannot tell'])); }
    if (k === 'read') { var a = rnd(1, 9), b = rnd(1, 9) * 100000, c = rnd(0, 9) * 1000, v = a * 1000000 + b + c;
      return Q({ tag: 'Writing large numbers', text: 'Write <b>' + a + ' million, ' + b / 100000 + ' hundred thousand' + (c ? ' and ' + c / 1000 + ' thousand' : '') + '</b> as a number.', answer: String(v), hints: ['1 million = 1,000,000 and 1 hundred thousand = 100,000.'], explain: 'It is ' + comma(v) + '.' }); }
    var x = rnd(2, 9) * 100000, y = rnd(2, 9) * 100000 + rnd(1, 9) * 10000;
    return Q({ tag: 'Large number calculations', text: 'A city has <b>' + comma(x + 1000000) + '</b> people. <b>' + comma(y) + '</b> more people move there. How many people live there now?', answer: String(x + 1000000 + y), hints: ['Add the two numbers, starting from the ones.'], explain: comma(x + 1000000) + ' + ' + comma(y) + ' = ' + comma(x + 1000000 + y) + '.' });
  }
  /* quadrilaterals */
  function gQuad() {
    var Z = [['square', 'four equal sides and four right angles'], ['rectangle', 'opposite sides equal and four right angles'], ['rhombus', 'four equal sides but no right angles'], ['parallelogram', 'two pairs of parallel sides, opposite sides equal, no right angles'], ['trapezium', 'exactly one pair of parallel sides'], ['kite', 'two pairs of equal sides next to each other']];
    var z = pick(Z);
    return mk({ tag: 'Quadrilaterals', text: 'Which quadrilateral has <b>' + z[1] + '</b>?', hints: ['A quadrilateral has 4 sides.', 'Think about which sides are equal or parallel.'], explain: 'A ' + z[0] + ' has ' + z[1] + '.' }, mcStr(z[0], Z.map(function (q) { return q[0]; }).filter(function (q) { return q !== z[0]; })));
  }
  /* probability words */
  function gProbWords() {
    var E = [['A fair coin lands on heads or tails.', 'certain'], ['You roll a 7 on a normal dice.', 'impossible'], ['You get heads when you flip a fair coin.', 'even chance'], ['The sun will rise tomorrow.', 'certain'], ['You roll a 6 on a normal dice.', 'unlikely'], ['You roll a number less than 6 on a normal dice.', 'likely'], ['A bag has only red balls. You pick a blue ball.', 'impossible'], ['A bag has 9 red and 1 blue ball. You pick red.', 'likely']];
    var e = pick(E); return mk({ tag: 'Probability words', text: e[0] + ' Which word best describes the chance?', hints: ['Use impossible, unlikely, even chance, likely or certain.'], explain: 'It is ' + e[1] + '.' }, mcStr(e[1], ['impossible', 'unlikely', 'even chance', 'likely', 'certain'].filter(function (x) { return x !== e[1]; })));
  }
  /* bar models */
  function gBarModel() {
    var a = rnd(12, 60), b = rnd(8, 50), k = pick(['total', 'part', 'times']);
    if (k === 'total') return Q({ tag: 'Bar models', text: 'A bar model shows two parts, <b>' + a + '</b> and <b>' + b + '</b>. What is the whole bar worth?', answer: String(a + b), hints: ['Add the parts to find the whole.'], explain: a + ' + ' + b + ' = ' + (a + b) + '.' });
    if (k === 'part') return Q({ tag: 'Bar models', text: 'A bar model shows a whole of <b>' + (a + b) + '</b> split into two parts. One part is <b>' + a + '</b>. What is the other part?', answer: String(b), hints: ['Subtract the known part from the whole.'], explain: (a + b) + ' − ' + a + ' = ' + b + '.' });
    var u = rnd(3, 12), n = rnd(2, 5); return Q({ tag: 'Bar models', text: 'In a bar model, Sam has <b>' + n + ' times</b> as many stickers as Ria. Ria has <b>' + u + '</b>. How many do they have altogether?', answer: String(u * (n + 1)), hints: ['Draw one block for Ria and ' + n + ' blocks for Sam.', 'Count all the blocks.'], explain: 'There are ' + (n + 1) + ' blocks of ' + u + ', so ' + u * (n + 1) + '.' });
  }
  /* take-home pay */
  function gTakeHome() {
    var g = rnd(15, 45) * 100, tax = Math.round(g * pick([0.1, 0.15, 0.2])), ni = Math.round(g * pick([0.05, 0.08])), k = pick(['net', 'ded']);
    if (k === 'net') return Q({ tag: 'Take-home pay', text: 'Mia earns <b>' + gbp(g) + '</b> a month before deductions. She pays <b>' + gbp(tax) + '</b> income tax and <b>' + gbp(ni) + '</b> National Insurance. What is her take-home pay?', answer: String(g - tax - ni), hints: ['Take-home pay = gross pay − all deductions.'], explain: gbp(g) + ' − ' + gbp(tax) + ' − ' + gbp(ni) + ' = ' + gbp(g - tax - ni) + '.' });
    return Q({ tag: 'Take-home pay', text: 'A worker’s gross pay is <b>' + gbp(g) + '</b> and take-home pay is <b>' + gbp(g - tax - ni) + '</b>. How much was deducted in total?', answer: String(tax + ni), hints: ['Deductions = gross pay − take-home pay.'], explain: gbp(g) + ' − ' + gbp(g - tax - ni) + ' = ' + gbp(tax + ni) + '.' });
  }
  /* vectors */
  function gVector() {
    var k = pick(['add', 'scale', 'mag', 'sub']), a = rnd(-6, 6), b = rnd(-6, 6), c = rnd(-6, 6), d = rnd(-6, 6);
    function col(x, y) { return '(' + (x < 0 ? M + Math.abs(x) : x) + ', ' + (y < 0 ? M + Math.abs(y) : y) + ')'; }
    if (k === 'add') return mk({ tag: 'Vectors', text: 'Work out the column vector sum: <b>' + col(a, b) + ' + ' + col(c, d) + '</b>', hints: ['Add the top numbers, then add the bottom numbers.'], explain: 'Top: ' + (a + c) + ', bottom: ' + (b + d) + '.' }, mcStr(col(a + c, b + d), [col(a - c, b - d), col(b + d, a + c), col(a + d, b + c)]));
    if (k === 'sub') return mk({ tag: 'Vectors', text: 'Work out <b>' + col(a, b) + ' − ' + col(c, d) + '</b>', hints: ['Subtract the top numbers, then the bottom numbers.'], explain: 'Top: ' + (a - c) + ', bottom: ' + (b - d) + '.' }, mcStr(col(a - c, b - d), [col(a + c, b + d), col(c - a, d - b), col(b - d, a - c)]));
    if (k === 'scale') { var s = rnd(2, 5); return mk({ tag: 'Vectors', text: 'Work out <b>' + s + '</b> × <b>' + col(a, b) + '</b>', hints: ['Multiply each number in the vector by ' + s + '.'], explain: 'Top: ' + s * a + ', bottom: ' + s * b + '.' }, mcStr(col(s * a, s * b), [col(s + a, s + b), col(s * a, b), col(a, s * b)])); }
    var t = pick([[3, 4, 5], [6, 8, 10], [5, 12, 13], [8, 15, 17]]); return Q({ tag: 'Vectors', text: 'What is the length (magnitude) of the vector <b>(' + t[0] + ', ' + t[1] + ')</b>?', answer: String(t[2]), hints: ['Use Pythagoras: length = √(x² + y²).'], explain: '√(' + t[0] * t[0] + ' + ' + t[1] * t[1] + ') = √' + t[2] * t[2] + ' = ' + t[2] + '.' });
  }
  /* easy factors and multiples */
  function gFactBasic() {
    var n = rnd(2, 9), m = rnd(2, 10), k = pick(['is', 'fac', 'div']);
    if (k === 'is') { var yes = Math.random() < 0.5, v = yes ? n * m : n * m + rnd(1, n - 1 || 1); return mk({ tag: 'Multiples', text: 'Is <b>' + v + '</b> a multiple of <b>' + n + '</b>?', hints: ['Count in ' + n + 's, or divide ' + v + ' by ' + n + '.'], explain: v + ' ÷ ' + n + (v % n === 0 ? ' = ' + v / n + ', so yes.' : ' leaves a remainder, so no.') }, mcStr(v % n === 0 ? 'Yes' : 'No', [v % n === 0 ? 'No' : 'Yes'])); }
    if (k === 'fac') { var f = [], x = pick([12, 18, 20, 24, 30]); for (var i = 1; i <= x; i++) if (x % i === 0) f.push(i); return Q({ tag: 'Factors', text: 'How many factors does <b>' + x + '</b> have?', answer: String(f.length), hints: ['Find the pairs of numbers that multiply to ' + x + '.'], explain: 'The factors of ' + x + ' are ' + f.join(', ') + ', so there are ' + f.length + '.' }); }
    var d = pick([2, 3, 5, 10]), cand = rnd(20, 99); return mk({ tag: 'Divisibility', text: 'Which of these is divisible by <b>' + d + '</b>?', hints: [d === 2 ? 'Even numbers end in 0, 2, 4, 6 or 8.' : d === 5 ? 'Numbers divisible by 5 end in 0 or 5.' : d === 10 ? 'Numbers divisible by 10 end in 0.' : 'Add the digits: if the total is in the ' + d + ' times table, the number is divisible by ' + d + '.'], explain: 'Check each number for divisibility by ' + d + '.' }, (function () { var r = [], w = [], v; while (r.length < 1) { v = rnd(20, 99); if (v % d === 0) r.push(v); } while (w.length < 3) { v = rnd(20, 99); if (v % d !== 0 && w.indexOf(String(v)) < 0) w.push(String(v)); } return mcStr(String(r[0]), w); })());
  }
  /* simple cube stacks */
  function gStackEasy() {
    var a = rnd(2, 5), b = rnd(2, 4), c = rnd(2, 4); return Q({ tag: 'Cube stacks', text: 'A block is built from cubes: <b>' + a + '</b> cubes long, <b>' + b + '</b> cubes wide and <b>' + c + '</b> cubes high. How many cubes is that?', answer: String(a * b * c), hints: ['Find the cubes in one layer (long × wide), then multiply by the number of layers.'], explain: a + ' × ' + b + ' = ' + a * b + ' in a layer, and ' + a * b + ' × ' + c + ' = ' + a * b * c + '.' });
  }
  var MAP = {};
  function add(ids, f) { ids.forEach(function (id) { MAP[id] = (MAP[id] || []).concat([f]); }); }
  add([501, 1, 701, 801], gMillions); add([507, 7], gQuad); add([508, 8], gProbWords); add([9], gBarModel);
  add([842, 824], gTakeHome); add([853, 833], gVector); add([510, 10, 710], gFactBasic); add([513, 13, 713, 813, 833, 853], gStackEasy);
  var prev = S.extraMakers;
  S.extraMakers = function (n, level) {
    var base = prev ? (prev(n, level) || []) : [], list = MAP[Number(n)];
    if (!list) return base;
    return list.map(function (g) { var f = function () { return g(); }; Object.defineProperty(f, 'name', { value: g.name }); return f; }).concat(base);
  };
})();
