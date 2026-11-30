/* Reveal owns navigation and scaling; this file owns decorative animations. */
(() => {
  'use strict';
  const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
  const printMode = new URLSearchParams(location.search).has('print-pdf');
  const timers = new Set();
  const frames = new Set();
  let overview = false;

  function later(callback, delay) {
    const timer = setTimeout(() => {
      timers.delete(timer);
      callback();
    }, delay);
    timers.add(timer);
  }

  function frame(callback) {
    const id = requestAnimationFrame(time => {
      frames.delete(id);
      callback(time);
    });
    frames.add(id);
  }

  function cancelAnimations() {
    timers.forEach(clearTimeout);
    frames.forEach(cancelAnimationFrame);
    timers.clear();
    frames.clear();
  }

  function formatCounter(element, value) {
    const prefix = value < 0 ? '−' : element.dataset.prefix || '';
    return prefix + Math.abs(value).toFixed(Number(element.dataset.dec || 0)) + (element.dataset.suffix || '');
  }

  function count(element, animate) {
    const target = Number(element.dataset.count);
    if (!animate) {
      element.textContent = formatCounter(element, target);
      return;
    }
    const start = performance.now();
    function step(time) {
      const progress = Math.min(1, (time - start) / 1200);
      element.textContent = formatCounter(element, target * (1 - (1 - progress) ** 3));
      if (progress < 1) frame(step);
    }
    frame(step);
  }

  function show(currentSlide) {
    cancelAnimations();
    const animate = !reducedMotion.matches && !printMode && !overview;
    document.documentElement.classList.toggle('static-motion', !animate);
    document.querySelectorAll('.slide').forEach(slide => {
      const active = slide === currentSlide;
      slide.classList.toggle('active', active);
      slide.querySelectorAll('[data-count]').forEach(element => count(element, active && animate));
      slide.querySelectorAll('svg').forEach(svg => {
        if (typeof svg.pauseAnimations !== 'function') return;
        if (active && animate) svg.unpauseAnimations();
        else svg.pauseAnimations();
      });
      if (printMode || overview || active) window.WSCDiagrams.show(slide, active && animate, later);
    });
  }

  function createBubbles() {
    const container = document.getElementById('bubbles');
    for (let i = 0; i < 26; i++) {
      const bubble = document.createElement('div');
      const size = 4 + Math.random() * 12;
      bubble.className = 'bub';
      bubble.style.width = bubble.style.height = `${size}px`;
      bubble.style.left = `${Math.random() * 100}%`;
      bubble.style.animationDuration = `${10 + Math.random() * 16}s`;
      bubble.style.animationDelay = `${-Math.random() * 20}s`;
      container.append(bubble);
    }
  }

  window.WSCDiagrams.initialize();
  createBubbles();
  if (!window.Reveal || !window.RevealNotes) {
    document.body.classList.add('dependency-error');
    document.getElementById('dependency-message').hidden = false;
    return;
  }
  Reveal.on('ready', event => show(event.currentSlide));
  Reveal.on('slidechanged', event => show(event.currentSlide));
  Reveal.on('overviewshown', () => { overview = true; show(Reveal.getCurrentSlide()); });
  Reveal.on('overviewhidden', () => { overview = false; show(Reveal.getCurrentSlide()); });
  reducedMotion.addEventListener('change', () => show(Reveal.getCurrentSlide()));
  addEventListener('pagehide', cancelAnimations);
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
    pdfMaxPagesPerSlide: 1,
    plugins: [RevealNotes],
  });
})();
