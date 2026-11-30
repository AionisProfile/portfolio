# Портфолио — Софья Говорущенко

Сайт-резюме: SMM, таргет и AI-контент. Статический сайт без сборки, хостинг на GitHub Pages (`main`, root).

- `index.html` — русская версия, `en/index.html` — английская
- `assets/styles.css`, `assets/main.js` — общие стили и скрипт (анимации, версии под вакансии)
- `assets/*.jpg|png` — фото; `assets/Sofia-Govorushchenko-CV-RU.pdf` / `-EN.pdf` — PDF-резюме
- `og.jpg`, `og-en.jpg` — превью ссылки для Telegram и соцсетей

## Ссылки под вакансии

| Версия | RU | EN |
|---|---|---|
| Общая | `/portfolio/` | `/portfolio/en/` |
| SMM | `/portfolio/?role=smm` | `/portfolio/en/?role=smm` |
| Таргет | `/portfolio/?role=target` | `/portfolio/en/?role=target` |
| AI-контент | `/portfolio/?role=ai` | `/portfolio/en/?role=ai` |

Тексты версий — объект `TEXT` в `assets/main.js`.

## Как обновлять

- `tools/build_en.py` — пересобирает `en/index.html` из русской страницы по словарю переводов. После правок в `index.html` добавь перевод новых строк в словарь и запусти скрипт.
- `tools/build_cv.py` — генерирует PDF-резюме (нужны Playwright + Chrome и шрифты `@fontsource`; пути в скрипте абсолютные, поправь под своё окружение).
