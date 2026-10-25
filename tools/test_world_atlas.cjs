/* Exercise the actual atlas controller against its generated region payload. */
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const rootDir = path.join(__dirname, '..');
const html = fs.readFileSync(path.join(rootDir, 'site/preview/world-atlas.html'), 'utf8');
const payload = html.match(/<script type="application\/json" data-atlas-data>([\s\S]*?)<\/script>/);
assert.ok(payload, 'The generated atlas contains its local region data');
const atlas = JSON.parse(payload[1].replace(/\\\//g, '/'));

class Element {
  constructor() {
    this.listeners = {}; this.attributes = {}; this.children = []; this.style = {};
    this.hidden = true; this.value = ''; this.textContent = ''; this.captured = new Set();
    this.classes = new Set();
    this.classList = { toggle: (name, on) => on ? this.classes.add(name) : this.classes.delete(name) };
  }
  addEventListener(name, fn) { this.listeners[name] = fn; }
  setAttribute(name, value) { this.attributes[name] = String(value); }
  getAttribute(name) { return this.attributes[name]; }
  removeAttribute(name) { delete this.attributes[name]; }
  appendChild(child) { this.children.push(child); }
  replaceChildren() { this.children = []; }
  getBoundingClientRect() { return { left: 0, top: 0, width: 1200, height: 600 }; }
  setPointerCapture(id) { this.captured.add(id); }
  hasPointerCapture(id) { return this.captured.has(id); }
  releasePointerCapture(id) { this.captured.delete(id); }
  fire(name, props = {}) {
    const event = { preventDefault() { this.prevented = true; }, ...props };
    this.listeners[name](event);
    return event;
  }
}
const selectors = [
  '[data-geographic-map]', '[data-atlas-data]', '[data-atlas-select]',
  '[data-atlas-region-actions]', '.atlas-canvas', '[data-atlas-zoom-status]',
  '[data-atlas-zoom="out"]', '[data-atlas-zoom="in"]', '[data-atlas-reset]',
  '[data-atlas-focus]', '[data-atlas-realms]', '[data-atlas-subtitle]',
  '[data-atlas-title]', '[data-atlas-description]', '[data-atlas-links]',
  '[data-atlas-article]', '[data-atlas-selection-status]'
];
const elements = Object.fromEntries(selectors.map(s => [s, new Element()]));
elements['[data-atlas-data]'].textContent = JSON.stringify(atlas);
const regions = atlas.regions.map(region => {
  const node = new Element(); node.setAttribute('data-atlas-region', region.key); return node;
});
const controls = [new Element(), new Element()];
const root = { querySelector: s => elements[s], querySelectorAll: s => s === '[data-atlas-region]' ? regions : controls };
const svg = elements['[data-geographic-map]'];
const layer = new Element(); svg.querySelector = () => layer;
const label = new Element(); label.setAttribute('data-base-size', 29);
svg.querySelectorAll = () => [label];
const source = fs.readFileSync(path.join(rootDir, 'site/assets/site.js'), 'utf8');
const start = source.indexOf('  function wireGeographicAtlas(');
const end = source.indexOf('  document.addEventListener("DOMContentLoaded"', start);
assert.ok(start >= 0 && end > start);
vm.runInNewContext(source.slice(start, end) + '\nwireGeographicAtlas(root);', {
  root, document: { createElement: () => new Element() }, window: { addEventListener() {} }
});
const view = () => svg.getAttribute('viewBox').split(' ').map(Number);
const pick = key => regions.find(r => r.getAttribute('data-atlas-region') === key);
const inBounds = () => {
  const [x, y, w, h] = view();
  assert.ok(w >= 300 && w <= 2400 && h === w / 2);
  assert.ok(x >= 0 && y >= 0 && x + w <= 2400.00001 && y + h <= 1200.00001);
};
assert.deepEqual(view(), [0, 0, 2400, 1200]);
assert.ok(controls.every(c => c.hidden === false));
assert.equal(elements['[data-atlas-zoom="out"]'].disabled, true);
pick('eptelon').fire('click', { detail: 1 });
assert.equal(elements['[data-atlas-title]'].textContent, 'Eptelon');
assert.equal(elements['[data-atlas-article]'].href, 'eptelon.html');
assert.equal(elements['[data-atlas-region-actions]'].hidden, false);
assert.equal(pick('eptelon').getAttribute('aria-current'), 'true');
assert.ok(elements['[data-atlas-links]'].children.every(a => a.href.endsWith('.html')));
elements['[data-atlas-focus]'].fire('click');
assert.ok(view()[2] < 600, 'Focusing Eptelon stays on its actual island');
assert.ok(parseFloat(label.style.fontSize) < 10, 'Label coordinates compensate for zoom instead of covering the terrain');
inBounds();
for (let i = 0; i < 12; i++) elements['[data-atlas-zoom="in"]'].fire('click');
assert.equal(view()[2], 300); inBounds();
svg.fire('keydown', { key: 'ArrowRight' }); inBounds();
svg.fire('keydown', { key: 'ArrowDown' }); inBounds();
svg.fire('pointerdown', { button: 0, pointerId: 1, clientX: 700, clientY: 300 });
svg.fire('pointermove', { pointerId: 1, clientX: 300, clientY: 500 });
svg.fire('pointerup', { pointerId: 1 }); inBounds();
pick('gurin').fire('click', { detail: 0 });
assert.equal(elements['[data-atlas-title]'].textContent, 'Gurin', 'Keyboard selection still works after dragging');
assert.ok(!pick('luxterra').fire('click', { ctrlKey: true, detail: 1 }).prevented);
assert.ok(!svg.fire('wheel', { ctrlKey: false, deltaY: -10 }).prevented, 'Normal scrolling is not trapped');
assert.ok(svg.fire('wheel', { ctrlKey: true, deltaY: 10, clientX: 400, clientY: 200 }).prevented);
inBounds();
elements['[data-atlas-realms]'].fire('change', { target: { checked: true } });
assert.equal(layer.style.display, '');
elements['[data-atlas-realms]'].fire('change', { target: { checked: false } });
assert.equal(layer.style.display, 'none');
elements['[data-atlas-reset]'].fire('click');
assert.deepEqual(view(), [0, 0, 2400, 1200]);
elements['[data-atlas-select]'].value = 'luxterra';
elements['[data-atlas-select]'].fire('change');
assert.equal(elements['[data-atlas-title]'].textContent, 'Luxterra');
console.log('Geographic atlas checks passed: selection, links, focus, bounded zoom/pan, keyboard, wheel, boundary layer, reset.');
