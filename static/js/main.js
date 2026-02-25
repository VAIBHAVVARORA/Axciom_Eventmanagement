// EventHub — Main JavaScript

// ── AUTO-DISMISS FLASH MESSAGES ──────────────────────────────
document.addEventListener('DOMContentLoaded', () => {
  // Auto dismiss flashes after 4s
  document.querySelectorAll('.flash').forEach(flash => {
    setTimeout(() => {
      flash.style.transition = 'opacity 0.4s, transform 0.4s';
      flash.style.opacity = '0';
      flash.style.transform = 'translateX(30px)';
      setTimeout(() => flash.remove(), 400);
    }, 4000);
  });

  // ── PAYMENT OPTION HIGHLIGHT ──────────────────────────────
  document.querySelectorAll('.payment-option').forEach(option => {
    const radio = option.querySelector('input[type="radio"]');
    if (radio) {
      const highlight = () => {
        document.querySelectorAll('.payment-option').forEach(o => o.style.borderColor = '');
        if (radio.checked) option.style.borderColor = 'var(--primary)';
      };
      radio.addEventListener('change', highlight);
      if (radio.checked) highlight(); // on load
    }
  });

  // ── CONFIRM BEFORE DELETE ─────────────────────────────────
  document.querySelectorAll('form[onsubmit]').forEach(form => {
    form.addEventListener('submit', e => {
      const msg = form.getAttribute('onsubmit').match(/confirm\('(.+?)'\)/);
      if (msg && !confirm(msg[1])) e.preventDefault();
    });
  });

  // ── ADD ACTIVE STATE TO NAV LINKS ────────────────────────
  const currentPath = window.location.pathname;
  document.querySelectorAll('.nav-link').forEach(link => {
    if (link.getAttribute('href') && currentPath.startsWith(link.getAttribute('href'))) {
      link.style.color = 'var(--text)';
      link.style.background = 'var(--bg3)';
    }
  });

  // ── QUANTITY INPUT GUARD ──────────────────────────────────
  document.querySelectorAll('input[type="number"]').forEach(input => {
    input.addEventListener('change', () => {
      const min = parseInt(input.getAttribute('min') || '0');
      const max = parseInt(input.getAttribute('max') || '99999');
      if (parseInt(input.value) < min) input.value = min;
      if (parseInt(input.value) > max) input.value = max;
    });
  });
});
