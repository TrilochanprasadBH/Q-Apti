/* bankgrowth — SI and CI side by side, year by year. Year 1 they agree;
   year 2 they part ways — and the gap is highlighted as what it is:
   year one's interest earning interest of its own. */
(function () {
  "use strict";

  QA.register("bankgrowth", function (host, spec) {
    var P = spec.principal || 1000;
    var MAX_RATE = spec.max_rate || 20;
    var MAX_YEARS = spec.max_years || 5;
    /* fixed scale so both bars grow against a common horizon */
    var maxScale = P * Math.pow(1 + MAX_RATE / 100, MAX_YEARS);

    var head = QA.el("div", "dg-head");
    var big = QA.el("span", "dg-count");
    big.setAttribute("aria-live", "polite");
    head.appendChild(big);
    head.appendChild(QA.el("span", "dg-count-label", "the CI advantage"));
    host.appendChild(head);

    var rows = QA.el("div", "ss-rows");
    host.appendChild(rows);
    var rowSI = QA.el("div", "ss-row");
    var rowCI = QA.el("div", "ss-row");
    rows.appendChild(rowSI);
    rows.appendChild(rowCI);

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
    var uiSI = buildRow(rowSI, "ss-cost", "simple");
    var uiCI = buildRow(rowCI, "ss-marked", "compound");

    var live = QA.el("div", "dg-sub");
    host.appendChild(live);

    var controls = QA.el("div", "dg-controls");
    host.appendChild(controls);

    function slider(label, min, max, value, step) {
      var panel = QA.el("div", "dg-step");
      panel.appendChild(QA.el("div", "dg-step-label", label));
      var input = document.createElement("input");
      input.type = "range";
      input.min = String(min);
      input.max = String(max);
      input.step = String(step || 1);
      input.value = String(value);
      input.setAttribute("aria-label", label);
      panel.appendChild(input);
      controls.appendChild(panel);
      return input;
    }

    var inR = slider("rate % per year", 5, MAX_RATE, spec.rate || 10, 1);
    var inN = slider("years", 0, MAX_YEARS, 0, 1);

    function r2(x) { return Math.round(x * 100) / 100; }

    function render() {
      var r = parseInt(inR.value, 10);
      var n = parseInt(inN.value, 10);
      var si = P * (1 + n * r / 100);
      var ci = P * Math.pow(1 + r / 100, n);
      var gap = ci - si;

      uiSI.bar.style.width = (si / maxScale * 100) + "%";
      uiCI.bar.style.width = (ci / maxScale * 100) + "%";
      uiSI.val.textContent = "₹" + QA.fmt.group(r2(si));
      uiCI.val.textContent = "₹" + QA.fmt.group(r2(ci));

      big.textContent = "₹" + QA.fmt.group(r2(gap));
      if (n === 0) {
        live.textContent = "Both accounts hold the principal — nothing has happened yet. Drag to year 1.";
      } else if (n === 1) {
        live.textContent = "Year 1: both added " + r + "% of the SAME base (₹" + QA.fmt.group(P) +
          "). No disagreement yet — the accounts part ways in year 2.";
      } else {
        var year2Gap = P * (r / 100) * (r / 100);
        live.textContent = "Year " + n + ": simple added another flat ₹" + QA.fmt.group(P * r / 100) +
          "; compound added " + r + "% of a GROWN base. The gap is now ₹" + QA.fmt.group(r2(gap)) +
          " — and the very first sliver of it (₹" + QA.fmt.group(r2(year2Gap)) +
          ", year 1's interest earning interest) never stops compounding.";
      }
    }

    [inR, inN].forEach(function (i) { i.addEventListener("input", render); });
    render();
  });
})();
