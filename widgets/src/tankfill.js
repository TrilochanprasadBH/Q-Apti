/* tankfill — rates land in the same tank and the fill adds. A pipe that
   'finishes in 12 days' is unpacked live as 1/12 of a tank per day; two
   pipes' rates sum; a leak is a negative rate that can win. The run
   buttons stay locked behind the lesson's guess, like the dot grid. */
(function () {
  "use strict";

  QA.register("tankfill", function (host, spec) {
    var aAlone = spec.a_alone || 12;
    var bAlone = spec.b_alone || 24;
    var leakDays = 0; /* 0 = no leak */
    var fill = 0;
    var days = 0;

    var head = QA.el("div", "dg-head");
    var big = QA.el("span", "dg-count");
    big.setAttribute("aria-live", "polite");
    head.appendChild(big);
    head.appendChild(QA.el("span", "dg-count-label", "tank filled"));
    host.appendChild(head);

    var tank = QA.el("div", "mt-tank tf-tank");
    var fillEl = QA.el("div", "mt-milk tf-fill");
    tank.appendChild(fillEl);
    host.appendChild(tank);

    var live = QA.el("div", "dg-sub");
    host.appendChild(live);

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

    var inA = slider("pipe A alone (days)", 4, 24, aAlone);
    var inB = slider("pipe B alone (days)", 4, 48, bAlone);

    /* leak chips */
    var chips = QA.el("div", "dg-hundreds");
    host.appendChild(chips);
    var chipBtns = {};
    [{ v: 0, label: "no leak" }, { v: 12, label: "leak: 12 days" }, { v: 6, label: "leak: 6 days" }]
      .forEach(function (o) {
        var b = QA.el("button", "dg-h", o.label);
        b.type = "button";
        b.addEventListener("click", function () {
          leakDays = o.v;
          Object.keys(chipBtns).forEach(function (k) {
            chipBtns[k].classList.toggle("on", Number(k) === o.v);
          });
          render();
        });
        chips.appendChild(b);
        chipBtns[o.v] = b;
      });

    var actions = QA.el("div", "guess-opts sb-actions");
    host.appendChild(actions);
    var runOne = QA.el("button", "sb-btn sb-mul", "run 1 day");
    runOne.type = "button";
    var runFull = QA.el("button", "sb-btn", "run to full");
    runFull.type = "button";
    var resetBtn = QA.el("button", "sb-btn", "reset");
    resetBtn.type = "button";
    actions.appendChild(runOne);
    actions.appendChild(runFull);
    actions.appendChild(resetBtn);

    var locked = !!spec.gate;

    function r2(x) { return Math.round(x * 100) / 100; }

    function netRate() {
      var a = parseInt(inA.value, 10);
      var b = parseInt(inB.value, 10);
      return 1 / a + 1 / b - (leakDays ? 1 / leakDays : 0);
    }

    function render() {
      fillEl.style.height = (fill * 100) + "%";
      big.textContent = r2(fill * 100) + "%";
      var a = parseInt(inA.value, 10);
      var b = parseInt(inB.value, 10);
      var net = netRate();
      var together = net > 0 ? 1 / net : Infinity;
      live.textContent =
        "per day: 1/" + a + " + 1/" + b + (leakDays ? " − 1/" + leakDays : "") +
        " = " + r2(net) + " of the tank" +
        (leakDays && net <= 0
          ? " — the leak wins: this tank never fills."
          : " → together in " + r2(together) + " days") +
        (days > 0 ? " · after " + days + " day" + (days === 1 ? "" : "s") + ": " + r2(fill * 100) + "% full" : "");
    }

    function day() {
      var net = netRate();
      fill = Math.min(1, Math.max(0, fill + net));
      days += 1;
      render();
    }

    runOne.addEventListener("click", day);

    runFull.addEventListener("click", function () {
      var net = netRate();
      if (net <= 0) { render(); return; }
      var total = Math.ceil(1 / net);
      /* animate in bounded chunks: every step is a whole day */
      var step = Math.max(1, Math.floor(total / 12));
      var timer = window.setInterval(function () {
        if (fill >= 1 - 1e-9 || days >= total) {
          window.clearInterval(timer);
          fill = 1;
          days = total;
          render();
          return;
        }
        for (var i = 0; i < step && fill < 1; i++) day();
      }, QA.reduced ? 16 : 130);
    });

    resetBtn.addEventListener("click", function () {
      fill = 0;
      days = 0;
      render();
    });

    [inA, inB].forEach(function (i) { i.addEventListener("input", render); });

    if (locked) {
      [runOne, runFull, resetBtn].forEach(function (b) { b.disabled = true; });
      live.textContent = "locked — answer the guess above first";
      QA.bus.on("gate:" + spec.gate, function () {
        locked = false;
        [runOne, runFull, resetBtn].forEach(function (b) { b.disabled = false; });
        render();
      });
    } else {
      render();
    }
    if (!locked) render();
    chipBtns[0].classList.add("on");
  });
})();
