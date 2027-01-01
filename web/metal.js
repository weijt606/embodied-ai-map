// Light follows the pointer across metal surfaces, and robot plates tilt slightly. Decorative only.
(() => {
  if (!matchMedia('(hover: hover) and (prefers-reduced-motion: no-preference)').matches) return;
  const metal = [...document.querySelectorAll('.plate, .bar, .btn, footer')]; let x = 0, y = 0, raf = 0;
  const paint = () => {
    raf = 0;
    const seen = metal.map(el => [el, el.getBoundingClientRect()]).filter(([, b]) => b.bottom > -80 && b.top < innerHeight + 80);
    for (const [el, b] of seen) {
      el.style.setProperty('--lx', (x - b.left).toFixed(0) + 'px'); el.style.setProperty('--ly', (y - b.top).toFixed(0) + 'px');
      if (!el.matches('.robot')) continue;
      const over = x > b.left && x < b.right && y > b.top && y < b.bottom;
      el.style.setProperty('--ry', over ? ((x - b.left) / b.width - .5) * 5 + 'deg' : '0deg'); el.style.setProperty('--rx', over ? (.5 - (y - b.top) / b.height) * 5 + 'deg' : '0deg');
    }
  };
  const ask = () => { raf ||= requestAnimationFrame(paint); };
  addEventListener('pointermove', e => { x = e.clientX; y = e.clientY; ask(); }, { passive: true }); addEventListener('scroll', ask, { passive: true });
})();
