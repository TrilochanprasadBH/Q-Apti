/* duel — the two-minute drill. Two options, one right; every wrong pick
   is a named misconception, and the summary tells you which pattern cost
   you. Deterministic order (authored, not shuffled); best score kept in
   localStorage only when the browser allows it. */
(function () {
  "use strict";

  QA.register("duel", function (host, spec) {
    var items = spec.items || [];
    var labels = spec.mclabels || {};
    var idx = 0, misses = [], hits = 0;

    var box = QA.el("div", "duel");
    host.appendChild(box);

    var prog = QA.el("div", "duel-progress");
    box.appendChild(prog);
    for (var d = 0; d < items.length; d++) prog.appendChild(QA.el("span", "duel-dot"));

    var prompt = QA.el("p", "duel-prompt");
    box.appendChild(prompt);

    var opts = QA.el("div", "duel-opts");
    box.appendChild(opts);

    var note = QA.el("p", "duel-note");
    note.hidden = true;
    box.appendChild(note);

    var next = QA.el("button", "duel-next");
    next.type = "button";
    next.hidden = true;
    box.appendChild(next);

    function render() {
      var it = items[idx];
      prompt.textContent = it.prompt;
      note.hidden = true;
      note.className = "duel-note";
      next.hidden = true;
      opts.textContent = "";
      (it.options || []).forEach(function (o) {
        var b = QA.el("button", "duel-opt", o.label);
        b.type = "button";
        b.addEventListener("click", function () { pick(o, b); });
        opts.appendChild(b);
      });
    }

    function pick(o, btn) {
      var it = items[idx];
      var buttons = opts.querySelectorAll(".duel-opt");
      Array.prototype.forEach.call(buttons, function (b) { b.disabled = true; });

      note.hidden = false;
      note.textContent = "";
      if (o.correct) {
        btn.classList.add("correct");
        hits++;
        note.classList.add("good");
        note.appendChild(document.createTextNode(o.note || ""));
        prog.children[idx].classList.add("on");
      } else {
        btn.classList.add("wrong");
        note.classList.add("bad");
        if (o.misconception) {
          note.appendChild(QA.el("span", "tag", o.misconception));
          if (misses.indexOf(o.misconception) < 0) misses.push(o.misconception);
        }
        note.appendChild(document.createTextNode(o.note || ""));
        Array.prototype.forEach.call(buttons, function (b, i) {
          if (it.options[i].correct) b.classList.add("correct");
        });
        prog.children[idx].classList.add("miss");
      }

      next.hidden = false;
      next.textContent = idx === items.length - 1 ? "see the pattern →" : "next →";
      next.focus();
    }

    next.addEventListener("click", function () {
      if (idx === items.length - 1) return summary();
      idx++;
      render();
    });

    function summary() {
      prompt.textContent = "";
      opts.textContent = "";
      note.hidden = true;
      next.hidden = true;

      var s = QA.el("div", "duel-summary");
      s.appendChild(QA.el(
        "h4", null,
        hits + "/" + items.length + (misses.length ? " — the pattern that cost you:" : " — clean sweep.")
      ));
      misses.forEach(function (m) {
        s.appendChild(QA.el(
          "p", null,
          (labels[m] || m) + " — read the notes above, then run it back."
        ));
      });

      var key = "duel:" + (spec.id || "drill");
      var best = parseInt(QA.store.get(key) || "0", 10);
      if (hits > best) QA.store.set(key, String(hits));

      var again = QA.el("button", "duel-next", "run it again →");
      again.type = "button";
      again.addEventListener("click", function () {
        idx = 0; misses = []; hits = 0;
        Array.prototype.forEach.call(prog.children, function (dot) { dot.className = "duel-dot"; });
        box.removeChild(s);
        render();
      });
      s.appendChild(again);
      box.appendChild(s);
    }

    render();
  });
})();
