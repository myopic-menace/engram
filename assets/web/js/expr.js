/* Engram safe math expression evaluator (no eval). Used by graph steps. */
(function (root) {
  'use strict';
  var FUNCS = {
    sin: Math.sin, cos: Math.cos, tan: Math.tan, asin: Math.asin, acos: Math.acos, atan: Math.atan,
    sinh: Math.sinh, cosh: Math.cosh, tanh: Math.tanh, sqrt: Math.sqrt, cbrt: Math.cbrt, abs: Math.abs,
    ln: Math.log, log: Math.log10, log2: Math.log2, exp: Math.exp, floor: Math.floor, ceil: Math.ceil,
    round: Math.round, sign: Math.sign, min: Math.min, max: Math.max, pow: Math.pow, atan2: Math.atan2,
    sec: function (x) { return 1 / Math.cos(x); }, csc: function (x) { return 1 / Math.sin(x); },
    cot: function (x) { return 1 / Math.tan(x); },
    clamp: function (x, a, b) { return Math.min(Math.max(x, a), b); }
  };
  var CONSTS = { pi: Math.PI, e: Math.E, tau: Math.PI * 2 };
  var SUP = '⁰¹²³⁴⁵⁶⁷⁸⁹', PART = { '½': 1 / 2, '⅓': 1 / 3, '⅔': 2 / 3, '¼': 1 / 4, '¾': 3 / 4, '⅕': 1 / 5, '⅛': 1 / 8 };
  function has(o, k) { return Object.prototype.hasOwnProperty.call(o, k); }

  /* opts.split: treat unknown names as products of one-letter variables ("xy" = x·y, "x(x+1)" = x·(x+1)) — for typed math answers */
  function tokenize(src, opts) {
    var t = [], i = 0, s = String(src);
    while (i < s.length) {
      var c = s[i];
      if (/\s/.test(c)) { i++; continue; }
      if (/[0-9.]/.test(c)) {
        var m = /^(\d*\.?\d+(?:[eE][+-]?\d+)?|\d+\.)/.exec(s.slice(i));
        if (!m) throw new Error('Bad number at ' + i);
        t.push({ k: 'n', v: parseFloat(m[0]) }); i += m[0].length; continue;
      }
      if (/[A-Za-z_]/.test(c)) {
        var w = /^[A-Za-z_][A-Za-z0-9_]*/.exec(s.slice(i))[0];
        i += w.length;
        if (opts && opts.split && !has(FUNCS, w) && !has(CONSTS, w) && w !== 'slope' && w !== 'area') {
          // split "xy2" → x, y, 2 (each letter a variable)
          w.split('').forEach(function (ch) {
            if (/[0-9]/.test(ch)) { var last = t[t.length - 1]; if (last && last.k === 'n') last.v = parseFloat(String(last.v) + ch); else t.push({ k: 'n', v: +ch }); }
            else t.push({ k: 'id', v: ch, vr: true });
          });
          continue;
        }
        t.push({ k: 'id', v: w }); continue;
      }
      if (c === '*' && s[i + 1] === '*') { t.push({ k: 'op', v: '^' }); i += 2; continue; }
      if ('<>=!'.indexOf(c) >= 0 && s[i + 1] === '=') { t.push({ k: 'op', v: c + '=' }); i += 2; continue; }
      if ('+-*/^(),<>%'.indexOf(c) >= 0) { t.push({ k: c === '(' || c === ')' || c === ',' ? c : 'op', v: c }); i++; continue; }
      if (c === '·' || c === '×' || c === '⋅') { t.push({ k: 'op', v: '*' }); i++; continue; }
      if (c === '÷') { t.push({ k: 'op', v: '/' }); i++; continue; }
      if (c === '−' || c === '–') { t.push({ k: 'op', v: '-' }); i++; continue; }
      if (SUP.indexOf(c) >= 0) { // a phone keyboard's x² or x¹⁰
        var up = ''; while (i < s.length && SUP.indexOf(s[i]) >= 0) up += SUP.indexOf(s[i++]);
        t.push({ k: 'op', v: '^' }); t.push({ k: 'n', v: +up }); continue;
      }
      if (has(PART, c)) { t.push({ k: 'n', v: PART[c] }); i++; continue; } // and its ½
      if (c === '√') { t.push({ k: 'id', v: 'sqrt' }); i++; continue; }
      if (c === '[' || c === '{') { t.push({ k: '(', v: '(' }); i++; continue; }
      if (c === ']' || c === '}') { t.push({ k: ')', v: ')' }); i++; continue; }
      if (c === 'π') { t.push({ k: 'id', v: 'pi' }); i++; continue; }
      throw new Error('Unexpected "' + c + '"');
    }
    // implicit multiplication: 2x, 2(x), )(, x(  [only when id is not a function], )x
    var out = [];
    for (var j = 0; j < t.length; j++) {
      var a = out[out.length - 1], b = t[j];
      if (a && ((a.k === 'n' && (b.k === 'id' || b.k === '(')) || (a.k === ')' && (b.k === 'id' || b.k === 'n' || b.k === '(')) ||
        (a.vr && (b.k === '(' || b.k === 'n' || b.k === 'id')) || (a.k === 'id' && has(CONSTS, a.v) && opts && opts.split && (b.k === 'id' || b.k === '(')))) out.push({ k: 'op', v: '*' });
      out.push(b);
    }
    return out;
  }

  // Pratt parser producing closures (env) => number
  function parse(src, isFn, opts) {
    var toks = tokenize(src, opts), p = 0;
    function peek() { return toks[p]; }
    function next() { return toks[p++]; }
    function expect(k) { var x = next(); if (!x || x.k !== k) throw new Error('Expected ' + k); return x; }
    var BIN = { '<': 1, '>': 1, '<=': 1, '>=': 1, '==': 1, '!=': 1, '+': 2, '-': 2, '*': 3, '/': 3, '%': 3, '^': 5 };
    function primary() {
      var x = next();
      if (!x) throw new Error('Unexpected end');
      if (x.k === 'n') { var v = x.v; return function () { return v; }; }
      if (x.k === '(') { var e = expr(0); expect(')'); return e; }
      if (x.k === 'op' && x.v === '-') { var u = expr(4); return function (env) { return -u(env); }; }
      if (x.k === 'op' && x.v === '+') return expr(4);
      if (x.k === 'id') {
        var name = x.v;
        if (peek() && peek().k === '(' && !x.vr && (has(FUNCS, name) || isFn(name) || name === 'slope' || name === 'area')) {
          next();
          var args = [];
          if (peek() && peek().k !== ')') {
            // slope/area take a function name as first argument
            if ((name === 'slope' || name === 'area') && peek().k === 'id') {
              var fname = next().v; args.push(fname);
              while (peek() && peek().k === ',') { next(); args.push(expr(0)); }
            } else {
              args.push(expr(0));
              while (peek() && peek().k === ',') { next(); args.push(expr(0)); }
            }
          }
          expect(')');
          if (name === 'slope') {
            var f1 = args[0], at = args[1];
            return function (env) {
              var fn = env.__fn(f1), xx = at(env), h = 1e-4 * Math.max(1, Math.abs(xx));
              return (fn(xx + h) - fn(xx - h)) / (2 * h);
            };
          }
          if (name === 'area') {
            var f2 = args[0], a0 = args[1], b0 = args[2];
            return function (env) { return simpson(env.__fn(f2), a0(env), b0(env)); };
          }
          if (has(FUNCS, name)) {
            var f = FUNCS[name];
            return function (env) { var v = []; for (var i = 0; i < args.length; i++) v.push(args[i](env)); return f.apply(null, v); };
          }
          return function (env) { var fn = env.__fn(name); return fn(args[0](env)); };
        }
        return function (env) {
          if (name !== '__fn' && has(env, name)) return env[name];
          if (has(CONSTS, name)) return CONSTS[name];
          throw new Error('Unknown name "' + name + '"');
        };
      }
      throw new Error('Unexpected token');
    }
    function expr(minP) {
      var left = primary();
      for (;;) {
        var o = peek();
        if (!o || o.k !== 'op' || !BIN[o.v]) break;
        var pr = BIN[o.v];
        if (pr < minP) break;
        next();
        var right = expr(o.v === '^' ? pr : pr + 1);
        left = bin(o.v, left, right);
      }
      return left;
    }
    function bin(op, l, r) {
      switch (op) {
        case '+': return function (e) { return l(e) + r(e); };
        case '-': return function (e) { return l(e) - r(e); };
        case '*': return function (e) { return l(e) * r(e); };
        case '/': return function (e) { return l(e) / r(e); };
        case '%': return function (e) { return l(e) % r(e); };
        case '^': return function (e) { return Math.pow(l(e), r(e)); };
        case '<': return function (e) { return l(e) < r(e) ? 1 : 0; };
        case '>': return function (e) { return l(e) > r(e) ? 1 : 0; };
        case '<=': return function (e) { return l(e) <= r(e) ? 1 : 0; };
        case '>=': return function (e) { return l(e) >= r(e) ? 1 : 0; };
        case '==': return function (e) { return Math.abs(l(e) - r(e)) < 1e-9 ? 1 : 0; };
        case '!=': return function (e) { return Math.abs(l(e) - r(e)) < 1e-9 ? 0 : 1; };
      }
    }
    // mark identifiers followed by '(' that are not functions → implicit multiplication handled at tokenize stage
    var e = expr(0);
    if (p < toks.length) throw new Error('Unexpected "' + toks[p].v + '"');
    return e;
  }

  function simpson(f, a, b) {
    if (a === b) return 0;
    var n = 200, h = (b - a) / n, s = f(a) + f(b);
    for (var i = 1; i < n; i++) s += f(a + i * h) * (i % 2 ? 4 : 2);
    return s * h / 3;
  }

  /** Compile a set of named functions + expressions sharing an environment. */
  function Scope(fnDefs) {
    this.defs = {};
    this.env = {};
    var self = this;
    this.env.__fn = function (name) {
      var d = has(self.defs, name) ? self.defs[name] : null;
      if (!d) throw new Error('Unknown function "' + name + '"');
      return d;
    };
    var names = Object.keys(fnDefs || {});
    function isFn(n) { return names.indexOf(n) >= 0; }
    this.isFn = isFn;
    names.forEach(function (n) {
      var c = parse(fnDefs[n], isFn);
      self.defs[n] = function (x) {
        var old = self.env.x; self.env.x = x;
        try { return c(self.env); } finally { self.env.x = old; }
      };
    });
  }
  Scope.prototype.compile = function (src) {
    var c = parse(String(src), this.isFn), env = this.env;
    return function (vars) {
      if (vars) for (var k in vars) env[k] = vars[k];
      return c(env);
    };
  };
  Scope.prototype.set = function (k, v) { this.env[k] = v; };

  /** Names of one-letter variables in a typed math expression (split mode). */
  function mathVars(src) {
    var out = {};
    tokenize(src, { split: true }).forEach(function (t) { if (t.vr) out[t.v] = 1; });
    return Object.keys(out).sort();
  }
  function compileMath(src) {
    var c = parse(String(src), function () { return false; }, { split: true });
    return function (vars) { var env = Object.assign({ __fn: function () { throw new Error('no functions'); } }, vars); return c(env); };
  }
  function evaluate(src, vars) {
    var s = new Scope({});
    return s.compile(src)(vars || {});
  }

  var api = { mathVars: mathVars, compileMath: compileMath, parse: parse, Scope: Scope, evaluate: evaluate, simpson: simpson, FUNCS: FUNCS };
  root.EngramExpr = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof window !== 'undefined' ? window : globalThis);
