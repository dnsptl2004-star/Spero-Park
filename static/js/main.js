// Vanilla JS for form validation, image lightbox, live search, active nav, and back-to-top
document.addEventListener('DOMContentLoaded', () => {
  // Highlight active navbar link
  const currentPath = window.location.pathname;
  document.querySelectorAll('.navbar-nav .nav-link').forEach((link) => {
    if (link.getAttribute('href') === currentPath) {
      link.classList.add('active');
    }
  });

  // Bootstrap client-side validation hints
  document.querySelectorAll('form.needs-validation').forEach((form) => {
    form.addEventListener('submit', (event) => {
      if (!form.checkValidity()) {
        event.preventDefault();
        event.stopPropagation();
      }
      form.classList.add('was-validated');
    });
  });

  // Image lightbox modal
  const lightboxModalEl = document.getElementById('imageLightboxModal');
  if (lightboxModalEl && typeof bootstrap !== 'undefined') {
    const lightboxModal = new bootstrap.Modal(lightboxModalEl);
    const modalImg = document.getElementById('lightboxImage');
    const modalCaption = document.getElementById('lightboxCaption');

    document.querySelectorAll('[data-lightbox-src]').forEach((el) => {
      el.style.cursor = 'pointer';
      el.addEventListener('click', () => {
        modalImg.src = el.getAttribute('data-lightbox-src');
        modalCaption.textContent = el.getAttribute('data-lightbox-caption') || '';
        lightboxModal.show();
      });
    });
  }

  // Live search filter for cards/rows with data-search-item
  const liveSearch = document.getElementById('liveSearchInput');
  if (liveSearch) {
    liveSearch.addEventListener('input', () => {
      const q = liveSearch.value.trim().toLowerCase();
      document.querySelectorAll('[data-search-item]').forEach((item) => {
        const text = item.textContent.toLowerCase();
        item.style.display = text.includes(q) ? '' : 'none';
      });
    });
  }

  // Back to top button
  const topBtn = document.getElementById('backToTopBtn');
  if (topBtn) {
    window.addEventListener('scroll', () => {
      topBtn.style.display = window.scrollY > 300 ? 'inline-flex' : 'none';
    });
    topBtn.addEventListener('click', () => {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }
});
