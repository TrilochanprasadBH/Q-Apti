/* scaleslider — cost, marked, sold: three bars and two percents that
   live on different bases. The markup stretches the cost bar into the
   marked bar; the discount cuts the MARKED bar. Net profit is computed
   live, on cost — the street answer (markup − discount) never appears. */
(function () {
  "use strict";

  QA.register("scaleslider", function (host, spec) {
    var cp = spec.cp || 100;

    var net = QA.el("div", "dg-sub");
    host.appendChild(net);

    var rows = QA.el("div", "ss-rows");
    host.appendChild(rows);
    var rowCost = QA.el("div", "ss-row");
    var rowMark = QA.el("div", "ss-row");
    var rowSold = QA.el("div", "ss-row");
    rows.appendChild(rowCost);
    rows.appendChild(rowMark);
    rows.appendChild(rowSold);

    function buildRow(row, cls, name) {
      row.textContent = "";
      row.appendChild(QA.el("span", "ss-label", name));
      var wrap = QA.el("div", "ss-barwrap");
      var bar = QA.el("div", "ss-bar " + cls);
      wrap.appendChild(bar);
      row.appendChild(wrap);
      var val = QA.el("span", "ss-val");
      row.appendChild(val);
      return { bar: bar, val: val };
    }

    var uiCost = buildRow(rowCost, "ss-cost", "cost");
    var uiMark = buildRow(rowMark, "ss-marked", "marked");
    var uiSold = buildRow(rowSold, "ss-sold", "sold");

    var controls = QA.el("div", "dg-controls");
    host.appendChild(controls);

    function slider(label, max, value) {
      var panel = QA.el("div", "dg-step");
      panel.appendChild(QA.el("div", "dg-step-label", label));
      var input = document.createElement("input");
      input.type = "range";
      input.min = "0";
      input.max = String(max);
      input.step = "5";
      input.value = String(value);
      input.setAttribute("aria-label", label);
      panel.appendChild(input);
      controls.appendChild(panel);
      return input;
    }

    var inM = slider("markup % on cost", 100, spec.markup != null ? spec.markup : 50);
    var inD = slider("discount % on marked", 60, spec.discount != null ? spec.discount : 20);

    function r2(x) { return Math.round(x * 100) / 100; }

    function render() {
      var markup = parseInt(inM.value, 10);
      var discount = parseInt(inD.value, 10);
      var mp = cp * (1 + markup / 100);
      var sp = mp * (1 - discount / 100);
      var f = sp / cp;
      var pct = (f - 1) * 100;

      /* the cost bar is the fixed 45% reference; every other bar is
         derived from its true parent — the visual never lies about
         which base a percent acted on */
      uiCost.bar.style.width = "45%";
      uiMark.bar.style.width = (45 * (1 + markup / 100)) + "%";
      uiSold.bar.style.width = (45 * (1 + markup / 100) * (1 - discount / 100)) + "%";
      uiCost.val.textContent = "₹" + QA.fmt.group(cp);
      uiMark.val.textContent = "₹" + QA.fmt.group(r2(mp));
      uiSold.val.textContent = "₹" + QA.fmt.group(r2(sp));

      net.textContent = "";
      net.appendChild(document.createTextNode("net ×" + r2(f) + " on cost → "));
      var cls = pct < 0 ? "neg" : "pos";
      var word = pct > 0 ? " profit" : pct < 0 ? " loss" : " — break even";
      net.appendChild(QA.el("span", "chain-net " + cls, QA.fmt.pct(pct) + word));
    }

    [inM, inD].forEach(function (i) { i.addEventListener("input", render); });
    render();
  });
})();
