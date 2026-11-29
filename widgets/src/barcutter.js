/* barcutter — a 12-block bar, cut into shares. The two numbers of a
   fraction each answer one question: how many shares you hold, and how
   big each share is. 9/12 and 3/4 light up the same nine blocks —
   equivalence discovered by hand, never memorized. */
(function () {
  "use strict";

  QA.register("barcutter", function (host, spec) {
    var blocks = spec.blocks || 12;
    var cuts = spec.cuts || [2, 3, 4, 6];
    var cut = cuts.indexOf(spec.default_cut) >= 0 ? spec.default_cut : cuts[0];

    var eq = QA.el("div", "dg-sub");
    host.appendChild(eq);

    var frac = QA.el("div", "bc-frac");
    host.appendChild(frac);

    var bar = QA.el("div", "bc-bar");
    host.appendChild(bar);

    /* cut chips */
    var chips = QA.el("div", "dg-hundreds");
    host.appendChild(chips);
    var chipBtns = {};
    cuts.forEach(function (c) {
      var b = QA.el("button", "dg-h", "cut into " + c);
      b.type = "button";
      b.addEventListener("click", function () {
        cut = c;
        render();
      });
      chips.appendChild(b);
      chipBtns[c] = b;
    });

    /* take slider */
    var controls = QA.el("div", "dg-controls");
    host.appendChild(controls);
    var panel = QA.el("div", "dg-step");
    panel.appendChild(QA.el("div", "dg-step-label", "shares taken"));
    var input = document.createElement("input");
    input.type = "range";
    input.min = "0";
    input.value = "0";
    input.setAttribute("aria-label", "shares taken");
    panel.appendChild(input);
    var live = QA.el("div", "dg-live");
    panel.appendChild(live);
    controls.appendChild(panel);

    function render() {
      var size = blocks / cut;
      input.max = String(cut);
      var take = Math.min(parseInt(input.value, 10) || 0, cut);

      /* the bar: share groups, taken ones whole */
      bar.textContent = "";
      var takenBlocks = 0;
      for (var g = 0; g < cut; g++) {
        var grp = QA.el("div", "bc-group" + (g < take ? " taken" : ""));
        for (var i = 0; i < size; i++) {
          grp.appendChild(QA.el("span", "bc-blk" + (g < take ? " taken" : "")));
          if (g < take) takenBlocks++;
        }
        bar.appendChild(grp);
      }

      cuts.forEach(function (c) { chipBtns[c].classList.toggle("on", c === cut); });

      /* both names of the same amount */
      frac.textContent = "";
      var big = QA.el("span", "bc-big");
      big.appendChild(QA.el("span", null, String(takenBlocks)));
      big.appendChild(QA.el("span", "bc-slash", "/"));
      big.appendChild(QA.el("span", null, String(blocks)));
      frac.appendChild(big);
      if (take > 0) {
        frac.appendChild(QA.el("span", "bc-eq", "= " + take + "/" + cut + " in shares"));
      }

      eq.textContent = take === 0
        ? "The whole bar — " + blocks + " blocks, nothing taken yet."
        : take + " of " + cut + " shares → " + takenBlocks + " of " + blocks +
          " blocks. Two names, one amount of chocolate.";
      live.textContent = take === 0 ? "" : "each share = " + size + " blocks";
    }

    input.addEventListener("input", render);
    render();
  });
})();
