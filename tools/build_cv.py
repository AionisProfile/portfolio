FS="/home/claude/og/node_modules/@fontsource"
fonts=''.join(f'<link rel="stylesheet" href="file://{FS}/{f}">' for f in ['cormorant-garamond/500.css','cormorant-garamond/500-italic.css','cormorant-garamond/600.css','manrope/400.css','manrope/500.css','manrope/600.css','manrope/700.css'])
CSS='''
@page { size: A4; margin: 0; }
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:210mm}
body{font-family:Manrope,sans-serif;color:#2F2230;font-size:9.8pt;line-height:1.4;font-variant-numeric:lining-nums;-webkit-print-color-adjust:exact;print-color-adjust:exact}
a{color:inherit;text-decoration:none}
.page{display:grid;grid-template-columns:62mm 1fr;height:296.5mm;overflow:hidden}
.side{background:#F6E9E6;padding:11mm 8mm 10mm 10mm;display:flex;flex-direction:column;gap:4.6mm}
.main{padding:11mm 11mm 8mm 10mm;display:flex;flex-direction:column}
.photo{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:3mm;display:block}
h3{font-size:7.6pt;letter-spacing:1.6pt;text-transform:uppercase;color:#B2607E;font-weight:700;margin-bottom:1.6mm}
.side p,.side li{font-size:9pt}
.side ul{list-style:none}
.side li{padding:0.2mm 0}
.tags{display:flex;flex-wrap:wrap;gap:1.2mm}
.tags span{font-size:8.2pt;background:#fff;border:0.25mm solid #EBDCDD;border-radius:3mm;padding:0.5mm 2.2mm}
.eyebrow{font-size:7.8pt;letter-spacing:2pt;text-transform:uppercase;color:#6E5D6B;font-weight:600}
h1{font-family:"Cormorant Garamond",serif;font-weight:500;font-size:35pt;line-height:.95;margin-top:1.5mm}
h1 em{font-style:italic;color:#B2607E}
.role{font-size:12pt;font-weight:700;margin-top:2.5mm}
.summary{margin-top:3mm;color:#4a3b48;font-size:9.6pt}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:2mm;margin:4mm 0 4mm}
.st{background:#fff;border:0.3mm solid #EBDCDD;border-radius:2.5mm;padding:2.4mm 2.6mm}
.st b{font-family:"Cormorant Garamond",serif;font-weight:600;font-size:19pt;line-height:1;display:block}
.st span{font-size:7.8pt;color:#6E5D6B;display:block;margin-top:.8mm;line-height:1.25}
h2{font-family:"Cormorant Garamond",serif;font-weight:600;font-size:15pt;margin:0 0 1.8mm;border-bottom:0.3mm solid #EBDCDD;padding-bottom:1mm}
h2 em{font-style:italic;color:#B2607E;font-weight:500}
.job{margin-bottom:1.9mm;break-inside:avoid}
.job .top{display:flex;justify-content:space-between;gap:3mm;align-items:baseline}
.job .co{font-weight:700;font-size:10pt}
.job .meta{font-size:8pt;color:#6E5D6B;white-space:nowrap}
.job .pos{font-size:8.8pt;color:#6E5D6B}
.job p{margin-top:.6mm}
.job .res{font-weight:500}
.job .res b{color:#B2607E}
.also{font-size:9pt;color:#4a3b48;margin-top:.5mm}
.foot{margin-top:auto;font-size:7.8pt;color:#6E5D6B;display:flex;justify-content:space-between;padding-top:2mm;border-top:0.3mm solid #EBDCDD}
'''
def job(co,meta,pos,desc,res):
    r=f' <span class="res">{res}</span>' if res else ''
    return f'<div class="job"><div class="top"><span><span class="co">{co}</span> <span class="pos">· {pos}</span></span><span class="meta">{meta}</span></div><p>{desc}{r}</p></div>'
