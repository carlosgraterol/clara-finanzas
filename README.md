# Clara: páginas legales

Política de privacidad y términos de uso de la app Clara (es/en/pt), publicados con GitHub Pages.
Este repo es público a propósito y no contiene código de la app.

- Texto y diseño: `scripts/build-legal-site.py` (Python 3, sin dependencias). Probar en local:
  `python scripts/build-legal-site.py --preview` y abrir `site-build/index.html`.
- Despliegue: `.github/workflows/pages.yml`. Necesita Pages con fuente "GitHub Actions" y la variable de
  repositorio `CONTACT_EMAIL` (el correo público de contacto).
- URLs: `/privacidad.html` y `/terminos.html`.
