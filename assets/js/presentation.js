/* Reveal handles navigation; this script coordinates slide transitions and SVG motion. */
(() => {
  'use strict';
  const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
  const printMode = new URLSearchParams(location.search).has('print-pdf');
  const stage = document.getElementById('stage');
  let overview = false;
  let activeSlide = null;
  let leavingTimer = null;

  function syncSvgMotion(slide, running, resetTime) {
    if (!slide) return;
    slide.querySelectorAll('svg').forEach(svg => {
      if (typeof svg.pauseAnimations !== 'function') return;
      if (running) {
        if (resetTime && typeof svg.setCurrentTime === 'function') {
          svg.setCurrentTime(0);
        }
        svg.unpauseAnimations();
      } else {
        svg.pauseAnimations();
      }
    });
  }

  function show(currentSlide) {
    const animate = !reducedMotion.matches && !printMode && !overview;
    document.documentElement.classList.toggle('static-motion', !animate);
    if (stage && currentSlide) {
      stage.dataset.slide = currentSlide.id || '';
    }

    if (leavingTimer) {
      clearTimeout(leavingTimer);
      leavingTimer = null;
    }

    const previousSlide = activeSlide !== currentSlide ? activeSlide : null;
    activeSlide = currentSlide;

    document.querySelectorAll('.slide').forEach(slide => {
      if (slide !== currentSlide && slide !== previousSlide) {
        slide.classList.remove('active', 'leaving');
        syncSvgMotion(slide, false, false);
      }
    });

    if (previousSlide) {
      previousSlide.classList.remove('active');
      if (animate) {
        previousSlide.classList.add('leaving');
        leavingTimer = setTimeout(() => {
          previousSlide.classList.remove('leaving');
          syncSvgMotion(previousSlide, false, false);
          leavingTimer = null;
        }, 650);
      } else {
        previousSlide.classList.remove('leaving');
        syncSvgMotion(previousSlide, false, false);
      }
    }

    if (currentSlide) {
      currentSlide.classList.remove('leaving');
      if (animate) {
        currentSlide.classList.remove('active');
        void currentSlide.offsetWidth;
      }
      currentSlide.classList.add('active');
      syncSvgMotion(currentSlide, animate, previousSlide !== null);
    }
  }

  const bubbles = document.getElementById('bubbles');
  for (let i = 0; i < 26; i++) {
    const bubble = document.createElement('div');
    const size = 4 + Math.random() * 12;
    bubble.className = 'bub';
    bubble.style.width = bubble.style.height = `${size}px`;
    bubble.style.left = `${Math.random() * 100}%`;
    bubble.style.animationDuration = `${10 + Math.random() * 16}s`;
    bubble.style.animationDelay = `${-Math.random() * 20}s`;
    bubbles.append(bubble);
  }

  if (!window.Reveal || !window.RevealNotes) {
    document.body.classList.add('dependency-error');
    document.getElementById('dependency-message').hidden = false;
    return;
  }
  Reveal.on('ready', event => {
    document.querySelectorAll('.slide svg').forEach(svg => {
      if (typeof svg.pauseAnimations === 'function') svg.pauseAnimations();
    });
    show(event.currentSlide);
  });
  Reveal.on('slidechanged', event => show(event.currentSlide));
  Reveal.on('overviewshown', () => { overview = true; show(Reveal.getCurrentSlide()); });
  Reveal.on('overviewhidden', () => { overview = false; show(Reveal.getCurrentSlide()); });
  reducedMotion.addEventListener('change', () => show(Reveal.getCurrentSlide()));
  Reveal.initialize({
    width: 1600,
    height: 900,
    margin: 0.025,
    minScale: 0.1,
    maxScale: 2,
    center: false,
    hash: true,
    controls: true,
    progress: true,
    slideNumber: 'c/t',
    transition: reducedMotion.matches ? 'none' : 'fade',
    transitionSpeed: 'default',
    pdfMaxPagesPerSlide: 1,
    plugins: [RevealNotes],
  });
})();
