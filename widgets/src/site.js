/* Q-Apti page glue: mounting, guess cards, example reveals, wrong turns,
   formula chips. Server renders the reading experience; JS only adds the
   hands-on layer, and the page still teaches when this file fails. */
(function () {
  "use strict";

  function ready(fn) {
    if (document.readyState !== "loading") fn();
    else document.addEventListener("DOMContentLoaded", fn);
  }

  function smooth() { return QA.reduced ? "auto" : "smooth"; }

  ready(function () {
    QA.mountAll();

    /* ---- guess cards ---- */
    Array.prototype.forEach.call(document.querySelectorAll(".guess"), function (g) {
      var gate = g.getAttribute("data-gate");
      var note = g.querySelector(".guess-note");
      Array.prototype.forEach.call(g.querySelectorAll(".gopt"), function (btn) {
        btn.addEventListener("click", function () {
          var correct = btn.getAttribute("data-correct") === "true";
          note.hidden = false;
          note.textContent = btn.getAttribute("data-note") || "";
          note.classList.toggle("good", correct);
          note.classList.toggle("bad", !correct);
          if (correct) {
            Array.prototype.forEach.call(g.querySelectorAll(".gopt"), function (b) {
              b.disabled = true;
              b.classList.remove("wrong");
            });
            btn.classList.add("correct");
            if (gate) QA.bus.emit("gate:" + gate, true);
          } else {
            btn.classList.add("wrong");
            window.setTimeout(function () { btn.classList.remove("wrong"); }, 450);
          }
        });
      });
    });

    /* ---- example cards: reveal + wrong turns ---- */
    Array.prototype.forEach.call(document.querySelectorAll(".example"), function (ex) {
      var btn = ex.querySelector(".reveal-btn");
      var body = ex.querySelector(".ex-body");
      if (btn && body) {
        btn.addEventListener("click", function () {
          var open = !body.hidden;
          body.hidden = open;
          btn.setAttribute("aria-expanded", String(!open));
          btn.textContent = open ? "Reveal the solve" : "Hide the solve";
          if (!open) {
            body.scrollIntoView({ behavior: smooth(), block: "nearest" });
          }
        });
      }
      var note = ex.querySelector(".wt-note");
      if (!note) return;
      Array.prototype.forEach.call(ex.querySelectorAll(".wt"), function (wt) {
        wt.addEventListener("click", function () {
          note.hidden = false;
          note.textContent = "";
          var tag = wt.getAttribute("data-tag");
          if (tag) {
            var chip = document.createElement("span");
            chip.className = "tag";
            chip.textContent = tag;
            note.appendChild(chip);
          }
          note.appendChild(document.createTextNode(wt.getAttribute("data-note") || ""));
          note.scrollIntoView({ behavior: smooth(), block: "nearest" });
        });
      });
    });

    /* ---- formula chips: jump to the derivation that earned the formula ---- */
    Array.prototype.forEach.call(document.querySelectorAll(".formula-chip"), function (chip) {
      chip.addEventListener("click", function () {
        var id = chip.getAttribute("data-goto");
        var target = id && document.getElementById(id);
        if (!target) return;
        target.scrollIntoView({ behavior: smooth(), block: "center" });
        target.classList.remove("flash");
        void target.offsetWidth; /* restart the animation */
        target.classList.add("flash");
      });
    });
  });
})();