def page(L):
    jobs=''.join(job(*j) for j in L['jobs'])
    ai=''.join(job(*j) for j in L['ai'])
    stats=''.join(f'<div class="st"><b>{a}</b><span>{b}</span></div>' for a,b in L['stats'])
    side=''.join(f'<div><h3>{h}</h3>{c}</div>' for h,c in L['side'])
    return f'''<!DOCTYPE html><html lang="{L['lang']}"><head><meta charset="utf-8"><title>{L['title']}</title>{fonts}<style>{CSS}</style></head><body>
<div class="page">
 <aside class="side">
  <img class="photo" src="file:///home/claude/portfolio/assets/photo.jpg">
  {side}
 </aside>
 <main class="main">
  <div class="eyebrow">{L['eyebrow']}</div>
  <h1>{L['first']} <em>{L['last']}</em></h1>
  <div class="role">{L['role']}</div>
  <p class="summary">{L['summary']}</p>
  <div class="stats">{stats}</div>
  <h2>{L['h_exp']}</h2>
  {jobs}
  <p class="also">{L['also']}</p>
  <h2 style="margin-top:2.5mm">{L['h_ai']}</h2>
  {ai}
 </main>
</div></body></html>'''
SITE='https://aionisprofile.github.io/portfolio/'
def tags(xs): return '<div class="tags">'+''.join(f'<span>{x}</span>' for x in xs)+'</div>'
RU=dict(lang='ru',title='Софья Говорущенко — резюме',eyebrow='SMM · таргет · AI-контент',first='Софья',last='Говорущенко',
 role='SMM-маркетолог и таргетолог',
 summary='4+ года в SMM: рестораны, fashion, e-commerce и тату-студии в Грузии и Черногории. Веду соцсети от стратегии до результата — съёмки, Reels, блогеры, таргет и аналитика. Сооснователь агентства Marketing 44.',
 stats=[('−36%','стоимость заявки, RoDaSoleil'),('+220%','бронирований, Biblioteka Lounge'),('+140%','заказов доставки, Lucky Burger'),('×7','рост аудитории, Tattoo Studio 44')],
 h_exp='Опыт <em>и кейсы</em>',
 jobs=[
  ('Marketing 44','Черногория','Сооснователь · руководитель SMM','Подбор и обучение SMM-специалистов, стажировки, контроль качества, рекламные концепции.','Команда <b>5 человек</b>, обучила <b>3 SMM-специалистов</b>.'),
  ('RoDaSoleil','Черногория','Lead SMM · бренд купальников','Стратегия продвижения, съёмки, сценарии и видеоконтент, обновление визуального позиционирования.','Стоимость заявки <b>2,85€&nbsp;→&nbsp;1,83€&nbsp;(−36%)</b>.'),
  ('Lucky Burger &amp; Lucky Karaoke','Будва · с 2024','SMM двух заведений','Визуальные концепции, съёмки, Reels, афиши и промокампании.','<b>+140%</b> заказов доставки, средний чек <b>14€&nbsp;→&nbsp;22€</b>.'),
  ('Tattoo Studio 44','Черногория · с 2025','SMM под ключ','Ведение соцсетей, съёмки мастеров и работ, рекламные запуски.','<b>700&nbsp;→&nbsp;5&nbsp;000+</b> подписчиков, узнаваемость в трёх городах.'),
  ('Biblioteka Lounge','Тбилиси','SMM · лаунж-бар','Контент и Reels, продвижение мероприятий, работа с блогерами.','<b>+220%</b> бронирований, <b>+2&nbsp;800</b> подписчиков органически за 3–4 месяца.'),
  ('AIONIS','Грузия','Основатель · fashion e-commerce','Бренд с нуля: контент для Instagram и Telegram, таргет, работа с командой.','<b>180&nbsp;000+</b> органического охвата в месяц, подписчик <b>≈0,15€</b>.'),
  ('Vista','Будва · с 2026','Контент · ресторан','Съёмки блюд и интерьера, Reels, блогеры, AI-обработка фото, запуск таргета.',''),
  ('S7 Airlines','2022 — н. в.','Фоторедактор журнала','Отбор фотографий, ретушь, цветокоррекция и контроль качества.',''),
 ],
 also='<b>Также:</b> SM_Investment (недвижимость, 2025–2026) — съёмки объектов, Reels и TikTok; Astory.Grooming (Тбилиси) — SMM-консультант.',
 h_ai='AI-<em>проекты</em>',
 ai=[
  ('Bloody Mary','TikTok · личный проект','AI-персонаж','Создание персонажа, генерация фото и видео, сценарии и монтаж.','<b>1&nbsp;510</b> подписчиков без рекламы, <b>112&nbsp;200</b> просмотров у топ-видео.'),
  ('Digital Soul','NDA','Виртуальные блогеры','Реалистичные цифровые персонажи: образы, сцены в Seedance и Kling AI, монтаж.',''),
 ],
 side=[
  ('Контакты',f'<ul><li><a href="https://t.me/S0one4ka_lakomkina">Telegram: @S0one4ka_lakomkina</a></li><li><a href="https://www.instagram.com/s0one4ka/">Instagram: @s0one4ka</a></li><li><a href="{SITE}">Портфолио: aionisprofile.github.io/portfolio</a></li></ul>'),
  ('Формат работы','<p>Удалённо или релокация</p>'),
  ('Реклама',tags(['Meta Ads','Telegram Ads','VK Ads'])),
  ('Площадки',tags(['Instagram','TikTok','Telegram'])),
  ('Навыки',tags(['Контент-стратегия','Позиционирование','Копирайтинг','Организация съёмок','Reels','Сценарии','Блогеры','Аналитика','Управление командой','Обучение специалистов'])),
  ('Инструменты',tags(['CapCut','Canva'])),
  ('AI',tags(['ChatGPT','Claude Code','Midjourney','Kling AI','Nano Banana','Seedance'])),
 ],
 foot_l='Кейсы, фото и AI-видео — на сайте-портфолио',site=SITE,site_t='aionisprofile.github.io/portfolio')
