/* stretchbar — addition walks, multiplication stretches. A bar on a fixed
   ruler: "+50" inches the bar along, "×2" lurches it. Four doublings pass
   four additions — the image that later becomes compound vs simple growth. */
(function () {
  "use strict";

  QA.register("stretchbar", function (host, spec) {
    var value = spec.start != null ? spec.start : 50;
    var add = spec.add != null ? spec.add : 50;
    var factor = spec.factor != null ? spec.factor : 2;
    var cap = spec.cap != null ? spec.cap : 800;

    var liveWrap = QA.el("div", "dg-head");
    var val = QA.el("span", "dg-count");
    val.textContent = String(value);
    val.setAttribute("aria-live", "polite");
    liveWrap.appendChild(val);
    liveWrap.appendChild(QA.el("span", "dg-count-label", "on the line"));
    host.appendChild(liveWrap);

    var intro = spec.intro || "Walk +" + add + ", or stretch ×" + factor + " — race them.";
    var msg = QA.el("div", "dg-sub", intro);
    host.appendChild(msg);

    var track = QA.el("div", "sb-track");
    var ruler = QA.el("div", "sb-ruler");
    for (var t = 0; t <= cap; t += cap / 8) {
      ruler.appendChild(QA.el("span", "sb-tick", QA.fmt.group(Math.round(t))));
    }
    track.appendChild(ruler);
    var line = QA.el("div", "sb-line");
    var bar = QA.el("div", "sb-bar");
    line.appendChild(bar);
    track.appendChild(line);
    host.appendChild(track);

    var actions = QA.el("div", "guess-opts sb-actions");
    host.appendChild(actions);
    var bAdd = QA.el("button", "sb-btn sb-add", "+" + add);
    bAdd.type = "button";
    var bMul = QA.el("button", "sb-btn sb-mul", "×" + factor);
    bMul.type = "button";
    actions.appendChild(bAdd);
    actions.appendChild(bMul);

    var done = false;
    var reset = QA.el("button", "duel-next", "run it again →");
    reset.type = "button";
    reset.hidden = true;
    host.appendChild(reset);

    function render() {
      bar.style.width = Math.min(100, value / cap * 100) + "%";
      val.textContent = QA.fmt.group(value);
      if (!done && value >= cap) {
        done = true;
        msg.textContent = spec.complete_msg || "Cap reached.";
        bAdd.disabled = true;
        bMul.disabled = true;
        reset.hidden = false;
      }
    }

    bAdd.addEventListener("click", function () {
      value += add;
      render();
    });

    bMul.addEventListener("click", function () {
      value *= factor;
      render();
    });

    reset.addEventListener("click", function () {
      value = spec.start != null ? spec.start : 50;
      done = false;
      bAdd.disabled = false;
      bMul.disabled = false;
      reset.hidden = true;
      msg.textContent = intro;
      render();
    });

    render();
  });
})();
