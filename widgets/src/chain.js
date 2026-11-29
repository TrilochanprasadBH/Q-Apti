/* chain — a factor chain: pills and multiply-chips, all values computed
   from the spec. Nothing on screen is typed; the display cannot drift
   from the arithmetic because both come from the same factors. */
(function () {
  "use strict";

  function r2(x) { return Math.round(x * 100) / 100; }

  QA.register("chain", function (host, spec) {
    var wrap = QA.el("div", "chain");
    var moves = spec.moves || [];
    var unit = spec.unit || "";

    function pill(val, final) {
      return QA.el("span", "chain-pill" + (final ? " final" : ""), unit + QA.fmt.group(r2(val)));
    }

    var v = spec.base;
    wrap.appendChild(pill(v, moves.length === 0));
    moves.forEach(function (m, i) {
      var x = QA.el("span", "chain-x");
      x.appendChild(QA.el("b", null, "×" + m.factor.toFixed(2)));
      if (m.label) x.appendChild(QA.el("small", null, m.label));
      wrap.appendChild(x);
      v *= m.factor;
      wrap.appendChild(pill(v, i === moves.length - 1));
    });
    if (spec.suffix) wrap.appendChild(QA.el("span", "chain-suffix", spec.suffix));

    var net = 1;
    moves.forEach(function (m) { net *= m.factor; });
    var pct = (net - 1) * 100;
    wrap.appendChild(QA.el("span", "chain-net " + (pct > 0 ? "pos" : "neg"), "net " + QA.fmt.pct(pct)));

    host.appendChild(wrap);
  });
})();
