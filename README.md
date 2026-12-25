# Gustavo Perin · portfolio

Source of [bobagi.space](https://bobagi.space), the portfolio of Gustavo Perin, software engineer.
**Bobagi** is the name he uses for games (and his GitHub handle), not the name of the site.

Static Vue 3 single-page app (vue-router + vue-i18n, English and Portuguese). No backend.

## Running

```bash
npm install
npm run dev     # https://localhost:8080
npm run lint
npm run build   # writes dist/
```

## Brand images

The favicon and the social card are rendered from `brand/*.html`:

```bash
PUPPETEER_DIR=<dir with puppeteer-core> CHROME=<chrome binary> node brand/render.mjs
```

## License

MIT, see [LICENSE](LICENSE).
