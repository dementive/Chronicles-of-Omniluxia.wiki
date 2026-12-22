/* The five questions on Find-Your-Realm.md. The thrones, their traits, and their stories are read from the page itself:
   each "### Realm" entry carries data-realm and data-traits, so adding a throne there adds it here. */
(function () {
  "use strict";
  var ASK = [
    ["You arrive at a stranger's door in the rain. What do you have with you?",
      [["A ledger, wrapped in oilcloth", "trade3 cunning1"], ["A sword, and somebody else's horse", "war3 defiance1"], ["A child who is not yours", "mercy3 defiance1"], ["A letter with a seal that you should not have opened", "cunning3 power1"], ["Nothing. It is your door, and they are the stranger", "power2 old2"]]],
    ["A holy man, a wizard, and a tax collector ask to share your fire. Whom do you sit beside?",
      [["The holy man. He knows how it ends", "faith3"], ["The wizard, at a sensible distance", "magic3"], ["The tax collector. He knows where everything is", "trade2 cunning2 power1"], ["None of them. You move the fire", "wild3 defiance1"]]],
    ["Something was taken from your family a long time ago. What do you do about it?",
      [["Take it back", "war2 defiance3"], ["Remember it, every year, out loud", "old3 faith1"], ["Buy it back, slowly, through a third party", "trade2 cunning2"], ["Build something they cannot take", "mercy2 sea1 trade1"], ["It was never ours. We took it first", "power3 cunning1"]]],
    ["What do you want to be able to see from your window?",
      [["Masts", "sea3 trade1"], ["Trees, and no road", "wild3 old1"], ["An army, facing the other way", "war3 power1"], ["Something very old that needs repairs", "old3 power1"], ["Snow, and one good lamp", "magic1 mercy2 wild1 faith1"]]],
    ["They will put one line on your tomb. Choose it.",
      [["Nobody was turned away", "mercy3"], ["It was bigger when I left", "power3 war1"], ["They never found out", "cunning3 sea1"], ["They said it could not be done", "defiance3 magic1"], ["Kept the faith, and the receipts", "faith2 trade2"], ["What tomb?", "magic2 old1 sea1"]]]
  ];
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function traits(s) { var o = {}; s.split(/\s+/).forEach(function (t) { var m = /^([a-z]+)(\d)$/.exec(t); if (m) o[m[1]] = +m[2]; }); return o; }

  function begin(root) {
    var thrones = Array.prototype.map.call(root.closest(".prose").querySelectorAll("[data-realm]"), function (el) {
      var p = el.closest("p"), head = p.previousElementSibling, read = p.querySelector("em a"), copy = p.cloneNode(true), em = copy.querySelector("em"); if (em) em.remove();
      return { tag: el.dataset.realm, traits: traits(el.dataset.traits), name: head.firstChild.textContent.trim(), story: copy.textContent.trim(), read: read ? read.getAttribute("href") : "", map: el.dataset.map, lands: +el.dataset.lands || 0 };
    });
    if (thrones.length < 3) return;
    var given = [];
    function chair(n) { return n <= 5 ? "A hard chair" : n <= 20 ? "A fair chance" : n <= 60 ? "Room for a mistake or two" : "More empire than one person needs"; }
    function verdict() {
      var you = {}; given.forEach(function (g, i) { var t = traits(ASK[i][1][g][1]); Object.keys(t).forEach(function (k) { you[k] = (you[k] || 0) + t[k]; }); });
      return thrones.map(function (r) { var dot = 0, size = 0; Object.keys(r.traits).forEach(function (k) { dot += r.traits[k] * (you[k] || 0); size += r.traits[k] * r.traits[k]; }); return [dot / Math.sqrt(size), r]; }).sort(function (a, b) { return b[0] - a[0]; }).slice(0, 3).map(function (x) { return x[1]; });
    }
    function draw(focus) {
      var i = given.length;
      if (i < ASK.length) {
        root.innerHTML = '<div class="qz-ask"><p class="qz-count">Question ' + ["one", "two", "three", "four", "five"][i] + " of five</p><h2 tabindex=\"-1\">" + esc(ASK[i][0]) + '</h2><div class="qz-answers">' + ASK[i][1].map(function (a, n) { return '<button type="button" data-a="' + n + '">' + esc(a[0]) + "</button>"; }).join("") + "</div>" + (i ? '<button type="button" class="qz-back" data-back>Take back that last answer</button>' : "") + "</div>";
      } else {
        root.innerHTML = '<div class="qz-ask qz-end"><p class="qz-count">The chamberlain closes his book</p><h2 tabindex="-1">Three thrones would have you</h2><div class="qz-thrones">' + verdict().map(function (r, n) {
          return "<article>" + (r.map ? '<img src="' + esc(r.map) + '" alt="Map of ' + esc(r.name) + '">' : "") + '<p class="qz-count">' + ["First, and he seems sure of it", "Or else", "And he would not rule out"][n] + "</p><h3>" + esc(r.name) + "</h3><p>" + esc(r.story) + "</p>" + (r.lands ? '<p class="qz-size"><strong>' + chair(r.lands) + "</strong> · " + r.lands + " territories</p>" : "") +
            '<p class="qz-go"><a class="btn primary" href="' + esc(r.read) + '">Read its story</a> <a class="btn" href="world-map.html#realm=' + r.tag + '">See it on the map</a></p></article>';
        }).join("") + '</div><button type="button" class="qz-back" data-again>Ask me again</button></div>';
      }
      if (focus) { root.querySelector("h2").focus({ preventScroll: true }); if (root.getBoundingClientRect().top < 0) root.scrollIntoView(); }
    }
    root.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return;
      if (b.dataset.a) given.push(+b.dataset.a); else if ("back" in b.dataset) given.pop(); else given = [];
      draw(true);
    });
    draw(false); root.classList.add("is-live");
  }
  function go() { document.querySelectorAll('[data-omni-app="quiz"]').forEach(begin); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", go); else go();
})();
