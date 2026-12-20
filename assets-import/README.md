# Importación en un solo paso de capturas FREDDTECH

1. Descarga el ZIP **FREDDTECH_25_capturas_originales_sin_barras.zip** preparado en ChatGPT.
2. Abre esta carpeta (`assets-import`) en GitHub.
3. Elige **Add file → Upload files**, selecciona el ZIP sin descomprimir y confirma **Commit changes** en `main`.
4. El flujo `Instalar capturas FREDDTECH desde ZIP` lo descomprime de forma automática en la carpeta `public/assets/img/screenshots-v2/`. Al acabar, Cloudflare Pages podrá desplegar las capturas.
5. En las fichas de las cinco aplicaciones, el carrusel detecta y sustituye las imágenes promocionales por las reales, con marcos de teléfono en CSS 3D.

Las imágenes del ZIP ya están recortadas para ocultar la barra de hora/señal/batería y la barra de gestos del sistema, sin alterar la interfaz interna de cada app.

No se cambia ningún botón de descarga de Google Play, ni el catálogo principal, ni las páginas de Juegos.
