# Portafolio profesional · Joaquín Arredondo Pérez

Versión aprobada para publicación mediante GitHub Pages. Sitio estático bilingüe ES/EN, seis casos de proyecto por idioma y CV PDF públicos minimizados. Sin backend, sin analítica y sin dependencias de ejecución externas; los vídeos se cargan desde YouTube en modo de privacidad mejorada únicamente al activarlos. Los vídeos de YouTube son accesibles mediante sus enlaces; se incorporan como evidencias del portafolio tras revisión y aprobación del propietario.

## Vista previa local
Con Python 3, desde el directorio raíz del repositorio:

```bash
python3 -m http.server 8000
```

Abrir http://localhost:8000. El sitio funciona bajo subruta y con navegación por archivos relativos.

## Editar
El contenido bilingüe y las páginas de proyecto se generan con `python3 build.py`. Los estilos están en `assets/style.css`, y el reproductor en `assets/video.js`. Los CV públicos (`assets/CV_ES.pdf` y `assets/CV_EN.pdf`) son las versiones profesionales con fotografía, aprobadas el 25/12/2026. Para actualizarlos, sustituir únicamente estos PDF por las versiones aprobadas; no regenerarlos con el script histórico `build_cv.py`, que produciría los CV anteriores. Los documentos de proyecto y sus ilustraciones son material del propietario preparado con asistencia de IA; se debe revisar autorización y privacidad antes de publicar. Las tipografías Inter y Manrope se incluyen con sus licencias OFL.

## Publicación y mantenimiento
- Revisar texto ES/EN y confirmar que las demostraciones no muestran datos de clientes y tienen permiso de inserción.
- El contacto público incluye correo profesional, LinkedIn y teléfono autorizado. No añadir otros datos personales sin aprobación.
- Confirmar los derechos de materiales colaborativos, incluido Green-Tech/GreenBot.
- Confirmar la versión de los dos CV antes de publicación.
- No añadir instrucciones privadas, claves, datos de ventas o contactos de terceros. Los proyectos en desarrollo y las pruebas preliminares se identifican como tales.
- La versión pública permite indexación mediante meta robots index,follow, enlaces canónicos y hreflang ES/EN, y sitemap.xml. Esto no garantiza indexación inmediata.
- Despliegue autorizado: GitHub Pages, rama main, directorio raíz. URL prevista: https://lafusteria19-oss.github.io/Portfolio/. Verificar que está activa antes de compartirla.
- Revisar acceso anónimo al sitio, HTTPS, navegación ES/EN, PDF y reproductores después de publicar.
