/* classifier — the capstone's exit exam. A novel problem, no solving:
   "which machine is underneath?" Six machine buttons; every pick gets
   the why and the tell. The trained skill is recognition, and the
   summary names the machines you missed. */
(function () {
  "use strict";

  QA.register("classifier", function (host, spec) {
    var items = spec.items || [];
    var machines = spec.machines || [];
    var byId = {};
    machines.forEach(function (m) { byId[m.id] = m; });

    var idx = 0;
    var hits = 0;
    var missed = {};

    var box = QA.el("div", "duel");
    host.appendChild(box);

    var prog = QA.el("div", "duel-progress");
    box.appendChild(prog);
    for (var d = 0; d < items.length; d++) prog.appendChild(QA.el("span", "duel-dot"));

    var prompt = QA.el("p", "duel-prompt");
    box.appendChild(prompt);

    var grid = QA.el("div", "cl-grid");
    box.appendChild(grid);

    var note = QA.el("div", "duel-note");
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
      grid.textContent = "";
      machines.forEach(function (m) {
        var b = QA.el("button", "cl-opt");
        b.type = "button";
        b.appendChild(QA.el("span", "cl-name", m.id));
        b.appendChild(QA.el("span", "cl-idea", m.idea));
        b.addEventListener("click", function () { pick(m.id, b); });
        grid.appendChild(b);
      });
    }

    function pick(id, btn) {
      var it = items[idx];
      var correct = id === it.answer_machine;
      Array.prototype.forEach.call(grid.querySelectorAll(".cl-opt"), function (b) {
        b.disabled = true;
        if (b.querySelector(".cl-name").textContent === it.answer_machine) {
          b.classList.add("correct");
        }
      });
      note.hidden = false;
      note.textContent = "";
      if (correct) {
        hits++;
        prog.children[idx].classList.add("on");
        note.classList.add("good");
      } else {
        btn.classList.add("wrong");
        missed[it.answer_machine] = (missed[it.answer_machine] || 0) + 1;
        prog.children[idx].classList.add("miss");
        note.classList.add("bad");
      }
      var name = QA.el("strong", null, "the " + it.answer_machine + " machine — ");
      note.appendChild(name);
      note.appendChild(document.createTextNode(it.why + " Tell: " + it.tell));
      next.hidden = false;
      next.textContent = idx === items.length - 1 ? "see the machines you missed →" : "next →";
      next.focus();
    }

    next.addEventListener("click", function () {
      if (idx === items.length - 1) return summary();
      idx++;
      render();
    });

    function summary() {
      prompt.textContent = "";
      grid.textContent = "";
      note.hidden = true;
      next.hidden = true;
      var s = QA.el("div", "duel-summary");
      s.appendChild(QA.el(
        "h4", null,
        hits + "/" + items.length + (Object.keys(missed).length ? " — machines that got away:" : " — clean sweep of the arc.")
      ));
      Object.keys(missed).forEach(function (m) {
        s.appendChild(QA.el(
          "p", null,
          byId[m] ? byId[m].name + " (" + missed[m] + "x) — " + byId[m].idea : m
        ));
      });
      var key = "classifier:" + (spec.id || "capstone");
      var best = parseInt(QA.store.get(key) || "0", 10);
      if (hits > best) QA.store.set(key, String(hits));

      var again = QA.el("button", "duel-next", "run it again →");
      again.type = "button";
      again.addEventListener("click", function () {
        idx = 0; hits = 0; missed = {};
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
