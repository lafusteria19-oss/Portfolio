# Portafolio profesional · Joaquín Arredondo Pérez

Borrador privado, preparado para GitHub Pages. Sitio estático bilingüe ES/EN, seis casos de proyecto por idioma y CV PDF públicos minimizados. Sin backend, sin analítica y sin dependencias de ejecución externas; los vídeos se cargan desde YouTube en modo de privacidad mejorada únicamente al activarlos. Los enlaces a YouTube son ocultos actualmente; no publicarlos antes de revisar su contenido integral.

## Vista previa local
Con Python 3, desde el directorio raíz del repositorio:

```bash
python3 -m http.server 8000
```

Abrir http://localhost:8000. El sitio funciona bajo subruta y con navegación por archivos relativos.

## Editar
El contenido bilingüe y las páginas de proyecto se generan con `python3 build.py`. Los estilos están en `assets/style.css`, y el reproductor en `assets/video.js`. Los CV se regeneran con `python3 build_cv.py` (requiere ReportLab). Los documentos de proyecto y sus ilustraciones son material del propietario preparado con asistencia de IA; se debe revisar autorización y privacidad antes de publicar. Las tipografías Inter y Manrope se incluyen con sus licencias OFL.

## Antes de publicar
- Revisar texto ES/EN y confirmar que las demostraciones no muestran datos de clientes y tienen permiso de inserción.
- Confirmar exactamente el contacto profesional a publicar. Correo y LinkedIn están en el borrador; teléfono excluido hasta confirmación.
- Confirmar los derechos de materiales colaborativos, incluido Green-Tech/GreenBot.
- Confirmar la versión de los dos CV antes de publicación.
- No añadir instrucciones privadas, claves, datos de ventas o contactos de terceros. Los proyectos en desarrollo y las pruebas preliminares se identifican como tales.
- El repositorio debe permanecer privado durante la revisión. Revisar **todo el historial** antes de cambiar visibilidad. El borrador tiene meta robots noindex,nofollow; retirarlo solo tras autorización de publicación.
- **No activar Pages hasta la aprobación final.** En GitHub Free, el repositorio de Pages debe ser público; entonces Settings → Pages → Deploy from a branch → main / (root). Si se quiere mantener privado el fuente, valorar Cloudflare Pages en su lugar.
- Revisar acceso anónimo al sitio, HTTPS, navegación ES/EN, PDF y reproductores después de publicar.
