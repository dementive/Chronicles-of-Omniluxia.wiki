/* Small progressive-enhancement helpers for indexes and data compendia. */
(function () {
  "use strict";

  function wireSearch(input, items, count, emptyText, facets) {
    if (!input || !items.length) return;
    facets = facets || [];
    function refresh() {
      var query = input.value.trim().toLowerCase();
      var visible = 0;
      items.forEach(function (item) {
        var textMatches = !query || item.textContent.toLowerCase().indexOf(query) !== -1;
        var facetMatches = facets.every(function (facet) {
          var selected = facet.value;
          if (!selected) return true;
          var key = facet.getAttribute("data-entry-facet");
          var values = (item.getAttribute("data-entry-" + key) || "").split(/\s+/);
          return values.indexOf(selected) !== -1;
        });
        var matches = textMatches && facetMatches;
        item.hidden = !matches;
        if (matches) visible += 1;
      });
      if (count) {
        var plural = visible === 1 ? emptyText : (emptyText === "entry" ? "entries" : emptyText + "s");
        count.textContent = visible.toLocaleString() + " " + plural;
      }
    }
    input.addEventListener("input", refresh);
    facets.forEach(function (facet) { facet.addEventListener("change", refresh); });
  }

  function wireFullSearch(input, category, count, results, staticIndex, dataNode) {
    if (!input || !results || !staticIndex || !dataNode) return false;
    var pages;
    try { pages = JSON.parse(dataNode.textContent); }
    catch (_error) { return false; }

    function excerpt(text, tokens) {
      var lower = text.toLowerCase();
      var at = -1;
      tokens.some(function (token) {
        at = lower.indexOf(token);
        return at !== -1;
      });
      if (at < 0) at = 0;
      var start = Math.max(0, at - 90);
      var end = Math.min(text.length, at + 190);
      return (start ? "…" : "") + text.slice(start, end).trim() + (end < text.length ? "…" : "");
    }

    function refresh() {
      var query = input.value.trim().toLowerCase();
      var selectedCategory = category ? category.value : "";
      var tokens = query.split(/\s+/).filter(Boolean);
      if (!tokens.length && !selectedCategory) {
        results.hidden = true;
        results.replaceChildren();
        staticIndex.hidden = false;
        if (count) count.textContent = pages.length.toLocaleString() + " pages";
        return;
      }
      var matches = pages.filter(function (page) {
        if (selectedCategory && page.category !== selectedCategory) return false;
        var haystack = (page.title + " " + page.text).toLowerCase();
        return tokens.every(function (token) { return haystack.indexOf(token) !== -1; });
      }).map(function (page) {
        var title = page.title.toLowerCase();
        var score = tokens.reduce(function (total, token) {
          if (title === token) return total + 100;
          if (title.indexOf(token) === 0) return total + 40;
          if (title.indexOf(token) !== -1) return total + 20;
          return total;
        }, 0);
        return { page: page, score: score };
      }).sort(function (a, b) {
        return b.score - a.score || a.page.title.localeCompare(b.page.title);
      });

      results.replaceChildren();
      matches.forEach(function (match) {
        var card = document.createElement("article");
        card.className = "search-result";
        var link = document.createElement("a");
        link.href = match.page.url;
        var heading = document.createElement("h2");
        heading.textContent = match.page.title;
        var subject = document.createElement("span");
        subject.className = "search-result-category";
        subject.textContent = match.page.category;
        var passage = document.createElement("p");
        passage.textContent = excerpt(match.page.text, tokens);
        link.appendChild(heading);
        link.appendChild(subject);
        link.appendChild(passage);
        card.appendChild(link);
        results.appendChild(card);
      });
      if (!matches.length) {
        var empty = document.createElement("p");
        empty.className = "search-empty";
        empty.textContent = "No pages contain every search term in this subject.";
        results.appendChild(empty);
      }
      staticIndex.hidden = true;
      results.hidden = false;
      if (count) count.textContent = matches.length.toLocaleString() + (matches.length === 1 ? " result" : " results");
    }
    function restoreQuery() {
      var params = new URLSearchParams(window.location.search);
      input.value = params.get("q") || "";
      if (category) category.value = params.get("subject") || "";
      refresh();
    }
    function updateQuery() {
      var url = new URL(window.location.href);
      if (input.value.trim()) url.searchParams.set("q", input.value.trim());
      else url.searchParams.delete("q");
      if (category && category.value) url.searchParams.set("subject", category.value);
      else url.searchParams.delete("subject");
      try { window.history.replaceState(null, "", url); }
      catch (_error) { /* Local file previews can restrict history updates. */ }
      refresh();
    }
    input.addEventListener("input", updateQuery);
    if (category) category.addEventListener("change", updateQuery);
    window.addEventListener("popstate", restoreQuery);
    restoreQuery();
    return true;
  }

  document.addEventListener("DOMContentLoaded", function () {
    var menu = document.querySelector(".nav-menu");
    if (menu && window.matchMedia("(max-width: 1300px)").matches) menu.open = false;
    var indexInput = document.querySelector("[data-index-search]");
    var fullSearch = wireFullSearch(
      indexInput,
      document.querySelector("[data-index-category]"),
      document.querySelector("[data-index-count]"),
      document.querySelector("[data-search-results]"),
      document.querySelector("[data-static-index]"),
      document.getElementById("full-search-data")
    );
    if (!fullSearch) {
      wireSearch(
        indexInput,
        Array.prototype.slice.call(document.querySelectorAll("[data-index-item]")),
        document.querySelector("[data-index-count]"),
        "page"
      );
    }
    wireSearch(
      document.querySelector("[data-entry-search]"),
      Array.prototype.slice.call(document.querySelectorAll(".data-entry")),
      document.querySelector("[data-entry-count]"),
      "entry",
      Array.prototype.slice.call(document.querySelectorAll("select[data-entry-facet]"))
    );
  });
}());

