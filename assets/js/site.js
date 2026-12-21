/* Le Mans Autoworks — site behaviour (no build step, works from disk) */
(function () {
  'use strict';
  var WA = '256708898912';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var DATA = {};
  try { DATA = JSON.parse(($('#lm-data') || {}).textContent || '{}'); } catch (e) { DATA = {}; }

  /* ---------- header */
  var header = $('.site-header');
  function onScroll() { if (header) header.classList.toggle('is-scrolled', window.scrollY > 40); }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  $$('.nav-drop').forEach(function (drop) {
    var btn = $('button', drop);
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var open = !drop.classList.contains('open');
      drop.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', String(open));
    });
  });
  document.addEventListener('click', function (e) {
    $$('.nav-drop.open').forEach(function (d) { if (!d.contains(e.target)) { d.classList.remove('open'); $('button', d).setAttribute('aria-expanded', 'false'); } });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') {
      $$('.nav-drop.open').forEach(function (d) { d.classList.remove('open'); $('button', d).setAttribute('aria-expanded', 'false'); });
      document.body.classList.remove('menu-open');
      closeLightbox();
    }
  });
  var menuBtn = $('.menu-btn');
  if (menuBtn) menuBtn.addEventListener('click', function () {
    var open = !document.body.classList.contains('menu-open');
    document.body.classList.toggle('menu-open', open);
    menuBtn.setAttribute('aria-expanded', String(open));
  });

  /* ---------- services index: category tabs + photo preview */
  $$('[data-svc-index]').forEach(function (root) {
    var rows = $$('.svc-row', root);
    var imgs = $$('.svc-preview img', root);
    var cap = $('.svc-preview figcaption', root);
    function preview(row) {
      rows.forEach(function (r) { r.classList.toggle('is-active', r === row); });
      imgs.forEach(function (im) { im.classList.toggle('is-active', im.dataset.for === row.dataset.slug); });
      if (cap) cap.textContent = row.dataset.caption || '';
    }
    rows.forEach(function (r) {
      r.addEventListener('mouseenter', function () { preview(r); });
      r.addEventListener('focus', function () { preview(r); });
    });
    $$('.svc-tabs button', root).forEach(function (tab) {
      tab.addEventListener('click', function () {
        $$('.svc-tabs button', root).forEach(function (t) { t.setAttribute('aria-selected', String(t === tab)); });
        var cat = tab.dataset.cat, first = null;
        rows.forEach(function (r) {
          var show = cat === 'all' || r.dataset.cat === cat;
          r.parentElement.hidden = !show;
          if (show && !first) first = r;
        });
        if (first) preview(first);
      });
    });
    if (rows[0]) preview(rows[0]);
  });

  /* ---------- testimonials slider */
  $$('[data-quotes]').forEach(function (root) {
    var items = $$('.quote', root), i = 0, count = $('.count', root), t = null;
    function go(n) {
      i = (n + items.length) % items.length;
      items.forEach(function (q, k) { q.classList.toggle('is-active', k === i); q.setAttribute('aria-hidden', String(k !== i)); });
      if (count) count.textContent = (i + 1) + ' / ' + items.length;
    }
    function auto() { clearInterval(t); if (!reduce) t = setInterval(function () { go(i + 1); }, 8000); }
    var prev = $('[data-prev]', root), next = $('[data-next]', root);
    if (prev) prev.addEventListener('click', function () { go(i - 1); auto(); });
    if (next) next.addEventListener('click', function () { go(i + 1); auto(); });
    root.addEventListener('mouseenter', function () { clearInterval(t); });
    root.addEventListener('mouseleave', auto);
    go(0); auto();
  });

  /* ---------- lightbox */
  var lb = $('.lightbox'), lbItems = [], lbI = 0;
  function openLightbox(items, i) {
    if (!lb) return;
    lbItems = items; lbI = i; renderLb();
    lb.classList.add('open'); document.body.classList.add('lightbox-open');
    $('.lb-close', lb).focus();
  }
  function renderLb() {
    var it = lbItems[lbI];
    $('img', lb).src = it.full; $('img', lb).alt = it.alt; $('p', lb).textContent = it.alt;
  }
  function closeLightbox() { if (lb && lb.classList.contains('open')) { lb.classList.remove('open'); document.body.classList.remove('lightbox-open'); } }
  if (lb) {
    $('.lb-close', lb).addEventListener('click', closeLightbox);
    $('.lb-prev', lb).addEventListener('click', function () { lbI = (lbI - 1 + lbItems.length) % lbItems.length; renderLb(); });
    $('.lb-next', lb).addEventListener('click', function () { lbI = (lbI + 1) % lbItems.length; renderLb(); });
    lb.addEventListener('click', function (e) { if (e.target === lb) closeLightbox(); });
  }
  document.addEventListener('click', function (e) {
    var img = e.target.closest && e.target.closest('img[data-zoom]');
    if (!img || img.closest('a')) return;
    openLightbox([{ full: img.dataset.zoom, alt: img.alt }], 0);
  });
  $$('[data-gallery]').forEach(function (g) {
    var btns = $$('button', g);
    var items = btns.map(function (b) { return { full: b.dataset.full, alt: $('img', b).alt }; });
    btns.forEach(function (b, i) { b.addEventListener('click', function () { openLightbox(items, i); }); });
  });

  /* ---------- contact quick form -> WhatsApp */
  $$('form[data-wa-form]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var f = new FormData(form), lines = ['Hello Le Mans Autoworks,'];
      f.forEach(function (v, k) { if (String(v).trim()) lines.push(k + ': ' + v); });
      window.open('https://wa.me/' + WA + '?text=' + encodeURIComponent(lines.join('\n')), '_blank', 'noopener');
    });
  });

  /* ---------- booking wizard */
  var bk = $('#booking');
  if (bk) {
    var steps = $$('.step', bk), prog = $$('.progress li', bk), cur = 0;
    var err = function (s) { return $('.form-error', steps[s]); };
    var techs = DATA.technicians || [];
    var params = new URLSearchParams(location.search);

    // prefill from links such as book-service.html?service=wheel-alignment&tech=adriko
    if (params.get('service')) params.get('service').split(',').forEach(function (s) {
      var c = $('input[name="service"][value="' + s + '"]', bk); if (c) c.checked = true;
    });
    if (params.get('brand')) { var bc = $('input[name="brand"][value="' + params.get('brand') + '"]', bk); if (bc) bc.checked = true; }
    if (params.get('tech')) { var tc = $('input[name="tech"][value="' + params.get('tech') + '"]', bk); if (tc) tc.checked = true; }

    var dateIn = $('#bk-date', bk);
    if (dateIn) { var d = new Date(); dateIn.min = d.toISOString().slice(0, 10); }

    function selected(name) { return $$('input[name="' + name + '"]:checked', bk).map(function (i) { return i.value; }); }
    function labelFor(input) { var s = input && input.closest('label'); return s ? (s.dataset.label || s.textContent.trim()) : ''; }
    function serviceNames() { return $$('input[name="service"]:checked', bk).map(labelFor); }

    function rankTechs() {
      var chosen = selected('service');
      var opts = $$('.tech-opt[data-tech]', bk);
      opts.forEach(function (o) {
        var t = techs.filter(function (x) { return x.slug === o.dataset.tech; })[0];
        if (!t) return;
        var hits = chosen.filter(function (s) { return t.services.indexOf(s) > -1; }).length;
        o.classList.toggle('is-dim', chosen.length > 0 && hits === 0);
        o.style.order = hits ? String(10 - hits) : '20';
        var m = $('.match', o);
        if (m) m.textContent = hits ? (hits === chosen.length ? 'Covers everything you picked' : 'Covers ' + hits + ' of ' + chosen.length + ' services') : '';
        if (m) m.hidden = !hits;
      });
    }

    function summary() {
      var set = function (k, v) { var el = $('[data-sum="' + k + '"]', bk); if (el) el.textContent = v || '—'; };
      set('services', serviceNames().join(', '));
      var b = $('input[name="brand"]:checked', bk);
      var model = ($('#bk-model', bk) || {}).value || '';
      set('vehicle', [b ? labelFor(b) : '', model].join(' ').trim());
      var t = $('input[name="tech"]:checked', bk);
      set('tech', t ? labelFor(t) : '');
      var dt = ($('#bk-date', bk) || {}).value, slot = $('input[name="slot"]:checked', bk);
      set('when', [dt ? new Date(dt + 'T00:00').toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'short' }) : '', slot ? labelFor(slot) : ''].join(', ').replace(/^, |, $/g, ''));
    }

    function validate(i) {
      var e = '';
      if (i === 0 && !selected('service').length) e = 'Choose at least one service to continue.';
      if (i === 1 && !$('input[name="brand"]:checked', bk)) e = 'Choose your car brand, or pick Other.';
      if (i === 3 && !($('#bk-date', bk).value)) e = 'Pick a preferred date. The workshop will confirm it with you.';
      if (i === 4) {
        if (!$('#bk-name', bk).value.trim()) e = 'Add your name so the team knows who to ask for.';
        else if ($('#bk-phone', bk).value.replace(/\D/g, '').length < 9) e = 'Add a phone number the workshop can reach you on.';
      }
      if (err(i)) err(i).textContent = e;
      return !e;
    }

    function buildReview() {
      var rows = [
        ['Services', serviceNames().join(', ')],
        ['Car', ($('[data-sum="vehicle"]', bk) || {}).textContent],
        ['Year / reg.', [$('#bk-year', bk).value, $('#bk-reg', bk).value].filter(Boolean).join(' · ')],
        ['Technician', ($('[data-sum="tech"]', bk) || {}).textContent],
        ['Preferred visit', ($('[data-sum="when"]', bk) || {}).textContent],
        ['Visit type', labelFor($('input[name="visit"]:checked', bk))],
        ['Name', $('#bk-name', bk).value],
        ['Phone', $('#bk-phone', bk).value],
        ['Notes', $('#bk-notes', bk).value]
      ].filter(function (r) { return r[1] && String(r[1]).trim() && r[1] !== '—'; });
      $('#bk-review', bk).innerHTML = rows.map(function (r) {
        var td = document.createElement('td'); td.textContent = r[1];
        return '<tr><th scope="row">' + r[0] + '</th>' + td.outerHTML + '</tr>';
      }).join('');
      return rows;
    }

    var first = true;
    function go(i) {
      cur = i;
      steps.forEach(function (s, k) { s.classList.toggle('is-active', k === i); });
      prog.forEach(function (p, k) { p.classList.toggle('done', k < i); p.classList.toggle('current', k === i); });
      if (i === 2) rankTechs();
      if (i === 5) buildReview();
      summary();
      if (!first) { var h = $('h2', steps[i]); if (h) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); } }
      first = false;
      var top = bk.getBoundingClientRect().top + window.scrollY - 100;
      if (!first && window.scrollY > top) window.scrollTo({ top: top, behavior: reduce ? 'auto' : 'smooth' });
    }
    $$('[data-next]', bk).forEach(function (b) { b.addEventListener('click', function () { if (validate(cur)) go(cur + 1); }); });
    $$('[data-back]', bk).forEach(function (b) { b.addEventListener('click', function () { go(cur - 1); }); });
    bk.addEventListener('change', function () { summary(); if (err(cur)) err(cur).textContent = ''; });
    bk.addEventListener('input', summary);

    $('#bk-send', bk).addEventListener('click', function () {
      if (!$('#bk-consent', bk).checked) { err(5).textContent = 'Tick the box to confirm your details.'; return; }
      var rows = buildReview();
      var msg = ['Hello Le Mans Autoworks, I would like to book a service.', ''].concat(rows.map(function (r) { return r[0] + ': ' + r[1]; }));
      msg.push('', 'Please include my free 20-point health check.');
      window.open('https://wa.me/' + WA + '?text=' + encodeURIComponent(msg.join('\n')), '_blank', 'noopener');
      $('#bk-sent', bk).hidden = false;
    });
    go(0);
  }


  /* =============== v3 interactive layer =============== */
  var canHover = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  var conn = navigator.connection || {};
  var smallScreen = window.innerWidth < 900 || conn.saveData || /(^|-)2g|3g/.test(conn.effectiveType || '');

  /* ---------- background videos: HD or phone file, loaded only near the screen */
  function srcFor(v) { return smallScreen ? v.dataset.sd : v.dataset.hd; }
  function loadVideo(v) { if (!v.getAttribute('src') && v.dataset.hd) { v.src = srcFor(v); v.load(); } }
  function playVideo(v) { if (reduce) return; loadVideo(v); var p = v.play(); if (p && p.catch) p.catch(function () {}); }
  var lazyVids = $$('video[data-hd]').filter(function (v) { return !v.closest('.hero-media'); });
  if ('IntersectionObserver' in window) {
    var vio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) playVideo(en.target); else en.target.pause(); });
    }, { rootMargin: '200px 0px', threshold: 0.01 });
    lazyVids.forEach(function (v) { if (v.hasAttribute('data-eager')) loadVideo(v); vio.observe(v); });
  } else lazyVids.forEach(playVideo);

  /* ---------- hero: clickable chapters over a crossfading playlist */
  var hero = $('.hero');
  if (hero) {
    var hv = $$('.hero-media video', hero), chapters = $$('.chapter', hero), toggle = $('.video-toggle', hero);
    var idx = 0, paused = reduce, userPaused = false, timer = null, DUR = 7500, started = 0, remaining = DUR;
    function bar(i, run, ms) {
      chapters.forEach(function (c, k) {
        var b = $('.bar i', c);
        c.classList.toggle('is-active', k === i);
        if (k !== i) { b.style.transition = 'none'; b.style.width = k < i ? '100%' : '0'; return; }
        if (!run) { var w = b.getBoundingClientRect().width / b.parentNode.getBoundingClientRect().width * 100; b.style.transition = 'none'; b.style.width = w + '%'; return; }
        b.style.transition = 'none'; if (ms === DUR) b.style.width = '0';
        void b.offsetWidth; b.style.transition = 'width ' + ms + 'ms linear'; b.style.width = '100%';
      });
    }
    function show(i) {
      idx = (i + hv.length) % hv.length;
      hv.forEach(function (v, k) {
        if (k === idx) { loadVideo(v); v.classList.add('is-active'); try { v.currentTime = 0; } catch (e) {} if (!paused) playVideo(v); }
        else { v.classList.remove('is-active'); v.pause(); }
      });
      var nx = hv[(idx + 1) % hv.length]; if (nx) setTimeout(function () { loadVideo(nx); }, 1500);
      remaining = DUR; schedule();
    }
    function schedule() {
      clearTimeout(timer);
      if (paused) { bar(idx, false); return; }
      started = Date.now(); bar(idx, true, remaining);
      timer = setTimeout(function () { show(idx + 1); }, remaining);
    }
    function setPaused(p) {
      if (p && !paused) remaining = Math.max(600, remaining - (Date.now() - started));
      paused = p;
      if (toggle) { toggle.setAttribute('aria-label', p ? 'Play background video' : 'Pause background video'); toggle.innerHTML = p ? toggle.dataset.play : toggle.dataset.pause; }
      var v = hv[idx]; if (v) { if (p) v.pause(); else playVideo(v); }
      schedule();
    }
    chapters.forEach(function (c, k) { c.addEventListener('click', function () { if (userPaused) { userPaused = false; paused = false; setPaused(false); } show(k); }); });
    if (toggle) toggle.addEventListener('click', function () { userPaused = !paused; setPaused(!paused); });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (en) {
      if (userPaused || reduce) return;
      setPaused(!en[0].isIntersecting);
    }, { threshold: 0.05 }).observe(hero);
    show(0); setPaused(paused);
    // gentle parallax on the footage
    if (canHover && !reduce) {
      var media = $('.hero-media', hero);
      hero.addEventListener('pointermove', function (e) {
        var r = hero.getBoundingClientRect();
        media.style.setProperty('--px', ((e.clientX - r.left) / r.width - 0.5) * -22 + 'px');
        media.style.setProperty('--py', ((e.clientY - r.top) / r.height - 0.5) * -14 + 'px');
      });
    }
  }

  /* ---------- spotlight on dark sections */
  if (canHover && !reduce) {
    var spotRaf = 0, spotEl = null, spotE = null;
    document.addEventListener('pointermove', function (e) {
      spotE = e; spotEl = e.target.closest && e.target.closest('.spot');
      if (!spotRaf && spotEl) spotRaf = requestAnimationFrame(function () {
        spotRaf = 0; if (!spotEl) return;
        var r = spotEl.getBoundingClientRect();
        spotEl.style.setProperty('--mx', (spotE.clientX - r.left) + 'px');
        spotEl.style.setProperty('--my', (spotE.clientY - r.top) + 'px');
      });
    }, { passive: true });
  }

  /* ---------- 3D tilt + glare on photos and cards */
  if (canHover && !reduce) {
    var tiltEl = null, tiltRaf = 0, tE = null;
    function resetTilt(el) { el.classList.remove('is-tilting'); el.style.setProperty('--rx', '0deg'); el.style.setProperty('--ry', '0deg'); }
    document.addEventListener('pointermove', function (e) {
      var el = e.target.closest && e.target.closest('.tilt');
      if (tiltEl && tiltEl !== el) resetTilt(tiltEl);
      tiltEl = el; tE = e;
      if (!el || tiltRaf) return;
      tiltRaf = requestAnimationFrame(function () {
        tiltRaf = 0; if (!tiltEl) return;
        var r = tiltEl.getBoundingClientRect(), x = (tE.clientX - r.left) / r.width, y = (tE.clientY - r.top) / r.height;
        var max = r.width > 500 ? 4 : 7;
        tiltEl.classList.add('is-tilting');
        tiltEl.style.setProperty('--ry', ((x - 0.5) * max * 2).toFixed(2) + 'deg');
        tiltEl.style.setProperty('--rx', ((0.5 - y) * max * 2).toFixed(2) + 'deg');
        tiltEl.style.setProperty('--gx', (x * 100).toFixed(1) + '%');
        tiltEl.style.setProperty('--gy', (y * 100).toFixed(1) + '%');
      });
    }, { passive: true });
    document.addEventListener('pointerleave', function () { if (tiltEl) resetTilt(tiltEl); tiltEl = null; });
  }

  /* ---------- scroll effects: hero image parallax and video-band zoom (visible elements only) */
  var plx = $$('img[data-parallax]'), scrub = $$('[data-scrub]');
  if (!reduce && (plx.length || scrub.length)) {
    var sRaf = 0;
    function onScrollFx() {
      sRaf = 0;
      var vh = window.innerHeight;
      plx.forEach(function (im) { var r = im.parentNode.getBoundingClientRect(); if (r.bottom > 0 && r.top < vh) im.style.setProperty('--plx', (-r.top * 0.18).toFixed(1) + 'px'); });
      scrub.forEach(function (sec) {
        var r = sec.getBoundingClientRect(); if (r.bottom < 0 || r.top > vh) return;
        var t = Math.min(1, Math.max(0, (vh - r.top) / (vh + r.height)));
        var v = $('video', sec); if (v) v.style.setProperty('--s', (1.16 - t * 0.16).toFixed(3));
      });
    }
    window.addEventListener('scroll', function () { if (!sRaf) sRaf = requestAnimationFrame(onScrollFx); }, { passive: true });
    onScrollFx();
  }

  /* ---------- 3D brand ring: drag to turn, click a make to book */
  $$('[data-ring]').forEach(function (stage) {
    var ring = $('.ring', stage), tiles = $$('.ring-tile', stage), n = tiles.length, step = 360 / n;
    var cur = $('.ring-current span', stage.closest('section'));
    var rot = 0, vel = reduce ? 0 : -0.1, auto = reduce ? 0 : -0.1, dragging = false, lastX = 0, moved = 0, visible = false, raf = 0, front = -1;
    stage.setAttribute('tabindex', '0');
    stage.setAttribute('role', 'region');
    stage.setAttribute('aria-label', 'Car brands we service. Use the left and right arrow keys to turn.');
    function draw() {
      ring.style.setProperty('--rot', rot.toFixed(2) + 'deg');
      var best = -2, bi = 0;
      for (var i = 0; i < n; i++) {
        var a = (i * step + rot) * Math.PI / 180, c = Math.cos(a);
        tiles[i].style.opacity = (0.18 + 0.82 * Math.max(0, c)).toFixed(2);
        tiles[i].style.pointerEvents = c > 0.2 ? 'auto' : 'none';
        tiles[i].tabIndex = c > 0.6 ? 0 : -1;
        if (c > best) { best = c; bi = i; }
      }
      if (bi !== front) {
        if (front > -1) tiles[front].classList.remove('is-front');
        front = bi; tiles[bi].classList.add('is-front');
        if (cur) { var sp = document.createElement('span'); sp.textContent = $('.ring-name', tiles[bi]).textContent; cur.replaceWith(sp); cur = sp; }
      }
    }
    function tick() {
      raf = 0;
      if (!dragging) { vel += (auto - vel) * 0.03; rot += vel; }
      draw();
      if (visible && (Math.abs(vel) > 0.001 || dragging)) raf = requestAnimationFrame(tick);
    }
    function kick() { if (!raf) raf = requestAnimationFrame(tick); }
    stage.addEventListener('pointerdown', function (e) { dragging = true; moved = 0; lastX = e.clientX; vel = 0; stage.setPointerCapture(e.pointerId); kick(); });
    stage.addEventListener('pointermove', function (e) { if (!dragging) return; var dx = e.clientX - lastX; lastX = e.clientX; moved += Math.abs(dx); rot += dx * 0.32; vel = dx * 0.32; kick(); });
    function end() { if (!dragging) return; dragging = false; auto = reduce ? 0 : (vel < 0 ? -0.1 : 0.1); kick(); }
    stage.addEventListener('pointerup', end); stage.addEventListener('pointercancel', end);
    stage.addEventListener('click', function (e) { if (moved > 6) { e.preventDefault(); e.stopPropagation(); } }, true);
    stage.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') { e.preventDefault(); auto = 0; vel = 0; rot += (e.key === 'ArrowLeft' ? step : -step); draw(); }
      if (e.key === 'Enter' && front > -1 && e.target === stage) tiles[front].click();
    });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (en) { visible = en[0].isIntersecting; if (visible) kick(); }, { threshold: 0.05 }).observe(stage);
    else visible = true;
    draw();
  });

  /* ---------- team flip cards */
  $$('[data-flip]').forEach(function (card) {
    var front = $('.flip-front', card), back = $('.flip-back', card), open = $('.flip-front .flip-btn', card);
    function set(on) {
      card.classList.toggle('is-flipped', on);
      open.setAttribute('aria-expanded', String(on));
      back.setAttribute('aria-hidden', String(!on)); front.setAttribute('aria-hidden', String(on));
      $$('a, button', back).forEach(function (el) { el.tabIndex = on ? 0 : -1; });
      $$('a, button', front).forEach(function (el) { el.tabIndex = on ? -1 : 0; });
      (on ? $('.btn', back) : open).focus({ preventScroll: true });
    }
    open.addEventListener('click', function () { set(true); });
    $('.flip-back-btn', card).addEventListener('click', function () { set(false); });
  });

  /* ---------- facility: 3D floor plan + list drive the zone viewer */
  $$('[data-zones]').forEach(function (root) {
    var ctrls = $$('[data-zone]', root), img = $('.zone-view img', root), h = $('.zone-view h3', root), p = $('.zone-view p', root);
    ctrls.forEach(function (b) {
      b.addEventListener('click', function () {
        var key = b.dataset.zone;
        ctrls.forEach(function (x) { var on = x.dataset.zone === key; x.classList.toggle('is-on', on); if (x.hasAttribute('aria-pressed')) x.setAttribute('aria-pressed', String(on)); });
        delete img.dataset.fellback; img.src = b.dataset.img; img.alt = b.dataset.title; h.textContent = b.dataset.title; p.textContent = b.dataset.text;
      });
    });
  });

  /* ---------- footer year */
  $$('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
