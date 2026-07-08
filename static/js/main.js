/* ==========================================================================
   Apex Yield — main.js
   Theme toggle · mobile nav · scroll reveal · animated counters ·
   telemetry bars · predict form loading state
   ========================================================================== */

(function () {
  'use strict';

  /* ------------------------------------------------------------
     Theme toggle (persisted, respects system preference on first visit)
     ------------------------------------------------------------ */
  const THEME_KEY = 'apex-yield-theme';
  const root = document.documentElement;
  const themeToggle = document.getElementById('themeToggle');

  function applyTheme(theme) {
    root.setAttribute('data-theme', theme);
    localStorage.setItem(THEME_KEY, theme);
  }

  (function initTheme() {
    const stored = localStorage.getItem(THEME_KEY);
    if (stored) {
      root.setAttribute('data-theme', stored);
    } else {
      const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
      root.setAttribute('data-theme', prefersDark ? 'dark' : 'light');
    }
  })();

  if (themeToggle) {
    themeToggle.addEventListener('click', () => {
      const current = root.getAttribute('data-theme');
      applyTheme(current === 'dark' ? 'light' : 'dark');
    });
  }

  /* ------------------------------------------------------------
     Mobile nav toggle
     ------------------------------------------------------------ */
  const navToggle = document.getElementById('navToggle');
  const navLinks = document.getElementById('navLinks');

  if (navToggle && navLinks) {
    navToggle.addEventListener('click', () => {
      navLinks.classList.toggle('open');
    });

    navLinks.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', () => navLinks.classList.remove('open'));
    });
  }

  /* ------------------------------------------------------------
     Navbar shadow on scroll
     ------------------------------------------------------------ */
  const navbar = document.querySelector('.navbar');
  if (navbar) {
    const onScroll = () => {
      navbar.style.boxShadow = window.scrollY > 12
        ? '0 8px 30px rgba(0,0,0,0.08)'
        : 'none';
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  /* ------------------------------------------------------------
     Scroll reveal — self-contained IntersectionObserver
     (mirrors the same pattern used to replace AOS on the
     hospital no-show project: no external library dependency)
     ------------------------------------------------------------ */
  const revealEls = document.querySelectorAll('.reveal');

  if ('IntersectionObserver' in window && revealEls.length) {
    const revealObserver = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-visible');
            revealObserver.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.15, rootMargin: '0px 0px -60px 0px' }
    );

    revealEls.forEach((el, i) => {
      el.style.setProperty('--stagger-index', i % 6);
      revealObserver.observe(el);
    });
  } else {
    // Fallback: no IO support, just show everything
    revealEls.forEach((el) => el.classList.add('is-visible'));
  }

  /* ------------------------------------------------------------
     Animated number counters — elements with [data-counter]
     and a numeric data-target attribute
     ------------------------------------------------------------ */
  function animateCounter(el) {
    const target = parseFloat(el.getAttribute('data-target'));
    const decimals = el.getAttribute('data-decimals') ? parseInt(el.getAttribute('data-decimals'), 10) : 0;
    const suffix = el.getAttribute('data-suffix') || '';
    const duration = 1400;
    const start = performance.now();

    function tick(now) {
      const progress = Math.min((now - start) / duration, 1);
      const eased = 1 - Math.pow(1 - progress, 3);
      const value = target * eased;
      el.textContent = value.toFixed(decimals) + suffix;
      if (progress < 1) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  }

  const counters = document.querySelectorAll('[data-counter]');
  if ('IntersectionObserver' in window && counters.length) {
    const counterObserver = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            animateCounter(entry.target);
            counterObserver.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.4 }
    );
    counters.forEach((el) => counterObserver.observe(el));
  }

  /* ------------------------------------------------------------
     Telemetry bar fill (hero panel) — animates width on load
     ------------------------------------------------------------ */
  window.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('.telemetry-bar-fill').forEach((bar) => {
      const target = bar.getAttribute('data-fill') || '0%';
      requestAnimationFrame(() => {
        setTimeout(() => { bar.style.width = target; }, 300);
      });
    });
  });

  /* ------------------------------------------------------------
     Predict form — loading state on submit
     (does not intercept or alter the actual POST/action/fields)
     ------------------------------------------------------------ */
  const predictForm = document.getElementById('predictForm');
  const predictBtn = document.getElementById('predictBtn');

  if (predictForm && predictBtn) {
    predictForm.addEventListener('submit', () => {
      predictBtn.classList.add('is-loading');
      predictBtn.disabled = true;
    });
  }
})();