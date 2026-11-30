  const LANG = document.documentElement.lang === 'en' ? 'en' : 'ru';

  // тень у меню при прокрутке
  const nav = document.getElementById('nav');
  const onScroll = () => nav.classList.toggle('scrolled', window.scrollY > 10);
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // плавное появление блоков
  const items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    items.forEach((el) => io.observe(el));
  } else {
    items.forEach((el) => el.classList.add('in'));
  }

  // ---------- версии под вакансии: ?role=smm | target | ai ----------
  const ORDER = {
    smm: ['biblioteka', 'rodasoleil', 'lucky', 'tattoo', 'aionis', 'vista', 'm44'],
    target: ['rodasoleil', 'aionis', 'lucky', 'tattoo', 'biblioteka', 'vista', 'm44'],
    ai: ['aionis', 'rodasoleil', 'biblioteka', 'lucky', 'tattoo', 'vista', 'm44']
  };
  const TEXT = {
    ru: {
      smm: {
        title: 'Софья Говорущенко — SMM-менеджер',
        eyebrow: 'SMM · контент · продвижение',
        role: 'SMM-менеджер · Lead SMM',
        offer: 'Веду соцсети от стратегии до результата: <b>+220% бронирований</b> для лаунж-бара, <b>+2 800 подписчиков органически</b> за 3–4 месяца без рекламы.'
      },
      target: {
        title: 'Софья Говорущенко — таргетолог',
        eyebrow: 'Таргет · Meta Ads · Telegram Ads · VK Ads',
        role: 'Таргетолог и SMM-маркетолог',
        offer: 'Снижаю стоимость заявки и привожу продажи: <b>−36% к стоимости заявки</b> для бренда купальников (2,85€ → 1,83€), <b>подписчик ≈0,15€</b> для fashion e-commerce.'
      },
      ai: {
        title: 'Софья Говорущенко — AI Content Creator',
        eyebrow: 'AI-контент · виртуальные блогеры · SMM',
        role: 'AI Content Creator',
        offer: 'Создаю реалистичные AI-фото и видео в Seedance и Kling AI: мой AI-персонаж набрал <b>1 510 подписчиков без рекламы</b> и <b>112 200 просмотров</b> у топ-видео.'
      }
    },
    en: {
      smm: {
        title: 'Sofia Govorushchenko — SMM Manager',
        eyebrow: 'SMM · content · growth',
        role: 'SMM Manager · Lead SMM',
        offer: 'I run social media from strategy to results: <b>+220% table bookings</b> for a lounge bar, <b>+2,800 organic followers</b> in 3–4 months with no ads.'
      },
      target: {
        title: 'Sofia Govorushchenko — Paid Social Specialist',
        eyebrow: 'Paid social · Meta Ads · Telegram Ads · VK Ads',
        role: 'Paid Social & SMM Specialist',
        offer: 'I lower the cost per lead and drive sales: <b>−36% cost per lead</b> for a swimwear brand (€2.85 → €1.83), <b>≈€0.15 per follower</b> for fashion e-commerce.'
      },
      ai: {
        title: 'Sofia Govorushchenko — AI Content Creator',
        eyebrow: 'AI content · virtual influencers · SMM',
        role: 'AI Content Creator',
        offer: 'I create realistic AI photos and videos in Seedance and Kling AI: my AI character gained <b>1,510 followers with no ads</b> and <b>112,200 views</b> on its top video.'
      }
    }
  };
  const roleKey = (new URLSearchParams(location.search).get('role') || '').toLowerCase();
  const R = TEXT[LANG][roleKey];
  if (R) {
    document.title = R.title;
    document.getElementById('h-eyebrow').textContent = R.eyebrow;
    document.getElementById('h-role').textContent = R.role;
    document.getElementById('h-offer').innerHTML = R.offer;
    const grid = document.getElementById('client-cases');
    ORDER[roleKey].forEach((key, i) => {
      const el = grid.querySelector(`[data-case="${key}"]`);
      if (!el) return;
      el.classList.toggle('wide', i === 0);
      grid.appendChild(el);
    });
    if (roleKey === 'ai') {
      const ai = document.getElementById('ai-block');
      const title = document.querySelector('.client-title');
      ai.classList.add('first');
      title.hidden = false;
      grid.parentNode.insertBefore(ai, title);
    }
  }

  // переключатель языка сохраняет версию под вакансию
  document.querySelectorAll('.lang').forEach((a) => {
    if (location.search) a.href = a.getAttribute('href') + location.search;
  });

  // ---------- анимированные цифры ----------
  const nums = document.querySelectorAll('[data-to]');
  const SEP = LANG === 'en' ? ',' : ' ';
  const fmt = (v) => String(v).replace(/\B(?=(\d{3})+(?!\d))/g, SEP);
  const run = (el) => {
    const to = +el.dataset.to, from = +(el.dataset.from || 0);
    const pre = el.dataset.prefix || '', suf = el.dataset.suffix || '';
    const dur = 1400, t0 = performance.now();
    const tick = (t) => {
      const k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3);
      el.textContent = pre + fmt(Math.round(from + (to - from) * e)) + suf;
      if (k < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  };
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if ('IntersectionObserver' in window && !reduce) {
    const io2 = new IntersectionObserver((entries) => {
      entries.forEach((e) => { if (e.isIntersecting) { run(e.target); io2.unobserve(e.target); } });
    }, { threshold: 0.6 });
    nums.forEach((el) => io2.observe(el));
  }

  // ---------- AI-видео: играют без звука, когда видны; клик включает звук ----------
  const vids = [...document.querySelectorAll('.vid')];
  const setSound = (fig, on) => {
    const v = fig.querySelector('video'), b = fig.querySelector('.vid-sound');
    v.muted = !on;
    fig.classList.toggle('sound-on', on);
    b.textContent = (on ? '🔊 ' + b.dataset.on : '🔈 ' + b.dataset.off);
  };
  vids.forEach((fig) => {
    fig.addEventListener('click', () => {
      const on = fig.querySelector('video').muted;
      vids.forEach((f) => { if (f !== fig) setSound(f, false); });
      setSound(fig, on);
      const v = fig.querySelector('video');
      if (v.paused) v.play().catch(() => {});
    });
  });
  if ('IntersectionObserver' in window) {
    const io3 = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        const v = e.target.querySelector('video');
        if (e.isIntersecting) { v.preload = 'auto'; v.play().catch(() => {}); }
        else { v.pause(); setSound(e.target, false); }
      });
    }, { threshold: 0.5 });
    vids.forEach((fig) => io3.observe(fig));
  }

  // при печати показать всё
  window.addEventListener('beforeprint', () => items.forEach((el) => el.classList.add('in')));
