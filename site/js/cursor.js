/* Custom cursor: a dot everywhere, an eye over clickable images.
   Only runs on devices with a mouse or trackpad (not touch screens).
   Shapes, sizes and timing are set in site/css/style.css under "Custom cursor". */
(function () {
  if (!window.matchMedia('(hover: hover) and (pointer: fine)').matches) return;

  var DOT = '<svg class="cursor-dot" width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="8" fill="currentColor"/></svg>';
  var EYE = '<svg class="cursor-eye" width="32" height="32" viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M31.87 15.01C30.05 8.35 23.64 3.5 16 3.5C8.36 3.5 1.95 8.35 0.13 15.01C-0.04 15.66 -0.04 16.34 0.13 16.99C1.95 23.65 8.36 28.5 16 28.5C23.64 28.5 30.05 23.65 31.87 16.99C32.04 16.34 32.04 15.66 31.87 15.01ZM16 24C11.58 24 8 20.42 8 16C8 11.58 11.58 8 16 8C20.42 8 24 11.58 24 16C24 20.42 20.42 24 16 24Z"/></svg>';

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
    // left/top (not a 3D transform) keeps the shapes drawn as sharp vectors
    // Snap to whole screen pixels so edges never fall between pixels on scaled displays.
    var r = window.devicePixelRatio || 1;
    el.style.left = Math.round(x * r) / r + 'px';
    el.style.top = Math.round(y * r) / r + 'px';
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
