// Shared by every page: language link, menu and site search.
(() => {
  // Switching language keeps the current filters and position.
  document.querySelectorAll('.lang').forEach(a => a.addEventListener('click', () => { a.search = location.search; a.hash = location.hash; }));
  document.querySelector('#menu').addEventListener('click', ev => { if (ev.target.closest('a')) ev.currentTarget.hidePopover?.(); });

  const open = document.querySelector('.find'), box = document.querySelector('.palette'), input = box.querySelector('input'), list = box.querySelector('ul'), none = box.querySelector('p'), said = box.querySelector('[role=status]');
  if (!/Mac|iPhone|iPad/.test(navigator.platform)) open.querySelector('kbd').textContent = 'Ctrl K';
  let index, at = 0;
  const draw = () => {
    const words = input.value.toLowerCase().split(/\s+/).filter(Boolean), score = r => words.every(w => r.name.toLowerCase().includes(w)) ? 0 : 1;
    const found = index.filter(r => words.every(w => r.text.includes(w))).sort((a, b) => score(a) - score(b)), hits = found.slice(0, 12);
    list.replaceChildren(...hits.map((r, i) => {
      const li = document.createElement('li'), a = document.createElement('a'), b = document.createElement('b'), s = document.createElement('span');
      a.href = r.url; b.textContent = r.name; s.textContent = r.kind; a.append(b, s); li.append(a); li.role = 'presentation'; a.role = 'option'; a.id = 'hit' + i; a.tabIndex = -1; li.onpointermove = () => mark(i); return li;
    }));
    none.hidden = hits.length > 0; said.textContent = said.dataset.text.replace('{n}', found.length); mark(0);
  };
  const mark = i => { at = i; [...list.children].forEach((li, k) => { li.firstChild.classList.toggle('on', k === i); li.firstChild.ariaSelected = k === i; }); if (list.children[i]) input.setAttribute('aria-activedescendant', 'hit' + i); else input.removeAttribute('aria-activedescendant'); list.children[i]?.scrollIntoView({ block: 'nearest' }); };
  const show = async () => {
    if (box.open) return;
    try { index ??= await (await fetch(open.dataset.index)).json(); box.showModal(); } catch { location.href = open.href; return; }
    input.value = ''; draw();
  };
  open.addEventListener('click', ev => { if (!ev.metaKey && !ev.ctrlKey) { ev.preventDefault(); show(); } });
  addEventListener('keydown', ev => {
    if (ev.key.toLowerCase() === 'k' && (ev.metaKey || ev.ctrlKey)) { ev.preventDefault(); show(); }
  });
  input.addEventListener('input', draw);
  input.addEventListener('keydown', ev => {
    const n = list.children.length, step = { ArrowDown: 1, ArrowUp: -1 }[ev.key];
    if (step && n) { ev.preventDefault(); mark((at + step + n) % n); }
    if (ev.key === 'Enter' && !ev.isComposing && n) { ev.preventDefault(); list.children[at].firstChild.click(); }
  });
  box.addEventListener('click', ev => { if (ev.target === box || ev.target.closest('a')) box.close(); });
})();
