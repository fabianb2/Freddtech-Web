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

/* FREDDTECH WEB · capturas auténticas en marcos de teléfono 3D.
   Los archivos screenshots-v2 se adoptan automáticamente cuando estén disponibles.
   Hasta entonces, las imágenes previas siguen visibles (sin enlaces rotos). */
(() => {
  'use strict';

  const catalog = {
    'donde-quedo': {key:'box', labels:['Inicio','Guardar un objeto','Filtros','Ajustes']},
    'mi-jornada': {key:'work', labels:['Hoy','Registros','Calendario','Ajustes','Registro diario']},
    'cuando-lo-hice': {key:'history', labels:['Inicio','Historial','Actividades','Registrar actividad']},
    'tecniruta': {key:'service', labels:['Jornada','Nuevo servicio','Servicios','Clientes','Nuevo cliente','Perfil técnico','Configuración']},
    'mi-auto-al-dia': {key:'auto', labels:['Inicio','Agregar vehículo','Tipos de vehículo','Ficha del vehículo','Registrar mantenimiento']}
  };
  const slug = location.pathname.split('/').filter(Boolean).pop();
  const data = catalog[slug];

  document.querySelectorAll('[data-app-gallery]').forEach(track => {
    const section = track.closest('.app-screenshots');
    const prev = section?.querySelector('[data-gallery-prev]');
    const next = section?.querySelector('[data-gallery-next]');
    const counter = section?.querySelector('[data-gallery-count]');
    const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
    const motion = () => reduced.matches ? 'auto' : 'smooth';
    const cards = () => [...track.querySelectorAll('.screenshot-card')];
    const selected = () => {
      const left = track.getBoundingClientRect().left;
      let best = Infinity, index = 0;
      cards().forEach((card, i) => {
        const distance = Math.abs(card.getBoundingClientRect().left - left);
        if (distance < best) { best = distance; index = i; }
      });
      return index;
    };
    const update = () => {
      const items = cards(), i = selected();
      if (counter) counter.textContent = String(i + 1).padStart(2,'0') + ' / ' + String(items.length).padStart(2,'0');
      if (prev) prev.disabled = track.scrollLeft <= 3;
      if (next) next.disabled = track.scrollLeft >= track.scrollWidth - track.clientWidth - 3;
    };
    const goTo = i => {
      const items = cards();
      if (!items.length) return;
      i = Math.max(0, Math.min(i, items.length - 1));
      track.scrollTo({left:items[i].offsetLeft - items[0].offsetLeft, behavior:motion()});
      if (counter) counter.textContent = String(i + 1).padStart(2,'0') + ' / ' + String(items.length).padStart(2,'0');
    };
    prev?.addEventListener('click', () => goTo(selected() - 1));
    next?.addEventListener('click', () => goTo(selected() + 1));
    track.addEventListener('keydown',event => {
      if (event.target !== track) return;
      if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
        event.preventDefault();
        goTo(selected() + (event.key === 'ArrowRight' ? 1 : -1));
      }
    });
    let frame = null;
    track.addEventListener('scroll', () => {
      if (frame !== null) return;
      frame = requestAnimationFrame(() => {frame = null;update();});
    },{passive:true});
    window.addEventListener('resize',update,{passive:true});

    // Use genuine, cropped app screenshots if uploaded; never replace with a broken image.
    if (data && !track.querySelector('.is-real-capture')) {
      const items = cards();
      const first = items[0]?.querySelector('img');
      if (first) {
        const oldPath = new URL(first.getAttribute('src'),location.href);
        const folder = new URL('../../screenshots-v2/' + data.key + '/',oldPath);
        const appName = track.getAttribute('aria-label') || document.title.split('|')[0].trim();
        const probe = (number, caption) => new Promise(resolve => {
          const path = new URL(number + '.webp',folder).href;
          const image = new Image();
          image.onload = () => resolve({number,caption,path});
          image.onerror = () => resolve(null);
          image.src = path;
        });
        Promise.all(data.labels.map((label,i) => probe(i+1,label))).then(found => {
          found.forEach((item,i) => {
            if (!item) return;
            let card = items[i];
            if (!card) {
              card = document.createElement('figure');
              card.className = 'screenshot-card';
              const link = document.createElement('a');
              link.setAttribute('aria-label','Ampliar: ' + item.caption);
              const image = document.createElement('img');
              image.loading = 'lazy';
              image.decoding = 'async';
              image.width = 709; image.height = 1434;
              link.appendChild(image);
              const caption = document.createElement('figcaption');
              card.append(link,caption);
              track.appendChild(card);
            }
            const link = card.querySelector('a');
            const img = card.querySelector('img');
            if (!link || !img) return;
            link.href = item.path;
            link.setAttribute('aria-label','Ampliar ' + item.caption + ' de ' + appName);
            img.src = item.path;
            img.alt = appName + ': ' + item.caption;
            card.querySelector('figcaption').textContent = item.caption;
            card.classList.add('is-real-capture');
          });
          if (found.some(Boolean)) {
            const note = section?.querySelector('.screenshot-note');
            if (note) note.textContent = 'Capturas reales de la aplicación. Toca una imagen para verla completa.';
          }
          update();
        });
      }
    }
    update();
  });
})();