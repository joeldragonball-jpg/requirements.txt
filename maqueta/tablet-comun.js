// Piezas comunes de las dos maquetas: formato español, cambios por plazo y gráfico de cierres que se lee con el dedo.
const DAT = JSON.parse(document.getElementById('datos').textContent), F = DAT.filas;
const $ = i => document.getElementById(i);
const el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x != null) e.textContent = x; return e; };
const num = (x, d) => x.toLocaleString('es-ES', {minimumFractionDigits: d, maximumFractionDigits: d, useGrouping: 'always'});
const dec = v => Math.abs(v) >= 1000 ? 0 : Math.abs(v) >= 10 ? 2 : Math.abs(v) >= 1 ? 3 : 4;
const val = v => num(v, dec(v));
const pct = x => x == null ? 'sin dato' : (x > 0 ? '+' : x < 0 ? '−' : '') + num(Math.abs(x), 2) + ' %';
const tri = x => x == null ? '' : x > 0 ? '▲' : x < 0 ? '▼' : '=';
const cls = x => x == null || x === 0 ? 'cero' : x > 0 ? 'sube' : 'baja';
const MES = ['ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'sep', 'oct', 'nov', 'dic'];
const fecha = f => +f.slice(8) + ' ' + MES[+f.slice(5, 7) - 1];
const fechaL = f => fecha(f) + ' ' + f.slice(0, 4);
const PLAZOS = [['1 mes', 30], ['3 meses', 91], ['6 meses', 182], ['1 año', 366]];
const tramo = (r, dias) => { const x = new Date(r.d.at(-1)[0] + 'T00:00:00Z'); x.setUTCDate(x.getUTCDate() - dias); const l = x.toISOString().slice(0, 10); return r.d.filter(p => p[0] >= l); };
const cambio = (r, dias) => { if (!r.d.length) return null; const t = tramo(r, dias); return (t.at(-1)[1] / t[0][1] - 1) * 100; };

// Gráfico de cierres: ocupa la caja que se le da, un solo eje, y al arrastrar el dedo dice fecha y valor
function grafico(caja, r, dias) {
  caja.textContent = '';
  if (!r.d.length) { caja.append(el('p', 'sin', 'Sin histórico de este valor en el repositorio: solo está el último dato, del ' + fechaL(r.f) + '.')); return; }
  const t = tramo(r, dias), W = caja.clientWidth, H = caja.clientHeight, L = 4, R = 74, T = 14, B = 26, NS = 'http://www.w3.org/2000/svg';
  const ys = t.map(p => p[1]); let lo = Math.min(...ys), hi = Math.max(...ys); const m = (hi - lo) * .06 || 1; lo -= m; hi += m;
  const X = i => L + i / (t.length - 1) * (W - L - R), Y = v => T + (hi - v) / (hi - lo) * (H - T - B);
  const s = document.createElementNS(NS, 'svg'); s.setAttribute('viewBox', `0 0 ${W} ${H}`); s.setAttribute('width', W); s.setAttribute('height', H);
  s.setAttribute('role', 'img'); s.setAttribute('aria-label', `${r.n}: cierres del ${fechaL(t[0][0])} al ${fechaL(t.at(-1)[0])}, mínimo ${val(Math.min(...ys))} y máximo ${val(Math.max(...ys))} ${r.u}`);
  const g = (n, a, x) => { const e = document.createElementNS(NS, n); for (const k in a) e.setAttribute(k, a[k]); if (x != null) e.textContent = x; s.append(e); return e; };
  for (let i = 0; i < 5; i++) { const v = lo + (hi - lo) * (i + .5) / 5; g('line', {x1: L, x2: W - R, y1: Y(v), y2: Y(v), class: 'rej'}); g('text', {x: W - R + 8, y: Y(v) + 4, class: 'eje'}, val(v)); }
  for (let i = 0; i < 5; i++) { const k = Math.round((t.length - 1) * i / 4); g('text', {x: X(k), y: H - 6, class: 'eje', 'text-anchor': i === 0 ? 'start' : i === 4 ? 'end' : 'middle'}, fecha(t[k][0])); }
  const c = cls(t.at(-1)[1] - t[0][1]), pts = t.map((p, i) => X(i).toFixed(1) + ',' + Y(p[1]).toFixed(1)).join(' ');
  g('polygon', {points: `${X(0)},${H - B} ${pts} ${X(t.length - 1)},${H - B}`, class: 'area ' + c});
  g('polyline', {points: pts, class: 'linea ' + c});
  const cv = g('line', {y1: T, y2: H - B, class: 'cruz'}), pt = g('circle', {r: 5, class: 'punto ' + c});
  const et = el('div', 'etq'); caja.append(s, et);
  const pon = i => { const [f, v] = t[i], x = X(i); cv.setAttribute('x1', x); cv.setAttribute('x2', x); pt.setAttribute('cx', x); pt.setAttribute('cy', Y(v));
    et.textContent = ''; et.append(el('b', null, val(v)), document.createTextNode(' ' + r.u), el('br'), el('span', null, fechaL(f)));
    et.style.left = Math.max(0, Math.min(W - R - et.offsetWidth, x - et.offsetWidth / 2)) + 'px'; };
  pon(t.length - 1); et.classList.add('quieta');
  const mover = e => { et.classList.remove('quieta'); const x = e.clientX - s.getBoundingClientRect().left; pon(Math.max(0, Math.min(t.length - 1, Math.round((x - L) / (W - L - R) * (t.length - 1))))); };
  s.addEventListener('pointerdown', mover); s.addEventListener('pointermove', mover);
}
