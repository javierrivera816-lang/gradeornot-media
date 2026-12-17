# Web gradeornot.net: precios nuevos + Argus (16 dic 2026)

Archivos: index.html y es.html de esta carpeta (hechos sobre el borrador web/gradeornot-site-v2, que NO tiene el arreglo de cabecera móvil fb9b1a7). Al desplegar, NO copiar estos archivos enteros: aplicar los cambios de abajo sobre website/ de la rama next-build en la Mac, diff contra lo vivo, y wrangler deploy solo con el «sube la web» de Javier, el mismo día que 2.9 y los precios nuevos estén en las tiendas.

Cambios (EN y ES iguales):
1. meta description y og:description: añaden «estimated grade from Argus» / «nota estimada de Argus».
2. FAQ «Does Grade or Not grade my card?»: ya no dice «No» seco; explica Argus, nota estimada con rango, no oficial, dinero con el número bajo.
3. FAQ «Where do the prices come from?»: ventas de esa misma carta; si no hay ventas, la app lo dice.
4. FAQ «Is Grade or Not free?»: 3 escaneos + 2 por semana, 3 notas estimadas al mes; Pro hasta 200 escaneos al día (ya no «ilimitados»).
5. FAQ «How much does Pro cost?»: $3.99/semana, $8.99/mes, $59.99/año, anual con 7 días gratis, precio según país.
6. FAQ nueva «What is Argus?» / «¿Qué es Argus?».
7. JSON-LD FAQPage: mismas respuestas + las 2 preguntas nuevas (JSON válido, 7 preguntas).
8. Pie legal: «Argus gives an estimated grade, not an official grade».

En la Mac, antes de desplegar, buscar también precios viejos en todo website/: grep -rn -E '7\.99|49\.99|2\.99|unlimited scans|ilimitados' website/

## Añadido 16 dic ~21:45Z: Argus en la web (video + textos)
9. Sección nueva arriba de Funciones: «Meet Argus, our own card checker» / «Conoce a Argus, nuestro propio revisor» (sin mencionar guía propia), con video en el teléfono (autoplay, sin sonido, en bucle) y lista: puntuaciones 1-10, defectos en la foto, «No es un defecto», binder Envíalas.
   Archivos: assets/video/argus-en.mp4, argus-es.mp4 (660x1434, H.264, sin audio, ~0.8 MB) y argus-*-poster.webp. HOY son del preview; cuando el hilo de capturas pase el corte nuevo con «No es un defecto», se rehacen con el mismo nombre (ffmpeg scale=660, -an, crf 26, +faststart; póster en 3.5 s).
10. «¿Cuánto pago por ella?»: ahora dice que Argus marca los defectos y la app te dice cuánto pagar.
11. Binder «Worth grading» → «Send it» / «Envíalas».
12. EN «How it works»: «Argus estimates the grade and the app takes out…».
13. Privacidad: línea de fotos de cartas corregidas (90 días) en privacidad-linea-argus.md. Va en /privacy el mismo día.
Vista: vista-seccion-argus-es.png.

## 17 dic ~02:00Z: finales del hilo de capturas
14. Video de Argus = final (store-assets-2.9/final/web/video-iphone-{en,es}.mp4, con «No es un defecto»), copiado como assets/video/argus-{en,es}.mp4; póster nuevo.
15. Sección nueva «See it in action» / «Míralo en acción» antes de Funciones: galería deslizable con 6 capturas finales por idioma (assets/shots/{en,es}-01,02,03,04,07,10.webp), con alt text. CSS .gal añadido.
Al desplegar: copiar assets/video/ y assets/shots/ a website/assets/ en next-build. Vista: vista-galeria-es.png.
