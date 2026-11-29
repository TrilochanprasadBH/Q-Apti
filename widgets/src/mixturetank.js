/* mixturetank — a vertical tank of milk (teal) under water (pale). Each
   round has two visible phases: removal takes the CURRENT mixture (the
   proportions never change while the level drops — the well-mixed
   assumption, on screen), then the refill adds water only. The milk
   amount survives each round times (1 - r/V): geometric, never linear. */
(function () {
  "use strict";

  QA.register("mixturetank", function (host, spec) {
    var cap = spec.capacity || 40;
    var initPct = spec.initial_milk != null ? spec.initial_milk : 100;
    var r = spec.remove != null ? spec.remove : 4;

    var milk = cap * initPct / 100;
    var water = cap - milk;
    var rounds = 0;
    var busy = false;

    var readout = QA.el("div", "dg-head");
    var big = QA.el("span", "dg-count");
    big.setAttribute("aria-live", "polite");
    readout.appendChild(big);
    readout.appendChild(QA.el("span", "dg-count-label", "milk in the tank"));
    host.appendChild(readout);

    var tank = QA.el("div", "mt-tank");
    var milkEl = QA.el("div", "mt-milk");
    var waterEl = QA.el("div", "mt-water");
    tank.appendChild(milkEl);
    tank.appendChild(waterEl);
    host.appendChild(tank);

    var live = QA.el("div", "dg-sub");
    host.appendChild(live);

    var controls = QA.el("div", "dg-controls");
    host.appendChild(controls);
    var rPanel = QA.el("div", "dg-step");
    rPanel.appendChild(QA.el("div", "dg-step-label", "litres replaced per round"));
    var rInput = document.createElement("input");
    rInput.type = "range";
    rInput.min = "1";
    rInput.max = String(Math.floor(cap / 2));
    rInput.value = String(r);
    rInput.setAttribute("aria-label", "litres replaced per round");
    rPanel.appendChild(rInput);
    var rLive = QA.el("div", "dg-live");
    rPanel.appendChild(rLive);
    controls.appendChild(rPanel);

    var actions = QA.el("div", "guess-opts sb-actions");
    host.appendChild(actions);
    var roundBtn = QA.el("button", "sb-btn sb-mul", "remove & refill");
    roundBtn.type = "button";
    var resetBtn = QA.el("button", "sb-btn", "reset");
    resetBtn.type = "button";
    actions.appendChild(roundBtn);
    actions.appendChild(resetBtn);

    function r1(x) { return Math.round(x * 10) / 10; }

    function render(m, w, msg) {
      var level = m + w;
      milkEl.style.height = (m / cap * 100) + "%";
      waterEl.style.bottom = (m / cap * 100) + "%";
      waterEl.style.height = (w / cap * 100) + "%";
      big.textContent = String(r1(m));
      var conc = level > 0 ? m / level * 100 : 0;
      live.textContent = "milk " + r1(m) + " L · water " + r1(w) + " L · concentration " +
        r1(conc) + "%" + (rounds > 0 ? " · round " + rounds + ": milk = " + cap + " × " +
        r1(100 - r / cap * 100) + "%^" + rounds : "") + (msg ? " — " + msg : "");
      rLive.textContent = "keep-share per round: " + r1((1 - r / cap) * 100) + "%";
    }

    function doRound() {
      if (busy) return;
      busy = true;
      r = parseInt(rInput.value, 10);
      var keep = 1 - r / cap;
      /* phase 1: the mixture leaves with its proportions (well-mixed) */
      var mAfter = milk * keep;
      var wAfter = water * keep;
      render(mAfter, wAfter, "phase 1: the mixture leaves, proportions intact — the concentration has not changed");
      window.setTimeout(function () {
        /* phase 2: refill with water — the milk amount freezes, the recipe shifts */
        milk = mAfter;
        water = wAfter + r;
        rounds++;
        render(milk, water, "phase 2: " + r + " L of water in — the milk did not move, the concentration did");
        busy = false;
      }, QA.reduced ? 30 : 700);
    }

    function reset() {
      milk = cap * initPct / 100;
      water = cap - milk;
      rounds = 0;
      render(milk, water, "fresh tank");
    }

    roundBtn.addEventListener("click", doRound);
    resetBtn.addEventListener("click", reset);
    rInput.addEventListener("input", function () {
      r = parseInt(rInput.value, 10);
      rLive.textContent = "keep-share per round: " + r1((1 - r / cap) * 100) + "%";
    });

    reset();
  });
})();
