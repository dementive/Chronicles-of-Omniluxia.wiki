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
