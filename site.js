// Paste your Microsoft Bookings or Calendly link between the quotes.
const BOOKING_URL = '';
const EMAIL = 'info@strongstepsit.ca';

const booking = document.getElementById('booking');
if (booking && BOOKING_URL) { booking.href = BOOKING_URL; booking.hidden = false; }

document.querySelectorAll('form[data-kind]').forEach(form => form.addEventListener('submit', e => {
  e.preventDefault();
  const body = [...new FormData(form)].map(([k, v]) => `${k}: ${v}`).join('\n');
  location.href = `mailto:${EMAIL}?subject=${encodeURIComponent(form.dataset.kind)}&body=${encodeURIComponent(body)}`;
}));

const boxes = document.querySelectorAll('#quiz input');
boxes.forEach(b => b.addEventListener('change', () => {
  const n = [...boxes].filter(x => x.checked).length;
  document.getElementById('score').textContent = `You answered yes to ${n} of ${boxes.length}. Each unticked item is worth raising in your evaluation.`;
}));
