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
