/* FREDDTECH WEB — navegación accesible; no recopila datos ni realiza solicitudes de red. */
(() => {
  'use strict';
  const toggle = document.querySelector('[data-menu-toggle]');
  const nav = document.querySelector('[data-main-nav]');
  if (toggle && nav) {
    const closeMenu = () => {
      nav.classList.remove('is-open');
      toggle.setAttribute('aria-expanded', 'false');
      toggle.setAttribute('aria-label', 'Abrir menú de navegación');
    };
    toggle.addEventListener('click', () => {
      const open = !nav.classList.contains('is-open');
      nav.classList.toggle('is-open', open);
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Cerrar menú de navegación' : 'Abrir menú de navegación');
    });
    nav.querySelectorAll('a').forEach(link => link.addEventListener('click', closeMenu));
    document.addEventListener('keydown', event => {
      if (event.key === 'Escape') { closeMenu(); toggle.focus(); }
    });
    document.addEventListener('click', event => {
      if (!nav.contains(event.target) && !toggle.contains(event.target)) closeMenu();
    });
    window.matchMedia('(min-width: 821px)').addEventListener('change', event => {
      if (event.matches) closeMenu();
    });
  }
  const year = document.querySelector('[data-year]');
  if (year) year.textContent = String(new Date().getFullYear());
})();

/* Carga opcional de la transición dimensional (solo para visitar /juegos/ y volver). */
(() => {
  const script = document.createElement('script');
  script.src = new URL('portal.js?v=portal-3', document.currentScript?.src || location.href).href;
  script.defer = true;
  document.head.appendChild(script);
})();

/* Carruseles de capturas para las cinco fichas FREDDTECH. */
(() => {
  'use strict';
  document.querySelectorAll('[data-app-gallery]').forEach(track => {
    const cards = [...track.querySelectorAll('.screenshot-card')];
    const section = track.closest('.app-screenshots');
    const previous = section?.querySelector('[data-gallery-prev]');
    const next = section?.querySelector('[data-gallery-next]');
    const counter = section?.querySelector('[data-gallery-count]');
    if (!cards.length) return;
    const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
    const behavior = () => reduced.matches ? 'auto' : 'smooth';
    const index = () => {
      let nearest = 0, distance = Infinity;
      const left = track.getBoundingClientRect().left;
      cards.forEach((card, i) => {
        const delta = Math.abs(card.getBoundingClientRect().left - left);
        if (delta < distance) {nearest = i; distance = delta;}
      });
      return nearest;
    };
    const update = () => {
      const i = index(), end = track.scrollWidth - track.clientWidth;
      if (counter) counter.textContent = String(i + 1).padStart(2, '0') + ' / ' + String(cards.length).padStart(2, '0');
      if (previous) previous.disabled = track.scrollLeft <= 3;
      if (next) next.disabled = track.scrollLeft >= end - 3;
    };
    const go = delta => {
      const i = Math.max(0, Math.min(cards.length - 1, index() + delta));
      const card = cards[i], pos = card.offsetLeft - cards[0].offsetLeft;
      track.scrollTo({left:pos,behavior:behavior()});
      if (counter) counter.textContent = String(i + 1).padStart(2, '0') + ' / ' + String(cards.length).padStart(2, '0');
    };
    previous?.addEventListener('click', () => go(-1));
    next?.addEventListener('click', () => go(1));
    track.addEventListener('keydown', event => {
      if (event.target !== track) return;
      if (event.key === 'ArrowLeft') {event.preventDefault(); go(-1);}
      if (event.key === 'ArrowRight') {event.preventDefault(); go(1);}
    });
    let queued = false;
    track.addEventListener('scroll', () => {
      if (queued) return;
      queued = true;
      requestAnimationFrame(() => {queued = false;update();});
    },{passive:true});
    window.addEventListener('resize',update,{passive:true});
    update();
  });
})();