/* Contested histories: several tellings of one event, one at a time. Without this script they read in sequence. */
(function () {
  "use strict";
  function wire(box) {
    var parts = Array.prototype.slice.call(box.querySelectorAll(".telling"));
    if (parts.length < 2) return;
    var bar = document.createElement("div");
    bar.className = "telling-tabs"; bar.setAttribute("role", "tablist"); bar.setAttribute("aria-label", "Whose telling");
    var tabs = parts.map(function (part, i) {
      var head = part.querySelector("h3"), tab = document.createElement("button");
      tab.type = "button"; tab.id = head.id + "-tab"; tab.textContent = head.firstChild.textContent; tab.setAttribute("role", "tab"); tab.setAttribute("aria-controls", part.id = head.id + "-telling");
      part.setAttribute("role", "tabpanel"); part.setAttribute("aria-labelledby", tab.id);
      tab.addEventListener("click", function () { show(i); });
      bar.appendChild(tab); return tab;
    });
    function show(n, focus) { parts.forEach(function (p, i) { p.hidden = i !== n; tabs[i].setAttribute("aria-selected", String(i === n)); tabs[i].tabIndex = i === n ? 0 : -1; }); if (focus) tabs[n].focus(); }
    bar.addEventListener("keydown", function (e) {
      var i = tabs.indexOf(document.activeElement), d = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
      if (i >= 0 && d) { show((i + d + tabs.length) % tabs.length, true); e.preventDefault(); }
    });
    box.insertBefore(bar, box.firstChild); box.classList.add("is-live");
    var asked = parts.findIndex(function (p) { return "#" + p.querySelector("h3").id === location.hash; });
    show(asked < 0 ? 0 : asked);
  }
  document.addEventListener("DOMContentLoaded", function () { document.querySelectorAll("[data-tellings]").forEach(wire); });
}());

/* The front page: a realm, a relic, and a rumor that change at midnight, and the theme. */
(function () {
  "use strict";
  document.addEventListener("DOMContentLoaded", function () {
    var data = document.getElementById("daily-data"), box = document.querySelector("[data-daily]");
    if (data && box) {
      var D = JSON.parse(data.textContent), now = new Date(), day = Math.floor((now - now.getTimezoneOffset() * 60000) / 86400000);
      var step = { realm: 7, relic: 11, rumor: 5 };
      Object.keys(step).forEach(function (kind) {
        var list = D[kind], pace = step[kind]; while (list.length % pace === 0) pace += 2; // visit every entry before repeating one
        var x = list[(day * pace) % list.length], card = box.querySelector('[data-kind="' + kind + '"]');
        card.href = x.url; card.querySelector("h3").textContent = x.name; card.querySelector("p").textContent = x.text;
        var art = card.querySelector(".day-art"); if (art && x.art) art.style.backgroundImage = "url('" + x.art + "')";
      });
      var line = box.querySelector("[data-date]"); if (line) line.textContent = now.toLocaleDateString("en-US", { weekday: "long", month: "long", day: "numeric" });
    }
    var button = document.querySelector("[data-theme-song]");
    if (!button) return;
    var song = null, label = button.querySelector("span"); button.hidden = false;
    button.addEventListener("click", function () {
      if (!song) {
        song = new Audio(button.getAttribute("data-theme-song")); song.volume = 0.7;
        song.addEventListener("ended", rest); song.addEventListener("error", function () { label.textContent = "The musicians are not here"; });
      }
      if (song.paused) { var p = song.play(); if (p) p.catch(function () { rest(); }); label.textContent = "Quiet the hall"; button.setAttribute("aria-pressed", "true"); button.classList.add("is-playing"); }
      else { song.pause(); rest(); }
    });
    function rest() { label.textContent = "Play the theme"; button.setAttribute("aria-pressed", "false"); button.classList.remove("is-playing"); }
  });
}());

/* The header's real height, for the parts of a page that stick beneath it. */
(function () {
  "use strict";
  document.addEventListener("DOMContentLoaded", function () {
    var bar = document.querySelector(".topbar");
    if (!bar || !window.ResizeObserver) return;
    new ResizeObserver(function () { document.documentElement.style.setProperty("--top", bar.offsetHeight + "px"); }).observe(bar);
  });
}());
