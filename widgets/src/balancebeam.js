/* balancebeam — the mean as a fulcrum. Two masses (counts) sit on a beam
   at their group values; the beam balances where count x arm matches on
   both sides. The combined average is a balance point, seen — not a
   midpoint, guessed. Alligation is this lever drawn as a cross. */
(function () {
  "use strict";

  QA.register("balancebeam", function (host, spec) {
    var left = spec.left || { count: 40, value: 50 };
    var right = spec.right || { count: 60, value: 70 };

    var head = QA.el("div", "dg-head");
    var big = QA.el("span", "dg-count");
    big.setAttribute("aria-live", "polite");
    head.appendChild(big);
    head.appendChild(QA.el("span", "dg-count-label", "combined average"));
    host.appendChild(head);

    var svg = QA.svgEl("svg", {
      class: "dg-svg bb-svg", width: "100%", viewBox: "0 0 640 150", "aria-hidden": "true"
    });
    host.appendChild(svg);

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

    var inLC = slider("count · left", 10, 100, left.count, 5);
    var inLV = slider("value · left", 20, 90, left.value, 1);
    var inRC = slider("count · right", 10, 100, right.count, 5);
    var inRV = slider("value · right", 20, 90, right.value, 1);

    function vx(v) { return 20 + v / 100 * 600; }
    function r1(x) { return Math.round(x * 10) / 10; }

    function render() {
      var lc = parseInt(inLC.value, 10);
      var lv = parseInt(inLV.value, 10);
      var rc = parseInt(inRC.value, 10);
      var rv = parseInt(inRV.value, 10);
      var total = lc + rc;
      var mean = (lc * lv + rc * rv) / total;
      var armL = mean - lv;
      var armR = rv - mean;

      svg.textContent = "";
      svg.appendChild(QA.svgEl("line", { x1: 20, y1: 78, x2: 620, y2: 78, stroke: "#8A8171", "stroke-width": 3 }));

      function block(count, value, fill) {
        var w = count / 110 * 150;
        var x = Math.max(4, vx(value) - w / 2);
        svg.appendChild(QA.svgEl("rect", { x: x, y: 56, width: w, height: 22, rx: 5, fill: fill }));
        var t = QA.svgEl("text", {
          x: x + w / 2, y: 46, "text-anchor": "middle", "font-size": 13,
          fill: "#514A3F", "font-family": "-apple-system, sans-serif"
        });
        t.textContent = count + " @ " + value;
        svg.appendChild(t);
      }
      block(lc, lv, "#0E7466");
      block(rc, rv, "#E08A00");

      var fx = vx(mean);
      svg.appendChild(QA.svgEl("polygon", {
        points: fx + ",78 " + (fx - 11) + ",106 " + (fx + 11) + ",106", fill: "#26221B"
      }));
      var mt = QA.svgEl("text", {
        x: fx, y: 128, "text-anchor": "middle", "font-size": 17,
        fill: "#26221B", "font-weight": "600", "font-family": "Georgia, serif"
      });
      mt.textContent = String(r1(mean));
      svg.appendChild(mt);

      if (Math.abs(armL) > 0.05 && Math.abs(armR) > 0.05) {
        svg.appendChild(QA.svgEl("line", { x1: vx(lv), y1: 96, x2: fx, y2: 96, stroke: "#C22B4A", "stroke-width": 2, "stroke-dasharray": "4 3" }));
        svg.appendChild(QA.svgEl("line", { x1: fx, y1: 96, x2: vx(rv), y2: 96, stroke: "#A85B07", "stroke-width": 2, "stroke-dasharray": "4 3" }));
        var tl = QA.svgEl("text", { x: (vx(lv) + fx) / 2, y: 112, "text-anchor": "middle", "font-size": 12, fill: "#C22B4A", "font-family": "-apple-system, sans-serif" });
        tl.textContent = String(r1(armL));
        svg.appendChild(tl);
        var tr = QA.svgEl("text", { x: (fx + vx(rv)) / 2, y: 112, "text-anchor": "middle", "font-size": 12, fill: "#A85B07", "font-family": "-apple-system, sans-serif" });
        tr.textContent = String(r1(armR));
        svg.appendChild(tr);
      }

      big.textContent = String(r1(mean));

      if (Math.abs(armL) < 0.05 || Math.abs(armR) < 0.05) {
        live.textContent = "Both sides at the same value — the fulcrum stands there too.";
      } else {
        var p = lc * armL; /* exactly equals rc * armR */
        live.textContent = lc + " × " + r1(armL) + " ≈ " + Math.round(p) + " · " +
          rc + " × " + r1(armR) + " ≈ " + Math.round(p) +
          " — counts are inverse to arms: the bigger side sits nearer the fulcrum.";
      }
    }

    [inLC, inLV, inRC, inRV].forEach(function (i) { i.addEventListener("input", render); });
    render();
  });
})();
