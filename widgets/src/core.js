/* Q-Apti widget runtime — vanilla, no dependencies, works from file://.
   Content is data: every widget renders from a JSON spec embedded on the
   page. The gesture vocabulary stays tiny (drag a slider, tap a card,
   reveal a step), so a learner meets each gesture once and reuses it. */
(function () {
  "use strict";

  var QA = {
    widgets: {},
    register: function (kind, factory) { this.widgets[kind] = factory; },

    bus: {
      _h: {},
      on: function (ev, fn) { (this._h[ev] = this._h[ev] || []).push(fn); },
      emit: function (ev, data) {
        var hs = this._h[ev] || [];
        for (var i = 0; i < hs.length; i++) hs[i](data);
      }
    },

    reduced: !!(window.matchMedia &&
      window.matchMedia("(prefers-reduced-motion: reduce)").matches),

    el: function (tag, cls, text) {
      var e = document.createElement(tag);
      if (cls) e.className = cls;
      if (text != null) e.textContent = text;
      return e;
    },

    svgEl: function (tag, attrs) {
      var e = document.createElementNS("http://www.w3.org/2000/svg", tag);
      for (var k in (attrs || {})) e.setAttribute(k, attrs[k]);
      return e;
    },

    fmt: {
      /* Indian grouping: 2,420 · 1,05,000 */
      group: function (n) {
        var neg = n < 0 ? "-" : "";
        var s = String(Math.abs(n));
        var dot = s.indexOf(".");
        var frac = "";
        if (dot >= 0) { frac = s.slice(dot); s = s.slice(0, dot); }
        if (s.length <= 3) return neg + s + frac;
        var out = s.slice(-3);
        s = s.slice(0, -3);
        while (s.length) {
          out = s.slice(-2) + "," + out;
          s = s.slice(0, -2);
        }
        return neg + out + frac;
      },
      /* signed percent: +21% / −4% */
      pct: function (v) {
        var r = Math.round(v * 100) / 100;
        return (r > 0 ? "+" : "") + r + "%";
      }
    },

    store: {
      get: function (k) {
        try { return window.localStorage.getItem(k); } catch (e) { return null; }
      },
      set: function (k, v) {
        try { window.localStorage.setItem(k, v); } catch (e) { /* file:// or private mode */ }
      }
    },

    mountAll: function (root) {
      var nodes = (root || document).querySelectorAll("[data-qa-kind]");
      Array.prototype.forEach.call(nodes, function (node) {
        var data = node.querySelector("script.qa-spec");
        if (!data) return;
        var spec;
        try { spec = JSON.parse(data.textContent); }
        catch (e) { node.classList.add("qa-broken"); return; }
        var kind = node.getAttribute("data-qa-kind");
        var factory = QA.widgets[kind];
        if (!factory) { node.classList.add("qa-broken"); return; }
        try { factory(node, spec); }
        catch (e) {
          node.classList.add("qa-broken");
          if (window.console) console.error("qa widget '" + kind + "':", e);
        }
      });
    }
  };

  window.QA = QA;
})();
