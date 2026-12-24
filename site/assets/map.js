/* The living map. Draws World-Map.md's territories with WebGL and labels them on a second canvas.
   Journeys.md and its four era pages use the same map beside their text. Data comes from tools/generate_living_map.py. */
(function () {
  "use strict";
  var D = window.OMNI_MAP;
  if (!D) return;
  var W = D.size[0], H = D.size[1];
  var P = { id: 0, name: 1, kind: 2, realm: 3, people: 4, faith: 5, terrain: 6, good: 7, rank: 8, holy: 9, area: 10, region: 11, x: 12, y: 13, px: 14 };
  var rowOf = {};
  D.rows.forEach(function (r) { rowOf[r[0]] = r; });

  var TERRAIN = {
    "Plains": [142, 146, 92], "Farmland": [170, 158, 88], "Hills": [138, 122, 84], "Mountain": [120, 110, 104], "Forest": [74, 104, 70],
    "Jungle": [58, 104, 68], "Steppes": [158, 148, 96], "Marsh": [84, 108, 94], "Eldritch Forest": [66, 92, 104], "Desert": [196, 164, 106],
    "Desert Hills": [180, 146, 96], "Dry Plains": [178, 158, 104], "Dry Hills": [164, 138, 94], "Cavern": [84, 74, 96], "Glacier": [186, 204, 212],
    "Taiga": [112, 132, 126], "Flood Plain": [134, 152, 84], "Mushroom Forest": [124, 92, 122], "Oasis": [110, 158, 104], "Impassable Terrain": [92, 86, 84]
  };
  var UNKNOWN = [84, 78, 76];

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function link(page) { var p = page.split("#"); return p[0].toLowerCase().replace(/_/g, "-") + ".html" + (p[1] ? "#" + p[1] : ""); }
  function plural(n, one, many) { return n.toLocaleString() + " " + (n === 1 ? one : many); }
  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function luma(c) { return (c[0] * 0.3 + c[1] * 0.59 + c[2] * 0.11) / 255; }
  function soften(c) { // game colors, brought into the same candlelight as the rest of the site
    var l = luma(c), lift = l < 0.24 ? (0.24 - l) * 1.5 : 0;
    return [0, 1, 2].map(function (i) {
      var v = c[i] * 0.74 + l * 255 * 0.1 + [176, 146, 104][i] * 0.2;
      return clamp(v + lift * [255, 226, 196][i], 0, 255);
    });
  }

  function realmOf(r) { return r[P.realm] < 0 ? null : D.realms[D.tags[r[P.realm]]]; }
  function groupOf(r) { var c = D.cultures[r[P.people]]; return c ? c[1] : ""; }

  // Each way of coloring the map: which group a territory belongs to, and that group's name, color, and article.
  var HIST = window.OMNI_HISTORY || { realms: {}, eras: [] }, eraMaps = [], eraLabelCache = {};
  (function () {
    var acc = {};
    HIST.eras.forEach(function (e) {
      if (e.inherit) { var next = {}; Object.keys(acc).forEach(function (k) { next[k] = acc[k]; }); acc = next; }
      else { acc = {}; }
      Object.keys(e.map).forEach(function (k) {
        if (e.map[k] === null) delete acc[k];
        else acc[k] = e.map[k];
      });
      eraMaps.push({ year: e.year, title: e.title, map: acc });
    });
  })();
  var pastYear = null;
  function eraFor(y) {
    if (y === null || y >= 1000 || !eraMaps.length) return null;
    var best = eraMaps[0];
    for (var i = 0; i < eraMaps.length; i++) if (eraMaps[i].year <= y) best = eraMaps[i];
    return best;
  }
  function histKey(r) {
    if (r[P.realm] < 0) return "";
    var e = eraFor(pastYear); if (!e) return D.tags[r[P.realm]];
    var rn = D.regions[r[P.region]] || "";
    return e.map[rn] || D.tags[r[P.realm]];
  }
  function labelsForEra(e) {
    if (eraLabelCache[e.year]) return eraLabelCache[e.year];
    var buckets = {};
    D.rows.forEach(function (r) {
      if (r[P.kind] === 1 || r[P.realm] < 0) return;
      var rn = D.regions[r[P.region]] || "";
      var k = e.map[rn] || D.tags[r[P.realm]];
      if (!k) return;
      var b = buckets[k];
      if (!b) b = buckets[k] = { sx: 0, sy: 0, w: 0, minX: 1e9, maxX: -1e9, minY: 1e9, maxY: -1e9, n: 0 };
      var wt = Math.max(1, r[P.px] || 1);
      b.sx += r[P.x] * wt; b.sy += r[P.y] * wt; b.w += wt; b.n++;
      if (r[P.x] < b.minX) b.minX = r[P.x]; if (r[P.x] > b.maxX) b.maxX = r[P.x];
      if (r[P.y] < b.minY) b.minY = r[P.y]; if (r[P.y] > b.maxY) b.maxY = r[P.y];
    });
    var list = [];
    Object.keys(buckets).forEach(function (k) {
      var b = buckets[k];
      var name = HIST.realms[k] ? HIST.realms[k][0] : (D.realms[k] ? D.realms[k][0] : "");
      if (!name) return;
      if (!HIST.realms[k] && D.realms[k] && D.realms[k][7][4]) {
        list.push([k, name, D.realms[k][7]]);
        return;
      }
      var cx = b.sx / b.w, cy = b.sy / b.w;
      var dx = b.maxX - b.minX, dy = b.maxY - b.minY;
      var span = Math.max(40, Math.min(Math.max(dx, dy) * 0.82, 420));
      list.push([k, name, [cx, cy, 0, span, b.w]]);
    });
    list.sort(function (a, b) { return b[2][4] - a[2][4]; });
    eraLabelCache[e.year] = list;
    return list;
  }
  var MODES = {
    realm: { label: "Realms", key: function (r) { var e = eraFor(pastYear); if (e) return histKey(r); return r[P.realm] < 0 ? "" : D.tags[r[P.realm]]; },
      info: function (k) { var e = eraFor(pastYear); if (e && HIST.realms[k]) { var h = HIST.realms[k]; return { name: h[0], color: h[1], page: h[2] }; } var x = D.realms[k]; return x ? { name: x[0], color: x[1], page: x[6] } : { name: k, color: UNKNOWN, page: "" }; } },
    people: { label: "Peoples", key: groupOf, info: function (k) { var g = D.groups[k]; return { name: g[0], color: g[1], page: g[2] }; } },
    faith: { label: "Faiths", key: function (r) { return r[P.faith] < 0 ? "" : String(r[P.faith]); },
      info: function (k) { var f = D.faiths[+k]; return { name: f[0], color: f[1], page: f[2] }; } },
    rule: { label: "Rule", key: function (r) { var x = realmOf(r); return x ? x[2] : ""; }, info: function (k) { return { name: D.govs[k], color: hue(k), page: "" }; } },
    land: { label: "Land", key: function (r) { return r[P.terrain] < 0 ? "" : D.terrain[r[P.terrain]]; },
      info: function (k) { return { name: k, color: TERRAIN[k] || UNKNOWN, page: "", exact: true }; } }
  };
  var govOrder = Object.keys(D.govs).sort();
  function hue(k) { // evenly spread, so neighboring forms of rule are easy to tell apart
    var h = (govOrder.indexOf(k) * 0.618034) % 1, i = Math.floor(h * 6), f = h * 6 - i, v = 205, p = 88, q = v - (v - p) * f, t = p + (v - p) * f;
    return [[v, t, p], [q, v, p], [p, v, t], [p, q, v], [t, p, v], [v, p, q]][i % 6];
  }

  var VERTEX = "attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}";
  var FRAGMENT = [
    "precision highp float;",
    "uniform sampler2D uIds,uCol,uKey,uRel;uniform vec2 uRes,uCen;uniform float uZoom,uDim,uPast,uShock;uniform vec2 uQuake;",
    "const vec2 S=vec2(" + W + ".," + H + ".);",
    "vec2 slot(float id){return vec2((mod(id,128.)+.5)/128.,(floor(id/128.)+.5)/64.);}",
    "float grain(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}",
    "void main(){",
    " vec2 px=vec2(gl_FragCoord.x,uRes.y-gl_FragCoord.y);",
    " vec2 m=uCen+(px-.5*uRes)/uZoom;",
    " float gap=max(1.,.8/uZoom);vec2 base=gap>1.?m:floor(m)+.5;",
    " float id[9];float w[9];vec4 col[9];vec4 key[9];float sum=0.,land=0.;vec3 mean=vec3(0.);",
    " for(int i=0;i<9;i++){",
    "  vec2 o=vec2(mod(float(i),3.)-1.,floor(float(i)/3.)-1.);vec2 c=base+o*gap;",
    "  vec4 t=texture2D(uIds,c/S);id[i]=floor(t.r*255.+.5)*256.+floor(t.g*255.+.5);",
    "  if(c.x<0.||c.y<0.||c.x>S.x||c.y>S.y)id[i]=0.;",
    "  vec2 d=(m-c)/gap;w[i]=exp(-dot(d,d)*1.15);",
    "  vec2 s=slot(id[i]);col[i]=texture2D(uCol,s);key[i]=texture2D(uKey,s);",
    "  sum+=w[i];float l=step(.25,col[i].a);land+=l*w[i];mean+=col[i].rgb*l*w[i];",
    " }",
    " float best=-1.,same=0.,kin=0.;vec4 bc=vec4(0.),bk=vec4(0.);",
    " for(int i=0;i<9;i++){float v=0.,g=0.;for(int j=0;j<9;j++){if(id[j]==id[i])v+=w[j];if(key[j].rg==key[i].rg)g+=w[j];}",
    "  v-=step(col[i].a,.25)*100.;if(v>best||i==0){best=v;same=v;kin=g;bc=col[i];bk=key[i];}}",
    " vec4 rel=texture2D(uRel,m/S);float shade=rel.r,near=rel.b;",
    " float L=land/sum;float on=clamp((L-.5)*max(uZoom,1.)*2.9+.5,0.,1.);if(uZoom<1.)on=smoothstep(.25,.75,L);",
    // the sea: ink-dark deeps, paler shallows, and the ripple lines of an old chart
    " vec3 sea=mix(vec3(.020,.034,.058),vec3(.095,.185,.215),smoothstep(.02,.62,near));",
    " float ring=abs(fract(near*8.)-.5);sea+=vec3(.05,.085,.09)*smoothstep(.055,.0,ring)*smoothstep(.03,.12,near)*(1.-smoothstep(.45,.6,near));",
    " sea+=(grain(floor(m*2.))-.5)*.006;",
    // the land
    " vec3 c=uZoom<.85&&land>0.?mean/land:bc.rgb;",
    " float open=step(bc.a,.75);c=mix(c,vec3(dot(c,vec3(.33)))*.85,open*.35);",
    " c*=.50+1.02*shade;c=mix(c,c*vec3(1.06,.99,.88),.6);",
    " c=mix(c,vec3(.16,.27,.33),rel.g*.55*smoothstep(.5,1.6,uZoom));",
    " float edge=1.-same/max(land,.001),border=1.-kin/sum*(sum/max(land,.001));",
    " float thin=min(.38,.40/uZoom),wide=min(.40,.95/uZoom);",
    " float a1=smoothstep(.5-thin-.10,.5-thin*.3,edge)*smoothstep(.7,2.,uZoom)*.30;",
    " float a2=smoothstep(.5-wide-.10,.5-wide*.35,border)*mix(.55,.92,smoothstep(.5,2.,uZoom))*(1.-uPast);",
    " c=mix(c,vec3(.055,.040,.045),a1);",
    " float lit=step(.5,bk.b);c=mix(c,mix(vec3(.05,.035,.04),vec3(1.,.85,.52),lit*uDim),a2);",
    " c*=mix(1.,mix(.40,1.16,lit),uDim);",
    " c=mix(c,vec3(.04,.03,.035),(1.-smoothstep(.5,.5+.8/max(uZoom,1.),L))*.75);",
    " c+=(grain(floor(m*3.))-.5)*.022;",
    " vec3 o=mix(sea,c,on);",
    // 670 LC
    " float far=distance(m,uQuake);float wave=uShock*1900.;o+=vec3(.95,.42,.85)*exp(-pow((far-wave)/46.,2.))*(1.-uShock)*1.1;o+=vec3(.5,.18,.5)*exp(-far/(60.+wave*.4))*(1.-uShock);",
    " vec2 q=px/uRes-.5;o*=1.-dot(q,q)*.55;",
    " gl_FragColor=vec4(o,1.);}"
  ].join("\n");

  function build(gl, type, src) {
    var s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s));
    return s;
  }

  function LivingMap(box, options) {
    options = options || {};
    var self = this, still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var back = document.createElement("canvas"), front = document.createElement("canvas");
    back.className = "lm-back"; front.className = "lm-front";
    front.tabIndex = 0; front.setAttribute("role", "application");
    front.setAttribute("aria-label", "Map of Omniluxia. Drag to move, scroll to zoom, or use the arrow keys and plus and minus. Press Enter to read the territory at the center.");
    box.appendChild(back); box.appendChild(front);
    var gl = back.getContext("webgl", { antialias: false, alpha: false, preserveDrawingBuffer: false });
    if (!gl) throw new Error("no webgl");
    var ctx = front.getContext("2d"), uni = {}, dpr = 1, vw = 1, vh = 1, ready = 0, queued = false, ids = null;
    var view = { x: 1180, y: 1010, z: 0.5 }, goal = null, mode = "realm", chosen = "", territory = 0, keyIndex = {}, pins = [], route = null, roads = null, past = false, shock = null;
    this.on = {};

    var program = gl.createProgram();
    gl.attachShader(program, build(gl, gl.VERTEX_SHADER, VERTEX)); gl.attachShader(program, build(gl, gl.FRAGMENT_SHADER, FRAGMENT));
    gl.linkProgram(program); gl.useProgram(program);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    gl.enableVertexAttribArray(0); gl.bindAttribLocation(program, 0, "a"); gl.vertexAttribPointer(gl.getAttribLocation(program, "a"), 2, gl.FLOAT, false, 0, 0);
    ["uIds", "uCol", "uKey", "uRel", "uRes", "uCen", "uZoom", "uDim", "uPast", "uShock", "uQuake"].forEach(function (n) { uni[n] = gl.getUniformLocation(program, n); });
    ["uIds", "uCol", "uKey", "uRel"].forEach(function (n, i) { gl.uniform1i(uni[n], i); });

    function texture(unit, filter) {
      var t = gl.createTexture(); gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, t);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, filter); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, filter);
      return t;
    }
    gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL, gl.NONE); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false);
    texture(0, gl.NEAREST); texture(1, gl.NEAREST); texture(2, gl.NEAREST); texture(3, gl.LINEAR);

    function load(url, unit, then) {
      var img = new Image();
      img.onload = function () {
        gl.activeTexture(gl.TEXTURE0 + unit); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, img);
        if (then) then(img);
        if (++ready === 2) { box.classList.add("is-ready"); paint(); if (self.on.ready) self.on.ready(); }
      };
      img.src = url;
    }

    function paint() { // territory colors and group keys for the current mode
      var col = new Uint8Array(128 * 64 * 4), key = new Uint8Array(128 * 64 * 4), M = MODES[mode]; keyIndex = {}; var n = 1, cache = {};
      D.rows.forEach(function (r) {
        var i = r[0] * 4; if (r[P.kind] === 1) return;
        var k = M.key(r), c;
        if (k) { if (!cache[k]) { var info = M.info(k); cache[k] = info.exact ? info.color : soften(info.color); } c = cache[k]; }
        else c = UNKNOWN;
        if (!(k in keyIndex)) keyIndex[k] = n++;
        col[i] = c[0]; col[i + 1] = c[1]; col[i + 2] = c[2]; col[i + 3] = k ? 255 : 128;
        key[i] = keyIndex[k] >> 8; key[i + 1] = keyIndex[k] & 255; key[i + 2] = chosen && k === chosen ? 255 : 0; key[i + 3] = 255;
      });
      gl.activeTexture(gl.TEXTURE1); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 128, 64, 0, gl.RGBA, gl.UNSIGNED_BYTE, col);
      gl.activeTexture(gl.TEXTURE2); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 128, 64, 0, gl.RGBA, gl.UNSIGNED_BYTE, key);
      refresh();
    }

    function size() {
      dpr = Math.min(window.devicePixelRatio || 1, 2); vw = box.clientWidth; vh = box.clientHeight;
      [back, front].forEach(function (c) { c.width = Math.round(vw * dpr); c.height = Math.round(vh * dpr); });
      gl.viewport(0, 0, back.width, back.height); keep(); refresh();
    }
    function least() { return Math.min(vw / W, vh / H) * 0.96; }
    function keep() {
      view.z = clamp(view.z, least(), 9);
      var hx = vw / view.z / 2, hy = vh / view.z / 2;
      view.x = hx * 2 > W * 1.08 ? W / 2 : clamp(view.x, hx - W * 0.04, W * 1.04 - hx);
      view.y = hy * 2 > H * 1.08 ? H / 2 : clamp(view.y, hy - H * 0.06, H * 1.06 - hy);
    }
    function refresh() { if (!queued) { queued = true; requestAnimationFrame(frame); } }

    function frame(now) {
      queued = false; if (ready < 2) return;
      var again = false;
      if (goal) {
        var t = clamp((now - goal.t0) / goal.ms, 0, 1), e = t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
        var hop = Math.sin(Math.PI * t) * goal.hop, z = Math.exp(goal.from.z + (goal.to.z - goal.from.z) * e - hop);
        view.x = goal.from.x + (goal.to.x - goal.from.x) * e; view.y = goal.from.y + (goal.to.y - goal.from.y) * e; view.z = z;
        if (t >= 1) goal = null; else again = true;
        view.z = clamp(view.z, least(), 9);
      }
      var s = 1; if (shock !== null) { s = clamp((now - shock) / 2600, 0, 1); if (s >= 1) shock = null; else again = true; }
      if (route && route.start) { route.at = clamp((now - route.start) / (route.stops.wave ? 3200 : 1500), 0, 1); if (route.at < 1) again = true; else route.start = 0; }
      gl.uniform2f(uni.uRes, back.width, back.height); gl.uniform2f(uni.uCen, view.x, view.y); gl.uniform1f(uni.uZoom, view.z * dpr);
      gl.uniform1f(uni.uDim, chosen ? 1 : 0); gl.uniform1f(uni.uPast, past ? 1 : 0); gl.uniform1f(uni.uShock, s); gl.uniform2f(uni.uQuake, 1269, 781);
      gl.drawArrays(gl.TRIANGLES, 0, 3); drawFront(now);
      if (again || (pins.length && !still)) refresh();
    }

    function toScreen(x, y) { return [(x - view.x) * view.z + vw / 2, (y - view.y) * view.z + vh / 2]; }
    function toMap(x, y) { return [(x - vw / 2) / view.z + view.x, (y - vh / 2) / view.z + view.y]; }

    function drawFront(now) {
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, vw, vh);
      var used = [];
      function free(x, y, w, h) {
        for (var i = 0; i < used.length; i++) { var u = used[i]; if (x < u[0] + u[2] && u[0] < x + w && y < u[1] + u[3] && u[1] < y + h) return false; }
        used.push([x, y, w, h]); return true;
      }
      function mark(r, q, big) {
        ctx.beginPath(); ctx.arc(q[0], q[1], big ? 3.6 : 2.6, 0, 7); ctx.fillStyle = big ? "#ffe9b4" : "#e3b569"; ctx.fill(); ctx.lineWidth = 1.2; ctx.strokeStyle = "rgba(16,11,15,.9)"; ctx.stroke();
      }
      if (roads) drawRoads();
      if (route) drawRoute(used);
      pins.forEach(function (p) { var q = toScreen(p.x, p.y); used.push([q[0] - 9, q[1] - 9, 18, 18]); });
      ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.lineJoin = "round";
      // realm names, stretched along the land they rule (including historical empires in Through the ages)
      if (mode === "realm") {
        var curEra = eraFor(pastYear);
        var labelList = curEra ? labelsForEra(curEra) : Object.keys(D.realms).map(function (t) { return [t, D.realms[t][0], D.realms[t][7]]; }).sort(function (a, b) { return b[2][4] - a[2][4]; });
        labelList.forEach(function (item) {
          var l = item[2]; if (!l[4]) return;
          var q = toScreen(l[0], l[1]); if (q[0] < -200 || q[1] < -80 || q[0] > vw + 200 || q[1] > vh + 80) return;
          var name = item[1].toUpperCase(), room = l[3] * view.z, fs = clamp(room / (name.length * 0.78), 0, 34); if (fs < 8.5 || view.z > 5.2 && room > vw) return;
          ctx.font = "700 " + fs + "px Cinzel, Georgia, serif";
          var wide = ctx.measureText(name).width, slack = clamp((room - wide) / Math.max(1, name.length - 1), 0, fs * 0.55), total = wide + slack * (name.length - 1);
          var ca = Math.abs(Math.cos(l[2])), sa = Math.abs(Math.sin(l[2])), bw = total * ca + fs * sa, bh = total * sa + fs * ca;
          if (!free(q[0] - bw / 2, q[1] - bh / 2, bw, bh)) return;
          var fade = item[0] === chosen || !chosen ? 1 : 0.35;
          ctx.save(); ctx.translate(q[0], q[1]); ctx.rotate(l[2]); ctx.globalAlpha = fade * clamp((fs - 7.5) / 3, 0.4, 0.96);
          ctx.lineWidth = Math.max(2, fs * 0.2); ctx.strokeStyle = "rgba(14,9,14,.62)"; ctx.fillStyle = "#fff2d4";
          var at = -total / 2; ctx.textAlign = "left";
          for (var i = 0; i < name.length; i++) { ctx.strokeText(name[i], at, 0); at += ctx.measureText(name[i]).width + slack; }
          at = -total / 2;
          for (i = 0; i < name.length; i++) { ctx.fillText(name[i], at, 0); at += ctx.measureText(name[i]).width + slack; }
          ctx.restore(); ctx.textAlign = "center";
        });
      }
      // towns and territories, once there is room for them
      if (view.z > 1.5) {
        var a = toMap(-60, -30), b = toMap(vw + 60, vh + 30);
        var seen = D.rows.filter(function (r) { return r[P.name] && r[P.kind] !== 1 && r[P.x] > a[0] && r[P.x] < b[0] && r[P.y] > a[1] && r[P.y] < b[1]; });
        seen.sort(function (m, n) { return (n[0] === territory) - (m[0] === territory) || n[P.rank] - m[P.rank] || n[P.px] - m[P.px]; });
        seen.forEach(function (r) {
          var city = r[P.rank] > 0, here = r[0] === territory; if (!city && !here && view.z < 2.7) return;
          var q = toScreen(r[P.x], r[P.y]); if (city) mark(r, q, r[P.rank] === 2);
          if (view.z < 2.1 && !here) return;
          var fs = here ? 15 : city ? 13 : 11.5; ctx.font = (city || here ? "600 " : "400 ") + fs + "px Spectral, Georgia, serif";
          var w = ctx.measureText(r[P.name]).width, y = q[1] + (city ? 12 : 0);
          if (!here && (!city && w > Math.sqrt(r[P.px]) * view.z * 1.7 || !free(q[0] - w / 2 - 2, y - 7, w + 4, 14))) return;
          ctx.globalAlpha = city || here ? 1 : 0.82; ctx.lineWidth = 3.2; ctx.strokeStyle = "rgba(13,9,13,.78)"; ctx.strokeText(r[P.name], q[0], y);
          ctx.fillStyle = here ? "#ffd98a" : city ? "#fff4dd" : "#e6d8bf"; ctx.fillText(r[P.name], q[0], y); ctx.globalAlpha = 1;
        });
      }
      pins.forEach(function (p) {
        var q = toScreen(p.x, p.y), beat = still ? 0.4 : (now / 1700) % 1, live = p.age < 1;
        ctx.globalAlpha = clamp(1 - p.age / 60, 0.16, 1);
        if (live) { ctx.beginPath(); ctx.arc(q[0], q[1], 7 + beat * 20, 0, 7); ctx.strokeStyle = "rgba(255,206,120," + (1 - beat) * 0.85 + ")"; ctx.lineWidth = 2; ctx.stroke(); }
        ctx.beginPath(); ctx.arc(q[0], q[1], live ? 6 : 3.6, 0, 7); ctx.fillStyle = live ? "#ffdc92" : "#c98f4e"; ctx.fill(); ctx.lineWidth = 1.6; ctx.strokeStyle = "#1a1016"; ctx.stroke();
        if (live) { ctx.font = "600 14px Spectral, Georgia, serif"; ctx.lineWidth = 3.5; ctx.strokeStyle = "rgba(13,9,13,.85)"; ctx.strokeText(p.name, q[0], q[1] - 17); ctx.fillStyle = "#ffe9b8"; ctx.fillText(p.name, q[0], q[1] - 17); }
        ctx.globalAlpha = 1;
      });
    }

    function trace(way, part) { // draws the first part of a road, rounding its corners
      var full = 0, i, at = 0, to; for (i = 1; i < way.length; i++) full += Math.hypot(way[i][0] - way[i - 1][0], way[i][1] - way[i - 1][1]);
      to = full * part; var p = toScreen(way[0][0], way[0][1]), q; ctx.beginPath(); ctx.moveTo(p[0], p[1]);
      for (i = 1; i < way.length; i++) {
        var step = Math.hypot(way[i][0] - way[i - 1][0], way[i][1] - way[i - 1][1]), t = step ? Math.min(1, (to - at) / step) : 1;
        q = toScreen(way[i - 1][0] + (way[i][0] - way[i - 1][0]) * t, way[i - 1][1] + (way[i][1] - way[i - 1][1]) * t); at += step;
        if (at >= to || i === way.length - 1) { ctx.quadraticCurveTo(p[0], p[1], q[0], q[1]); break; }
        ctx.quadraticCurveTo(p[0], p[1], (p[0] + q[0]) / 2, (p[1] + q[1]) / 2); p = q;
      }
    }
    function drawRoads() { // every road at once, for the page that lists them
      ctx.lineJoin = ctx.lineCap = "round";
      roads.forEach(function (road) {
        if (route && route.stops === road) return; var dim = route ? 0.3 : 0.62;
        if (road.wave) { ripple(road[0], road.reach, 0.16 * dim * 2); return; }
        ctx.lineWidth = 1.7; ctx.strokeStyle = "rgba(" + road.tint + "," + dim + ")";
        road.forEach(function (p) { if (p.way) { trace(p.way, 1); ctx.stroke(); } });
      });
      ctx.lineCap = "butt";
    }
    function ripple(from, reach, strength) {
      var c = toScreen(from.x, from.y), r = reach * view.z; if (r < 1) return;
      [[14, 0.25], [6, 0.5], [2, 1]].forEach(function (b) { ctx.beginPath(); ctx.arc(c[0], c[1], r, 0, 7); ctx.lineWidth = b[0]; ctx.strokeStyle = "rgba(214,150,255," + strength * b[1] + ")"; ctx.stroke(); });
    }
    function drawWave(s, step) { // the shock of 670 LC: a front that has reached this stop, and the rings it left behind
      function far(i) { return Math.hypot(s[i].x - s[0].x, s[i].y - s[0].y); }
      for (var i = 1; i < step; i++) ripple(s[0], far(i), 0.3);
      if (!step) return;
      var front = far(step - 1) + (far(step) - far(step - 1)) * route.at, c = toScreen(s[0].x, s[0].y), g = ctx.createRadialGradient(c[0], c[1], 0, c[0], c[1], Math.max(1, front * view.z));
      g.addColorStop(0, "rgba(190,110,235,0)"); g.addColorStop(0.72, "rgba(190,110,235,0.02)"); g.addColorStop(1, "rgba(206,130,250,0.24)");
      ctx.beginPath(); ctx.arc(c[0], c[1], front * view.z, 0, 7); ctx.fillStyle = g; ctx.fill(); ripple(s[0], front, 0.95);
    }
    function drawRoute(used) {
      var s = route.stops, step = route.step;
      if (s.wave) drawWave(s, step); else drawWay(s, step);
      s.forEach(function (p, i) { if (!route.whole) drawStop(p, i, i === step, used); else if (!i || i === s.length - 1) drawStop(p, i, true, used); else drawStop(p, -1, false, used); });
    }
    function drawWay(s, step) {
      ctx.lineJoin = ctx.lineCap = "round";
      for (var i = 1; i < s.length; i++) {
        var part = i < step ? 1 : i === step ? route.at : 0, way = s[i].way;
        if (part < 1) { ctx.setLineDash([2, 7]); ctx.lineWidth = 2; ctx.strokeStyle = "rgba(240,215,165,.36)"; trace(way, 1); ctx.stroke(); ctx.setLineDash([]); }
        if (!part) continue;
        trace(way, part); ctx.lineWidth = 6; ctx.strokeStyle = "rgba(20,12,16,.5)"; ctx.stroke();
        ctx.lineWidth = 2.8; ctx.strokeStyle = i === step ? "#ffcf7d" : "#d9a35c"; ctx.stroke();
      }
      ctx.lineCap = "butt";
    }
    function drawStop(p, i, here, used) {
        var step = route.step, q = toScreen(p.x, p.y); ctx.beginPath(); ctx.arc(q[0], q[1], here ? 7.5 : 4.5, 0, 7);
        ctx.fillStyle = here ? "#ffdf9c" : i < step ? "#cf9a55" : "#5d5049"; ctx.fill(); ctx.lineWidth = 2; ctx.strokeStyle = "#1a1016"; ctx.stroke();
        if (here) {
          ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.font = "700 17px Cinzel, Georgia, serif"; ctx.lineWidth = 4.5; ctx.strokeStyle = "rgba(13,9,13,.85)";
          var w = ctx.measureText(p.name).width, tx = clamp(q[0], w / 2 + 8, Math.max(w / 2 + 8, vw - w / 2 - 8)); // keep the name on the map
          if (used.some(function (u) { return tx - w / 2 < u[0] + u[2] && u[0] < tx + w / 2 && q[1] - 32 < u[1] + u[3] && u[1] < q[1] - 12; })) return;
          ctx.strokeText(p.name, tx, q[1] - 21); ctx.fillStyle = "#ffeabf"; ctx.fillText(p.name, tx, q[1] - 21); used.push([tx - w / 2, q[1] - 32, w, 42]);
        }
    }

    function pick(x, y) { // the territory under a point, forgiving small islands
      if (!ids) return null;
      var m = toMap(x, y), reach = Math.max(0, Math.round(7 / view.z)), best = null, near = 1e9;
      for (var dy = -reach; dy <= reach; dy++) for (var dx = -reach; dx <= reach; dx++) {
        var gx = Math.floor(m[0]) + dx, gy = Math.floor(m[1]) + dy; if (gx < 0 || gy < 0 || gx >= W || gy >= H) continue;
        var r = rowOf[ids[gy * W + gx]], d = dx * dx + dy * dy; if (r && r[P.kind] !== 1 && d < near) { best = r; near = d; }
      }
      return best;
    }

    // --- movement
    var held = {}, moved = 0, last = null, speed = [0, 0];
    function spread() { var k = Object.keys(held); return Math.hypot(held[k[0]][0] - held[k[1]][0], held[k[0]][1] - held[k[1]][1]); }
    function zoomAt(x, y, by) { goal = null; var a = toMap(x, y); view.z = clamp(view.z * by, least(), 9); var b = toMap(x, y); view.x += a[0] - b[0]; view.y += a[1] - b[1]; keep(); refresh(); }
    function spot(e) { var r = front.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; }
    front.addEventListener("pointerdown", function (e) { front.setPointerCapture(e.pointerId); held[e.pointerId] = spot(e); moved = Object.keys(held).length > 1 ? 99 : 0; last = e.timeStamp; speed = [0, 0]; goal = null; });
    front.addEventListener("pointermove", function (e) {
      var q = spot(e);
      if (!held[e.pointerId]) { if (e.pointerType === "mouse" && self.on.hover) self.on.hover(pick(q[0], q[1]), q); return; }
      var k = Object.keys(held), was = held[e.pointerId];
      if (k.length === 1) {
        var dx = q[0] - was[0], dy = q[1] - was[1]; moved += Math.abs(dx) + Math.abs(dy); if (moved > 5) { view.x -= dx / view.z; view.y -= dy / view.z; speed = [dx, dy]; last = e.timeStamp; if (self.on.hover) self.on.hover(null); }
        held[e.pointerId] = q;
      } else if (k.length === 2) {
        var before = spread(); held[e.pointerId] = q; var other = held[k[0] === String(e.pointerId) ? k[1] : k[0]];
        zoomAt((q[0] + other[0]) / 2, (q[1] + other[1]) / 2, spread() / Math.max(before, 1)); view.x -= (q[0] - was[0]) / 2 / view.z; view.y -= (q[1] - was[1]) / 2 / view.z;
      }
      keep(); refresh();
    });
    function release(e) {
      if (!held[e.pointerId]) return; var q = held[e.pointerId]; delete held[e.pointerId];
      if (e.type === "pointerup" && moved <= 5 && self.on.pick) self.on.pick(pick(q[0], q[1]));
      else if (!still && e.timeStamp - last < 40 && Math.hypot(speed[0], speed[1]) > 3) self.fly(view.x - speed[0] * 7 / view.z, view.y - speed[1] * 7 / view.z, view.z, 420, true);
    }
    front.addEventListener("pointerup", release); front.addEventListener("pointercancel", release);
    front.addEventListener("pointerleave", function () { if (self.on.hover) self.on.hover(null); });
    front.addEventListener("wheel", function (e) {
      if (options.quiet && !e.ctrlKey) return; // beside a story, the wheel turns the page
      e.preventDefault(); var q = spot(e); zoomAt(q[0], q[1], Math.exp(-clamp(e.deltaY * (e.deltaMode ? 24 : 1), -240, 240) * 0.0022));
    }, { passive: false });
    front.addEventListener("dblclick", function (e) { var q = spot(e), m = toMap(q[0], q[1]); self.fly(m[0], m[1], view.z * 2.2, 420); });
    front.addEventListener("keydown", function (e) {
      var d = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key];
      if (d) { view.x += d[0] * 70 / view.z; view.y += d[1] * 70 / view.z; keep(); refresh(); }
      else if (e.key === "+" || e.key === "=") zoomAt(vw / 2, vh / 2, 1.35);
      else if (e.key === "-") zoomAt(vw / 2, vh / 2, 1 / 1.35);
      else if (e.key === "Enter" && self.on.pick) self.on.pick(pick(vw / 2, vh / 2));
      else if (e.key === "Escape" && self.on.pick) self.on.pick(null);
      else return;
      e.preventDefault();
    });

    // --- what the pages use
    this.fly = function (x, y, z, ms, flat) {
      z = clamp(z, least(), 9); goal = null;
      if (still) { view.x = x; view.y = y; view.z = z; keep(); refresh(); return; }
      var far = Math.hypot(x - view.x, y - view.y) * Math.min(view.z, z) / Math.max(vw, 300);
      goal = { from: { x: view.x, y: view.y, z: Math.log(view.z) }, to: { x: x, y: y, z: Math.log(z) }, t0: performance.now(), ms: ms || clamp(700 + far * 420, 700, 2300), hop: flat ? 0 : clamp(far * 0.28, 0, 1.15) };
      refresh();
    };
    this.fit = function (list, most, side) {
      var x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
      list.forEach(function (r) { var g = Math.sqrt(r[P.px] || 0) * 0.7; x0 = Math.min(x0, r[P.x] - g); x1 = Math.max(x1, r[P.x] + g); y0 = Math.min(y0, r[P.y] - g); y1 = Math.max(y1, r[P.y] + g); });
      side = side || 0; var z = clamp(Math.min((vw - side) * 0.78 / Math.max(x1 - x0, 8), vh * 0.62 / Math.max(y1 - y0, 8)), least(), most || 4);
      self.fly((x0 + x1) / 2 + side / 2 / z, (y0 + y1) / 2, z);
    };
    this.see = function (points, most) { // bring a road into view
      var xs = points.map(function (p) { return p[0]; }), ys = points.map(function (p) { return p[1]; }), x0 = Math.min.apply(null, xs), x1 = Math.max.apply(null, xs), y0 = Math.min.apply(null, ys), y1 = Math.max.apply(null, ys);
      self.fly((x0 + x1) / 2, (y0 + y1) / 2 - 14, clamp(Math.min(vw * 0.76 / Math.max(x1 - x0, 60), vh * 0.72 / Math.max(y1 - y0, 60)), least(), most));
    };
    this.zoom = function (by) { zoomAt(vw / 2, vh / 2, by); };
    this.home = function () { self.fly(1300, 1010, Math.max(vw / 2500, vh / 2150, least()), 1100); };
    this.setMode = function (m) { mode = m; chosen = ""; paint(); };
    this.mode = function () { return mode; };
    this.choose = function (key, id) { chosen = key || ""; territory = id || 0; paint(); };
    this.setPins = function (list) { pins = list; refresh(); };
    this.setPast = function (on) { past = on; if (!on) { pastYear = null; paint(); } else refresh(); };
    this.setPastYear = function (y) { pastYear = y; paint(); };
    this.quake = function () { if (!still) { shock = performance.now(); refresh(); } };
    this.setRoute = function (stops, step) { var fresh = !route || route.stops !== stops || step === route.step + 1; route = { stops: stops, step: step, at: fresh && step > 0 && !still ? 0 : 1, start: fresh && step > 0 && !still ? performance.now() + 250 : 0 }; refresh(); };
    this.setRoads = function (list) { roads = list; refresh(); };
    this.showRoad = function (road) { route = road ? { stops: road, step: road.length - 1, at: 1, start: 0, whole: true } : null; refresh(); };
    this.width = function () { return vw; };

    size(); view.z = Math.max(vw / 2500, vh / 2150, least()); view.x = 1300; keep();
    new ResizeObserver(size).observe(box);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(refresh);
    load(D.ids, 0, function (img) {
      var c = document.createElement("canvas"); c.width = W; c.height = H; var x = c.getContext("2d", { willReadFrequently: true }); x.drawImage(img, 0, 0);
      ids = new Uint16Array(W * H);
      for (var y = 0; y < H; y += 256) { var d = x.getImageData(0, y, W, 256).data; for (var i = 0, o = y * W; i < d.length; i += 4) ids[o++] = d[i] << 8 | d[i + 1]; }
    });
    load(window.OMNI_RELIEF, 3);
  }

  // ------------------------------------------------------------------ World-Map.md
  function atlasPage(root) {
    root.innerHTML = '<div class="lm-box"></div>' +
      '<div class="lm-top"><div class="lm-modes" role="group" aria-label="Color the map by">' + Object.keys(MODES).map(function (m) { return '<button type="button" data-mode="' + m + '" aria-pressed="' + (m === "realm") + '">' + MODES[m].label + "</button>"; }).join("") + "</div>" +
      '<div class="lm-find"><label class="sr-only" for="lm-q">Find a place</label><input id="lm-q" type="search" placeholder="Find a place, realm, or people…" autocomplete="off"><ul hidden></ul></div></div>' +
      '<div class="lm-zoom"><button type="button" data-z="1.6" aria-label="Zoom in">+</button><button type="button" data-z="0.625" aria-label="Zoom out">−</button><button type="button" data-z="0" aria-label="See the whole world">◎</button></div>' +
      '<aside class="lm-card" hidden aria-live="polite"></aside><div class="lm-tip" hidden></div>' +
      '<div class="lm-time"><button type="button" class="lm-age" aria-pressed="false">Through the ages</button><div class="lm-years" hidden><button type="button" class="lm-play" aria-label="Play the chronicle">▶</button><input type="range" min="1" max="1000" value="1" aria-label="Year"><output></output></div><div class="lm-eras" hidden>' +
      [[1,"1 LC"],[60,"60 Zanis"],[353,"353"],[669,"669 Peak"],[690,"690 Split"],[795,"795 Balthazar"],[902,"902 Open Harbors"],[1000,"1000 LC"]].map(function (p) { return '<button type="button" class="lm-era-btn" data-era="' + p[0] + '">' + p[1] + "</button>"; }).join("") +
      '</div><div class="lm-event" hidden aria-live="polite"></div></div>';
    var map; try { map = new LivingMap(root.querySelector(".lm-box")); } catch (e) { return false; }
    var card = root.querySelector(".lm-card"), tip = root.querySelector(".lm-tip"), find = root.querySelector("#lm-q"), list = root.querySelector(".lm-find ul");
    var narrow = function () { return map.width() < 720; };

    function rowsFor(mode, key) { var M = MODES[mode]; return D.rows.filter(function (r) { return r[P.kind] !== 1 && M.key(r) === key; }); }
    function swatch(c) { return '<i class="lm-dot" style="background:rgb(' + c.map(Math.round).join(",") + ')"></i>'; }
    function named(info) { return info.page ? '<a href="' + link(info.page) + '">' + esc(info.name) + "</a>" : esc(info.name); }
    function open(html) { card.innerHTML = '<button type="button" class="lm-close" aria-label="Close">×</button>' + html; card.hidden = false; card.scrollTop = 0; root.classList.add("has-card"); }
    function shut() { card.hidden = true; root.classList.remove("has-card"); map.choose(""); note(""); }
    function note(h) { try { history.replaceState(null, "", h ? "#" + h : location.pathname + location.search); } catch (e) { /* a preview without history */ } }

    function showTerritory(r, travel) {
      var x = realmOf(r), M = MODES[map.mode()], key = M.key(r), dl = [];
      map.choose(key, r[0]); note("place=" + r[0]);
      function line(t, v) { if (v) dl.push("<dt>" + t + "</dt><dd>" + v + "</dd>"); }
      if (eraFor(pastYear) && key && HIST.realms[key]) line("Historical realm (" + pastYear + " LC)", named({ name: HIST.realms[key][0], page: HIST.realms[key][2] }));
      else if (x) line("Realm", '<button type="button" class="lm-link" data-realm="' + D.tags[r[P.realm]] + '">' + esc(x[0]) + "</button>");
      if (r[P.people] >= 0) { var c = D.cultures[r[P.people]], g = D.groups[c[1]]; line("People", g ? named({ name: c[0], page: g[2] }) : esc(c[0])); }
      if (r[P.faith] >= 0) line("Faith", named({ name: D.faiths[r[P.faith]][0], page: D.faiths[r[P.faith]][2] }));
      if (r[P.terrain] >= 0) line("Land", esc(D.terrain[r[P.terrain]]));
      if (r[P.good] >= 0) line("Trade", esc(D.goods[r[P.good]]));
      var marks = [x && x[5] === r[0] ? "Seat of the realm" : "", ["", "City", "Metropolis"][r[P.rank]], r[P.holy] ? "Holy site" : ""].filter(Boolean).join(" · ");
      var told = D.events.filter(function (e) { return e[1].indexOf(r[0]) >= 0; });
      open('<p class="lm-where">' + esc([D.areas[r[P.area]], D.regions[r[P.region]]].filter(Boolean).join(" · ")) + "</p><h3>" + esc(r[P.name] || "Untamed country") + "</h3>" +
        (marks ? '<p class="lm-marks">' + marks + "</p>" : "") + (r[P.kind] === 2 ? '<p>This shore belongs to <a href="new-world.html">the New World</a>. The cartographers of Luxterra have drawn its outline and very little else.</p>' : r[P.kind] === 3 ? "<p>No crown claims this ground, and few roads cross it.</p>" : "") +
        (dl.length ? "<dl>" + dl.join("") + "</dl>" : "") + (x && x[6] ? '<p><a class="lm-read" href="' + link(x[6]) + '">Read about ' + esc(x[0]) + "</a></p>" : "") +
        (told.length ? '<h4>In the chronicle</h4><ul class="lm-told">' + told.map(function (e) { return '<li><button type="button" class="lm-link" data-year="' + e[0] + '">' + e[0] + " LC</button> " + esc(e[2]) + "</li>"; }).join("") + "</ul>" : ""));
      if (travel) map.fit([r], 4.2, narrow() ? 0 : 340);
    }
    function showGroup(mode, key) {
      if (map.mode() !== mode) setMode(mode);
      var info = MODES[mode].info(key), rows = rowsFor(mode, key); map.choose(key); if (mode === "realm") note("realm=" + key);
      var extra = "";
      if (mode === "realm" && D.realms[key]) { var x = D.realms[key], seat = rowOf[x[5]], c = D.groups[seat || rows[0] ? groupOf(seat || rows[0]) : ""];
        extra = "<dl><dt>Government</dt><dd>" + esc(D.govs[x[2]]) + "</dd>" + (seat ? "<dt>Seat</dt><dd>" + '<button type="button" class="lm-link" data-place="' + seat[0] + '">' + esc(seat[P.name]) + "</button></dd>" : "") + (c ? "<dt>People of the seat</dt><dd>" + named({ name: c[0], page: c[2] }) + "</dd>" : "") + "</dl>"; }
      var cities = rows.filter(function (r) { return r[P.rank]; }).length;
      open('<p class="lm-where">' + { realm: "Realm", people: "People", faith: "Faith", rule: "Form of rule", land: "Land" }[mode] + "</p><h3>" + swatch(info.exact ? info.color : soften(info.color)) + esc(info.name) + '</h3><p class="lm-marks">' + plural(rows.length, "territory", "territories") + (cities ? " · " + plural(cities, "city", "cities") : "") + "</p>" + extra + (info.page ? '<p><a class="lm-read" href="' + link(info.page) + '">Read about ' + esc(info.name) + "</a></p>" : ""));
      if (rows.length) map.fit(rows, 3.4, narrow() ? 0 : 340);
    }
    function legend(mode) {
      var count = {}; D.rows.forEach(function (r) { var k = r[P.kind] === 1 ? "" : MODES[mode].key(r); if (k) count[k] = (count[k] || 0) + 1; });
      var keys = Object.keys(count).sort(function (a, b) { return count[b] - count[a]; });
      open('<p class="lm-where">' + keys.length + " on the map</p><h3>" + MODES[mode].label + '</h3><ul class="lm-legend">' + keys.map(function (k) { var i = MODES[mode].info(k); return '<li><button type="button" data-key="' + esc(k) + '">' + swatch(i.exact ? i.color : soften(i.color)) + "<span>" + esc(i.name) + "</span><em>" + count[k] + "</em></button></li>"; }).join("") + "</ul>");
    }
    function setMode(m) {
      map.setMode(m); root.querySelectorAll("[data-mode]").forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-mode") === m)); });
    }

    map.on.pick = function (r) { if (!r) shut(); else showTerritory(r); };
    map.on.hover = function (r, q) {
      if (!r) { tip.hidden = true; return; }
      var k = MODES[map.mode()].key(r), i = k ? MODES[map.mode()].info(k) : null;
      tip.innerHTML = "<strong>" + esc(r[P.name] || (r[P.kind] === 2 ? "The New World" : "Untamed country")) + "</strong>" + (i ? "<span>" + esc(i.name) + "</span>" : ""); tip.hidden = false;
      tip.style.transform = "translate(" + clamp(q[0] + 16, 0, map.width() - 210) + "px," + (q[1] + 18) + "px)";
    };
    root.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return;
      if (b.dataset.mode) { stopPast(); setMode(b.dataset.mode); if (b.dataset.mode === "realm") shut(); else legend(b.dataset.mode); }
      else if (b.dataset.z) { if (+b.dataset.z) map.zoom(+b.dataset.z); else map.home(); }
      else if (b.classList.contains("lm-event-toggle")) { var c = told.classList.toggle("is-compact"); b.textContent = c ? "Show" : "Hide"; }
      else if (b.classList.contains("lm-close")) shut();
      else if (b.dataset.realm) showGroup("realm", b.dataset.realm);
      else if (b.dataset.place) showTerritory(rowOf[+b.dataset.place], true);
      else if (b.dataset.key) showGroup(map.mode(), b.dataset.key);
      else if (b.dataset.era) { halt(); setYear(+b.dataset.era, false); }
      else if (b.dataset.year) { startPast(); setYear(+b.dataset.year, true); }
    });

    // finding places
    var plain = function (s) { return s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/['’`-]/g, "").toLowerCase(); };
    var index = [];
    Object.keys(D.realms).forEach(function (t) { index.push([plain(D.realms[t][0]), D.realms[t][0], "Realm", function () { showGroup("realm", t); }, 3]); });
    Object.keys(D.groups).forEach(function (g) { index.push([plain(D.groups[g][0]), D.groups[g][0], "People", function () { showGroup("people", g); }, 2]); });
    D.faiths.forEach(function (f, i) { index.push([plain(f[0]), f[0], "Faith", function () { showGroup("faith", String(i)); }, 2]); });
    D.rows.forEach(function (r) { if (r[P.name] && r[P.kind] !== 1) index.push([plain(r[P.name]), r[P.name], (realmOf(r) || ["Territory"])[0], function () { showTerritory(r, true); }, r[P.rank]]); });
    function search() {
      var q = plain(find.value.trim()); if (q.length < 2) { list.hidden = true; return []; }
      var hits = index.filter(function (i) { return i[0].indexOf(q) >= 0; }).sort(function (a, b) { return (b[0] === q) - (a[0] === q) || (b[0].indexOf(q) === 0) - (a[0].indexOf(q) === 0) || b[4] - a[4]; }).slice(0, 8);
      list.innerHTML = hits.length ? hits.map(function (h, i) { return '<li><button type="button" data-hit="' + i + '">' + esc(h[1]) + "<em>" + esc(h[2]) + "</em></button></li>"; }).join("") : "<li><p>No chart records that name.</p></li>";
      list.hidden = false; list.hits = hits; return hits;
    }
    find.addEventListener("input", search);
    find.addEventListener("keydown", function (e) { if (e.key === "Enter") { var h = search(); if (h[0]) { stopPast(); h[0][3](); list.hidden = true; find.blur(); } e.preventDefault(); } if (e.key === "Escape") list.hidden = true; });
    list.addEventListener("click", function (e) { var b = e.target.closest("[data-hit]"); if (b) { stopPast(); list.hits[+b.dataset.hit][3](); list.hidden = true; } e.stopPropagation(); });
    document.addEventListener("click", function (e) { if (!e.target.closest(".lm-find")) list.hidden = true; });

    // the ages
    var age = root.querySelector(".lm-age"), years = root.querySelector(".lm-years"), erasBar = root.querySelector(".lm-eras"), range = years.querySelector("input"), out = years.querySelector("output"), told = root.querySelector(".lm-event"), play = root.querySelector(".lm-play"), timer = 0, shown = -1;
    function startPast() { if (!years.hidden) return; shut(); setMode("realm"); map.setPast(true); years.hidden = erasBar.hidden = told.hidden = false; age.setAttribute("aria-pressed", "true"); root.classList.add("in-past"); }
    function stopPast() { if (years.hidden) return; halt(); map.setPast(false); map.setPins([]); years.hidden = erasBar.hidden = told.hidden = true; age.setAttribute("aria-pressed", "false"); root.classList.remove("in-past"); shown = -1; setMode("realm"); note(""); }
    function halt() { clearTimeout(timer); timer = 0; play.textContent = "▶"; play.setAttribute("aria-label", "Play the chronicle"); }
    function setYear(y, travel) {
      range.value = y; out.textContent = y + " LC"; map.setPastYear(y); var era = eraFor(y); var i = -1; D.events.forEach(function (e, n) { if (e[0] <= y) i = n; }); if (i < 0) i = 0;
      while (i > 0 && D.events[i - 1][0] === D.events[i][0]) i--;
      var when = D.events[i][0], now = D.events.filter(function (e) { return e[0] === when; }), pins = [], first = [];
      D.events.forEach(function (e) { if (e[0] <= y && y - e[0] < 60 || e[0] === when) e[1].forEach(function (p) { var r = rowOf[p]; pins.push({ x: r[P.x], y: r[P.y], name: r[P.name], age: e[0] === when ? 0 : y - e[0] + 1 }); if (e[0] === when) first.push(r); }); });
      pins.sort(function (a, b) { return b.age - a.age; }); map.setPins(pins);
      if (shown !== when) {
        shown = when;
        var collapsed = told.classList.contains("is-compact");
        told.innerHTML = '<div class="lm-event-head"><p class="lm-when">' + when + ' LC</p><button type="button" class="lm-event-toggle" aria-label="Toggle chronicle panel">' + (collapsed ? "Show" : "Hide") + '</button></div><div class="lm-event-body">' + now.map(function (e) { return "<p>" + esc(e[2]) + "</p>"; }).join("") + '<p class="lm-from"><a href="' + link(now[0][3]) + '">' + esc(now[0][3].replace(/-/g, " ")) + "</a>" + (first.length ? "" : " · The chronicle names no place the cartographers can mark.") + (when < 670 ? " · Before 670 LC, Morrigon and Luxterra were one land." : "") + "</p></div>"; told.scrollTop = 0;
        if (when === 670) map.quake();
        if (travel && first.length) map.fit(first, 1.7); note("year=" + when);
      }
    }
    function next() { var i = 0; while (i < D.events.length && D.events[i][0] <= +range.value) i++; if (i >= D.events.length) { halt(); return; } setYear(D.events[i][0], true); timer = setTimeout(next, clamp(D.events[i][2].length * 32, 2800, 8500)); }
    age.addEventListener("click", function (e) { e.stopPropagation(); if (years.hidden) { startPast(); setYear(1, true); } else stopPast(); });
    range.addEventListener("input", function () { halt(); setYear(+range.value, false); });
    range.addEventListener("change", function () { setYear(+range.value, false); });
    play.addEventListener("click", function (e) { e.stopPropagation(); if (timer) { halt(); return; } if (+range.value >= 999) setYear(1, true); play.textContent = "❚❚"; play.setAttribute("aria-label", "Pause"); next(); });

    function arrive() {
      var m = /^#(realm|place|year)=([\w-]+)/.exec(location.hash); if (!m) return;
      if (m[1] === "realm" && D.realms[m[2]]) { stopPast(); showGroup("realm", m[2]); }
      else if (m[1] === "place" && rowOf[+m[2]]) { stopPast(); showTerritory(rowOf[+m[2]], true); }
      else if (m[1] === "year") { startPast(); setYear(clamp(+m[2] || 1, 1, 999), true); }
    }
    map.on.ready = arrive; window.addEventListener("hashchange", arrive);
    return true;
  }

  // ------------------------------------------------------------------ Journeys*.md
  function addStop(stops, r, by, name) { // by: how the traveler came, from data-by; the courses come from tools/generate_journey_routes.py
    var from = stops[stops.length - 1], here = [r[P.x], r[P.y]], way = null;
    if (from && by === "wave") { stops.wave = true; stops.reach = Math.hypot(here[0] - stops[0].x, here[1] - stops[0].y); }
    else if (from) way = (window.OMNI_ROUTES || {})[from.row[0] + "-" + r[0] + "-" + by] || (from.row === r ? [here, here] : [[from.x, from.y], [(from.x + here[0]) / 2 - (here[1] - from.y) * 0.14, (from.y + here[1]) / 2 + (here[0] - from.x) * 0.14], here]);
    stops.push({ x: here[0], y: here[1], name: name || r[P.name], row: r, way: way });
  }

  // The list of every road. Whichever one is pointed at, or read, lights up.
  function roadsPage(root) {
    var prose = root.closest(".prose"), items = Array.prototype.slice.call(prose.querySelectorAll(".roads li")); if (!items.length || !window.OMNI_ROADS) return false;
    root.innerHTML = '<div class="lm-box"></div>'; var map; try { map = new LivingMap(root.querySelector(".lm-box"), { quiet: true }); } catch (e) { return false; }
    prose.classList.add("has-journey", "has-roads");
    var tints = ["255,214,138", "214,170,255", "255,160,120", "150,214,190"], eras = Array.prototype.slice.call(prose.querySelectorAll(".roads"));
    items = items.map(function (li) {
      var list = [], link = li.querySelector("a"); (window.OMNI_ROADS[link.hash.slice(1)] || []).forEach(function (s) { if (rowOf[s[0]]) addStop(list, rowOf[s[0]], s[1], s[2]); });
      list.tint = tints[eras.indexOf(li.closest(".roads")) % 4]; li.style.setProperty("--tint", "rgb(" + list.tint + ")"); return { li: li, road: list, link: link };
    }).filter(function (x) { return x.road.length; });
    var at = null, held = false;
    function overview() { map.see(items.reduce(function (all, x) { return all.concat(x.road.wave ? [] : x.road.map(function (p) { return [p.x, p.y]; })); }, []), 1); }
    function light(x) {
      if (x === at) return; if (at) at.li.classList.remove("is-here"); at = x; if (x) x.li.classList.add("is-here"); map.showRoad(x && x.road);
      if (!x) { overview(); return; }
      var r = x.road, c = r[0], pts = r.reduce(function (all, p) { return all.concat(p.way || [[p.x, p.y]]); }, r.wave ? [[c.x - 330, c.y - 330], [c.x + 330, c.y + 330]] : []); map.see(pts, 1.7);
    }
    items.forEach(function (x) {
      x.li.addEventListener("pointerenter", function (e) { if (e.pointerType === "mouse") { held = true; light(x); } });
      x.li.addEventListener("pointerleave", function () { held = false; });
      x.link.addEventListener("focus", function () { light(x); });
    });
    function settle() {
      if (held) return; var line = window.innerHeight * (window.innerWidth < 1080 ? 0.66 : 0.5), best = null;
      items.forEach(function (x) { if (x.li.getBoundingClientRect().top < line) best = x; }); light(best);
    }
    map.setMode("land"); map.setRoads(items.map(function (x) { return x.road; })); map.on.ready = function () { overview(); settle(); }; window.addEventListener("scroll", settle, { passive: true });
    return true;
  }

  function journeyPage(root) {
    var prose = root.closest(".prose"), marks = Array.prototype.slice.call(prose.querySelectorAll("[data-stop]")); if (!marks.length) return false;
    root.innerHTML = '<div class="lm-box"></div>'; var map; try { map = new LivingMap(root.querySelector(".lm-box"), { quiet: true }); } catch (e) { return false; }
    prose.classList.add("has-journey");
    var trips = [], where = [], heading = null;
    Array.prototype.forEach.call(prose.querySelectorAll("h2, [data-stop]"), function (el) {
      if (el.tagName === "H2") { heading = { stops: [] }; return; }
      if (!heading) return; if (!heading.stops.length) trips.push(heading);
      var r = rowOf[+el.getAttribute("data-stop")]; if (!r) return;
      addStop(heading.stops, r, el.getAttribute("data-by") || "", el.getAttribute("data-name")); where.push([el.closest("p"), heading, heading.stops.length - 1]);
    });
    var at = null;
    function settle() {
      var line = window.innerHeight * (window.innerWidth < 1080 ? 0.72 : 0.5), best = where[0];
      where.forEach(function (w) { if (w[0].getBoundingClientRect().top < line) best = w; });
      if (best === at) return; var fresh = !at || at[1] !== best[1]; if (at) at[0].classList.remove("is-here"); at = best; at[0].classList.add("is-here");
      var s = best[1].stops, i = best[2]; map.setRoute(s, i);
      if (s.wave) { // stay on the center, and draw back as the shock travels
        var c = s[0], reach = i ? Math.hypot(s[i].x - c.x, s[i].y - c.y) * 1.12 : 230; if (!i) map.quake();
        map.see(i > 3 ? [[c.x, c.y], [s[i].x, s[i].y]] : [[c.x - reach, c.y - reach], [c.x + reach, c.y + reach]], 2); return;
      }
      var seen = i ? [s[i]] : s; // the whole road at first, then one leg of it at a time
      map.see(seen.reduce(function (all, x) { return all.concat(x.way || [[x.x, x.y]]); }, []), i ? 2.6 : 2.4);
    }
    map.setMode("land"); map.on.ready = settle; window.addEventListener("scroll", settle, { passive: true }); window.addEventListener("resize", settle);
    return true;
  }

  function begin() {
    document.querySelectorAll("[data-omni-app]").forEach(function (root) {
      var kind = root.getAttribute("data-omni-app"), before = root.innerHTML, fine = false;
      var page = { map: atlasPage, journey: journeyPage, roads: roadsPage }[kind]; if (!page) return;
      try { fine = page(root); } catch (e) { if (window.console) console.error(e); }
      if (fine) { root.classList.add("is-live"); document.documentElement.classList.add("has-" + kind); } else root.innerHTML = before;
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", begin); else begin();
})();
