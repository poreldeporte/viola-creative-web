// Run with node --test tools/test-consultation.cjs. All delivery is intercepted.
const assert = require('node:assert/strict');
const test = require('node:test');
const lead = require('../api/lead');

test('consultations only notify the studio and ignore legacy signup fields', async (t) => {
  const sent = [];
  t.mock.method(global, 'fetch', async (url, { body }) => {
    assert.equal(url, 'https://api.resend.com/emails');
    sent.push(JSON.parse(body));
    return { ok: true };
  });
  process.env.RESEND_API_KEY = 'test';
  const form = {
    request: 'commerce', name: 'Visitor', email: 'test@example.invalid',
    store: 'store.example', brief: 'Connect <inventory>', elapsed: 5000,
  };
  const post = async (fields, status) => {
    const res = { status(code) { this.code = code; return this; }, json(body) { return body; } };
    const result = await lead({ method: 'POST', headers: {}, body: { ...form, ...fields } }, res);
    assert.equal(res.code, status);
    assert.equal(result.ok, status === 200);
  };

  process.env.VERCEL_ENV = 'preview';
  await post({}, 403);
  process.env.VERCEL_ENV = 'production';
  await post({ brief: ' ' }, 400);
  assert.equal(sent.length, 0);

  await post({}, 200);
  await post({ series: 'commerce-v1' }, 200);
  assert.equal(sent.length, 2);
  for (const notification of sent) {
    assert.deepEqual(notification.to, ['hello@violacreative.com']);
    assert.equal(notification.cc, undefined);
    assert.equal(notification.reply_to, form.email);
    assert.match(notification.html, /&lt;inventory&gt;/);
    assert.match(notification.text, /Store: store\.example/);
    assert.doesNotMatch(notification.text + notification.html, /series|commerce-v1/i);
  }
});
