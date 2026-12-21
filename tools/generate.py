#!/usr/bin/env python3
"""Regenera páginas estáticas FREDDTECH con solo la biblioteca estándar de Python.
Salida en public/. No publica ni interactúa con cuentas externas.
"""
from pathlib import Path
from html import escape
import hashlib
import base64
ROOT = Path(__file__).resolve().parent.parent / "public"
PLAY_URL = "https://play.google.com/store/apps/details?id=com.freddtech.dondequedo"

PLAY_URLS = {
    "box": PLAY_URL,
    "work": "https://play.google.com/store/apps/details?id=com.freddtech.mijornada",
    "history": "https://play.google.com/store/apps/details?id=com.freddtech.cuandolohice",
    "service": "https://play.google.com/store/apps/details?id=com.freddtech.mitecnico",
    "auto": "https://play.google.com/store/apps/details?id=com.freddtech.miautoaldia",
}

def play_button(key="box"):
    return f'<a href="{PLAY_URLS[key]}" class="btn btn-primary">Descargar en Google Play</a>'




def ic(name: str) -> str:
    return f'<svg class="icon" aria-hidden="true"><use href="{{{{ASSET}}}}assets/img/icons.svg#{escape(name)}"></use></svg>'


def link(label: str, path: str, klass: str = "", icon: str = "") -> str:
    return f'<a href="{{{{ROOT}}}}{path}" class="{klass}">{escape(label)} {ic(icon) if icon else ""}</a>'


def badge(text: str, kind: str = "blue") -> str:
    return f'<span class="badge badge-{kind}"><span class="bullet"></span>{escape(text)}</span>'


def breadcrumb(segments):
    parts = [link("Inicio", "")]
    for title, url in segments[:-1]:
        parts.append(ic("chevron"))
        parts.append(link(title, url))
    parts.append(ic("chevron"))
    parts.append(f'<span aria-current="page">{escape(segments[-1][0])}</span>')
    return '<nav aria-label="Ruta de navegación" class="breadcrumb">' + "".join(parts) + '</nav>'


def section_hero(label, heading, intro, bc=None):
    crumbs = breadcrumb(bc) if bc else ""
    return f'''<section class="page-hero"><div class="container">{crumbs}
    <span class="eyebrow"><span class="dot"></span>{label}</span>
    <h1>{heading}</h1><p>{intro}</p></div></section>'''



CATALOG = {
    'history': dict(name='¿Cuándo lo hice?', slug='cuando-lo-hice', icon='cuando-lo-hice.png', desc='Registra cuándo realizaste una actividad y consulta su historial para recordar la última vez.', quote='Recuerda la última vez.', features=[('Actividades a tu manera','Organiza actividades y categorías personalizadas.'),('Historial de registros','Consulta cuándo realizaste cada actividad.'),('Recordatorios','Recibe avisos para tus actividades.'),('Gestión sencilla','Edita, archiva y elimina registros con confirmación.')]),
    'work': dict(name='Control de Horas Laborales', slug='mi-jornada', icon='mi-jornada.png', desc='Registra entradas y salidas, organiza tus tramos de trabajo y consulta el tiempo de tu jornada.', quote='Tu tiempo de trabajo, más claro.', features=[('Entradas y salidas','Marca el inicio y fin de cada tramo de trabajo.'),('Varios tramos al día','Los descansos entre tramos no se suman al tiempo trabajado.'),('Historial por fecha','Consulta registros diarios y añade observaciones.'),('Jornada configurable','Configura tu jornada y revisa tus horas registradas.')]),
    'service': dict(name='TecniRuta', slug='tecniruta', icon='tecniruta.png', desc='Organiza clientes, equipos y servicios técnicos en campo, con agenda e informes de trabajo.', quote='Cada servicio, bien organizado.', features=[('Clientes y equipos','Organiza clientes, ubicaciones y equipos.'),('Agenda de servicios','Consulta citas, trabajos pendientes y próximas revisiones.'),('Registro del trabajo','Conserva diagnósticos, procedimientos, repuestos y fotografías.'),('Informes y copias','Genera informes PDF y copias de tus registros.')])
}

CATALOG['auto'] = {'name': 'Mi Auto al Día', 'slug': 'mi-auto-al-dia', 'icon': 'mi-auto-al-dia.png', 'desc': 'Organiza tus autos y motos, registra mantenimientos y consulta sus próximos avisos por fecha o kilometraje.', 'quote': 'El cuidado de tus vehículos, al día.', 'features': [('Autos y motos', 'Guarda tus vehículos con nombre, kilometraje y foto opcional.'), ('Historial de mantenimiento', 'Registra servicios, notas y fotografías en la ficha de cada vehículo.'), ('Avisos por fecha o kilometraje', 'Consulta los mantenimientos próximos y vencidos.'), ('Copias de seguridad', 'Conserva tus registros y fotos mediante copias manuales o copias privadas de Google Drive.')]}

def catalog_visual(key, style='app-visual', caption=True):
    app = CATALOG[key]
    cls = 'detail-art' if style == 'detail-art' else 'app-visual mint'
    return f'<div class="{cls}"><div class="app-symbol official-app-symbol"><img src="{{{{ASSET}}}}assets/img/{app["icon"]}" width="512" height="512" alt="Icono de {app["name"]}"></div></div>'


SCREENSHOTS = {
    'box': ['Inicio', 'Guardar un objeto', 'Filtros', 'Ajustes'],
    'work': ['Hoy', 'Registros', 'Calendario', 'Ajustes', 'Registro diario'],
    'history': ['Inicio', 'Historial', 'Actividades', 'Registrar actividad'],
    'service': ['Jornada', 'Nuevo servicio', 'Servicios', 'Clientes', 'Nuevo cliente', 'Perfil técnico', 'Configuración'],
    'auto': ['Inicio', 'Agregar vehículo', 'Tipos de vehículo', 'Ficha del vehículo', 'Registrar mantenimiento'],
}

def screenshot_gallery(key):
    name = '¿Dónde Quedó?' if key == 'box' else CATALOG[key]['name']
    total = len(SCREENSHOTS[key])
    cards = ''.join(
        f'<figure class="screenshot-card is-real-capture"><a href="{{{{ASSET}}}}assets/img/screenshots-v2/{key}/{i}.webp" aria-label="Ampliar: {escape(label)} de {escape(name)}">'
        f'<img src="{{{{ASSET}}}}assets/img/screenshots-v2/{key}/{i}.webp" alt="{escape(name)}: {escape(label)}" width="709" height="1434" loading="lazy" decoding="async"></a>'
        f'<figcaption>{escape(label)}</figcaption></figure>'
        for i, label in enumerate(SCREENSHOTS[key], 1)
    )
    return f'''<section class="section app-screenshots" id="capturas"><div class="container"><div class="app-gallery-heading"><div class="section-head"><span class="eyebrow">Conoce la app</span><h2>Explora la experiencia</h2><p>Desliza las imágenes o utiliza las flechas para descubrir cada pantalla.</p></div><div class="app-gallery-controls"><span class="app-gallery-counter" data-gallery-count aria-live="polite">01 / {total:02d}</span><button type="button" class="app-gallery-arrow" data-gallery-prev aria-label="Captura anterior">‹</button><button type="button" class="app-gallery-arrow" data-gallery-next aria-label="Captura siguiente">›</button></div></div><div class="app-gallery-track screenshot-grid" data-app-gallery tabindex="0" aria-label="Capturas de {escape(name)}">{cards}</div><p class="small muted screenshot-note">Capturas reales de la aplicación. Toca una imagen para verla en tamaño completo.</p></div></section>'''

