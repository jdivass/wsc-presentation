/* Reveal handles navigation; the build supplies complete, accessible SVG figures. */
(() => {
  'use strict';
  const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
  const printMode = new URLSearchParams(location.search).has('print-pdf');
  let overview = false;

  function show(currentSlide) {
    document.documentElement.classList.toggle('static-motion', reducedMotion.matches || printMode || overview);
    document.querySelectorAll('.slide').forEach(slide => {
      slide.classList.toggle('active', slide === currentSlide);
    });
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
  Reveal.on('ready', event => show(event.currentSlide));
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
    pdfMaxPagesPerSlide: 1,
    plugins: [RevealNotes],
  });
})();
