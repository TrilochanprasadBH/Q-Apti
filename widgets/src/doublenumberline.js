/* doublenumberline — speed as a gear ratio between two dials. Distance
   and time move together; every vertically aligned pair shares the same
   ratio. Uniform motion IS proportionality, seen end-on. */
(function () {
  "use strict";

  QA.register("doublenumberline", function (host, spec) {
    var speed = spec.speed || 60;
    var maxT = spec.max_time || 6;

    var live = QA.el("div", "dg-sub");
    host.appendChild(live);

    var distRow = QA.el("div", "dn-row");
    var timeRow = QA.el("div", "dn-row");
    host.appendChild(distRow);
    host.appendChild(timeRow);

    function buildRow(row, label, cls) {
      row.textContent = "";
      row.appendChild(QA.el("span", "dn-label", label));
      var wrap = QA.el("div", "dn-line");
      var ruler = QA.el("div", "sb-ruler");
      var track = QA.el("div", "dn-track");
      var marker = QA.el("div", "dn-marker " + cls);
      track.appendChild(marker);
      wrap.appendChild(ruler);
      wrap.appendChild(track);
      row.appendChild(wrap);
      var val = QA.el("span", "dn-val");
      row.appendChild(val);
      return { ruler: ruler, marker: marker, val: val };
    }

    var d = buildRow(distRow, "distance", "dist");
    var tm = buildRow(timeRow, "time", "time");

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

    var inS = slider("speed (km/h)", 10, 120, speed, 5);
    var inT = slider("time travelled (h)", 0.5, maxT, 2, 0.25);

    function render() {
      speed = parseInt(inS.value, 10);
      var t = parseFloat(inT.value);
      var maxD = speed * maxT;
      var dist = speed * t;

      /* ticks relabel with the speed: the distance dial re-gears */
      [d, tm].forEach(function (ui) {
        ui.ruler.textContent = "";
        for (var i = 0; i <= 6; i++) ui.ruler.appendChild(QA.el("span", "sb-tick", ""));
      });
      Array.prototype.forEach.call(d.ruler.children, function (el, i) {
        el.textContent = QA.fmt.group(Math.round(maxD * i / 6));
      });
      Array.prototype.forEach.call(tm.ruler.children, function (el, i) {
        el.textContent = (Math.round(maxT * i / 6 * 10) / 10) + "h";
      });

      var pos = (t / maxT * 100);
      d.marker.style.left = "calc(" + pos + "% - 3px)";
      tm.marker.style.left = "calc(" + pos + "% - 3px)";
      d.val.textContent = QA.fmt.group(Math.round(dist * 10) / 10) + " km";
      tm.val.textContent = (Math.round(t * 100) / 100) + " h";

      live.textContent = speed + " km/h — every hour buys " + speed + " km: " +
        QA.fmt.group(Math.round(dist * 10) / 10) + " km in " + (Math.round(t * 100) / 100) +
        " h. Aligned pairs share the ratio " + speed + ":1, always.";
    }

    [inS, inT].forEach(function (i) { i.addEventListener("input", render); });
    render();
  });
})();