FEATURE_DESIGN = {'box':{'heading':"Encuentra lo que necesitas, <span class=\"text-blue\">sin perder tiempo.</span>",'subtitle':"Guarda tus objetos, recuerda sus ubicaciones y vuelve a encontrarlos cuando los necesites.",'icons':["box","search","layers","bell"]},'history':{'heading':"Tus actividades, <span class=\"text-blue\">siempre presentes.</span>",'subtitle':"Registra lo que haces, consulta cuándo fue la última vez y organiza mejor tus rutinas.",'icons':["calendar","clock","bell","check"]},'work':{'heading':"Tu jornada más clara, <span class=\"text-blue\">de principio a fin.</span>",'subtitle':"Registra horarios y tramos de trabajo con información organizada para cada día.",'icons':["clock","layers","calendar","check"]},'auto':{'heading':"Cada mantenimiento, <span class=\"text-blue\">bajo control.</span>",'subtitle':"Organiza tus vehículos, consulta su historial y mantente al tanto de las próximas revisiones.",'icons':["layers","file","bell","shield"]},'service':{'heading':"Todo tu servicio técnico, <span class=\"text-blue\">bajo control.</span>",'subtitle':"Del registro de un equipo hasta la entrega del informe, organiza lo importante desde un solo lugar.",'icons':["layers","calendar","check","file"]}}

def catalog_detail(key):
    if key == 'box':
        app = dict(name='¿Dónde Quedó?', slug='donde-quedo', icon='donde-quedo-icon.png', desc='Recuerda dónde guardaste tus objetos y encuentra cada cosa cuando la necesites.', quote='Menos buscar, más vivir.', features=[('Registro de objetos','Guarda el nombre, una foto y los detalles de tus objetos.'),('Ubicación de guardado','Recuerda el lugar donde dejaste cada cosa.'),('Búsqueda sencilla','Consulta tus registros para encontrar lo que necesitas.'),('Recordatorios','Programa avisos para revisar tus objetos.')])
    else:
        app = CATALOG[key]
    state = 'Disponible en Google Play' if key in PLAY_URLS else 'Disponible en Google Play'
    action = play_button(key) if key in PLAY_URLS else '<a class="btn btn-primary" href="mailto:freddtech26@gmail.com">Contactar al equipo</a>'
    availability = 'Consulta la disponibilidad para tu dispositivo y región en Google Play.' if key in PLAY_URLS else 'La aplicación ya pasó a producción. Consulta la disponibilidad para tu dispositivo y región en Google Play.'
    design = FEATURE_DESIGN[key]
    feature_icons = design['icons']
    features = ''.join(
        f'<article class="feature"><div class="feature-topline"><span class="feature-illustration" aria-hidden="true">{ic(feature_icons[i-1])}</span>'
        f'<span class="feature-number">{i:02d} / 04</span></div><h3>{title}</h3><p>{text}</p></article>'
        for i,(title,text) in enumerate(app['features'],1)
    )
    section_class = 'section app-features app-features-premium'
    feature_header = f'<div class="section-head"><span class="eyebrow">Diseñada para simplificar</span><h2>{design["heading"]}</h2><p>{design["subtitle"]}</p></div>'
    return f'''<section class="app-detail-hero"><div class="container">{breadcrumb([('Aplicaciones','aplicaciones/'),(app['name'],'aplicaciones/'+app['slug']+'/')])}<div class="app-detail-intro"><div class="app-detail-copy">{badge(state,'green')}<h1>{app['name']}</h1><p class="app-detail-tagline">{app['quote']}</p><p class="app-detail-description">{app['desc']}</p><div class="buttons">{action}<a href="#capturas" class="btn btn-secondary">Explorar capturas {ic('arrow-right')}</a></div><p class="app-availability">{availability}</p></div><img class="app-detail-icon" src="{{{{ASSET}}}}assets/img/{app['icon']}" alt="Icono de {app['name']}" width="512" height="512"></div><nav class="app-detail-nav" aria-label="Secciones de la aplicación"><a href="#capturas">Capturas</a><a href="#funciones">Funciones</a><a href="#ayuda-app">Soporte</a></nav></div></section>''' + screenshot_gallery(key) + f'''<section class="{section_class}" id="funciones"><div class="container">{feature_header}<div class="feature-list">{features}</div></div></section><section class="app-help" id="ayuda-app"><div class="container"><div class="contact-card"><div><span class="eyebrow">Estamos para ayudarte</span><h2>¿Tienes alguna consulta?</h2><p>Indica el nombre de la app y cuéntanos cómo podemos ayudarte.</p></div><a class="btn btn-secondary" href="mailto:freddtech26@gmail.com">freddtech26@gmail.com {ic('arrow-up-right')}</a></div></div></section>'''


def app_visual(which, style="app-visual", caption=True):
    if which in CATALOG:
        return catalog_visual(which, style, caption)
    if which == 'box':
        cls = 'detail-art' if style == 'detail-art' else 'app-visual mint'
        cap = '' if caption and style != 'detail-art' else ''
        return f'<div class="{cls}" aria-label="Icono oficial de ¿Dónde Quedó?"><div class="app-symbol official-app-symbol"><img src="{{{{ASSET}}}}assets/img/donde-quedo-icon.png" width="512" height="512" alt="Icono de ¿Dónde Quedó?: una caja sonriente sobre fondo azul"></div>{cap}</div>'
    mint = which == 'box'
    icon = 'box' if mint else 'calendar'
    cls = 'mint' if mint else 'peach'
    if style == 'detail-art':
        return f'<div class="detail-art {"" if mint else "peach"}" aria-label="Ilustración conceptual, no es un icono ni captura oficial"><div class="app-symbol">{ic(icon)}</div></div>'
    cap = '<span class="visual-caption">Ilustración conceptual</span>' if caption else ''
    return f'<div class="app-visual {cls}" aria-label="Ilustración conceptual, no es un icono oficial"><div class="app-symbol">{ic(icon)}</div>{cap}</div>'


def app_card(which):
    if which in CATALOG:
        app = CATALOG[which]
        name, status, kind, quote, desc, url = app['name'], ('Disponible en Google Play' if which in PLAY_URLS else 'Disponible en Google Play'), ('green'), app['quote'], app['desc'], 'aplicaciones/'+app['slug']+'/'
    elif which == 'box':
        name, status, kind, quote, desc, url = '¿Dónde Quedó?', 'Disponible en Google Play', 'blue', 'Menos buscar, más vivir.', 'Recuerda dónde guardaste tus objetos y encuentra cada cosa cuando la necesites.', 'aplicaciones/donde-quedo/'
    else:
        name, status, kind, quote, desc, url = '¿Cuánto Queda?', 'En planificación', 'peach', 'Menos desperdicio, más ahorro.', 'Organiza productos, revisa fechas de caducidad y recibe alertas antes de su vencimiento.', 'aplicaciones/cuanto-queda/'
    return f'''<article class="app-card">{app_visual(which)}<div class="card-content">{badge(status,kind)}<h3>{name}</h3><p>{desc}</p>
      <div class="card-bottom"><strong>{quote}</strong>{link('Ver detalles',url,'','arrow-right')}</div>{play_button(which) if which in PLAY_URLS else (('<a class="btn btn-secondary" href="mailto:freddtech26@gmail.com?subject=Consulta%20de%20descarga%20' + app['slug'] + '">Consultar descarga</a>') if which in CATALOG else '')}</div></article>'''


