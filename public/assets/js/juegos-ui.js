/* FREDDTECH JUEGOS — interacciones accesibles y sin librerías. */
(() => {
  'use strict';
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  const motion = () => reduceMotion.matches ? 'instant' : 'smooth';
  document.querySelectorAll('[data-games-slider]').forEach(slider => {
    const cards = [...slider.querySelectorAll('.game-card')];
    const step = () => (cards[0]?.getBoundingClientRect().width || 300) + 20;
    document.querySelector('[data-slide-prev]')?.addEventListener('click', () => slider.scrollBy({left:-step(),behavior:motion()}));
    document.querySelector('[data-slide-next]')?.addEventListener('click', () => slider.scrollBy({left:step(),behavior:motion()}));
  });
  document.querySelectorAll('[data-shot-track]').forEach(track => {
    const buttons = [...track.querySelectorAll('button[data-image-src]')];
    const live = document.querySelector('[data-slide-count]');
    // Centrar la captura activa, también al navegar con flechas.
    let currentSlide = 0;
    const centered = () => {
      const middle = track.getBoundingClientRect().left + track.clientWidth / 2;
      let nearest = 0, distance = Infinity;
      buttons.forEach((button, i) => {
        const rect = button.getBoundingClientRect();
        const diff = Math.abs(rect.left + rect.width / 2 - middle);
        if (diff < distance) { nearest = i; distance = diff; }
      });
      return nearest;
    };
    const updateCount = () => {
      currentSlide = centered();
      if (live) live.textContent = String(currentSlide + 1).padStart(2, '0') + ' / ' + String(buttons.length).padStart(2, '0');
    };
    const goTo = (index) => {
      if (!buttons.length) return;
      currentSlide = Math.max(0, Math.min(index, buttons.length - 1));
      const button = buttons[currentSlide];
      const target = track.scrollLeft + button.getBoundingClientRect().left +
        button.getBoundingClientRect().width / 2 -
        track.getBoundingClientRect().left - track.clientWidth / 2;
      track.scrollTo({left:target, behavior:motion()});
      if (live) live.textContent = String(currentSlide + 1).padStart(2, '0') + ' / ' + String(buttons.length).padStart(2, '0');
    };
    document.querySelector('[data-shots-prev]')?.addEventListener('click', () => goTo(centered() - 1));
    document.querySelector('[data-shots-next]')?.addEventListener('click', () => goTo(centered() + 1));
    let scrollFrame = 0;
    track.addEventListener('scroll', () => {
      if (scrollFrame) return;
      scrollFrame = requestAnimationFrame(() => {scrollFrame = 0; updateCount();});
    }, {passive:true});
    updateCount();
    const dialog=document.querySelector('[data-shot-dialog]');
    if (!dialog || !dialog.showModal) return;
    const big=dialog.querySelector('img'),caption=dialog.querySelector('[data-shot-label]');
    let current=0;
    const show=(i)=>{
      current=(i+buttons.length)%buttons.length;
      const b=buttons[current], src=b.dataset.imageSrc;
      big.src=src;big.alt=b.dataset.imageAlt || '';
      caption.textContent=b.dataset.imageLabel || '';
    };
    buttons.forEach((b,i)=>b.addEventListener('click',()=>{
      if(b.dataset.missing==='true')return;
      show(i);dialog.showModal();
    }));
    dialog.querySelector('[data-modal-close]')?.addEventListener('click',()=>dialog.close());
    dialog.querySelector('[data-modal-prev]')?.addEventListener('click',()=>show(current-1));
    dialog.querySelector('[data-modal-next]')?.addEventListener('click',()=>show(current+1));
    dialog.addEventListener('click',e=>{if(e.target===dialog)dialog.close()});
    dialog.addEventListener('keydown',e=>{
      if(e.key==='ArrowRight'){e.preventDefault();show(current+1)}
      else if(e.key==='ArrowLeft'){e.preventDefault();show(current-1)}
    });
  });
  /* Si aún no están los ficheros definitivos, mostrar un estado útil, no imágenes rotas. */
  document.querySelectorAll('img[data-fallback-icon]').forEach(img=>{
    img.addEventListener('error',()=>{
      const card=img.closest('[data-shot-card]');
      if(card) {
        card.classList.add('shot-unavailable');
        card.querySelector('[data-image-src]')?.setAttribute('data-missing','true');
        const placeholder=card.querySelector('.shot-placeholder');
        if(placeholder)placeholder.hidden=false;
      }
      img.hidden=true;
    },{once:true});
  });
  if('IntersectionObserver' in window && !reduceMotion.matches){
    const io=new IntersectionObserver(entries=>{
      entries.forEach(e=>{if(e.isIntersecting){e.target.classList.add('is-visible');io.unobserve(e.target)}});
    },{threshold:.08,rootMargin:'0px 0px 20px 0px'});
    document.querySelectorAll('.reveal').forEach(el=>io.observe(el));
  } else {
    document.querySelectorAll('.reveal').forEach(el=>el.classList.add('is-visible'));
  }
})();
