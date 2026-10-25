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

  function wireGeographicAtlas(root) {
    if (!root) return;
    var svg = root.querySelector("[data-geographic-map]");
    var dataNode = root.querySelector("[data-atlas-data]");
    if (!svg || !dataNode) return;
    var atlas;
    try { atlas = JSON.parse(dataNode.textContent); }
    catch (_error) { return; }
    var width = atlas.renderedSize[0], height = atlas.renderedSize[1];
    var view = [0, 0, width, height], selected = null, drag = null, dragged = false;
    var regions = root.querySelectorAll("[data-atlas-region]");
    var select = root.querySelector("[data-atlas-select]");
    var regionActions = root.querySelector("[data-atlas-region-actions]");
    var canvas = root.querySelector(".atlas-canvas");
    svg.setAttribute("tabindex", "0");
    svg.setAttribute("aria-label", "World map. Use arrow keys to pan, plus and minus to zoom, and zero to reset. Region links select a reading guide.");
    root.querySelectorAll("[data-atlas-controls]").forEach(function (control) { control.hidden = false; });

    function setView(next) {
      var w = Math.max(width / 8, Math.min(width, next[2]));
      var h = w * height / width;
      view = [Math.max(0, Math.min(width - w, next[0])), Math.max(0, Math.min(height - h, next[1])), w, h];
      svg.setAttribute("viewBox", view.join(" "));
      var screenWidth = svg.getBoundingClientRect().width || width;
      svg.querySelectorAll("[data-base-size]").forEach(function (label) {
        var base = Number(label.getAttribute("data-base-size"));
        var pixels = Math.max(11, Math.min(17, base * screenWidth / width));
        label.style.fontSize = (pixels * w / screenWidth) + "px";
      });
      canvas.classList.toggle("is-zoomed", w < width);
      root.querySelector("[data-atlas-zoom-status]").textContent = " · " + (width / w).toFixed(1) + "×";
      root.querySelector('[data-atlas-zoom="out"]').disabled = w >= width;
      root.querySelector('[data-atlas-zoom="in"]').disabled = w <= width / 8;
    }
    function zoom(factor, fx, fy) {
      fx = fx === undefined ? .5 : fx;
      fy = fy === undefined ? .5 : fy;
      var w = Math.max(width / 8, Math.min(width, view[2] / factor));
      var h = w * height / width;
      setView([view[0] + (view[2] - w) * fx, view[1] + (view[3] - h) * fy, w, h]);
    }
    function choose(key) {
      var item = atlas.regions.find(function (r) { return r.key === key; });
      if (!item) return;
      selected = item;
      select.value = key;
      regions.forEach(function (region) {
        var active = region.getAttribute("data-atlas-region") === key;
        region.classList.toggle("is-selected", active);
        if (active) region.setAttribute("aria-current", "true");
        else region.removeAttribute("aria-current");
      });
      root.querySelector("[data-atlas-subtitle]").textContent = item.subtitle;
      root.querySelector("[data-atlas-title]").textContent = item.name;
      root.querySelector("[data-atlas-description]").textContent = item.description;
      var links = root.querySelector("[data-atlas-links]");
      links.replaceChildren();
      item.links.forEach(function (entry) {
        var link = document.createElement("a");
        link.href = entry.url;
        link.textContent = entry.title + " →";
        links.appendChild(link);
      });
      root.querySelector("[data-atlas-article]").href = item.url;
      regionActions.hidden = false;
      root.querySelector("[data-atlas-selection-status]").textContent = item.name + " selected. Its reading guide is now shown.";
    }
    regions.forEach(function (region) {
      region.addEventListener("click", function (event) {
        if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
        event.preventDefault();
        if (!dragged || event.detail === 0) choose(region.getAttribute("data-atlas-region"));
      });
    });
    select.addEventListener("change", function () {
      if (select.value) choose(select.value);
    });
    root.querySelector('[data-atlas-zoom="in"]').addEventListener("click", function () { zoom(1.5); });
    root.querySelector('[data-atlas-zoom="out"]').addEventListener("click", function () { zoom(1 / 1.5); });
    root.querySelector("[data-atlas-reset]").addEventListener("click", function () { setView([0, 0, width, height]); });
    root.querySelector("[data-atlas-focus]").addEventListener("click", function () {
      if (!selected) return;
      var b = selected.bounds;
      var w = Math.min(width, Math.max(b[2] * 1.3, b[3] * width / height * 1.3, width / 8));
      setView([b[0] + b[2] / 2 - w / 2, b[1] + b[3] / 2 - w * height / width / 2, w, w * height / width]);
    });
    root.querySelector("[data-atlas-realms]").addEventListener("change", function (event) {
      svg.querySelector(".atlas-realm-layer").style.display = event.target.checked ? "" : "none";
    });
    svg.addEventListener("keydown", function (event) {
      var next = view.slice(), step = view[2] * .12;
      if (event.key === "+" || event.key === "=") zoom(1.5);
      else if (event.key === "-") zoom(1 / 1.5);
      else if (event.key === "0") setView([0, 0, width, height]);
      else if (event.key === "ArrowLeft") { next[0] -= step; setView(next); }
      else if (event.key === "ArrowRight") { next[0] += step; setView(next); }
      else if (event.key === "ArrowUp") { next[1] -= step; setView(next); }
      else if (event.key === "ArrowDown") { next[1] += step; setView(next); }
      else return;
      event.preventDefault();
    });
    svg.addEventListener("wheel", function (event) {
      if (!event.ctrlKey) return;
      event.preventDefault();
      var box = svg.getBoundingClientRect();
      zoom(event.deltaY < 0 ? 1.2 : 1 / 1.2, (event.clientX - box.left) / box.width, (event.clientY - box.top) / box.height);
    }, { passive: false });
    svg.addEventListener("pointerdown", function (event) {
      if (event.button !== 0) return;
      dragged = false;
      drag = { id: event.pointerId, x: event.clientX, y: event.clientY, view: view.slice() };
    });
    svg.addEventListener("pointermove", function (event) {
      if (!drag || drag.id !== event.pointerId) return;
      var dx = event.clientX - drag.x, dy = event.clientY - drag.y;
      if (Math.abs(dx) + Math.abs(dy) < 5 && !dragged) return;
      dragged = true;
      svg.setPointerCapture(event.pointerId);
      var box = svg.getBoundingClientRect();
      setView([drag.view[0] - dx / box.width * drag.view[2], drag.view[1] - dy / box.height * drag.view[3], drag.view[2], drag.view[3]]);
    });
    function endDrag(event) {
      if (svg.hasPointerCapture(event.pointerId)) svg.releasePointerCapture(event.pointerId);
      drag = null;
    }
    svg.addEventListener("pointerup", endDrag);
    svg.addEventListener("pointercancel", endDrag);
    window.addEventListener("resize", function () { setView(view); });
    setView(view);
  }

  document.addEventListener("DOMContentLoaded", function () {
    wireGeographicAtlas(document.querySelector("[data-atlas-viewer]"));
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
