/* The Spellbook planner on Spellbook.md. Rules follow Magic-Instructions.md; data comes from tools/generate_spellbook.py. */
(function () {
  "use strict";
  var D = window.OMNI_SPELLS;
  if (!D) return;
  var FAMS = Object.keys(D.families), CLASSES = [], famOf = {}, byKey = {}, ROMAN = ["", "I", "II", "III", "IV"], NEED = { 2: 2, 3: 3, 4: 4 };
  FAMS.forEach(function (f) { D.families[f][1].forEach(function (c) { CLASSES.push(c[0]); famOf[c[0]] = f; }); });
  D.spells.forEach(function (s, i) { byKey[s[0]] = { i: i, key: s[0], name: s[1], places: s[2], classes: s[3], needs: s[4], mana: s[5], effect: s[6] }; });
  var ALL = D.spells.map(function (s) { return byKey[s[0]]; });
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  function begin(root) {
    var rank = {}, known = [], tab = "omnic", gift = "", look = null;
    CLASSES.forEach(function (c) { rank[c] = 0; });

    function save() {
      var s = CLASSES.map(function (c) { return rank[c]; }).join("") + "." + known.map(function (k) { return ("0" + byKey[k].i.toString(36)).slice(-2); }).join("") + (gift ? "." + byKey[gift].i.toString(36) : "");
      try { history.replaceState(null, "", known.length || /[1-4]/.test(s.slice(0, 8)) ? "#mage=" + s : location.pathname + location.search); } catch (e) { /* no history here */ }
    }
    function restore() {
      var m = /^#mage=([0-4]{8})\.([0-9a-z]*)(?:\.([0-9a-z]+))?$/.exec(location.hash); if (!m) return;
      CLASSES.forEach(function (c, i) { rank[c] = +m[1][i]; }); known = []; gift = "";
      if (m[3]) { var g = ALL[parseInt(m[3], 36)]; gift = g ? g.key : ""; }
      (m[2].match(/../g) || []).forEach(function (x) { var s = ALL[parseInt(x, 36)]; if (s && known.indexOf(s.key) < 0 && !why(s)) known.push(s.key); });
      if (gift && known.indexOf(gift) < 0) gift = "";
      var best = FAMS.slice().sort(function (a, b) { return count(b, 0) - count(a, 0); })[0]; if (count(best, 0)) tab = best;
    }

    function mastered() { return CLASSES.filter(function (c) { return rank[c] === 4; }).length; }
    function supreme() { return mastered() === 8; }
    function top() { return Math.max.apply(null, CLASSES.map(function (c) { return rank[c]; })); }
    function reached(f, n) { return D.families[f][1].some(function (c) { return rank[c[0]] >= n; }); }
    function roads(s) { var low = Math.min.apply(null, s.places.map(function (p) { return p[1]; })); return s.places.filter(function (p) { return p[1] === low; }); }
    function count(f, tier) { return known.filter(function (k) { return byKey[k].places.some(function (p) { return p[0] === f && (!tier || p[1] === tier); }); }).length; }
    function points() { return CLASSES.reduce(function (n, c) { return n + (rank[c] >= 2) + (rank[c] >= 3) + (rank[c] >= 4 ? 2 : 0); }, 0); }
    function price(s, p) {
      if (s.key === gift) return 0; var f = p[0], t = p[1];
      if (t === 1) return 1; if (t === 4) return reached(f, 4) ? 5 : 8;
      var own = s.classes.some(function (c) { return famOf[c] === f && rank[c] >= t + 1; }), n = own ? 1 : reached(f, t + 1) ? 2 : 3; return t === 3 ? n * 2 : n;
    }
    function blocked(s, p) { // what still stands between this mage and the spell, by this road
      var f = p[0], t = p[1], needRank = Math.min(t + 1, 4), others = known.filter(function (k) { return k !== s.key && byKey[k].places.some(function (q) { return q[0] === f && q[1] === t - 1; }); }).length;
      if (top() < needRank) return t >= 3 ? "Master a class first" : "Raise a class to rank " + ROMAN[needRank];
      if (NEED[t] && others < NEED[t]) return "Know " + NEED[t] + " Tier " + ROMAN[t - 1] + " " + D.families[f][0] + " spells (" + others + " so far)";
      if (s.needs && known.indexOf(s.needs) < 0) return "Learn " + byKey[s.needs].name + " first"; return "";
    }
    function road(s) { var best = null; roads(s).forEach(function (p) { if (blocked(s, p)) return; var c = price(s, p); if (!best || c < best.cost) best = { cost: c, place: p }; }); return best; }
    function why(s) { return road(s) ? "" : blocked(s, roads(s)[0]); }
    function spent() { return known.reduce(function (n, k) { var r = road(byKey[k]); return n + (r ? r.cost : 0); }, 0); }
    function prune() { var again = true; while (again) { again = false; known.slice().forEach(function (k) { if (why(byKey[k])) { known.splice(known.indexOf(k), 1); again = true; } }); } if (!supreme() || known.indexOf(gift) < 0) gift = ""; }
    function title() { var n = mastered(); return n === 8 ? "Magus Supreme" : n >= 4 ? "Grand Archmage" : n >= 2 ? "Archmage" : top() ? "Mage" : "Untaught"; }

    function detail(s) {
      if (!s) return '<p class="sb-hint">Choose a spell to read it. Raise a class to earn the right to learn one.</p>';
      var have = known.indexOf(s.key) >= 0, w = have ? "" : why(s), r = road(s), four = s.places.some(function (p) { return p[1] === 4; });
      return '<p class="sb-kind">' + s.places.map(function (p) { return D.families[p[0]][0] + " Tier " + ROMAN[p[1]]; }).join(" · ") + " · " + s.classes.map(function (c) { return D.families[famOf[c]][1].filter(function (x) { return x[0] === c; })[0][1]; }).join(", ") + "</p><h3>" + esc(s.name) + "</h3>" + s.effect.map(function (e) { return "<p>" + esc(e) + "</p>"; }).join("") +
        '<p class="sb-cost">' + (s.mana ? s.mana + " base mana" : "No mana cost listed") + (r ? " · " + (r.cost ? r.cost + (r.cost === 1 ? " spell point" : " spell points") : "claimed freely") : "") + "</p>" +
        (have ? '<button type="button" class="btn" data-drop="' + s.key + '">Unlearn</button>' + (supreme() && four && gift !== s.key ? ' <button type="button" class="btn" data-gift="' + s.key + '">Claim as the Supreme\'s free spell</button>' : "") : w ? '<p class="sb-need">' + esc(w) + ".</p>" : '<button type="button" class="btn primary" data-learn="' + s.key + '">Learn this spell</button>');
    }
    function draw() {
      prune(); save(); var have = points(), used = spent(), short = used - have, f = D.families[tab];
      root.innerHTML = '<div class="sb-mage"><div class="sb-title"><span>' + title() + "</span><strong>" + used + " / " + have + "</strong><em>spell points</em></div>" +
        '<div class="sb-classes">' + FAMS.map(function (x) { return "<fieldset><legend>" + D.families[x][0] + "</legend>" + D.families[x][1].map(function (c) { return '<div class="sb-class"><span>' + c[1] + '</span><div role="group" aria-label="' + c[1] + ' rank">' + [1, 2, 3, 4].map(function (n) { return '<button type="button" data-class="' + c[0] + '" data-rank="' + n + '" aria-pressed="' + (rank[c[0]] >= n) + '" aria-label="Rank ' + ROMAN[n] + '">' + ROMAN[n] + "</button>"; }).join("") + "</div></div>"; }).join("") + "</fieldset>"; }).join("") + "</div>" +
        '<p class="sb-tally">' + (short > 0 ? "This mage needs <strong>" + short + "</strong> more " + (short === 1 ? "point" : "points") + ", or " + short + (short === 1 ? " year" : " years") + " of Study Spells." : known.length ? "Courses alone pay for this book." + (short < 0 ? " " + -short + (short === -1 ? " point is" : " points are") + " unspent." : "") : "Rank II and III courses earn a point each. Mastery earns two.") + "</p>" +
        '<div class="sb-act"><button type="button" class="btn" data-act="copy">Copy a link to this mage</button><button type="button" class="btn" data-act="clear">Begin again</button></div></div>' +
        '<div class="sb-book"><div class="sb-tabs" role="tablist">' + FAMS.map(function (x) { var n = count(x, 0); return '<button type="button" role="tab" data-tab="' + x + '" aria-selected="' + (x === tab) + '" class="fam-' + x + '">' + D.families[x][0] + (n ? "<sup>" + n + "</sup>" : "") + "</button>"; }).join("") + "</div>" +
        '<div class="sb-open"><div class="sb-tree fam-' + tab + '" role="tabpanel" aria-label="' + f[0] + '">' + [1, 2, 3, 4].map(function (t) {
          var list = ALL.filter(function (s) { return s.places.some(function (p) { return p[0] === tab && p[1] === t; }); });
          return '<section><h4>Tier ' + ROMAN[t] + "</h4><ul>" + list.map(function (s) { var k = known.indexOf(s.key) >= 0, w = !k && why(s); return '<li><button type="button" data-spell="' + s.key + '" class="' + (k ? "is-known" : w ? "is-shut" : "is-open") + (look === s.key ? " is-read" : "") + '"' + (k ? ' aria-label="' + esc(s.name) + ', known"' : w ? ' aria-label="' + esc(s.name) + ", locked: " + esc(w) + '"' : "") + ">" + esc(s.name) + "</button></li>"; }).join("") + "</ul></section>";
        }).join("") + '</div><div class="sb-page" aria-live="polite">' + detail(look ? byKey[look] : null) + "</div></div></div>";
    }
    root.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return; var d = b.dataset, focus = "";
      if (d.class) { var n = +d.rank; rank[d.class] = rank[d.class] === n ? n - 1 : n; focus = '[data-class="' + d.class + '"][data-rank="' + n + '"]'; }
      else if (d.tab) { tab = d.tab; look = null; focus = '[data-tab="' + tab + '"]'; }
      else if (d.spell) { look = d.spell; focus = '[data-spell="' + look + '"]'; }
      else if (d.learn) { known.push(d.learn); focus = '[data-spell="' + d.learn + '"]'; }
      else if (d.drop) { known.splice(known.indexOf(d.drop), 1); focus = '[data-spell="' + d.drop + '"]'; }
      else if (d.gift) { gift = d.gift; focus = '[data-spell="' + gift + '"]'; }
      else if (d.act === "clear") { CLASSES.forEach(function (c) { rank[c] = 0; }); known = []; gift = ""; look = null; focus = '[data-act="clear"]'; }
      else if (d.act === "copy") {
        var done = function (ok) { b.textContent = ok ? "Copied" : "Copy it from the address bar"; };
        if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(location.href).then(function () { done(true); }, function () { done(false); }); else done(false); return;
      } else return;
      draw(); var f = root.querySelector(focus); if (f) f.focus({ preventScroll: true });
    });
    window.addEventListener("hashchange", function () { restore(); draw(); });
    restore(); draw(); root.classList.add("is-live");
  }
  function go() { document.querySelectorAll('[data-omni-app="spellbook"]').forEach(begin); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", go); else go();
})();