def foot_note():
    return '<p class="small muted">FREDDTECH no solicita datos personales desde esta web en su versión inicial. No se utilizan formularios ni herramientas de seguimiento.</p>'


def home():
    return f'''<section class="hero"><div class="container hero-grid"><div class="hero-copy">
      <span class="eyebrow"><span class="dot"></span> Tecnología útil, todos los días</span>
      <h1>Pequeñas apps.<br><span class="text-blue">Grandes soluciones.</span></h1>
      <p class="hero-description">Desarrollamos herramientas sencillas e intuitivas para resolver problemas reales de la vida cotidiana. Menos complicaciones, más tiempo para ti.</p>
      <div class="buttons">{link('Explorar aplicaciones','aplicaciones/','btn btn-primary','arrow-right')}{link('Conoce FREDDTECH','nosotros/','btn btn-secondary')}</div>
      <div class="hero-meta"><span>{ic('check')} Diseño intuitivo</span><span>{ic('check')} Soluciones prácticas</span><span>{ic('check')} Tecnología accesible</span></div>
    </div><div class="hero-art hero-real-preview" aria-label="Vista previa de la aplicación ¿Dónde Quedó?">
      <div class="art-halo"></div>
      <a class="hero-preview-link" href="{{{{ROOT}}}}aplicaciones/donde-quedo/#capturas" aria-label="Ver capturas de la aplicación ¿Dónde Quedó?">
        <img class="hero-preview-image" src="{{{{ASSET}}}}assets/img/screenshots/box/1.webp" width="900" height="1600" alt="Imagen de presentación de la interfaz de ¿Dónde Quedó?" loading="eager" decoding="async">
      </a>
      <div class="float-note note-one" aria-hidden="true"><span class="note-symbol">{ic('spark')}</span><span class="note-words"><strong>Menos estrés</strong><small>Todo más sencillo</small></span></div>
      <div class="float-note note-two" aria-hidden="true"><span class="note-symbol">{ic('check')}</span><span class="note-words"><strong>Más tranquilidad</strong><small>Pequeñas soluciones</small></span></div>
      <a class="hero-preview-caption" href="{{{{ROOT}}}}aplicaciones/donde-quedo/#capturas">Ver capturas de ¿Dónde Quedó?</a></div></div></section>
    <div class="trust-strip"><div class="container trust-grid"><span class="trust-lead">Así entendemos la tecnología</span>
       <span class="trust-item">{ic('bolt')} Simple de usar</span><span class="trust-item">{ic('heart')} Pensada para personas</span><span class="trust-item">{ic('shield')} Privacidad consciente</span>
    </div></div>
    <section class="section" id="aplicaciones"><div class="container"><div class="section-head"><span class="eyebrow">01 / Nuestras aplicaciones</span>
      <h2>Apps que hacen tu día <span class="text-blue">más fácil.</span></h2><p>Cada proyecto empieza con una necesidad cotidiana y una pregunta: ¿cómo podemos resolverla de forma más simple?</p></div>
      <div class="app-grid">{app_card('box')}{''.join(app_card(key) for key in CATALOG)}</div>
      <div class="space-top-27">{link('Conocer todas las aplicaciones','aplicaciones/','btn btn-plain','arrow-right')}</div>
    </div></section>
    <aside class="ad-section" aria-label="Publicidad"><div class="container"><p class="ad-label">Publicidad</p><ins class="adsbygoogle" data-ad-client="ca-pub-1728686227442320" data-ad-slot="1959689089" data-ad-format="auto" data-full-width-responsive="true"></ins></div></aside>
    <section class="section band"><div class="container band-grid"><div><span class="eyebrow eyebrow-light">02 / Nuestro enfoque</span>
      <h2>La tecnología debería ayudarte, no complicarte.</h2>
      <p>En FREDDTECH creemos que la mejor aplicación no es la que más funciones tiene, sino la que resuelve bien lo que necesitas.</p>
      {link('Nuestra filosofía','nosotros/','btn btn-secondary','arrow-right')}</div>
      <div class="value-list">
        <div class="value-row"><span class="value-icon">{ic('search')}</span><div><h3>Problemas reales</h3><p>Partimos de situaciones que ocurren todos los días.</p></div></div>
        <div class="value-row"><span class="value-icon">{ic('bolt')}</span><div><h3>Experiencias simples</h3><p>Interacciones directas, claras y sin pasos innecesarios.</p></div></div>
        <div class="value-row"><span class="value-icon">{ic('shield')}</span><div><h3>Confianza y cuidado</h3><p>Buenas prácticas de privacidad, calidad y seguridad.</p></div></div>
      </div></div></section>
    <section class="section"><div class="container"><div class="section-head"><span class="eyebrow">03 / Mantente al día</span><h2>Lo nuevo en <span class="text-blue">FREDDTECH.</span></h2>
       <p>Descubre los lanzamientos, mejoras y novedades de nuestras aplicaciones.</p></div>
       <div class="news-list"><article class="news-card"><span class="kicker">Novedades · Diciembre de 2026</span><h3>Nuevas aplicaciones en el catálogo FREDDTECH</h3><p>¿Cuándo lo hice?, Mi Auto al Día y TecniRuta ya pasaron a producción. Explora sus funciones y consulta la disponibilidad de cada app.</p></article>
       <article class="news-card"><span class="kicker">Disponible en Google Play</span><h3>Control de Horas Laborales</h3><p>Control de Horas Laborales ya está disponible en Google Play. ¿Cuándo lo hice?, TecniRuta y Mi Auto al Día ya han sido publicadas en Google Play.</p></article></div>
       <div class="space-top-25">{link('Ver novedades','novedades/','btn btn-plain','arrow-right')}</div></div></section>
    <section class="cta-section"><div class="container"><div class="cta-panel"><div><span class="eyebrow">Hablemos de soluciones</span><h2>¿Tienes una idea o necesitas ayuda?</h2><p>Encuentra respuestas, consulta el estado de nuestras apps y descubre cómo contactar con el equipo.</p></div>
      {link('Ir a soporte','soporte/','btn btn-primary','arrow-right')}</div></div></section>'''


