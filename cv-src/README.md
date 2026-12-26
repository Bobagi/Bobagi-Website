# Currículo

`gerar.py` tem o texto PT e EN e gera `public/cv/gustavo-antonio-perin-cv-{pt,en}.pdf` (uma página cada):

    python3 cv-src/gerar.py

Depois: subir o `?v=` em `cvHref` (`HomePage.vue`), porque o Cloudflare guarda `/cv/*.pdf` por 4 h, e `npm run build`.
O PDF é público: sem telefone nem endereço. `old/` guarda a versão de julho de 2026, só como histórico.
