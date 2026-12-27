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

  button.disabled = true;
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
    button.disabled = false;
  }
});

const gallery = document.querySelector('.phones');
const screens = [...gallery.querySelectorAll('a')];
const controls = document.querySelector('.switcher');
let current = screens.findIndex(screen => screen.dataset.slot === 'center');

function showStore(index) {
  current = (index + screens.length) % screens.length;
  screens.forEach((screen, i) => {
    const offset = (i - current + screens.length) % screens.length;
    screen.dataset.slot = ['center', 'right', 'left'][offset];
  });
  controls.querySelector('span').textContent = screens[current].querySelector('img').alt;
}

controls.hidden = false;
showStore(current);
controls.querySelector('button:first-child').addEventListener('click', () => showStore(current - 1));
controls.querySelector('button:last-child').addEventListener('click', () => showStore(current + 1));
screens.forEach((screen, i) => {
  screen.addEventListener('click', event => {
    if (i === current || !event.detail || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    showStore(i);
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
    showStore(current - Math.sign(dx));
  }
  start = null;
});

if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const onView = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      entry.target.classList.add('arrived');
      onView.unobserve(entry.target);
    }
  });
  document.querySelectorAll('.platforms li, article, .section h2, .examples, .rates, form')
    .forEach(el => onView.observe(el));
}