def applications():
    """Catálogo de cinco apps: cuadrícula limpia de iconos y descarga directa."""
    return '''
<section class="apps-page-intro"><div class="container"><nav aria-label="Ruta de navegación" class="breadcrumb"><a href="../">Inicio</a><svg class="icon" aria-hidden="true"><use href="../assets/img/icons.svg#chevron"></use></svg><span aria-current="page">Aplicaciones</span></nav><span class="eyebrow"><span class="dot"></span>FREDDTECH APPS</span><h1>Apps para hacer tu día <span class="text-blue">más fácil.</span></h1><p>Herramientas prácticas, diseñadas para simplificar lo cotidiano.</p></div></section>
<section class="apps-available" aria-labelledby="available-title"><div class="container"><div class="apps-section-heading"><div><span class="apps-section-kicker"><span class="product-dot" aria-hidden="true"></span> 5 APLICACIONES PUBLICADAS</span><h2 id="available-title">Disponibles ahora en Google Play</h2><p>Cinco soluciones para organizar tu día. Descubre sus funciones y elige la que necesitas.</p></div></div><div class="apps-featured-grid premium-apps-grid">
<article class="product-feature-card premium-app-card premium-app-1"><div class="product-feature-art"><img class="product-feature-icon" src="../assets/img/donde-quedo-icon.png" width="512" height="512" alt="Icono de ¿Dónde Quedó?" loading="lazy"></div><div class="product-feature-info"><span class="product-availability"><span aria-hidden="true" class="product-dot"></span>Disponible en Google Play</span><h3>¿Dónde Quedó?</h3><p>Guarda dónde dejaste tus objetos y encuéntralos sin perder tiempo.</p><div class="product-feature-actions"><a class="btn btn-primary" href="https://play.google.com/store/apps/details?id=com.freddtech.dondequedo" target="_blank" rel="noopener noreferrer" aria-label="Descargar ¿Dónde Quedó? en Google Play">Descargar en Google Play <svg class="icon" aria-hidden="true"><use href="../assets/img/icons.svg#arrow-right"></use></svg></a><a class="product-detail-link" href="donde-quedo/">Ver detalles</a></div></div></article>
<article class="product-feature-card premium-app-card premium-app-2"><div class="product-feature-art"><img class="product-feature-icon" src="../assets/img/mi-jornada.png" width="512" height="512" alt="Icono de Control de Horas Laborales" loading="lazy"></div><div class="product-feature-info"><span class="product-availability"><span aria-hidden="true" class="product-dot"></span>Disponible en Google Play</span><h3>Control de Horas Laborales</h3><p>Registra tus horarios, controla tus horas trabajadas y mantén tu jornada organizada.</p><div class="product-feature-actions"><a class="btn btn-primary" href="https://play.google.com/store/apps/details?id=com.freddtech.mijornada" target="_blank" rel="noopener noreferrer" aria-label="Descargar Control de Horas Laborales en Google Play">Descargar en Google Play <svg class="icon" aria-hidden="true"><use href="../assets/img/icons.svg#arrow-right"></use></svg></a><a class="product-detail-link" href="mi-jornada/">Ver detalles</a></div></div></article>
<article class="product-feature-card premium-app-card premium-app-3"><div class="product-feature-art"><img class="product-feature-icon" src="../assets/img/cuando-lo-hice.png" width="512" height="512" alt="Icono de ¿Cuándo lo hice?" loading="lazy"></div><div class="product-feature-info"><span class="product-availability"><span aria-hidden="true" class="product-dot"></span>Disponible en Google Play</span><h3>¿Cuándo lo hice?</h3><p>Recuerda cuándo realizaste tus actividades y consulta sus registros.</p><div class="product-feature-actions"><a class="btn btn-primary" href="https://play.google.com/store/apps/details?id=com.freddtech.cuandolohice" target="_blank" rel="noopener noreferrer" aria-label="Descargar ¿Cuándo lo hice? en Google Play">Descargar en Google Play <svg class="icon" aria-hidden="true"><use href="../assets/img/icons.svg#arrow-right"></use></svg></a><a class="product-detail-link" href="cuando-lo-hice/">Ver detalles</a></div></div></article>
<article class="product-feature-card premium-app-card premium-app-4"><div class="product-feature-art"><img class="product-feature-icon" src="../assets/img/tecniruta.png" width="512" height="512" alt="Icono de TecniRuta" loading="lazy"></div><div class="product-feature-info"><span class="product-availability"><span aria-hidden="true" class="product-dot"></span>Disponible en Google Play</span><h3>TecniRuta</h3><p>Organiza clientes, equipos y servicios técnicos desde un solo lugar.</p><div class="product-feature-actions"><a class="btn btn-primary" href="https://play.google.com/store/apps/details?id=com.freddtech.mitecnico" target="_blank" rel="noopener noreferrer" aria-label="Descargar TecniRuta en Google Play">Descargar en Google Play <svg class="icon" aria-hidden="true"><use href="../assets/img/icons.svg#arrow-right"></use></svg></a><a class="product-detail-link" href="tecniruta/">Ver detalles</a></div></div></article>
<article class="product-feature-card premium-app-card premium-app-5"><div class="product-feature-art"><img class="product-feature-icon" src="../assets/img/mi-auto-al-dia.png" width="512" height="512" alt="Icono de Mi Auto al Día" loading="lazy"></div><div class="product-feature-info"><span class="product-availability"><span aria-hidden="true" class="product-dot"></span>Disponible en Google Play</span><h3>Mi Auto al Día</h3><p>Registra mantenimientos y controla los próximos cuidados de tus vehículos.</p><div class="product-feature-actions"><a class="btn btn-primary" href="https://play.google.com/store/apps/details?id=com.freddtech.miautoaldia" target="_blank" rel="noopener noreferrer" aria-label="Descargar Mi Auto al Día en Google Play">Descargar en Google Play <svg class="icon" aria-hidden="true"><use href="../assets/img/icons.svg#arrow-right"></use></svg></a><a class="product-detail-link" href="mi-auto-al-dia/">Ver detalles</a></div></div></article>
</div></div></section>
<aside class="apps-games-promo" aria-label="FREDDTECH Juegos"><div class="container"><div class="apps-games-inner"><div class="apps-games-pictograms" aria-hidden="true"><img src="../assets/img/pasaporte-icon-nuevo-512.png" width="512" height="512" alt=""><img src="../assets/img/relight/ReLight-icon-generador-512.png" width="512" height="512" alt=""><img src="../assets/img/alchemy-lab-concept.svg" width="512" height="512" alt=""></div><div class="apps-games-copy"><span class="apps-games-kicker">FREDDTECH JUEGOS · OTRO UNIVERSO</span><strong>Las aventuras también tienen su lugar.</strong><span>Viaja con Pasaporte, enciende ReLight y descubre Alquimia.</span></div><a class="apps-games-link" href="../juegos/">Entrar a Juegos <span aria-hidden="true">↗</span></a></div></div></aside>
'''


def app_detail(which):
    return catalog_detail(which)


