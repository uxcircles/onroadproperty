/* On Road Property hero map: MapLibre + OpenFreeMap vector tiles in the site's palette.
   Every home from the official buyer page is a roundel; sold homes are brown. */
(() => {
  const C = {
    land: '#f4ece1',
    urban: '#ece1d2',
    building: '#e4d6c4',
    park: '#e3e6cf',
    water: '#c9d9de',
    road: '#ffffff',
    roadCase: '#e0d3c2',
    major: '#fff7ee',
    majorCase: '#d7b99a',
    motorway: '#f7d9c4',
    motorwayCase: '#d79b7b',
    rail: '#b4a08c',
    label: '#2e2620',
    labelSoft: '#6a5d52',
    halo: '#f4ece1',
  };
  const name = ['coalesce', ['get', 'name:en'], ['get', 'name_en'], ['get', 'name']];
  const w = (a, b, c) => ['interpolate', ['exponential', 1.5], ['zoom'], 8, a, 12, b, 16, c];
  const cls = (list) => ['match', ['get', 'class'], list, true, false];

  const style = {
    version: 8,
    glyphs: 'https://tiles.openfreemap.org/fonts/{fontstack}/{range}.pbf',
    sources: { omt: { type: 'vector', url: 'https://tiles.openfreemap.org/planet' } },
    layers: [
      { id: 'land', type: 'background', paint: { 'background-color': C.land } },
      { id: 'urban', type: 'fill', source: 'omt', 'source-layer': 'landuse', filter: cls(['residential', 'suburb', 'neighbourhood', 'commercial', 'industrial', 'retail']), paint: { 'fill-color': C.urban } },
      { id: 'park', type: 'fill', source: 'omt', 'source-layer': 'park', paint: { 'fill-color': C.park } },
      { id: 'green', type: 'fill', source: 'omt', 'source-layer': 'landcover', filter: cls(['grass', 'wood', 'farmland']), paint: { 'fill-color': C.park, 'fill-opacity': 0.55 } },
      { id: 'water', type: 'fill', source: 'omt', 'source-layer': 'water', paint: { 'fill-color': C.water } },
      { id: 'building', type: 'fill', source: 'omt', 'source-layer': 'building', minzoom: 13, paint: { 'fill-color': C.building } },
      { id: 'rail', type: 'line', source: 'omt', 'source-layer': 'transportation', filter: cls(['rail', 'transit']), paint: { 'line-color': C.rail, 'line-width': 1.1, 'line-dasharray': [3, 2] } },
      { id: 'minor', type: 'line', source: 'omt', 'source-layer': 'transportation', minzoom: 11, filter: cls(['tertiary', 'minor', 'residential', 'street']), layout: { 'line-cap': 'round' }, paint: { 'line-color': C.road, 'line-width': w(0.3, 1, 6) } },
      { id: 'major-case', type: 'line', source: 'omt', 'source-layer': 'transportation', filter: cls(['primary', 'secondary', 'trunk']), layout: { 'line-cap': 'round', 'line-join': 'round' }, paint: { 'line-color': C.majorCase, 'line-width': w(1, 3, 12) } },
      { id: 'major', type: 'line', source: 'omt', 'source-layer': 'transportation', filter: cls(['primary', 'secondary', 'trunk']), layout: { 'line-cap': 'round', 'line-join': 'round' }, paint: { 'line-color': C.major, 'line-width': w(0.5, 2, 9) } },
      { id: 'mway-case', type: 'line', source: 'omt', 'source-layer': 'transportation', filter: cls(['motorway']), layout: { 'line-cap': 'round', 'line-join': 'round' }, paint: { 'line-color': C.motorwayCase, 'line-width': w(1.6, 4, 14) } },
      { id: 'mway', type: 'line', source: 'omt', 'source-layer': 'transportation', filter: cls(['motorway']), layout: { 'line-cap': 'round', 'line-join': 'round' }, paint: { 'line-color': C.motorway, 'line-width': w(0.8, 2.6, 11) } },
      { id: 'mway-ref', type: 'symbol', source: 'omt', 'source-layer': 'transportation_name', filter: cls(['motorway']), minzoom: 8, layout: { 'symbol-placement': 'line', 'symbol-spacing': 400, 'text-field': ['get', 'ref'], 'text-font': ['Noto Sans Bold'], 'text-size': 11 }, paint: { 'text-color': '#8a4a2c', 'text-halo-color': C.halo, 'text-halo-width': 1.6 } },
      { id: 'town', type: 'symbol', source: 'omt', 'source-layer': 'place', filter: cls(['city', 'town']), layout: { 'text-field': name, 'text-font': ['Noto Sans Bold'], 'text-size': ['match', ['get', 'class'], 'city', 15, 12], 'text-letter-spacing': 0.06 }, paint: { 'text-color': C.label, 'text-halo-color': C.halo, 'text-halo-width': 1.8 } },
      { id: 'village', type: 'symbol', source: 'omt', 'source-layer': 'place', minzoom: 10, filter: cls(['village', 'suburb']), layout: { 'text-field': name, 'text-font': ['Noto Sans Regular'], 'text-size': 11 }, paint: { 'text-color': C.labelSoft, 'text-halo-color': C.halo, 'text-halo-width': 1.4 } },
    ],
  };

  const ROUNDEL = '<svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="50" fill="#FF5757"/><circle cx="50" cy="50" r="17" fill="#fff"/></svg>';

  window.orpMap = (box, data, show) => {
    const { maplibregl } = window;
    const holder = document.createElement('div');
    holder.className = 'mapbox';
    box.appendChild(holder);
    const phone = () => window.matchMedia('(max-width: 640px)').matches;
    const wide = () => window.matchMedia('(min-width: 861px)').matches;
    const map = new maplibregl.Map({
      container: holder, style, center: [-2.4, 53.42], zoom: 8.6, maxZoom: 15, minZoom: 7,
      dragRotate: false, pitchWithRotate: false, cooperativeGestures: true, attributionControl: { compact: true },
    });
    map.touchZoomRotate.disableRotation();

    const bounds = new maplibregl.LngLatBounds(data.homes[0].ll, data.homes[0].ll);
    data.homes.forEach((h) => bounds.extend(h.ll));
    const pad = () => (phone() ? { top: 30, bottom: 60, left: 24, right: 24 }
      : wide() ? { top: 50, bottom: 50, left: Math.round(document.querySelector('.hero-panel').getBoundingClientRect().right + 30), right: 80 }
        : { top: 40, bottom: 360, left: 40, right: 40 });
    const fit = () => map.fitBounds(bounds, { padding: pad(), duration: 0, maxZoom: 11 });
    fit();
    let touched = false;
    map.on('dragstart', () => { touched = true; });
    map.on('zoomstart', (e) => { if (e.originalEvent) touched = true; });
    window.addEventListener('resize', () => { if (!touched) fit(); });

    const pins = [];
    let current = null;
    const select = (h, el) => {
      pins.forEach((p) => p.el.classList.remove('is-on'));
      el.classList.add('is-on');
      current = h.id;
      show(h);
    };
    data.homes.slice().sort((a, b) => b.sold - a.sold).forEach((h) => {
      const el = document.createElement('button');
      el.type = 'button';
      el.className = 'map-pin' + (h.sold ? ' sold' : '');
      el.innerHTML = ROUNDEL;
      el.setAttribute('aria-label', `${h.place}, ${h.what}, ${h.price}${h.sold ? ', ' + data.soldLabel : ''}`);
      el.addEventListener('click', () => { stop(); select(h, el); });
      new maplibregl.Marker({ element: el, anchor: 'center' }).setLngLat(h.ll).addTo(map);
      pins.push({ h, el });
    });

    // show the homes for sale in turn until someone touches the map
    const forSale = pins.filter((p) => !p.h.sold);
    let i = 3 % forSale.length, timer = null;
    const step = () => { const p = forSale[i % forSale.length]; select(p.h, p.el); i += 1; };
    const stop = () => { clearInterval(timer); timer = null; };
    step();
    if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches && wide()) timer = setInterval(step, 4500);
    map.on('dragstart', stop);

    map.on('load', () => box.classList.add('is-live'));
    if (phone()) map.on('load', () => holder.querySelectorAll('.maplibregl-compact-show').forEach((a) => a.classList.remove('maplibregl-compact-show')));
    return map;
  };
})();
