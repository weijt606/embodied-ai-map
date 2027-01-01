(() => {
  const form = document.querySelector('.filters');
  if (!form) return;
  const rows = [...document.querySelectorAll('.row')], groups = [...document.querySelectorAll('.group')];
  const count = form.querySelector('.count'), none = document.querySelector('.empty'), keys = ['q', 'cat', 'use', 'status'];
  const aimed = () => document.getElementById(location.hash.slice(1));
  const apply = save => {
    const v = Object.fromEntries(keys.map(k => [k, form.elements[k].value.trim()]));
    const words = v.q.toLowerCase().split(/\s+/).filter(Boolean);
    const any = keys.some(k => v[k]); let n = 0;
    for (const r of rows) {
      const d = r.dataset;
      const ok = (!v.cat || d.cat === v.cat) && (!v.use || d.use.split(' ').includes(v.use)) && (!v.status || d.status === v.status) && words.every(w => d.text.includes(w));
      r.hidden = !ok; n += ok;
    }
    for (const g of groups) {
      const hits = [...g.querySelectorAll('.row:not([hidden])')], shown = hits.length, all = g.querySelector('.all');
      // Unfiltered, a long category starts with its first five projects.
      const fold = !any && !g.dataset.open && shown > 6;
      if (fold) hits.slice(5).forEach(r => { r.hidden = true; });
      all.hidden = !fold; all.textContent = all.dataset.text.replace('{n}', shown - 5);
      g.hidden = !shown;
      g.querySelector('h3 small').textContent = shown;
    }
    none.hidden = n > 0;
    count.textContent = (n === 1 ? count.dataset.one : count.dataset.many).replace('{n}', n);
    if (save) {
      const p = new URLSearchParams(Object.entries(v).filter(([, x]) => x));
      history.replaceState(null, '', location.pathname + (p.size ? '?' + p : '') + (aimed()?.hidden ? '' : location.hash));
    }
  };
  // An empty value does not select the "All" radio button, so check it directly.
  const clear = () => { for (const k of keys) form.elements[k].value = ''; form.elements.cat[0].checked = true; apply(true); };
  for (const g of groups) g.querySelector('.all').addEventListener('click', () => { g.dataset.open = 1; apply(false); g.querySelectorAll('.row h4 a')[5].focus(); });
  const start = new URLSearchParams(location.search);
  for (const k of keys) if (start.has(k)) form.elements[k].value = start.get(k);
  form.hidden = false;
  form.addEventListener('input', () => apply(true));
  form.addEventListener('reset', () => setTimeout(() => apply(true)));
  form.addEventListener('submit', ev => ev.preventDefault());
  // A joint or category link must always land on a visible group.
  addEventListener('click', ev => {
    const a = ev.target.closest('a[href^="#"]'), g = a && document.getElementById(a.hash.slice(1));
    if (g && g.hidden) { clear(); }
  });
  apply(false);
  const aim = aimed();
  if (aim?.hidden) { clear(); aim.scrollIntoView(); }
})();