def about():
    return section_hero('Sobre FREDDTECH','Tecnología que <span class="text-blue">sirve para algo.</span>','FREDDTECH es una marca enfocada en desarrollar microaplicaciones y herramientas Android que solucionan necesidades específicas con sencillez y claridad.',[('Sobre FREDDTECH','nosotros/')]) + f'''<section class="section"><div class="container detail-grid"><div><span class="eyebrow">Nuestra filosofía</span><h2>Primero la necesidad. Después, la app.</h2><p>Creemos en soluciones digitales accesibles, de uso intuitivo y que aporten valor en pequeños momentos del día.</p><p>No se trata de sumar funciones sin sentido, sino de reducir pasos, ahorrar tiempo y ofrecer una experiencia agradable.</p></div>
    <div class="detail-art" aria-label="Representación abstracta de herramientas digitales"><div class="app-symbol">{ic('spark')}</div></div></div></section>
    <section class="section section-warm"><div class="container"><div class="section-head"><span class="eyebrow">Lo que nos guía</span><h2>Tres principios claros.</h2></div><div class="three-grid">
    <article class="mini-card"><span class="mini-icon">{ic('search')}</span><h3>Utilidad cotidiana</h3><p>Resolver problemas concretos con soluciones fáciles de entender.</p></article>
    <article class="mini-card"><span class="mini-icon">{ic('heart')}</span><h3>Personas primero</h3><p>Diseñar experiencias que se adapten a la vida real.</p></article>
    <article class="mini-card"><span class="mini-icon">{ic('shield')}</span><h3>Confianza</h3><p>Cuidar la calidad, la claridad y la privacidad desde el desarrollo.</p></article>
    </div></div></section>'''


def support():
    faqs = [
      ('¿Puedo descargar «¿Dónde Quedó?»?', 'Sí. Visita <a href="https://play.google.com/store/apps/details?id=com.freddtech.dondequedo">la ficha de ¿Dónde Quedó? en Google Play</a> para descargarla y consultar la disponibilidad en tu dispositivo o región.'),
      ('¿Puedo descargar Control de Horas Laborales?', 'Sí. Visita <a href="https://play.google.com/store/apps/details?id=com.freddtech.mijornada">Control de Horas Laborales en Google Play</a> para descargarla y consultar la disponibilidad en tu dispositivo.'),
      ('¿Cómo consulto las aplicaciones en producción?', '¿Cuándo lo hice?, TecniRuta y Mi Auto al Día ya han sido publicadas en Google Play. Consulta su disponibilidad actual o escribe al equipo para más información. Escribe a <a href="mailto:freddtech26@gmail.com">freddtech26@gmail.com</a> para consultar.'),
      ('¿Cómo solicito una nueva función?', 'Envía tu propuesta a <a href="mailto:freddtech26@gmail.com">freddtech26@gmail.com</a> e indica a qué aplicación corresponde.'),
      ('¿Cómo puedo reportar un error?', 'Escribe a <a href="mailto:freddtech26@gmail.com">freddtech26@gmail.com</a> e indica la aplicación, el problema, el modelo de dispositivo y los pasos para reproducirlo. No envíes contraseñas ni información sensible.'),
      ('¿Dónde encuentro la política de privacidad?', 'La sección Privacidad incluye un apartado independiente para cada aplicación. Enlazaremos allí los documentos oficiales una vez confirmados.'),
      ('¿Cómo obtengo ayuda con una compra Plus?', 'Para consultas sobre compras o restauración de beneficios, escribe a <a href="mailto:freddtech26@gmail.com">freddtech26@gmail.com</a>. Nunca compartas credenciales de Google Play.')
    ]
    items = ''.join(f'<details class="faq-item"><summary>{q}</summary><p>{a}</p></details>' for q,a in faqs)
    return section_hero('Centro de soporte','Estamos aquí para <span class="text-blue">hacerlo simple.</span>','Consulta respuestas frecuentes y encuentra los canales de asistencia para nuestras aplicaciones.',[('Soporte','soporte/')]) + f'''<section class="section"><div class="container"><div class="section-head"><span class="eyebrow">Preguntas frecuentes</span><h2>Respuestas sin complicaciones.</h2></div>
      <div class="faq-grid">{items}</div></div></section>
      <section class="section section-warm"><div class="container"><div class="section-head"><span class="eyebrow">Contacta con FREDDTECH</span><h2>¿Necesitas ayuda específica?</h2><p>Escríbenos al correo oficial de soporte. El enlace abrirá tu aplicación de correo; revisa y envía el mensaje desde allí. Si no tienes una aplicación configurada, copia la dirección en tu servicio de correo.</p></div>
      <div class="contact-card"><div><h3>Correo de soporte</h3><p><a href="mailto:freddtech26@gmail.com">freddtech26@gmail.com</a></p></div><a class="btn btn-primary" href="mailto:freddtech26@gmail.com">Escribir un correo</a></div>
      <p class="small space-top-19">Para preparar un reporte, anota el nombre de la app, versión, dispositivo y una descripción del problema. Evita adjuntar datos sensibles.</p></div></section>'''


def privacy():
    return section_hero('Privacidad y documentación','Información clara.<br><span class="text-blue">Confianza real.</span>','Cada aplicación contará con su documentación de privacidad individual, publicada solo cuando sus textos y enlaces oficiales estén confirmados.',[('Privacidad','privacidad/')]) + f'''<section class="section"><div class="container"><div class="section-head"><span class="eyebrow">Documentos por aplicación</span><h2>Privacidad de la web y las aplicaciones.</h2><p>Consulta cómo tratamos la información al visitar este sitio.</p>{link('Privacidad y cookies de la web','privacidad/web/','btn btn-primary','arrow-right')}</div>
      <div class="policy-grid"><article class="policy-card">{badge('Disponible en Google Play','blue')}<h3 class="space-top-17">¿Dónde Quedó?</h3><p>Área reservada para la política oficial de privacidad de «¿Dónde Quedó?». Este sitio no sustituye el documento legal publicado para la app.</p>{link('Ver apartado de privacidad','privacidad/donde-quedo/','btn btn-secondary','arrow-right')}</article>
      <article class="policy-card"><span class="badge badge-blue"><span class="bullet"></span>FREDDTECH APPS</span><h3 class="space-top-17">¿Cuándo lo hice?</h3><p>Política de privacidad de registros, recordatorios, respaldos en Google Drive, anuncios y compras.</p><a href="{{{{ROOT}}}}privacidad-cuandolohice.html" class="btn btn-secondary">Ver política de privacidad</a></article>
      <article class="policy-card"><span class="badge badge-blue"><span class="bullet"></span>FREDDTECH JUEGOS</span><h3 class="space-top-17">Sopa de Letras: Pasaporte / Word Search: Passport</h3><p>Política de privacidad del juego y solicitud de eliminación de cuenta, en español e inglés.</p><a href="{{{{ROOT}}}}privacidad/pasaporte-de-letras/" class="btn btn-secondary">Ver política de privacidad</a></article>
      <article class="policy-card"><span class="badge badge-blue"><span class="bullet"></span>FREDDTECH JUEGOS</span><h3 class="space-top-17">ReLight: Puzles de energía / Energy Puzzles</h3><p>Política de privacidad del juego y solicitud de eliminación de cuenta, en español e inglés.</p><a href="{{{{ROOT}}}}privacidad/relight/" class="btn btn-secondary">Ver política de privacidad</a></article>
      </div>
      <div class="status-info page-bottom"><strong>Importante:</strong> las secciones informativas pendientes no constituyen una política de privacidad legal. Antes de publicar un documento definitivo, verifica su contenido y enlace oficial.</div>
    </div></section>'''



