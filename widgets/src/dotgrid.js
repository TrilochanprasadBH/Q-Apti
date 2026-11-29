/* dotgrid — the flagship experience: feel the base shift before naming it.
   A 10×10 grid of 100 dots; each step's slider adds a tray of new dots.
   The learner discovers that the second +10% adds eleven dots, not ten. */
(function () {
  "use strict";

  var SP = 26, R = 8.5, M = 9;
  var FILL = {
    base: "#C9DFD6",
    green: "#2E9E5B",
    amber: "#E08A00",
    rose: "#C22B4A"
  };

  function makeDots(width, capacity, fill) {
    var rows = Math.max(1, Math.ceil(capacity / 10));
    var height = rows * SP + M * 2;
    var svg = QA.svgEl("svg", {
      class: "dg-svg", width: "100%",
      viewBox: "0 0 " + width + " " + height,
      "aria-hidden": "true"
    });
    var dots = [];
    for (var i = 0; i < capacity; i++) {
      var cx = M + (i % 10) * SP;
      var cy = M + Math.floor(i / 10) * SP;
      var c = QA.svgEl("circle", { cx: cx, cy: cy, r: R, fill: fill, "class": "dg-dot" });
      svg.appendChild(c);
      dots.push(c);
    }
    return { svg: svg, dots: dots };
  }

  QA.register("dotgrid-chain", function (host, spec) {
    var base = spec.base || 100;
    var steps = spec.steps || [];

    /* header: the count, live */
    var head = QA.el("div", "dg-head");
    var count = QA.el("span", "dg-count");
    count.textContent = String(base);
    count.setAttribute("aria-live", "polite");
    head.appendChild(count);
    head.appendChild(QA.el("span", "dg-count-label", "dots"));
    host.appendChild(head);

    var intro = spec.intro || "The base — " + base + " dots, ten rows of ten.";
    var sub = QA.el("div", "dg-sub", intro);
    host.appendChild(sub);

    /* base grid */
    var gridW = 10 * SP + M * 2;
    var grid = makeDots(gridW, base, FILL.base);
    host.appendChild(grid.svg);
    if (!QA.reduced) {
      Array.prototype.forEach.call(grid.dots, function (d, i) {
        d.style.transitionDelay = (i * 5) + "ms";
      });
    }
    window.requestAnimationFrame(function () {
      window.requestAnimationFrame(function () {
        Array.prototype.forEach.call(grid.dots, function (d) { d.classList.add("on"); });
      });
    });

    /* one tray per step, with fixed full-counts from the spec's chain */
    var totals = [], full = [], trays = [];
    var running = base;
    steps.forEach(function (st) {
      var f = Math.round(running * st.pct / 100);
      full.push(f);
      totals.push(running);
      running += f;

      var wrap = QA.el("div", "dg-tray");
      var tray = makeDots(gridW, f, FILL[st.color] || FILL.amber);
      wrap.appendChild(tray.svg);
      wrap.appendChild(QA.el("p", "dg-live", "tray · " + st.label));
      host.appendChild(wrap);
      trays.push({ dots: tray.dots, on: 0, svg: tray.svg });
    });

    /* controls */
    var controls = QA.el("div", "dg-controls");
    host.appendChild(controls);

    function refreshCount() {
      var total = base;
      for (var k = 0; k < trays.length; k++) total += trays[k].on;
      if (count.textContent !== String(total)) {
        count.textContent = String(total);
        count.classList.remove("pop");
        void count.offsetWidth;
        count.classList.add("pop");
      }
    }

    steps.forEach(function (st, k) {
      var panel = QA.el("div", "dg-step");
      panel.appendChild(QA.el("div", "dg-step-label", st.label));
      var input = document.createElement("input");
      input.type = "range";
      input.min = "0";
      input.max = String(st.pct);
      input.value = "0";
      input.setAttribute("aria-label", st.label);
      panel.appendChild(input);
      var live = QA.el("div", "dg-live");
      panel.appendChild(live);
      controls.appendChild(panel);

      var ring = null;

      function addRing() {
        var d = trays[k].dots[trays[k].dots.length - 1];
        d.setAttribute("fill", FILL.rose);
        ring = QA.svgEl("circle", {
          cx: d.getAttribute("cx"), cy: d.getAttribute("cy"),
          r: R + 5, fill: "none", stroke: FILL.rose, "stroke-width": 2.5
        });
        trays[k].svg.appendChild(ring);
      }

      function removeRing() {
        if (ring) { ring.parentNode.removeChild(ring); ring = null; }
        var d = trays[k].dots[trays[k].dots.length - 1];
        d.setAttribute("fill", FILL[st.color] || FILL.amber);
      }

      function paint(n) {
        var dots = trays[k].dots;
        var prev = trays[k].on;
        for (var i = 0; i < dots.length; i++) {
          if (i < n && i >= prev) {
            dots[i].style.transitionDelay = QA.reduced ? "0ms" : ((i - prev) * 70) + "ms";
            dots[i].classList.add("on");
          } else if (i >= n && i < prev) {
            dots[i].style.transitionDelay = "0ms";
            dots[i].classList.remove("on");
          }
        }
        trays[k].on = n;
        refreshCount();
      }

      function update() {
        var v = parseInt(input.value, 10);
        var n = Math.round(totals[k] * v / 100);
        paint(n);
        live.textContent = v === 0
          ? ""
          : "+" + v + "% of " + QA.fmt.group(totals[k]) + " = " + QA.fmt.group(n) + " new dots";

        if (v === st.pct) {
          if (st.complete_msg) sub.textContent = st.complete_msg;
          if (st.callout_dot && !ring) addRing();
        } else {
          if (st.callout_dot && ring) removeRing();
          if (v === 0 && k === 0 && trays.length > 1 && trays[1].on === 0) {
            sub.textContent = intro;
          }
        }
      }

      input.addEventListener("input", update);

      if (st.gate) {
        panel.classList.add("locked");
        input.disabled = true;
        live.textContent = "locked — answer the guess above first";
        QA.bus.on("gate:" + st.gate, function () {
          panel.classList.remove("locked");
          input.disabled = false;
          live.textContent = "";
        });
      }
    });
  });

  /* ---- dotgrid-percent: x dots in each hundred ---- */

  QA.register("dotgrid-percent", function (host, spec) {
    var hs = spec.hundreds || [1, 2, 3];
    var current = hs[0];
    var pct = spec.pct != null ? spec.pct : 40;

    var eq = QA.el("div", "dg-sub");
    host.appendChild(eq);

    var stepper = QA.el("div", "dg-hundreds");
    host.appendChild(stepper);
    var hButtons = {};
    hs.forEach(function (h) {
      var b = QA.el("button", "dg-h", h === 1 ? "1 hundred" : h + " hundreds");
      b.type = "button";
      b.setAttribute("aria-label", b.textContent);
      b.addEventListener("click", function () { setHundreds(h); });
      stepper.appendChild(b);
      hButtons[h] = b;
    });

    var gridsWrap = QA.el("div", "dg-grids");
    host.appendChild(gridsWrap);

    var controls = QA.el("div", "dg-controls");
    host.appendChild(controls);
    var panel = QA.el("div", "dg-step");
    panel.appendChild(QA.el("div", "dg-step-label", "the percent"));
    var input = document.createElement("input");
    input.type = "range";
    input.min = "0";
    input.max = "100";
    input.value = String(pct);
    input.setAttribute("aria-label", "the percent");
    panel.appendChild(input);
    var live = QA.el("div", "dg-live");
    panel.appendChild(live);
    controls.appendChild(panel);

    var grids = [];

    function buildGrids() {
      gridsWrap.textContent = "";
      grids = [];
      var gridW = 10 * SP + M * 2;
      for (var g = 0; g < current; g++) {
        var m = makeDots(gridW, 100, FILL.base);
        /* percent grids start fully visible: the base is not arriving,
           it is being selected */
        Array.prototype.forEach.call(m.dots, function (d) {
          d.classList.add("pg-base");
        });
        gridsWrap.appendChild(m.svg);
        grids.push(m.dots);
      }
      paint();
    }

    function setHundreds(h) {
      current = h;
      hs.forEach(function (n) { hButtons[n].classList.toggle("on", n === h); });
      buildGrids();
    }

    function paint() {
      grids.forEach(function (dots) {
        for (var i = 0; i < dots.length; i++) {
          var d = dots[i];
          var want = i < pct ? FILL.amber : FILL.base;
          if (d.getAttribute("fill") !== want) d.setAttribute("fill", want);
        }
      });
      var total = pct * current;
      eq.textContent = pct + "% of " + QA.fmt.group(current * 100) + " = " +
        QA.fmt.group(total) + " dots" +
        (current > 1 ? " — " + pct + " lit in each hundred" : "");
      live.textContent = pct + "% lights " + pct + " dots per hundred";
    }

    input.addEventListener("input", function () {
      pct = parseInt(input.value, 10);
      paint();
    });

    setHundreds(hs[0]);
  });
})();
