/* Run with node tools/test_search.cjs. Exercises the shipped script without dependencies. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

class Element {
  constructor() { this.children = []; this.listeners = {}; this.value = ''; this.hidden = false; }
  addEventListener(name, fn) { this.listeners[name] = fn; }
  appendChild(child) { this.children.push(child); }
  replaceChildren() { this.children = []; }
}

function archive(search = '', blockHistory = false) {
  const input = new Element(), category = new Element(), count = new Element();
  const results = new Element(), index = new Element();
  const data = new Element();
  data.textContent = JSON.stringify([
    { title: 'Hellas', text: 'A creator worshipped by the faithful.', category: 'Religions', url: 'hellas.html' },
    { title: 'Voyage', text: 'Hellas guides refugees across the sea.', category: 'History', url: 'voyage.html' }
  ]);
  const selectors = {
    '[data-index-search]': input, '[data-index-category]': category,
    '[data-index-count]': count, '[data-search-results]': results,
    '[data-static-index]': index
  };
  const events = {};
  const window = {
    location: new URL('https://example.test/wiki/all.html' + search),
    addEventListener(name, fn) { events[name] = fn; },
    history: { replaceState(_state, _unused, url) {
      if (blockHistory) throw new Error('file preview policy');
      window.location = new URL(url);
    } }
  };
  const document = {
    querySelector: selector => selectors[selector] || null,
    querySelectorAll: () => [],
    getElementById: () => data,
    createElement: () => new Element(),
    addEventListener(_name, fn) { fn(); }
  };
  vm.runInNewContext(fs.readFileSync(path.join(__dirname, '../site/assets/site.js'), 'utf8'),
    { document, window, URL, URLSearchParams });
  return { input, category, count, results, index, window, events };
}

let a = archive('?q=Hellas');
assert.equal(a.input.value, 'Hellas');
assert.equal(a.count.textContent, '2 results');
assert.equal(a.results.children[0].children[0].href, 'hellas.html');
assert.equal(a.index.hidden, true);

a.category.value = 'History';
a.category.listeners.change();
assert.equal(a.count.textContent, '1 result');
assert.equal(a.window.location.searchParams.get('subject'), 'History');
assert.equal(a.results.children[0].children[0].href, 'voyage.html');

a.input.value = 'Hellas refugees';
a.input.listeners.input();
assert.equal(a.count.textContent, '1 result');
assert.match(a.results.children[0].children[0].children[2].textContent, /refugees/);

a.input.value = '<script>missing</script>';
a.input.listeners.input();
assert.equal(a.count.textContent, '0 results');
assert.match(a.results.children[0].textContent, /No pages/);

a.input.value = ''; a.category.value = '';
a.input.listeners.input();
assert.equal(a.index.hidden, false);
assert.equal(a.results.hidden, true);
assert.equal(a.window.location.search, '');

a.window.location = new URL('https://example.test/wiki/all.html?q=refugees&subject=History');
a.events.popstate();
assert.equal(a.input.value, 'refugees');
assert.equal(a.category.value, 'History');
assert.equal(a.count.textContent, '1 result');

a = archive('?q=Hellas&subject=Religions');
assert.equal(a.count.textContent, '1 result');
a = archive('?q=Hellas', true);
a.input.value = 'refugees'; a.input.listeners.input();
assert.equal(a.count.textContent, '1 result');
console.log('Search checks passed: URL restoration, ranking, terms, facets, empty/reset, navigation, restricted history.');
