/* barmodel — Singapore bars: two stretchable bars whose widths follow the
   ratio and whose labels follow the batch. Drag the parts and the recipe
   changes; drag the batch and the amounts move together while the shape
   holds. A ratio is the shape of a mix, never the size of it. */
(function () {
  "use strict";

  QA.register("barmodel", function (host, spec) {
    var nameA = spec.name_a || "A";
    var nameB = spec.name_b || "B";
    var unit = spec.unit || "";

    var live = QA.el("div", "dg-sub");
    host.appendChild(live);

    var rows = QA.el("div", "bm-rows");
    host.appendChild(rows);
    var rowA = QA.el("div", "bm-row");
    var rowB = QA.el("div", "bm-row");
    rows.appendChild(rowA);
    rows.appendChild(rowB);

    function buildRow(row, parts, cls, name) {
      row.textContent = "";
      row.appendChild(QA.el("span", "bm-label", name));
      var wrap = QA.el("div", "bm-barwrap");
      var bar = QA.el("div", "bm-bar " + cls);
      for (var i = 0; i < parts; i++) bar.appendChild(QA.el("span", "bm-seg"));
      wrap.appendChild(bar);
      row.appendChild(wrap);
      var val = QA.el("span", "bm-val");
      row.appendChild(val);
      return { bar: bar, val: val };
    }

    var controls = QA.el("div", "dg-controls");
    host.appendChild(controls);

    function slider(label, min, max, value) {
      var panel = QA.el("div", "dg-step");
      panel.appendChild(QA.el("div", "dg-step-label", label));
      var input = document.createElement("input");
      input.type = "range";
      input.min = String(min);
      input.max = String(max);
      input.value = String(value);
      input.setAttribute("aria-label", label);
      panel.appendChild(input);
      controls.appendChild(panel);
      return input;
    }

    var inA = slider("parts · " + nameA, 1, spec.max_parts || 8, spec.a || 3);
    var inB = slider("parts · " + nameB, 1, spec.max_parts || 8, spec.b || 2);
    var inT = slider(
      "the batch (total)",
      spec.total_min || 5,
      spec.total_max || 40,
      spec.total || 10
    );

    function r2(x) { return Math.round(x * 100) / 100; }

    function render() {
      var a = parseInt(inA.value, 10);
      var b = parseInt(inB.value, 10);
      var total = parseInt(inT.value, 10);
      var parts = a + b;
      var each = total / parts;

      var uiA = buildRow(rowA, a, "bm-a", nameA);
      var uiB = buildRow(rowB, b, "bm-b", nameB);
      uiA.bar.style.width = (a / parts * 100) + "%";
      uiB.bar.style.width = (b / parts * 100) + "%";
      uiA.val.textContent = QA.fmt.group(r2(a * each)) + (unit ? " " + unit : "");
      uiB.val.textContent = QA.fmt.group(r2(b * each)) + (unit ? " " + unit : "");

      live.textContent = a + ":" + b + " with a batch of " + total + " → each part is " +
        r2(each) + " → " + nameA + " holds " + r2(a * each) + ", " + nameB +
        " holds " + r2(b * each) + ". The recipe holds at any batch size.";
    }

    [inA, inB, inT].forEach(function (i) { i.addEventListener("input", render); });
    render();
  });
})();
