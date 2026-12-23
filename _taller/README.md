# Taller de publicaciones
1. `npm i lucide-static` en esta carpeta (iconos). Playwright con el Chromium del sistema y ffmpeg.
2. Carruseles: edita el diccionario `C` de gen.py (icono, frase, PALABRA grande, apoyo), `mkdir -p out && python3 gen.py` y `NODE_PATH=$(npm root -g) node shot.js`.
3. Reels: edita `R` en reels.py, `python3 reels.py` y `node film.js <nombre>` (unos 2-4 min cada uno). Con un segundo argumento «0,2,5» saca fotogramas de prueba.
4. Mira siempre las imágenes antes de publicar. Súbelas a /social con un nombre nuevo y a Buffer con upload_asset(url). Máximo 30 subidas por minuto; comprueba cada id por su tamaño.
