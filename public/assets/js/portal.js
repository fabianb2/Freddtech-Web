/* FREDDTECH — Portal dimensional de transición entre sitio y Juegos.
   Exclusivo en las direcciones /juegos/ <-> web principal, sin red ni dependencias. */
(() => {
  "use strict";
  const pathname = (p) => p.replace(/\/index\.html$/i, "/").replace(/\/+$/, "/");
  const isGames = pathname(location.pathname).startsWith("/juegos/");
  const reduceMotion = matchMedia("(prefers-reduced-motion: reduce)");
  const KEY = "freddtech-portal-v2";
  const EXIT_MS = 1050;
  const ARRIVE_MS = 650;
  let active = false, frame = 0, overlay = null;
  const storage = {
    set(value) { try { sessionStorage.setItem(KEY, JSON.stringify(value)); } catch (_) {} },
    take() {
      try { const raw = sessionStorage.getItem(KEY); sessionStorage.removeItem(KEY); return raw ? JSON.parse(raw) : null; }
      catch (_) { return null; }
    }
  };

  function buildOverlay(label) {
    const layer = document.createElement("div");
    layer.className = "ft-wormhole";
    layer.setAttribute("aria-hidden", "true");
    layer.innerHTML = '<canvas class="ft-wormhole-canvas"></canvas><span class="ft-wormhole-title"></span>';
    layer.querySelector(".ft-wormhole-title").textContent = label;
    document.body.append(layer);
    return layer;
  }

  function draw(canvas, p, direction) {
    const c = canvas.getContext("2d", { alpha: false });
    if (!c) return;
    const ratio = Math.min(devicePixelRatio || 1, 1.6);
    const width = Math.max(1, Math.round(innerWidth * ratio));
    const height = Math.max(1, Math.round(innerHeight * ratio));
    if (canvas.width !== width || canvas.height !== height) {
      canvas.width = width; canvas.height = height;
    }
    const cx = width * 0.5, cy = height * 0.5, unit = Math.min(width, height);
    const eased = p * p * (3 - 2 * p);
    const zoom = direction === "exit" ? eased : 1 - eased;
    c.fillStyle = "#050d1b";
    c.fillRect(0, 0, width, height);
    const bloom = c.createRadialGradient(cx, cy, 0, cx, cy, unit * 0.8);
    bloom.addColorStop(0, "rgba(36,191,214,.42)");
    bloom.addColorStop(.36, "rgba(29,80,157,.24)");
    bloom.addColorStop(1, "rgba(5,13,27,0)");
    c.fillStyle = bloom; c.fillRect(0, 0, width, height);
    const rings = 16;
    for (let i=0; i<rings; i++) {
      const depth = (i + 0.35) / rings;
      const radius = unit * (.04 + depth * .60) * (1 + zoom * 3.7);
      c.beginPath();
      c.ellipse(cx, cy, radius, radius * (.76 + .12 * Math.sin(i)), zoom * 2.1 + i * .18, 0, Math.PI * 2);
      const alpha = Math.max(.12, .76 - depth * .42);
      c.strokeStyle = i % 4 === 0 ? `rgba(255,209,126,${alpha})` : `rgba(91,235,235,${alpha})`;
      c.lineWidth = (1.3 + zoom * 2.2) * ratio;
      c.stroke();
    }
    for (let i=0; i<72; i++) {
      const angle = i * 2.39996 + zoom * 2.3;
      const spread = unit * (.04 + ((i * 19) % 73) / 73 * .59) * (1 + zoom * 3.1);
      const x = cx + Math.cos(angle) * spread, y = cy + Math.sin(angle) * spread * .76;
      const size = Math.max(.7, (i % 3 + 1) * ratio * (1 + zoom * .7));
      c.beginPath(); c.arc(x, y, size, 0, 2*Math.PI);
      c.fillStyle = i % 8 === 0 ? "rgba(255,214,143,.75)" : "rgba(149,245,237,.55)";
      c.fill();
    }
    const hole = c.createRadialGradient(cx, cy, unit*.02, cx, cy, unit*(.11 + zoom*.43));
    hole.addColorStop(0, "#03101e");
    hole.addColorStop(.28, "rgba(4,30,58,.96)");
    hole.addColorStop(.58, "rgba(22,154,194,.34)");
    hole.addColorStop(1, "rgba(35,170,205,0)");
    c.fillStyle = hole;
    c.beginPath();c.arc(cx, cy, unit*(.11 + zoom*.43), 0, Math.PI*2);c.fill();
    c.beginPath();c.ellipse(cx,cy,unit*(.085+zoom*.24),unit*(.06+zoom*.18),0,0,Math.PI*2);
    c.fillStyle = "#020916";c.fill();
  }

  function animate(direction, label, done) {
    active = true;
    overlay = buildOverlay(label);
    const canvas = overlay.querySelector("canvas");
    let start = null;
    const duration = direction === "exit" ? EXIT_MS : ARRIVE_MS;
    const paint = (now) => {
      if (start === null) start = now;
      const p = Math.min(1, (now - start)/duration);
      draw(canvas, p, direction);
      overlay.style.opacity = direction === "exit" ? String(Math.min(1, p * 9)) : String(Math.min(1, (1-p) * 5));
      if (p < 1) frame = requestAnimationFrame(paint);
      else {
        if (direction === "arrive") cleanup();
        done?.();
      }
    };
    frame = requestAnimationFrame(paint);
  }
  function cleanup() {
    cancelAnimationFrame(frame);
    if (overlay) { overlay.remove(); overlay = null; }
    active = false;
  }
  window.addEventListener("pageshow", (event) => { if (event.persisted) cleanup(); });

  // La llegada no se repite al refrescar ni al navegar dentro del portal.
  const pending = storage.take();
  if (pending && pending.to === pathname(location.pathname) && Date.now() - pending.at < 12000 && !reduceMotion.matches) {
    animate("arrive", isGames ? "FREDDTECH JUEGOS" : "FREDDTECH", () => {});
  }

  document.addEventListener("click", event => {
    if (active || event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    const a = event.target.closest("a[href]");
    if (!a || a.hasAttribute("download") || (a.target && a.target !== "_self")) return;
    let destination;
    try { destination = new URL(a.href, location.href); } catch (_) { return; }
    if (destination.origin !== location.origin) return;
    const to = pathname(destination.pathname);
    const shouldTransition = isGames ? to === "/" : to === "/juegos/";
    if (!shouldTransition || reduceMotion.matches) return;
    event.preventDefault();
    storage.set({ to, at: Date.now() });
    animate("exit", isGames ? "VOLVIENDO A FREDDTECH" : "ENTRANDO A FREDDTECH JUEGOS", () => {
      location.assign(destination.href);
    });
  });
})();
