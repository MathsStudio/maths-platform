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
  /* tenths and hundredths */
  function gTenths() {
    var k = pick(['val', 'frac', 'order']), a = rnd(1, 9), b = rnd(1, 9);
    if (k === 'val') return mk({ tag: 'Tenths and hundredths', text: 'In <b>0.' + a + b + '</b>, what is the value of the digit <b>' + b + '</b>?', hints: ['The first place after the point is tenths, the second is hundredths.'], explain: 'The ' + b + ' is in the hundredths place, so it is worth ' + b + '/100.' }, mcStr(b + ' hundredths', [b + ' tenths', b + ' ones', b + ' thousandths']));
    if (k === 'frac') return Q({ tag: 'Tenths and hundredths', text: 'Write <b>' + a + '/10</b> as a decimal.', answer: '0.' + a, hints: ['Tenths are the first place after the decimal point.'], explain: a + '/10 = 0.' + a + '.' });
    var x = '0.' + a + b, y = '0.' + b + a; if (a === b) return gTenths();
    return mk({ tag: 'Tenths and hundredths', text: 'Which is <b>bigger</b>: <b>' + x + '</b> or <b>' + y + '</b>?', hints: ['Compare the tenths first.'], explain: 'The bigger one is ' + (+x > +y ? x : y) + '.' }, mcStr(+x > +y ? x : y, [+x > +y ? y : x, 'They are equal']));
  }
  /* faces, edges, vertices */
  function gFEV() {
    var S3D = [['cube', 6, 12, 8], ['cuboid', 6, 12, 8], ['triangular prism', 5, 9, 6], ['square-based pyramid', 5, 8, 5], ['triangular pyramid', 4, 6, 4], ['pentagonal prism', 7, 15, 10]], z = pick(S3D), w = pick(['faces', 'edges', 'vertices']), v = z[w === 'faces' ? 1 : w === 'edges' ? 2 : 3];
    return Q({ tag: 'Faces, edges and vertices', text: 'How many <b>' + w + '</b> does a <b>' + z[0] + '</b> have?', answer: String(v), hints: ['Faces are the flat surfaces, edges are where two faces meet, vertices are the corners.'], explain: 'A ' + z[0] + ' has ' + z[1] + ' faces, ' + z[2] + ' edges and ' + z[3] + ' vertices.' });
  }
  /* am and pm */
  function gAmPm() {
    var h = rnd(1, 11), k = pick(['pm24', 'am24', 'which']);
    if (k === 'pm24') return Q({ tag: 'am and pm', text: 'Write <b>' + h + ':00 pm</b> as a 24-hour time (like 14:00).', answer: (h + 12) + ':00', hints: ['For pm times after 12 noon, add 12 hours.'], explain: h + ' + 12 = ' + (h + 12) + ', so ' + (h + 12) + ':00.' });
    if (k === 'am24') return Q({ tag: 'am and pm', text: 'Write <b>' + (h + 12) + ':00</b> as a time using am or pm (like 3 pm).', answer: h + ' pm', hints: ['Take away 12 from a time after 12:00.'], explain: (h + 12) + ' − 12 = ' + h + ', so ' + h + ' pm.' });
    var E = [['Waking up', 'am'], ['Eating dinner', 'pm'], ['Going to school in the morning', 'am'], ['Going to bed', 'pm']], e = pick(E);
    return mk({ tag: 'am and pm', text: 'Which fits best: <b>' + e[0] + '</b> at 7:00 ...?', hints: ['am is from midnight to noon, pm is from noon to midnight.'], explain: e[0] + ' is usually in the ' + (e[1] === 'am' ? 'morning (am)' : 'evening (pm)') + '.' }, mcStr(e[1], [e[1] === 'am' ? 'pm' : 'am']));
  }
  /* tally charts and collecting data */
  function gTally() {
    var items = shuffle(['red', 'blue', 'green', 'yellow']).slice(0, 3), n = [rnd(3, 12), rnd(3, 12), rnd(3, 12)], tot = n[0] + n[1] + n[2], k = pick(['one', 'total', 'most']);
    var tbl = items.map(function (it, i) { return it + ': ' + n[i] + ' votes'; }).join(', ');
    if (k === 'one') return Q({ tag: 'Collecting data', text: 'A class voted for a favourite colour: ' + tbl + '. How many votes did <b>' + items[0] + '</b> get?', answer: String(n[0]), hints: ['Read the number next to the colour.'], explain: items[0] + ' got ' + n[0] + ' votes.' });
    if (k === 'total') return Q({ tag: 'Collecting data', text: 'A class voted for a favourite colour: ' + tbl + '. How many children voted altogether?', answer: String(tot), hints: ['Add all the votes.'], explain: n.join(' + ') + ' = ' + tot + '.' });
    var mx = n.indexOf(Math.max.apply(null, n)); if (n.filter(function (v) { return v === n[mx]; }).length > 1) return gTally();
    return mk({ tag: 'Collecting data', text: 'A class voted for a favourite colour: ' + tbl + '. Which colour is the <b>most popular</b>?', hints: ['Find the biggest number of votes.'], explain: items[mx] + ' has the most votes (' + n[mx] + ').' }, mcStr(items[mx], items.filter(function (x, i) { return i !== mx; }).concat(['none'])));
  }
  /* always, sometimes, never */
  function gASN() {
    var S = [['The sum of two even numbers is even.', 'Always'], ['The sum of two odd numbers is even.', 'Always'], ['A multiple of 4 is a multiple of 2.', 'Always'], ['A prime number is odd.', 'Sometimes'], ['A square has four equal sides and a right angle at each corner.', 'Always'], ['A number ending in 5 is divisible by 10.', 'Sometimes'], ['A rectangle is a square.', 'Sometimes'], ['A triangle has four sides.', 'Never'], ['An even number ends in 3.', 'Never'], ['Doubling a number makes it bigger.', 'Sometimes'], ['The product of two odd numbers is even.', 'Never']], z = pick(S);
    return mk({ tag: 'Always, sometimes, never', text: 'Is this statement <b>always</b>, <b>sometimes</b> or <b>never</b> true? <b>' + z[0] + '</b>', hints: ['Try a few examples. One example that does not work means it is not always true.'], explain: 'It is ' + z[1].toLowerCase() + ' true.' }, mcStr(z[1], ['Always', 'Sometimes', 'Never'].filter(function (x) { return x !== z[1]; })));
  }
  /* division with remainders in context */
  function gDivRem() {
    var d = rnd(4, 12), q = rnd(5, 25), r = rnd(1, d - 1), n = d * q + r, k = pick(['left', 'groups', 'need']);
    if (k === 'left') return Q({ tag: 'Division with remainders', text: n + ' pencils are shared into packs of <b>' + d + '</b>. How many pencils are <b>left over</b>?', answer: String(r), hints: ['Divide ' + n + ' by ' + d + ' and find the remainder.'], explain: n + ' ÷ ' + d + ' = ' + q + ' remainder ' + r + '.' });
    if (k === 'groups') return Q({ tag: 'Division with remainders', text: n + ' pupils go on a trip. Each minibus holds <b>' + d + '</b>. How many <b>full</b> minibuses are filled?', answer: String(q), hints: ['Divide and ignore the remainder.'], explain: n + ' ÷ ' + d + ' = ' + q + ' remainder ' + r + ', so ' + q + ' full minibuses.' });
    return Q({ tag: 'Division with remainders', text: n + ' pupils go on a trip. Each minibus holds <b>' + d + '</b>. How many minibuses are <b>needed</b> so everyone has a seat?', answer: String(q + 1), hints: ['There is a remainder, so one more minibus is needed.'], explain: n + ' ÷ ' + d + ' = ' + q + ' remainder ' + r + ', so ' + (q + 1) + ' minibuses.' });
  }
  /* ratio from one known part */
  function gRatioPart() {
    var a = rnd(1, 5), b = rnd(a + 1, 7), u = rnd(2, 9), k = pick(['other', 'total']);
    if (k === 'other') return Q({ tag: 'Ratio from one known part', text: 'Red and blue counters are in the ratio <b>' + a + ' : ' + b + '</b>. There are <b>' + a * u + '</b> red counters. How many blue counters are there?', answer: String(b * u), hints: ['Find how many counters one share is worth.'], explain: a + ' shares = ' + a * u + ', so 1 share = ' + u + ' and blue = ' + b + ' × ' + u + ' = ' + b * u + '.' });
    return Q({ tag: 'Ratio from one known part', text: 'A drink mixes juice and water in the ratio <b>' + a + ' : ' + b + '</b>. There are <b>' + b * u + '</b> ml of water. How much drink is made altogether (ml)?', answer: String((a + b) * u), hints: ['Find the value of one share, then multiply by the total shares.'], explain: '1 share = ' + u + ' ml, and ' + (a + b) + ' shares make ' + (a + b) * u + ' ml.' });
  }
  /* best value */
  function gBestValue() {
    var w1 = rnd(2, 5) * 100, p1 = rnd(80, 200) / 100, w2 = w1 * 2, p2 = Math.round(p1 * 2 * rnd(85, 105)) / 100;
    var u1 = p1 / w1, u2 = p2 / w2, best = u1 < u2 ? 'A' : 'B'; if (Math.abs(u1 - u2) < 1e-9) return gBestValue();
    return mk({ tag: 'Best value', text: 'Pack A: <b>' + w1 + ' g</b> for <b>' + gbp(p1) + '</b>. Pack B: <b>' + w2 + ' g</b> for <b>' + gbp(p2) + '</b>. Which is the <b>better value</b>?', hints: ['Work out the price for the same amount, for example per 100 g.'], explain: 'A costs ' + gbp(p1 / w1 * 100) + ' per 100 g, B costs ' + gbp(p2 / w2 * 100) + ' per 100 g, so ' + best + ' is cheaper per gram.' }, mcStr(best, [best === 'A' ? 'B' : 'A', 'They cost the same']));
  }
  /* VAT, currency, tax bands */
  function gMoneyUse() {
    var k = pick(['vat', 'cur', 'band']);
    if (k === 'vat') { var p = rnd(2, 20) * 10; return Q({ tag: 'VAT', text: 'A bike costs <b>' + gbp(p) + '</b> before VAT. VAT is <b>20%</b>. What is the price including VAT?', answer: String(p * 1.2), hints: ['Find 20% of the price, then add it on.', 'Or multiply by 1.2.'], explain: '20% of ' + gbp(p) + ' = ' + gbp(p * 0.2) + ', so ' + gbp(p * 1.2) + '.' }); }
    if (k === 'cur') { var r = pick([1.2, 1.25, 1.1, 1.3]), g = rnd(2, 20) * 10; return Q({ tag: 'Currency', text: '£1 = €' + r + '. How many euros do you get for <b>£' + g + '</b>?', answer: T(Math.round(g * r * 100) / 100), hints: ['Multiply the pounds by the exchange rate.'], explain: g + ' × ' + r + ' = ' + T(Math.round(g * r * 100) / 100) + '.' }); }
    var allow = 12000, lim = rnd(15, 25) * 1000, inc = lim + rnd(2, 9) * 1000, tx = (inc - allow) * 0.2; if (inc > 37700 + allow) return gMoneyUse();
    return Q({ tag: 'Tax bands', text: 'Sam earns <b>£' + inc.toLocaleString('en-GB') + '</b> a year. The first <b>£' + allow.toLocaleString('en-GB') + '</b> is tax free and the rest is taxed at <b>20%</b>. How much tax does Sam pay?', answer: String(tx), hints: ['Take away the tax-free amount first.', 'Then find 20% of what is left.'], explain: '£' + inc + ' − £' + allow + ' = £' + (inc - allow) + ', and 20% of that is £' + tx + '.' });
  }
  /* rational and irrational */
  function gRational() {
    var R = ['1/2', '0.75', '√16', '3', '−4', '0.3333... (recurring)'], I = ['√2', 'π', '√3', '√5', '√10'], rat = Math.random() < 0.5, z = rat ? pick(R) : pick(I);
    return mk({ tag: 'Rational and irrational numbers', text: 'Is <b>' + z + '</b> rational or irrational?', hints: ['A rational number can be written as a fraction of two whole numbers.', 'Square roots of non-square numbers and π never end or repeat.'], explain: z + ' is ' + (rat ? 'rational' : 'irrational') + '.' }, mcStr(rat ? 'Rational' : 'Irrational', [rat ? 'Irrational' : 'Rational']));
  }
  /* formula from a sequence, using a formula */
  function gFormula() {
    var a = rnd(2, 9), b = rnd(-5, 8), n = rnd(10, 30), k = pick(['nth', 'use']), f = a + 'n' + (b < 0 ? ' − ' + -b : b > 0 ? ' + ' + b : '');
    if (k === 'nth') { var t = [1, 2, 3, 4].map(function (i) { return a * i + b; }); return mk({ tag: 'Formulae from sequences', text: 'Find the rule for the n-th term of: <b>' + t.join(', ') + ', ...</b>', hints: ['Find the common difference: it is the number in front of n.', 'Then see what to add or subtract to get the first term.'], explain: 'The difference is ' + a + ', so the rule is ' + f + '.' }, mcStr(f, [a + 'n' + (b + 1 < 0 ? ' − ' + -(b + 1) : ' + ' + (b + 1)), (a + 1) + 'n' + (b < 0 ? ' − ' + -b : ' + ' + b), 'n + ' + a])); }
    return Q({ tag: 'Using formulae', text: 'The n-th term of a sequence is <b>' + f + '</b>. What is the <b>' + n + 'th</b> term?', answer: String(a * n + b), hints: ['Replace n with ' + n + '.'], explain: a + ' × ' + n + (b < 0 ? ' − ' + -b : ' + ' + b) + ' = ' + (a * n + b) + '.' });
  }
  /* using letters for numbers */
  function gLetters() {
    var a = rnd(2, 9), b = rnd(1, 9), x = rnd(2, 8), k = pick(['sub', 'word']);
    if (k === 'sub') return Q({ tag: 'Using letters for numbers', text: 'If <b>x = ' + x + '</b>, what is <b>' + a + 'x + ' + b + '</b>?', answer: String(a * x + b), hints: ['Replace x with ' + x + ', then multiply before you add.'], explain: a + ' × ' + x + ' + ' + b + ' = ' + (a * x + b) + '.' });
    return mk({ tag: 'Using letters for numbers', text: 'A pencil costs <b>p</b> pence. Which expression is the cost of <b>' + a + '</b> pencils?', hints: ['Multiply the number of pencils by the price of one.'], explain: a + ' pencils cost ' + a + 'p.' }, mcStr(a + 'p', ['p + ' + a, 'p ÷ ' + a, a + ' − p']));
  }
  /* alphabet series */
  function gAlpha() {
    var L = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', st = rnd(0, 8), step = rnd(1, 3), seq = [0, 1, 2, 3].map(function (i) { return L[st + i * step]; }), nx = L[st + 4 * step];
    return mk({ tag: 'Letter series', text: 'What letter comes next? <b>' + seq.join(', ') + ', ?</b>', hints: ['Count how many letters you skip each time.'], explain: 'The letters go up by ' + step + ' each time, so the next is ' + nx + '.' }, mcStr(nx, [L[st + 4 * step + 1], L[st + 4 * step - 1], L[st + 5 * step]]));
  }
  var MAP = {};
  function add(ids, f) { ids.forEach(function (id) { MAP[id] = (MAP[id] || []).concat([f]); }); }
  add([501, 1, 701, 801], gMillions); add([507, 7], gQuad); add([508, 8], gProbWords); add([9], gBarModel);
  add([842, 824], gTakeHome); add([853, 833], gVector); add([510, 10, 710], gFactBasic); add([513, 13, 713, 813, 833, 853], gStackEasy);
  add([501, 1], gTenths); add([507, 7, 844], gFEV); add([8, 508], gTally); add([9], gASN); add([801], gDivRem); add([823, 11, 805], gRatioPart);
  add([824, 806], gBestValue); add([842], gMoneyUse); add([841], gRational); add([845], gFormula); add([809], gLetters); add([513, 13], gAlpha);
  var prev = S.extraMakers;
  S.extraMakers = function (n, level) {
    var base = prev ? (prev(n, level) || []) : [], list = MAP[Number(n)];
    if (!list) return base;
    return list.map(function (g) { var f = function () { return g(); }; Object.defineProperty(f, 'name', { value: g.name }); return f; }).concat(base);
  };
})();
