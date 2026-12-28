const form = document.querySelector('form');
const opened = Date.now();

form.addEventListener('submit', async event => {
  event.preventDefault();
  const button = form.querySelector('button');
  const error = form.querySelector('[role=alert]');
  const data = Object.fromEntries(new FormData(form));
  data.elapsed = Date.now() - opened;
  if (data.elapsed < 2500) {
    error.textContent = 'Give the form a moment to load, then try again.';
    return;
  }

  const label = button.textContent;
  button.disabled = true;
  button.textContent = 'Sending request…';
  error.textContent = '';
  try {
    const response = await fetch(form.action, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data),
      signal: AbortSignal.timeout(15000),
    });
    const result = await response.json();
    if (response.ok && result.ok) {
      form.hidden = true;
      const received = document.querySelector('#received');
      received.hidden = false;
      received.focus();
    } else if ([400, 403, 429].includes(response.status) && result.error) {
      error.textContent = result.error;
    } else {
      error.textContent = 'We couldn’t take your request. Please email hello@violacreative.com.';
    }
  } catch {
    error.textContent = 'We couldn’t confirm your request. Please check with hello@violacreative.com.';
  } finally {
    button.textContent = label;
    button.disabled = false;
  }
});

const gallery = document.querySelector('.phones');
const screens = [...gallery.querySelectorAll('a')];
const controls = document.querySelector('.switcher');
const rotation = controls.querySelector('.rotation');
const caption = controls.querySelector('span');
const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
let current = screens.findIndex(screen => screen.dataset.slot === 'center');

function showStore(index) {
  current = (index + screens.length) % screens.length;
  screens.forEach((screen, i) => {
    const offset = (i - current + screens.length) % screens.length;
    screen.dataset.slot = ['center', 'right', 'left'][offset];
  });
  caption.textContent = screens[current].querySelector('img').alt;
}

function setRotation(playing) {
  rotation.classList.toggle('paused', !playing);
  rotation.setAttribute('aria-label', playing ? 'Pause slideshow' : 'Play slideshow');
  caption.setAttribute('aria-live', playing ? 'off' : 'polite');
}

function selectStore(index) {
  setRotation(false);
  showStore(index);
}

controls.hidden = false;
showStore(current);
controls.querySelectorAll('[data-step]').forEach(button => {
  button.addEventListener('click', () => selectStore(current + Number(button.dataset.step)));
});
document.querySelector('.showcase').addEventListener('focusin', event => {
  if (event.target !== rotation || rotation.matches(':focus-visible')) setRotation(false);
});
screens.forEach((screen, i) => {
  screen.addEventListener('click', event => {
    if (i === current || !event.detail || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    selectStore(i);
  });
});

let start;
gallery.addEventListener('touchstart', event => {
  start = event.touches.length === 1 ? event.touches[0] : null;
}, { passive: true });
gallery.addEventListener('touchend', event => {
  if (!start) return;
  const end = event.changedTouches[0];
  const dx = end.clientX - start.clientX;
  if (Math.abs(dx) > Math.max(40, Math.abs(end.clientY - start.clientY))) {
    selectStore(current - Math.sign(dx));
  }
  start = null;
});

// The progress ring is the slideshow clock, so pausing either pauses both.
rotation.addEventListener('animationiteration', () => showStore(current + 1));
rotation.addEventListener('click', () => setRotation(rotation.classList.contains('paused')));
function syncMotion() {
  rotation.hidden = reducedMotion.matches || !('IntersectionObserver' in window);
  setRotation(!rotation.hidden);
}
syncMotion();
reducedMotion.addEventListener('change', syncMotion);

if ('IntersectionObserver' in window) {
  const threshold = .35;
  let inView = false;
  function syncVisibility() {
    rotation.classList.toggle('visible', inView && !document.hidden);
  }
  new IntersectionObserver(([entry]) => {
    inView = entry.intersectionRatio >= threshold;
    syncVisibility();
  }, { threshold }).observe(gallery);
  document.addEventListener('visibilitychange', syncVisibility);

  const onView = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      entry.target.classList.add('arrived');
      onView.unobserve(entry.target);
    }
  });
  document.querySelectorAll('.platforms li, .services li, article, .section h2, .examples, form')
    .forEach(el => onView.observe(el));
}

const brief = document.querySelector('textarea[name=brief]');
let suggestion = '';
document.querySelectorAll('a[href="#contact"]').forEach(link => {
  link.addEventListener('click', event => {
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    if (brief.value && brief.value !== suggestion) return;
    suggestion = link.dataset.brief || '';
    brief.value = suggestion;
  });
});