def privacy_web():
    return section_hero('Privacidad de FREDDTECH WEB','Tu privacidad, <span class="text-blue">con claridad.</span>','Información sobre la navegación en este sitio, el contacto de soporte y la futura publicidad.',[('Privacidad','privacidad/'),('Privacidad de la web','privacidad/web/')]) + '''<section class="section"><div class="container content-block">
      <p class="small">Última actualización: 5 de noviembre de 2026.</p>
      <h2>Quién gestiona este sitio</h2><p>FREDDTECH publica información sobre sus aplicaciones en freddtech-web.pages.dev. Para consultas sobre privacidad o soporte, escribe a <a href="mailto:freddtech26@gmail.com">freddtech26@gmail.com</a>.</p>
      <h2>Información al navegar</h2><p>La web no tiene registro de usuarios, compras ni formularios de contacto. No incorpora Google Analytics. La página de Inicio incluye el código de Google AdSense y un bloque publicitario adaptable; su disponibilidad depende de la aprobación y del servicio de Google. La etiqueta de verificación de AdSense y el archivo ads.txt identifican nuestra cuenta de editor; por sí solos no muestran anuncios ni instalan cookies.</p>
      <p>Cloudflare Pages aloja y entrega el sitio. Al solicitar una página, su infraestructura procesa datos técnicos como la dirección IP, la URL solicitada y datos del navegador para entregar el contenido y proteger el servicio. Consulta la <a href="https://www.cloudflare.com/privacypolicy/">política de privacidad de Cloudflare</a> para conocer su tratamiento de datos.</p>
      <h2>Cuando nos escribes</h2><p>Los enlaces de correo abren tu aplicación o servicio de correo. Si envías un mensaje, recibimos la dirección del remitente y la información que incluyas para responder a tu consulta. El servicio de correo utilizado es Gmail, de Google. No envíes contraseñas, información de pago ni otros datos sensibles.</p>
      <p>Conservamos los mensajes mientras sean necesarios para atender la consulta y sus seguimientos o cumplir obligaciones aplicables. Puedes solicitar su eliminación escribiendo al mismo correo; atenderemos la solicitud en la medida que corresponda.</p>
      <h2>Publicidad y cookies</h2><p>Este sitio utiliza Google AdSense en Inicio. Hemos publicado un mensaje de consentimiento de Google para los visitantes a quienes corresponda. La integración está instalada; Google determina la disponibilidad de anuncios según la aprobación del sitio, las opciones de privacidad y la disponibilidad publicitaria.</p>
      <p>Google y sus proveedores publicitarios pueden utilizar cookies o almacenamiento similar para servir y medir anuncios, prevenir fraude y, cuando exista el consentimiento correspondiente, personalizar la publicidad a partir de visitas a este y otros sitios. Estos servicios pueden procesar identificadores, dirección IP, información del navegador e interacciones con anuncios.</p>
      <p>Puedes conocer <a href="https://policies.google.com/technologies/partner-sites?hl=es">cómo usa Google los datos de sitios asociados</a>, consultar su <a href="https://policies.google.com/privacy?hl=es">política de privacidad</a> y gestionar la personalización en <a href="https://myadcenter.google.com/">Mi centro de anuncios</a>. También puedes gestionar las cookies desde tu navegador.</p>
      <h2>Tus opciones y solicitudes</h2><p>Los visitantes a quienes corresponda verán el mensaje de consentimiento de Google y podrán aceptar, rechazar o gestionar sus opciones. Para cambiar esa decisión, visita <a href="../../#opciones-privacidad">Opciones de privacidad en Inicio</a>: el botón de gestión aparece cuando Google informa que su panel de consentimiento está disponible. Google también puede mostrar su propio enlace de opciones de privacidad. Si bloqueas los servicios de Google, el panel puede no cargarse; puedes gestionar las cookies desde tu navegador o contactarnos.</p>
      <p>Para solicitar acceso, corrección o eliminación de información que nos hayas enviado, o plantear una consulta sobre su uso, contacta con freddtech26@gmail.com. Revisaremos tu solicitud y los derechos que correspondan según la normativa aplicable.</p>
      <h2>Enlaces y aplicaciones</h2><p>Los servicios externos tienen sus propias políticas. Esta información se refiere al sitio web; las aplicaciones Android tienen su documentación independiente, accesible desde la sección Privacidad. Las condiciones de una aplicación no se sustituyen por esta página.</p>
      <h2>Cambios</h2><p>Actualizaremos esta página cuando cambien los servicios o el tratamiento de información, indicando la fecha de modificación.</p>
      </div></section>'''


def privacy_app(which):
    is_box = which == 'box'
    name = '¿Dónde Quedó?' if is_box else '¿Cuánto Queda?'
    text = ('Esta sección está preparada para enlazar la política de privacidad oficial existente de la aplicación. Por seguridad, el enlace se incorporará cuando se verifique su dirección actual y su contenido.' if is_box else 'La política específica se redactará cuando estén definidas las funcionalidades y el tratamiento de datos reales de la aplicación.')
    return section_hero('Documentación de privacidad',f'Privacidad de <span class="text-blue">{name}</span>',text,[('Privacidad','privacidad/'),(name,'privacidad/'+('donde-quedo/' if is_box else 'cuanto-queda/'))]) + f'''<section class="section"><div class="container content-block"><div class="info-box"><h2>Documento oficial pendiente de incorporar</h2>
      <p>{text}</p><p>No se presenta una política inventada ni se afirma que este texto cumpla requisitos legales o de Google Play.</p>
      <p>Al confirmar el documento oficial, puede añadirse aquí un enlace externo y una fecha de actualización comprobada.</p></div>
      <div class="page-bottom">{link('Volver a privacidad','privacidad/','btn btn-secondary','arrow-right')}</div></div></section>'''


def news():
    return section_hero('Novedades','Ideas que avanzan.<br><span class="text-blue">Apps que evolucionan.</span>','Un espacio para comunicar futuros lanzamientos, mejoras y noticias reales de nuestras aplicaciones.',[('Novedades','novedades/')]) + f'''<section class="section"><div class="container"><div class="news-list">
       <article class="news-card"><span class="kicker">FREDDTECH JUEGOS · Diciembre de 2026</span><h3>ReLight ya tiene su galería de imágenes</h3><p>Conoce ReLight a través de imágenes de inicio, mundos, tienda, logros y personalización.</p><a class="btn btn-secondary" href="../juegos/pasaporte/">Explorar ReLight</a></article>
       <article class="news-card"><span class="kicker">Disponible en Google Play</span><h3>Control de Horas Laborales</h3><p>Control de Horas Laborales ya está disponible en Google Play. ¿Cuándo lo hice?, TecniRuta y Mi Auto al Día ya han sido publicadas en Google Play.</p></article>
       <article class="news-card"><span class="kicker">Aplicación · Disponible en Google Play</span><h3>¿Dónde Quedó?</h3><p>La app Android que ayuda a recordar dónde se guardaron los objetos ya está disponible en Google Play.</p></article>
       <article class="news-card"><span class="kicker">Disponible en Google Play</span><h3>Mi Auto al Día</h3><p>Una bitácora para autos y motos: mantenimientos, kilometraje y avisos. Ya está publicada.</p></article>
       <article class="news-card"><span class="kicker">Próximas publicaciones</span><h3>Actualizaciones verificadas</h3><p>Publicaremos fechas y enlaces solo cuando existan anuncios oficiales confirmados. No se muestran cifras de usuarios ni estadísticas inventadas.</p></article>
      </div></div></section>'''


