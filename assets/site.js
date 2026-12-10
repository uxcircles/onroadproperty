/* On Road Property concept: menu, hero map, listings filter, checks list, WhatsApp forms. */
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const zh = document.documentElement.lang.startsWith('zh');
  const base = (document.querySelector('link[rel=stylesheet]').getAttribute('href') || '').replace(/assets\/site\.css.*$/, '');

  // menu
  const btn = $('.menu-btn'), menu = $('#menu');
  if (btn && menu) {
    btn.addEventListener('click', () => {
      const open = btn.getAttribute('aria-expanded') !== 'true';
      btn.setAttribute('aria-expanded', open);
      menu.hidden = !open;
      document.body.classList.toggle('menu-open', open);
    });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !menu.hidden) { btn.click(); btn.focus(); } });
  }

  // listings filter
  $$('.filter button').forEach((b) => b.addEventListener('click', () => {
    $$('.filter button').forEach((x) => x.setAttribute('aria-pressed', x === b));
    const f = b.dataset.f;
    $$('#homes-list .home').forEach((li) => { li.hidden = f !== 'all' && li.dataset.sold !== f; });
  }));

  // checks list (kept in localStorage)
  const boxes = $$('[data-check]');
  if (boxes.length) {
    const KEY = 'orp-checks';
    let saved = {};
    try { saved = JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) { /* private mode */ }
    const sync = () => {
      const n = boxes.filter((b) => b.checked).length;
      $('#check-n').textContent = n;
      $('#check-bar').style.width = (100 * n / boxes.length) + '%';
      try { localStorage.setItem(KEY, JSON.stringify(Object.fromEntries(boxes.map((b) => [b.dataset.check, b.checked])))); } catch (e) { /* ignore */ }
    };
    boxes.forEach((b) => { b.checked = !!saved[b.dataset.check]; b.addEventListener('change', sync); });
    $('#check-reset').addEventListener('click', () => { boxes.forEach((b) => { b.checked = false; }); sync(); });
    sync();
  }

  // forms -> WhatsApp
  $$('[data-wa-form]').forEach((form) => form.addEventListener('submit', (e) => {
    e.preventDefault();
    const err = $('.f-err', form);
    const name = form.elements.name.value.trim();
    if (!name) { err.hidden = false; form.elements.name.focus(); return; }
    err.hidden = true;
    const lines = [
      (zh ? '你好，我是' + name + '。' : 'Hello, I am ' + name + '.'),
      (zh ? '查詢：' : 'About: ') + form.elements.topic.value,
      form.elements.where.value.trim() && ((zh ? '地區：' : 'Area: ') + form.elements.where.value.trim()),
      (zh ? '身在：' : 'Based in: ') + form.elements.from.value,
      form.elements.msg.value.trim(),
    ].filter(Boolean);
    window.open('https://wa.me/447391212922?text=' + encodeURIComponent(lines.join('\n')), '_blank', 'noopener');
  }));

  // hero map
  const box = $('[data-hero-map]');
  if (!box) return;
  const data = JSON.parse($('#map-data').textContent);
  const card = $('#hero-card');
  const show = (h) => {
    if (!card) return;
    const img = card.querySelector('img');
    if (h.img) { img.src = h.img; img.hidden = false; } else img.hidden = true;
    card.querySelector('figcaption').innerHTML = `<strong>${h.oc} · ${h.price}</strong><span>${h.place}</span><span>${h.what}</span><span class="st ${h.sold ? 'st-sold' : 'st-sale'}">${h.sold ? data.soldLabel : data.saleLabel}</span>`;
  };
  const load = (src, cb) => { const s = document.createElement('script'); s.src = src; s.onload = cb; document.head.appendChild(s); };
  const css = document.createElement('link'); css.rel = 'stylesheet'; css.href = base + 'assets/vendor/maplibre/maplibre-gl.css'; document.head.appendChild(css);
  load(base + 'assets/vendor/maplibre/maplibre-gl.js', () => load(base + 'assets/map.js', () => {
    if (!window.orpMap) return;
    window.orpMap(box, data, show);
  }));
})();
