/* Reveal handles navigation; this script coordinates slide transitions, SVG motion and cursor-reactive Shoegaze washes. */
(() => {
  'use strict';
  const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
  const printMode = new URLSearchParams(location.search).has('print-pdf');
  const stage = document.getElementById('stage');
  let overview = false;
  let activeSlide = null;
  let leavingTimer = null;

  /* Smooth liquid cursor tracking for the Shoegaze background washes. */
  const pointer = { tx: 0.68, ty: 0.28, cx: 0.68, cy: 0.28, lx: 0.68, ly: 0.28, raf: 0 };

  function applyPointerVars() {
    if (!stage) return;
    stage.style.setProperty('--cx', `${(pointer.cx * 100).toFixed(2)}%`);
    stage.style.setProperty('--cy', `${(pointer.cy * 100).toFixed(2)}%`);
    stage.style.setProperty('--lx', `${(pointer.lx * 100).toFixed(2)}%`);
    stage.style.setProperty('--ly', `${(pointer.ly * 100).toFixed(2)}%`);
    stage.style.setProperty('--dx', `${((pointer.cx - 0.5) * 520).toFixed(1)}px`);
    stage.style.setProperty('--dy', `${((pointer.cy - 0.5) * 380).toFixed(1)}px`);
    stage.style.setProperty('--ldx', `${((pointer.lx - 0.5) * 680).toFixed(1)}px`);
    stage.style.setProperty('--ldy', `${((pointer.ly - 0.5) * 480).toFixed(1)}px`);
  }

  function stepPointer() {
    pointer.raf = 0;
    if (reducedMotion.matches || printMode || overview) return;
    pointer.cx += (pointer.tx - pointer.cx) * 0.11;
    pointer.cy += (pointer.ty - pointer.cy) * 0.11;
    pointer.lx += (pointer.tx - pointer.lx) * 0.045;
    pointer.ly += (pointer.ty - pointer.ly) * 0.045;
    applyPointerVars();
    if (Math.hypot(pointer.tx - pointer.lx, pointer.ty - pointer.ly) > 0.0006) {
      pointer.raf = requestAnimationFrame(stepPointer);
    }
  }

  function onPointerMove(clientX, clientY) {
    if (reducedMotion.matches || printMode || overview) return;
    pointer.tx = Math.min(1, Math.max(0, clientX / (window.innerWidth || 1)));
    pointer.ty = Math.min(1, Math.max(0, clientY / (window.innerHeight || 1)));
    if (!pointer.raf) {
      pointer.raf = requestAnimationFrame(stepPointer);
    }
  }

  applyPointerVars();
  window.addEventListener('pointermove', event => onPointerMove(event.clientX, event.clientY), { passive: true });
  window.addEventListener('touchmove', event => {
    if (event.touches && event.touches[0]) {
      onPointerMove(event.touches[0].clientX, event.touches[0].clientY);
    }
  }, { passive: true });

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
    if (!animate && pointer.raf) {
      cancelAnimationFrame(pointer.raf);
      pointer.raf = 0;
    }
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
  const bubbleTints = ['#a855f728', '#f43f5e24', '#3b82f62a'];
  for (let i = 0; i < 26; i++) {
    const bubble = document.createElement('div');
    const size = 4 + Math.random() * 12;
    bubble.className = 'bub';
    bubble.style.width = bubble.style.height = `${size}px`;
    bubble.style.left = `${Math.random() * 100}%`;
    bubble.style.background = bubbleTints[i % bubbleTints.length];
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
    navigationMode: 'default',
    controls: true,
    controlsTutorial: true,
    progress: true,
    slideNumber: 'c/t',
    transition: reducedMotion.matches ? 'none' : 'fade',
    transitionSpeed: 'default',
    pdfMaxPagesPerSlide: 1,
    plugins: [RevealNotes],
  });
})();