def terms():
    return section_hero('Información legal','Términos de uso <span class="text-blue">en preparación.</span>','Este apartado está reservado para la publicación de los términos de uso oficiales del sitio y, cuando corresponda, de los productos FREDDTECH.',[('Términos de uso','terminos/')]) + f'''<section class="section"><div class="container content-block"><div class="info-box"><h2>Aún no se ha publicado un documento legal definitivo</h2>
      <p>La versión inicial de esta web es informativa, sin cuentas, compras ni formularios de envío. Los términos definitivos requieren revisión antes de su publicación.</p>
      <p>Este aviso de preparación no sustituye unos términos de uso ni constituye asesoría legal.</p></div></div></section>'''


def render_page(slug, title, description, body, active=''):
    depth = len([p for p in slug.strip('/').split('/') if p])
    root = '../' * depth or './'
    normal_policy = "default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'none'; form-action 'none'"
    if slug == '':
        bootstrap = "document.addEventListener('DOMContentLoaded',()=>{for(const src of ['./assets/js/site.js','./assets/js/ads.js']){const s=document.createElement('script');s.src=src;document.head.appendChild(s);}});"
        digest = base64.b64encode(hashlib.sha256(bootstrap.encode()).digest()).decode()
        page_policy = f"script-src 'sha256-{digest}' 'strict-dynamic' 'unsafe-eval'; style-src 'self' 'unsafe-inline'; form-action 'none'"
        page_scripts = f'<script>{bootstrap}</script>'
    else:
        page_policy = normal_policy
        page_scripts = f'<script src="{root}assets/js/site.js?v=phone-3d-2" defer></script>'
    nav_entries = [('Inicio','', 'home'),('Aplicaciones','aplicaciones/','apps'),('Nosotros','nosotros/','about'),('Novedades','novedades/','news'),('Soporte','soporte/','support')]
    nav = ''.join(f'<a class="nav-link {"nav-cta" if key=="support" else ""}" href="{root}{path}" {"aria-current=\"page\"" if active == key else ""}>{name}</a>' for name,path,key in nav_entries)
    html = f'''<!doctype html><html lang="es"><head>
  <meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="theme-color" content="#F9F6F1"><meta name="color-scheme" content="light">
  <meta name="description" content="{escape(description,quote=True)}">
  <meta name="robots" content="index,follow">
  <meta name="google-adsense-account" content="ca-pub-1728686227442320">
  <meta property="og:type" content="website"><meta property="og:title" content="{escape(title,quote=True)}">
  <meta property="og:description" content="{escape(description,quote=True)}"><meta property="og:locale" content="es_EC">
  <title>{escape(title)}</title>
  <link rel="icon" type="image/svg+xml" href="{root}assets/img/freddtech-symbol.svg?v=curva-1">
  <link rel="stylesheet" href="{root}assets/css/styles.css{'?v=home-compact-1' if slug == '' else ''}">
  <meta http-equiv="Content-Security-Policy" content="{page_policy}">
  {page_scripts}
</head><body><a class="skip-link" href="#contenido">Saltar al contenido</a>
  <header class="site-header"><div class="container nav-shell"><a class="brand" href="{root}" aria-label="FREDDTECH, volver al inicio">
    <img class="brand-symbol" src="{root}assets/img/freddtech-symbol.svg?v=curva-1" width="44" height="44" alt=""><span class="brand-label">FREDD<span class="brand-highlight">TECH</span><span class="brand-caption">Pequeñas apps. Grandes soluciones.</span></span></a>
    <button class="menu-toggle" type="button" aria-label="Abrir menú de navegación" aria-expanded="false" aria-controls="navegacion" data-menu-toggle>{ic('menu')}</button>
    <nav class="nav-links" id="navegacion" data-main-nav aria-label="Navegación principal">{nav}</nav>
  </div></header>
  <main id="contenido"{' class="apps-curated-page"' if slug == 'aplicaciones' else (' class="home-page"' if slug == '' else '')}>{body}</main>
  {('<div class="container privacy-options" id="opciones-privacidad"><button class="btn btn-secondary" type="button" data-privacy-options hidden>Gestionar consentimiento</button><a href="./privacidad/web/">Información sobre privacidad y cookies</a></div>' if slug == '' else '')}
  <footer class="site-footer"><div class="container"><div class="footer-grid"><div class="footer-main">
    <a class="brand" href="{root}" aria-label="FREDDTECH, volver al inicio"><img class="brand-symbol" src="{root}assets/img/freddtech-symbol.svg?v=curva-1" width="44" height="44" alt=""><span class="brand-label">FREDD<span class="brand-highlight">TECH</span><span class="brand-caption">Pequeñas apps. Grandes soluciones.</span></span></a>
    <p class="footer-about">Pequeñas apps. Grandes soluciones. Tecnología práctica para resolver problemas reales de la vida cotidiana.</p></div>
    <div class="footer-col"><h3>Explora</h3><a href="{root}aplicaciones/">Aplicaciones</a><a href="{root}nosotros/">Sobre FREDDTECH</a><a href="{root}novedades/">Novedades</a></div>
    <div class="footer-col"><h3>Ayuda</h3><a href="mailto:freddtech26@gmail.com">freddtech26@gmail.com</a><a href="{root}soporte/">Centro de soporte</a></div>
    <div class="footer-col"><h3>Aplicaciones</h3><a href="{root}aplicaciones/donde-quedo/">¿Dónde Quedó?</a><a href="{root}aplicaciones/cuando-lo-hice/">¿Cuándo lo hice?</a><a href="{root}aplicaciones/mi-jornada/">Control de Horas Laborales</a><a href="{root}aplicaciones/tecniruta/">TecniRuta</a><a href="{root}aplicaciones/mi-auto-al-dia/">Mi Auto al Día</a></div><div class="footer-col"><h3>Legal</h3><a href="{root}#opciones-privacidad">Opciones de privacidad</a><a href="{root}privacidad/web/">Privacidad y cookies de la web</a><a href="{root}privacidad/">Privacidad</a><a href="{root}terminos/">Términos de uso</a></div>
  </div><div class="footer-bottom"><span>© <span data-year>2026</span> FREDDTECH. Pequeñas apps. Grandes soluciones.</span>
  <span>Hecho para simplificar lo cotidiano.</span></div></div></footer>
  </body></html>'''
    html = html.replace('{{ASSET}}', root).replace('{{ROOT}}', root)
    path = ROOT / slug / 'index.html' if slug else ROOT / 'index.html'
    path.parent.mkdir(parents=True,exist_ok=True)
    html = '\n'.join(line.rstrip() for line in html.splitlines()) + '\n'
    path.write_text(html, encoding='utf-8')
    return path


