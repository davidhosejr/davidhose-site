/* Custom cursor: a dot everywhere, an eye over clickable images.
   Only runs on devices with a mouse or trackpad (not touch screens).
   Shapes, sizes and timing are set in site/css/style.css under "Custom cursor". */
(function () {
  if (!window.matchMedia('(hover: hover) and (pointer: fine)').matches) return;

  var DOT = '<svg class="cursor-dot" width="24" height="24" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="currentColor"/></svg>';
  var EYE = '<svg class="cursor-eye" width="48" height="48" viewBox="0 0 48 48" aria-hidden="true"><path fill="currentColor" d="M47.8 22.5C45.07 12.37 35.45 5 24 5C12.55 5 2.93 12.37 0.2 22.5C-0.07 23.48 -0.07 24.52 0.2 25.5C2.93 35.63 12.55 43 24 43C35.45 43 45.07 35.63 47.8 25.5C48.07 24.52 48.07 23.48 47.8 22.5ZM24 36C17.37 36 12 30.63 12 24C12 17.37 17.37 12 24 12C30.63 12 36 17.37 36 24C36 30.63 30.63 36 24 36Z"/></svg>';

  // What counts as a clickable image, and where the normal cursor stays.
  var IMAGE_LINK = 'a img, a .card-media, button img';
  var LINK = 'a, button, [role="button"], label, summary';
  var NATIVE = 'input, textarea, select, [contenteditable="true"], iframe';

  var el = document.createElement('div');
  el.className = 'cursor';
  el.setAttribute('aria-hidden', 'true');
  el.innerHTML = DOT + EYE;
  document.body.appendChild(el);
  document.documentElement.classList.add('has-cursor');

  var x = 0, y = 0, queued = false, state = '';

  function setState(s) {
    if (s === state) return;
    state = s;
    el.setAttribute('data-state', s);
  }

  function place() {
    queued = false;
    el.style.transform = 'translate3d(' + x + 'px,' + y + 'px,0)';
  }

  document.addEventListener('mousemove', function (e) {
    x = e.clientX; y = e.clientY;
    if (!queued) { queued = true; requestAnimationFrame(place); }
    var t = e.target;
    if (!(t instanceof Element)) return;
    if (t.closest(NATIVE)) setState('hidden');
    else if (t.closest(IMAGE_LINK)) setState('image');
    else if (t.closest(LINK)) setState('link');
    else setState('default');
  }, { passive: true });

  document.addEventListener('mousedown', function () { el.classList.add('is-down'); });
  document.addEventListener('mouseup', function () { el.classList.remove('is-down'); });
  document.documentElement.addEventListener('mouseleave', function () { setState('hidden'); });
  window.addEventListener('blur', function () { setState('hidden'); });
})();
