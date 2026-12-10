/* Engram chemistry: formula parsing, equation balancing checks, periodic table data. No DOM. */
(function (root) {
  'use strict';
  // [Z, symbol, name, standard atomic weight (rounded), category, period, group (null for f-block)]
  var C = { a: 'alkali', e: 'alkaline-earth', t: 'transition', p: 'post-transition', m: 'metalloid', n: 'nonmetal', h: 'halogen', g: 'noble-gas', l: 'lanthanide', c: 'actinide', u: 'unknown' };
  var RAW = [
    [1, 'H', 'Hydrogen', 1.008, 'n', 1, 1], [2, 'He', 'Helium', 4.0026, 'g', 1, 18],
    [3, 'Li', 'Lithium', 6.94, 'a', 2, 1], [4, 'Be', 'Beryllium', 9.0122, 'e', 2, 2], [5, 'B', 'Boron', 10.81, 'm', 2, 13], [6, 'C', 'Carbon', 12.011, 'n', 2, 14],
    [7, 'N', 'Nitrogen', 14.007, 'n', 2, 15], [8, 'O', 'Oxygen', 15.999, 'n', 2, 16], [9, 'F', 'Fluorine', 18.998, 'h', 2, 17], [10, 'Ne', 'Neon', 20.180, 'g', 2, 18],
    [11, 'Na', 'Sodium', 22.990, 'a', 3, 1], [12, 'Mg', 'Magnesium', 24.305, 'e', 3, 2], [13, 'Al', 'Aluminium', 26.982, 'p', 3, 13], [14, 'Si', 'Silicon', 28.085, 'm', 3, 14],
    [15, 'P', 'Phosphorus', 30.974, 'n', 3, 15], [16, 'S', 'Sulfur', 32.06, 'n', 3, 16], [17, 'Cl', 'Chlorine', 35.45, 'h', 3, 17], [18, 'Ar', 'Argon', 39.948, 'g', 3, 18],
    [19, 'K', 'Potassium', 39.098, 'a', 4, 1], [20, 'Ca', 'Calcium', 40.078, 'e', 4, 2], [21, 'Sc', 'Scandium', 44.956, 't', 4, 3], [22, 'Ti', 'Titanium', 47.867, 't', 4, 4],
    [23, 'V', 'Vanadium', 50.942, 't', 4, 5], [24, 'Cr', 'Chromium', 51.996, 't', 4, 6], [25, 'Mn', 'Manganese', 54.938, 't', 4, 7], [26, 'Fe', 'Iron', 55.845, 't', 4, 8],
    [27, 'Co', 'Cobalt', 58.933, 't', 4, 9], [28, 'Ni', 'Nickel', 58.693, 't', 4, 10], [29, 'Cu', 'Copper', 63.546, 't', 4, 11], [30, 'Zn', 'Zinc', 65.38, 't', 4, 12],
    [31, 'Ga', 'Gallium', 69.723, 'p', 4, 13], [32, 'Ge', 'Germanium', 72.630, 'm', 4, 14], [33, 'As', 'Arsenic', 74.922, 'm', 4, 15], [34, 'Se', 'Selenium', 78.971, 'n', 4, 16],
    [35, 'Br', 'Bromine', 79.904, 'h', 4, 17], [36, 'Kr', 'Krypton', 83.798, 'g', 4, 18],
    [37, 'Rb', 'Rubidium', 85.468, 'a', 5, 1], [38, 'Sr', 'Strontium', 87.62, 'e', 5, 2], [39, 'Y', 'Yttrium', 88.906, 't', 5, 3], [40, 'Zr', 'Zirconium', 91.224, 't', 5, 4],
    [41, 'Nb', 'Niobium', 92.906, 't', 5, 5], [42, 'Mo', 'Molybdenum', 95.95, 't', 5, 6], [43, 'Tc', 'Technetium', 98, 't', 5, 7], [44, 'Ru', 'Ruthenium', 101.07, 't', 5, 8],
    [45, 'Rh', 'Rhodium', 102.91, 't', 5, 9], [46, 'Pd', 'Palladium', 106.42, 't', 5, 10], [47, 'Ag', 'Silver', 107.87, 't', 5, 11], [48, 'Cd', 'Cadmium', 112.41, 't', 5, 12],
    [49, 'In', 'Indium', 114.82, 'p', 5, 13], [50, 'Sn', 'Tin', 118.71, 'p', 5, 14], [51, 'Sb', 'Antimony', 121.76, 'm', 5, 15], [52, 'Te', 'Tellurium', 127.60, 'm', 5, 16],
    [53, 'I', 'Iodine', 126.90, 'h', 5, 17], [54, 'Xe', 'Xenon', 131.29, 'g', 5, 18],
    [55, 'Cs', 'Caesium', 132.91, 'a', 6, 1], [56, 'Ba', 'Barium', 137.33, 'e', 6, 2],
    [57, 'La', 'Lanthanum', 138.91, 'l', 6, null], [58, 'Ce', 'Cerium', 140.12, 'l', 6, null], [59, 'Pr', 'Praseodymium', 140.91, 'l', 6, null], [60, 'Nd', 'Neodymium', 144.24, 'l', 6, null],
    [61, 'Pm', 'Promethium', 145, 'l', 6, null], [62, 'Sm', 'Samarium', 150.36, 'l', 6, null], [63, 'Eu', 'Europium', 151.96, 'l', 6, null], [64, 'Gd', 'Gadolinium', 157.25, 'l', 6, null],
    [65, 'Tb', 'Terbium', 158.93, 'l', 6, null], [66, 'Dy', 'Dysprosium', 162.50, 'l', 6, null], [67, 'Ho', 'Holmium', 164.93, 'l', 6, null], [68, 'Er', 'Erbium', 167.26, 'l', 6, null],
    [69, 'Tm', 'Thulium', 168.93, 'l', 6, null], [70, 'Yb', 'Ytterbium', 173.05, 'l', 6, null], [71, 'Lu', 'Lutetium', 174.97, 'l', 6, 3],
    [72, 'Hf', 'Hafnium', 178.49, 't', 6, 4], [73, 'Ta', 'Tantalum', 180.95, 't', 6, 5], [74, 'W', 'Tungsten', 183.84, 't', 6, 6], [75, 'Re', 'Rhenium', 186.21, 't', 6, 7],
    [76, 'Os', 'Osmium', 190.23, 't', 6, 8], [77, 'Ir', 'Iridium', 192.22, 't', 6, 9], [78, 'Pt', 'Platinum', 195.08, 't', 6, 10], [79, 'Au', 'Gold', 196.97, 't', 6, 11],
    [80, 'Hg', 'Mercury', 200.59, 't', 6, 12], [81, 'Tl', 'Thallium', 204.38, 'p', 6, 13], [82, 'Pb', 'Lead', 207.2, 'p', 6, 14], [83, 'Bi', 'Bismuth', 208.98, 'p', 6, 15],
    [84, 'Po', 'Polonium', 209, 'p', 6, 16], [85, 'At', 'Astatine', 210, 'h', 6, 17], [86, 'Rn', 'Radon', 222, 'g', 6, 18],
    [87, 'Fr', 'Francium', 223, 'a', 7, 1], [88, 'Ra', 'Radium', 226, 'e', 7, 2],
    [89, 'Ac', 'Actinium', 227, 'c', 7, null], [90, 'Th', 'Thorium', 232.04, 'c', 7, null], [91, 'Pa', 'Protactinium', 231.04, 'c', 7, null], [92, 'U', 'Uranium', 238.03, 'c', 7, null],
    [93, 'Np', 'Neptunium', 237, 'c', 7, null], [94, 'Pu', 'Plutonium', 244, 'c', 7, null], [95, 'Am', 'Americium', 243, 'c', 7, null], [96, 'Cm', 'Curium', 247, 'c', 7, null],
    [97, 'Bk', 'Berkelium', 247, 'c', 7, null], [98, 'Cf', 'Californium', 251, 'c', 7, null], [99, 'Es', 'Einsteinium', 252, 'c', 7, null], [100, 'Fm', 'Fermium', 257, 'c', 7, null],
    [101, 'Md', 'Mendelevium', 258, 'c', 7, null], [102, 'No', 'Nobelium', 259, 'c', 7, null], [103, 'Lr', 'Lawrencium', 266, 'c', 7, 3],
    [104, 'Rf', 'Rutherfordium', 267, 't', 7, 4], [105, 'Db', 'Dubnium', 268, 't', 7, 5], [106, 'Sg', 'Seaborgium', 269, 't', 7, 6], [107, 'Bh', 'Bohrium', 270, 't', 7, 7],
    [108, 'Hs', 'Hassium', 269, 't', 7, 8], [109, 'Mt', 'Meitnerium', 278, 'u', 7, 9], [110, 'Ds', 'Darmstadtium', 281, 'u', 7, 10], [111, 'Rg', 'Roentgenium', 282, 'u', 7, 11],
    [112, 'Cn', 'Copernicium', 285, 't', 7, 12], [113, 'Nh', 'Nihonium', 286, 'u', 7, 13], [114, 'Fl', 'Flerovium', 289, 'u', 7, 14], [115, 'Mc', 'Moscovium', 290, 'u', 7, 15],
    [116, 'Lv', 'Livermorium', 293, 'u', 7, 16], [117, 'Ts', 'Tennessine', 294, 'u', 7, 17], [118, 'Og', 'Oganesson', 294, 'u', 7, 18]
  ];
  var ELEMENTS = RAW.map(function (r) {
    var e = { z: r[0], sym: r[1], name: r[2], mass: r[3], cat: C[r[4]], period: r[5], group: r[6] };
    // grid position: f-block rows sit below the table (rows 9 and 10), columns 3–17
    if (e.group == null) { e.row = e.period === 6 ? 9 : 10; e.col = 3 + (e.z - (e.period === 6 ? 57 : 89)); }
    else { e.row = e.period; e.col = e.group; }
    return e;
  });
  var BY_SYM = {}; ELEMENTS.forEach(function (e) { BY_SYM[e.sym] = e; BY_SYM[e.sym.toLowerCase()] = e; BY_SYM[e.name.toLowerCase()] = e; });
  BY_SYM.aluminum = BY_SYM.aluminium; BY_SYM.cesium = BY_SYM.caesium; BY_SYM.sulphur = BY_SYM.sulfur;
  var CATEGORY_NAMES = { alkali: 'Alkali metal', 'alkaline-earth': 'Alkaline earth metal', transition: 'Transition metal', 'post-transition': 'Post-transition metal', metalloid: 'Metalloid', nonmetal: 'Nonmetal', halogen: 'Halogen', 'noble-gas': 'Noble gas', lanthanide: 'Lanthanide', actinide: 'Actinide', unknown: 'Unknown properties' };

  /**
   * Parse a formula into atom counts and charge: "Ca(OH)2" → {atoms:{Ca:1,O:2,H:2}, charge:0}
   * Supports nested ( ) and [ ], hydrates "CuSO4·5H2O" / "CuSO4*5H2O", charges "SO4^2-", "Fe^3+", "Na+", "e-",
   * and a leading state label is ignored: "H2O(l)", "NaCl(aq)".
   */
  function parseFormula(f) {
    var s = String(f).trim().replace(/\s+/g, '').replace(/\((s|l|g|aq)\)$/i, '');
    var charge = 0;
    var cm = /\^?\{?(\d*)([+-])\}?$/.exec(s);
    if (cm && !/^e$/.test(s.replace(/\^?\{?\d*[+-]\}?$/, '')) && s.length > cm[0].length) { charge = (cm[1] ? +cm[1] : 1) * (cm[2] === '+' ? 1 : -1); s = s.slice(0, -cm[0].length); }
    if (/^e\^?-?$/.test(s) || s === 'e-') return { atoms: {}, charge: -1 };
    var parts = s.split(/[·*.•]/), total = {};
    parts.forEach(function (part, pi) {
      var mult = 1, m = /^(\d+)(.*)$/.exec(part);
      if (pi > 0 && m) { mult = +m[1]; part = m[2]; }
      var counts = group(part, 0, mult);
      if (counts.i !== part.length) throw new Error('Cannot read "' + f + '"');
      add(total, counts.atoms, 1);
    });
    return { atoms: total, charge: charge };
    function group(str, i, mult) {
      var atoms = {};
      while (i < str.length) {
        var c = str[i];
        if (c === '(' || c === '[') {
          var inner = group(str, i + 1, 1); i = inner.i;
          if (str[i] !== ')' && str[i] !== ']') throw new Error('Unclosed bracket in "' + f + '"');
          i++;
          var n = /^\d+/.exec(str.slice(i)); var k = n ? +n[0] : 1; if (n) i += n[0].length;
          add(atoms, inner.atoms, k);
        } else if (c === ')' || c === ']') break;
        else {
          var em = /^([A-Z][a-z]?)(\d*)/.exec(str.slice(i));
          if (!em) throw new Error('Cannot read "' + f + '" at "' + str.slice(i) + '"');
          if (!BY_SYM[em[1]] || BY_SYM[em[1]].sym !== em[1]) throw new Error('"' + em[1] + '" is not an element');
          atoms[em[1]] = (atoms[em[1]] || 0) + (em[2] ? +em[2] : 1);
          i += em[0].length;
        }
      }
      var out = {}; add(out, atoms, mult);
      return { atoms: out, i: i };
    }
    function add(into, from, k) { Object.keys(from).forEach(function (el) { into[el] = (into[el] || 0) + from[el] * k; }); }
  }
  /** Atom (and charge) totals for each side, given coefficients. */
  function tally(reactants, products, coefs) {
    var left = {}, right = {}, ql = 0, qr = 0, all = {};
    reactants.forEach(function (f, i) { var p = parseFormula(f), k = coefs[i] || 0; Object.keys(p.atoms).forEach(function (a) { left[a] = (left[a] || 0) + p.atoms[a] * k; all[a] = 1; }); ql += p.charge * k; });
    products.forEach(function (f, i) { var p = parseFormula(f), k = coefs[reactants.length + i] || 0; Object.keys(p.atoms).forEach(function (a) { right[a] = (right[a] || 0) + p.atoms[a] * k; all[a] = 1; }); qr += p.charge * k; });
    var els = Object.keys(all).sort(function (a, b) { return order(a) - order(b); });
    return { elements: els, left: left, right: right, chargeLeft: ql, chargeRight: qr, charged: reactants.concat(products).some(function (f) { return parseFormula(f).charge !== 0; }) };
    function order(a) { return a === 'C' ? -2 : a === 'H' ? -1 : (BY_SYM[a] ? BY_SYM[a].z : 999); } // Hill-ish: C, H, then by Z
  }
  function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = a % b; a = b; b = t; } return a; }
  /** {balanced, lowest, unbalanced: [elements…]} */
  function checkBalance(reactants, products, coefs) {
    var t = tally(reactants, products, coefs), off = [];
    t.elements.forEach(function (el) { if ((t.left[el] || 0) !== (t.right[el] || 0)) off.push(el); });
    if (t.charged && t.chargeLeft !== t.chargeRight) off.push('charge');
    var g = coefs.reduce(function (a, b) { return gcd(a, b); }, 0);
    var positive = coefs.every(function (c) { return c > 0; });
    return { balanced: positive && off.length === 0, lowest: g === 1, unbalanced: off, tally: t };
  }
  /** Smallest whole-number coefficients that balance the equation (search up to `max` each), or null. */
  function solveBalance(reactants, products, max) {
    max = max || 12;
    var n = reactants.length + products.length, coefs = [];
    for (var i = 0; i < n; i++) coefs.push(1);
    var best = null;
    (function rec(i) {
      if (best) return;
      if (i === n) { var r = checkBalance(reactants, products, coefs); if (r.balanced && r.lowest) best = coefs.slice(); return; }
      for (var k = 1; k <= max && !best; k++) { coefs[i] = k; rec(i + 1); }
    })(0);
    return best;
  }
  /** "Ca(OH)2" → "\\ce{Ca(OH)2}" for KaTeX + mhchem. */
  function tex(f) { return '\\ce{' + String(f).replace(/[{}\\]/g, '') + '}'; }
  function element(q) { return q == null ? null : BY_SYM[String(q).trim()] || BY_SYM[String(q).trim().toLowerCase()] || (typeof q === 'number' ? ELEMENTS[q - 1] : null) || null; }

  var api = { ELEMENTS: ELEMENTS, CATEGORY_NAMES: CATEGORY_NAMES, element: element, parseFormula: parseFormula, tally: tally, checkBalance: checkBalance, solveBalance: solveBalance, tex: tex };
  root.EngramChem = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof window !== 'undefined' ? window : globalThis);