def main():
    pages=[
       ('','FREDDTECH — Pequeñas apps. Grandes soluciones.','FREDDTECH desarrolla aplicaciones Android sencillas que resuelven problemas cotidianos.', home(),'home'),
       ('aplicaciones','Aplicaciones Android: descarga y novedades | FREDDTECH','Descubre cinco aplicaciones FREDDTECH disponibles en Google Play, con enlaces y capturas.', applications(),'apps'),
       ('aplicaciones/donde-quedo','¿Dónde Quedó? | FREDDTECH','¿Dónde Quedó? te ayuda a recordar dónde guardaste tus objetos. App disponible en Google Play.', app_detail('box'),'apps'),
       ('nosotros','Sobre FREDDTECH | Aplicaciones con propósito','Conoce la filosofía de FREDDTECH: aplicaciones Android útiles, simples y confiables.', about(),'about'),
       ('soporte','Soporte FREDDTECH | Ayuda y preguntas frecuentes','Encuentra respuestas sobre aplicaciones FREDDTECH, disponibilidad y soporte.', support(),'support'),
       ('privacidad','Privacidad y documentación | FREDDTECH','Secciones independientes para la documentación de privacidad de cada app FREDDTECH.', privacy(),''),
       ('privacidad/web','Privacidad y cookies de la web | FREDDTECH','Información sobre navegación, soporte, cookies y preparación de Google AdSense en FREDDTECH WEB.', privacy_web(),''),
       ('privacidad/donde-quedo','Privacidad de ¿Dónde Quedó? | FREDDTECH','Área informativa para enlazar la política oficial de privacidad de ¿Dónde Quedó?.', privacy_app('box'),''),
       ('novedades','Novedades y lanzamientos | FREDDTECH','Consulta los estados de desarrollo de las aplicaciones y novedades de FREDDTECH.', news(),'news'),
       ('terminos','Términos de uso | FREDDTECH','Sección en preparación para términos de uso oficiales FREDDTECH.', terms(),'')
    ]
    pages.extend(('aplicaciones/'+app['slug'], app['name']+' | FREDDTECH', app['desc'], catalog_detail(key), 'apps') for key,app in CATALOG.items())
    for data in pages:
       print(render_page(*data))
    # 404 sin redirigir automáticamente ni cargar recursos externos
    html = (ROOT/'index.html').read_text(encoding='utf-8')
    import re
    html = re.sub(r'<main id="contenido"(?: class="home-page")?>.*?</main>', '<main id="contenido"><section class="section"><div class="container content-block"><span class="eyebrow">Error 404</span><h1>Página no encontrada.</h1><p>Es posible que el enlace haya cambiado o que la dirección no exista.</p><a class="btn btn-primary" href="./">Volver al inicio</a></div></section></main>', html, flags=re.S)
    html = re.sub(r'<meta http-equiv="Content-Security-Policy" content="[^"]*">', "<meta http-equiv=\"Content-Security-Policy\" content=\"default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'none'; form-action 'none'\">", html)
    html = re.sub(r'<script>.*?</script>', '<script src="./assets/js/site.js?v=phone-3d-2" defer></script>', html, flags=re.S)
    html = re.sub(r'<div class="container privacy-options".*?</div>', '', html, flags=re.S)
    html = html.replace('href="./', 'href="/').replace('src="./', 'src="/')
    html = html.replace('<title>FREDDTECH — Pequeñas apps. Grandes soluciones.</title>','<title>Página no encontrada | FREDDTECH</title>').replace('<meta name="robots" content="index,follow">','<meta name="robots" content="noindex,follow">')
    html = '\n'.join(line.rstrip() for line in html.splitlines()) + '\n'
    (ROOT/'404.html').write_text(html,encoding='utf-8')

def add_games_sections():
    import re
    for path, root in [('index.html','./'),('aplicaciones/index.html','../'),('novedades/index.html','../'),('soporte/index.html','../')]:
        target = ROOT / path
        html = target.read_text(encoding='utf-8')
        game = ('<section class="section games-section" id="juegos"><div class="container"><div class="games-panel">'
                '<div class="games-copy"><span class="games-kicker">FREDDTECH JUEGOS · UNIVERSO DE JUEGOS</span>'
                '<h2>Tres mundos. Nuevas aventuras.</h2><p>Explora culturas y palabras en <strong>Sopa de Letras: Pasaporte</strong>'
                ' y conecta circuitos para devolver la energía en <strong>ReLight</strong>.</p>'
                '<span class="games-status">Pasaporte publicado · ReLight y Alquimia en desarrollo</span><div class="buttons">'
                '<a class="btn games-button" href="./juegos/">Entrar a FREDDTECH JUEGOS</a>'
                '<a class="btn games-outline" href="./juegos/pasaporte/">Conocer Pasaporte</a></div></div>'
                '<div class="games-feature-icons"><a href="./juegos/pasaporte/" aria-label="Conocer Sopa de Letras: Pasaporte">'
                '<img src="./assets/img/pasaporte-icon-nuevo-512.png" width="512" height="512" alt="Icono oficial de Sopa de Letras: Pasaporte" loading="lazy"><span>Pasaporte</span></a>'
                '<a href="./juegos/relight/" aria-label="Conocer ReLight"><img src="./assets/img/relight/ReLight-icon-generador-512.png" width="512" height="512" alt="Icono oficial de ReLight" loading="lazy"><span>ReLight</span></a></div>'
                '</div></div></section>').replace('./', root)
        announcement = "<article class=\"news-card\"><span class=\"kicker\">FREDDTECH JUEGOS · DESCUBRE NUESTROS JUEGOS</span><h3>Sopa de Letras: Pasaporte</h3><p>Sopa de Letras: Pasaporte ya fue lanzado en producción en Google Play. Conoce su aventura de palabras, viajes y sellos.</p><a class=\"btn btn-secondary\" href=\"./juegos/\">Conocer nuestros juegos</a></article>".replace('./', root)
        nav_start = '<a class="nav-link " href="' + root + 'nosotros/"'
        html = html.replace(nav_start, '<a class="nav-link" href="' + root + 'juegos/">Juegos</a>' + nav_start, 1)
        html = html.replace('</nav>', '<a class="nav-link language-link" href="' + root + 'en/" lang="en" hreflang="en">EN</a></nav>', 1)
        if path == 'index.html':
            html = html.replace('<aside class="ad-section"', game + '<aside class="ad-section"', 1)
            html = html.replace('<div class="news-list">', '<div class="news-list">' + announcement, 1)
        elif path == 'aplicaciones/index.html':
            pass  # La página de Apps ya incluye un banner compacto de Juegos.
        elif path == 'novedades/index.html':
            html = html.replace('<div class="news-list">', '<div class="news-list">' + announcement, 1)
        else:
            html = html.replace('<div class="faq-grid">', '<div class="faq-grid">' + "<details class=\"faq-item\"><summary>¿Dónde puedo encontrar Sopa de Letras: Pasaporte?</summary><p>Sopa de Letras: Pasaporte ya fue lanzado en producción en Google Play. Consulta la disponibilidad y los requisitos por <a href=\"mailto:freddtech26@gmail.com?subject=Prueba%20cerrada%20Pasaporte\">correo de soporte</a>. El acceso depende de la autorización de Google Play y del equipo.</p></details>", 1)
        target.write_text(html, encoding='utf-8')

if __name__=='__main__':
    main()
    add_games_sections()
