/* Intonate site script: mobile menu, language memory, enquiry form, button tracking. */
{
  const btn = document.querySelector('.menu-btn');
  const nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    nav.addEventListener('click', e => {
      if (e.target.closest('a')) { nav.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); }
    });
  }

  // Remember the visitor's language choice for the next visit to the root page.
  document.querySelectorAll('.lang a').forEach(a => a.addEventListener('click', () => {
    try { localStorage.setItem('intonate-lang', a.hreflang); } catch (e) {}
  }));

  // Analytics hook: every element with data-track sends an event once GA4 or GTM is added.
  document.addEventListener('click', e => {
    const el = e.target.closest('[data-track]');
    if (!el) return;
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push({ event: 'cta_click', cta: el.dataset.track, lang: document.documentElement.lang });
  });

  // Enquiry and newsletter forms. Not connected in the preview; at launch these post to the form service.
  document.querySelectorAll('form[data-form]').forEach(f => f.addEventListener('submit', e => {
    e.preventDefault();
    if (!f.reportValidity()) return;
    const done = f.querySelector('.form-done');
    if (done) { done.hidden = false; done.focus(); }
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push({ event: 'form_submit', form: f.dataset.form, lang: document.documentElement.lang });
  }));

  const y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
}