EN=dict(lang='en',title='Sofia Govorushchenko — CV',eyebrow='SMM · paid social · AI content',first='Sofia',last='Govorushchenko',
 role='SMM &amp; Paid Social Specialist',
 summary='4+ years in SMM: restaurants, fashion, e-commerce and tattoo studios in Georgia and Montenegro. I run social media from strategy to results — shoots, Reels, influencers, paid ads and analytics. Co-founder of Marketing 44 agency.',
 stats=[('−36%','cost per lead, RoDaSoleil'),('+220%','table bookings, Biblioteka Lounge'),('+140%','delivery orders, Lucky Burger'),('×7','audience growth, Tattoo Studio 44')],
 h_exp='Experience <em>&amp; cases</em>',
 jobs=[
  ('Marketing 44','Montenegro','Co-founder · Head of SMM','Hiring and training SMM specialists, internships, quality control, ad concepts.','Team of <b>5</b>, trained <b>3 SMM specialists</b>.'),
  ('RoDaSoleil','Montenegro','Lead SMM · swimwear brand','Promotion strategy, shoots, scripts and video content, refreshed visual positioning.','Cost per lead <b>€2.85&nbsp;→&nbsp;€1.83&nbsp;(−36%)</b>.'),
  ('Lucky Burger &amp; Lucky Karaoke','Budva · since 2024','SMM for two venues','Visual concepts, shoots, Reels, posters and promo campaigns.','<b>+140%</b> delivery orders, average check <b>€14&nbsp;→&nbsp;€22</b>.'),
  ('Tattoo Studio 44','Montenegro · since 2025','End-to-end SMM','Social media management, shooting artists and their work, ad launches.','<b>700&nbsp;→&nbsp;5,000+</b> followers, recognised in three cities.'),
  ('Biblioteka Lounge','Tbilisi','SMM · lounge bar','Content and Reels, event promotion, influencer collaborations.','<b>+220%</b> table bookings, <b>+2,800</b> organic followers in 3–4 months.'),
  ('AIONIS','Georgia','Founder · fashion e-commerce','Built the brand from scratch: Instagram and Telegram content, paid ads, team management.','<b>180,000+</b> monthly organic reach, <b>≈€0.15</b> per follower.'),
  ('Vista','Budva · since 2026','Content · restaurant','Food and interior shoots, Reels, influencers, AI photo retouching, paid ads launch.',''),
  ('S7 Airlines','2022 — present','Magazine photo editor','Photo selection, retouching, colour correction and quality control.',''),
 ],
 also='<b>Also:</b> SM_Investment (real estate, 2025–2026) — property shoots, Reels and TikTok; Astory.Grooming (Tbilisi) — SMM consultant.',
 h_ai='AI <em>projects</em>',
 ai=[
  ('Bloody Mary','TikTok · personal project','AI character','Character creation, photo and video generation, scripts and editing.','<b>1,510</b> followers with no ads, <b>112,200</b> views on the top video.'),
  ('Digital Soul','NDA','Virtual influencers','Realistic digital characters: looks, scenes in Seedance and Kling AI, editing.',''),
 ],
 side=[
  ('Contacts',f'<ul><li><a href="https://t.me/S0one4ka_lakomkina">Telegram: @S0one4ka_lakomkina</a></li><li><a href="https://www.instagram.com/s0one4ka/">Instagram: @s0one4ka</a></li><li><a href="{SITE}en/">Portfolio: aionisprofile.github.io/portfolio</a></li></ul>'),
  ('Work format','<p>Remote or relocation</p>'),
  ('Paid ads',tags(['Meta Ads','Telegram Ads','VK Ads'])),
  ('Platforms',tags(['Instagram','TikTok','Telegram'])),
  ('Skills',tags(['Content strategy','Positioning','Copywriting','Shoot production','Reels','Scripts','Influencers','Analytics','Team management','Training specialists'])),
  ('Tools',tags(['CapCut','Canva'])),
  ('AI',tags(['ChatGPT','Claude Code','Midjourney','Kling AI','Nano Banana','Seedance'])),
 ],
 foot_l='Cases, photos and AI videos on the portfolio site',site=SITE+'en/',site_t='aionisprofile.github.io/portfolio/en')
open('cv-ru.html','w',encoding='utf-8').write(page(RU))
open('cv-en.html','w',encoding='utf-8').write(page(EN))
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"])
    for src,out in [('cv-ru.html','Sofia-Govorushchenko-CV-RU.pdf'),('cv-en.html','Sofia-Govorushchenko-CV-EN.pdf')]:
        pg=b.new_page(); pg.goto('file:///home/claude/cv/'+src); pg.wait_for_timeout(1000)
        pg.pdf(path='/home/claude/portfolio/assets/'+out, format='A4', print_background=True, margin={'top':'0','bottom':'0','left':'0','right':'0'})
    b.close()
