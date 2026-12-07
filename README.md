# laurentterry.com

Site officiel de Laurent Terry, romancier. Site statique : HTML et CSS, sans base de données ni WordPress.

- Les pages `.html` sont générées par `outils/gen.py` (textes des romans, liens Amazon, réseaux).
  Pour régénérer : `python3 outils/gen.py .`
- `css/site.css` : la mise en forme. `images/` : couvertures et portrait.
- `.htaccess` : réglages pour un hébergement Apache (Ionos). `_redirects` : équivalent pour Netlify.
