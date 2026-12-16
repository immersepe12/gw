/* Generations Wellness — v2 enhancement script (no dependencies, ~7KB)
   Every module is optional enhancement; the page is complete without JS.
   Spec: docs/design-v2-spec.md */
(function () {
  'use strict';

  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var header = document.querySelector('.site-header');
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('site-nav');

  /* ---------------------------------------------- mobile navigation drawer */
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = document.body.classList.toggle('nav-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    nav.addEventListener('click', function (e) {
      if (e.target.closest('a')) {
        document.body.classList.remove('nav-open');
        toggle.setAttribute('aria-expanded', 'false');
      }
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && document.body.classList.contains('nav-open')) {
        document.body.classList.remove('nav-open');
        toggle.setAttribute('aria-expanded', 'false');
        toggle.focus();
      }
      if (e.key === 'Tab' && document.body.classList.contains('nav-open')) {
        var focusables = [toggle].concat(
          Array.prototype.slice.call(nav.querySelectorAll('a, button'))
        );
        var first = focusables[0];
        var last = focusables[focusables.length - 1];
        if (e.shiftKey && document.activeElement === first) {
          e.preventDefault(); last.focus();
        } else if (!e.shiftKey && document.activeElement === last) {
          e.preventDefault(); first.focus();
        }
      }
    });
    document.addEventListener('click', function (e) {
      if (!document.body.classList.contains('nav-open')) return;
      if (e.target.closest('.site-nav') || e.target.closest('.nav-toggle')) return;
      document.body.classList.remove('nav-open');
      toggle.setAttribute('aria-expanded', 'false');
    });
  }

  /* ---------------------------------------------- grouped nav: disclosure submenus (keyboard, touch, mobile) */
  var menuBtns = Array.prototype.slice.call(document.querySelectorAll('.submenu-btn'));
  function closeMenus(except) {
    menuBtns.forEach(function (b) {
      if (b === except) return;
      b.setAttribute('aria-expanded', 'false');
      b.parentNode.classList.remove('open');
    });
  }
  menuBtns.forEach(function (btn) {
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var li = btn.parentNode, open = btn.getAttribute('aria-expanded') !== 'true';
      closeMenus(btn);
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      li.classList.toggle('open', open);
      li.classList.toggle('closed', !open);
    });
  });
  document.addEventListener('click', function (e) { if (!e.target.closest('.has-menu')) closeMenus(); });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    var openBtn = menuBtns.filter(function (b) { return b.getAttribute('aria-expanded') === 'true'; })[0];
    var inMenu = document.activeElement && document.activeElement.closest && document.activeElement.closest('.has-menu');
    if (openBtn) { closeMenus(); openBtn.parentNode.classList.add('closed'); openBtn.focus(); }
    else if (inMenu) { inMenu.classList.add('closed'); var b = inMenu.querySelector('.submenu-btn'); if (b) b.focus(); }
  });
  document.querySelectorAll('.has-menu').forEach(function (li) {
    li.addEventListener('mouseleave', function () { li.classList.remove('closed'); });
    li.addEventListener('focusout', function (e) { if (!li.contains(e.relatedTarget)) li.classList.remove('closed'); });
  });

  /* ---------------------------------------------- header: transparent-over-hero flip
     A sentinel sits at the hero's end; once it passes above the bar, the header
     flips from transparent-on-dark to the cream ledger bar. */
  var sentinel = document.querySelector('.hero-end-sentinel');
  if (header && sentinel && 'IntersectionObserver' in window) {
    new IntersectionObserver(function (entries) {
      var e = entries[0];
      header.classList.toggle('past-hero', !e.isIntersecting && e.boundingClientRect.top < 0);
    }, { rootMargin: '-72px 0px 0px 0px' }).observe(sentinel);
  } else if (header) {
    header.classList.add('past-hero');
  }

  /* ---------------------------------------------- scroll-progress line (fallback)
     Pure-CSS scroll(root) timeline where supported; otherwise one rAF-throttled
     scroll handler writes --progress. */
  var progress = document.querySelector('.progress-line');
  var hasScrollTimeline = window.CSS && CSS.supports && CSS.supports('animation-timeline: scroll(root)');
  if (progress && !hasScrollTimeline) {
    progress.classList.add('js-progress');
    var ticking = false;
    var updateProgress = function () {
      ticking = false;
      var doc = document.documentElement;
      var max = doc.scrollHeight - window.innerHeight;
      progress.style.setProperty('--progress', max > 0 ? Math.min(1, window.scrollY / max) : 0);
    };
    window.addEventListener('scroll', function () {
      if (!ticking) { ticking = true; requestAnimationFrame(updateProgress); }
    }, { passive: true });
    updateProgress();
  }

  /* ---------------------------------------------- oxygen meridian (fallback draw) */
  var meridian = document.querySelector('.meridian');
  if (meridian && !hasScrollTimeline) {
    meridian.classList.add('js-meridian');
    var mTick = false;
    var updateMeridian = function () {
      mTick = false;
      var doc = document.documentElement;
      var max = doc.scrollHeight - window.innerHeight;
      /* 1.35× overshoot keeps the drawn tip ahead of the viewport */
      meridian.style.setProperty('--p', max > 0 ? Math.min(1.35, 1.35 * window.scrollY / max) : 1);
    };
    window.addEventListener('scroll', function () {
      if (!mTick) { mTick = true; requestAnimationFrame(updateMeridian); }
    }, { passive: true });
    updateMeridian();
  }

  /* ---------------------------------------------- on-view reveals
     Fire once at 25% visibility; safety timer guarantees nothing stays hidden. */
  var items = document.querySelectorAll('.reveal');
  var revealAll = function () {
    items.forEach(function (el) { el.classList.add('is-visible'); });
  };
  if (!reduced && 'IntersectionObserver' in window && items.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.25 });
    items.forEach(function (el) { io.observe(el); });
    /* failsafe scoped to the current viewport: rescue stragglers the observer
       missed without cancelling below-fold entrances */
    setTimeout(function () {
      items.forEach(function (el) {
        if (!el.classList.contains('is-visible') &&
            el.getBoundingClientRect().top < window.innerHeight) {
          el.classList.add('is-visible');
          io.unobserve(el);
        }
      });
    }, 2500);
  } else {
    revealAll();
  }

  /* ---------------------------------------------- breath rings: pause off-screen */
  var breathers = document.querySelectorAll('[data-breathe]');
  if (breathers.length && 'IntersectionObserver' in window && !reduced) {
    var bio = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        entry.target.classList.toggle('breathing', entry.isIntersecting);
      });
    }, { threshold: 0 });
    breathers.forEach(function (el) { bio.observe(el); });
  }

  /* ---------------------------------------------- steps axis + generic in-view hooks
     (fallback timing for scroll-linked fills where scroll timelines are missing) */
  var inviewEls = document.querySelectorAll('[data-inview]');
  if (inviewEls.length && 'IntersectionObserver' in window) {
    var vio = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('in-view');
          vio.unobserve(entry.target);
        }
      });
    }, { threshold: 0.35 });
    inviewEls.forEach(function (el) { vio.observe(el); });
  }

  /* ---------------------------------------------- pressure counters (truth-first)
     Canonical numbers live in the HTML. Only when scroll-timeline + @property
     support exists AND motion is allowed do we swap in animated counter spans.
     "100%" / "1st" are never wired (data-count guards). */
  var canCount = !reduced && window.CSS && CSS.supports &&
    CSS.supports('animation-timeline: view()') &&
    typeof window.CSSPropertyRule !== 'undefined';
  if (canCount) {
    document.querySelectorAll('.stat-real[data-count]').forEach(function (el) {
      var parts = el.textContent.split('–');
      var frag = document.createDocumentFragment();
      var ok = true;
      parts.forEach(function (p, i) {
        var n = parseInt(p, 10);
        if (isNaN(n)) { ok = false; return; }
        if (i > 0) frag.appendChild(document.createTextNode('–'));
        var s = document.createElement('span');
        s.className = 'stat-count';
        s.style.setProperty('--n', n);
        frag.appendChild(s);
      });
      if (!ok) return;
      var wrap = document.createElement('span');
      wrap.className = 'stat-anim';
      wrap.setAttribute('aria-hidden', 'true');
      wrap.appendChild(frag);
      el.parentNode.insertBefore(wrap, el.nextSibling);
      el.classList.add('stat-real--replaced');
    });
  }
})();

/* Conversion hook: records call clicks and [data-track] clicks with only the event name, pillar id and page
   path, never form data or patient details. No-op until an approved, privacy-reviewed analytics tool defines
   window.gwTrack. */
document.addEventListener('click', function (e) {
  if (typeof window.gwTrack !== 'function' || !e.target.closest) return;
  var t = e.target.closest('[data-track]');
  var tel = e.target.closest('a[href^="tel:"]');
  try {
    if (tel) window.gwTrack('call_click', { page: location.pathname });
    else if (t) window.gwTrack(t.getAttribute('data-track'), { pillar: t.getAttribute('data-pillar') || '', page: location.pathname });
  } catch (err) {}
});

/* "What are your wellness goals?" finder (homepage and /nine-pillars/). Choices stay in the browser. */
document.querySelectorAll('[data-finder]').forEach(function (sec) {
  var box = sec.querySelector('[data-goal-finder]');
  var results = sec.querySelectorAll('.goal-result[data-pillar]');
  var status = sec.querySelector('[data-goal-status]');
  var reset = sec.querySelector('[data-goal-reset]');
  if (!box) return;
  function update() {
    var picked = Array.prototype.map.call(box.querySelectorAll('input:checked'), function (i) { return i.value; });
    results.forEach(function (r) { r.hidden = picked.indexOf(r.getAttribute('data-pillar')) < 0; });
    if (status) status.textContent = picked.length
      ? 'Showing services for ' + picked.length + (picked.length === 1 ? ' goal.' : ' goals.')
      : 'Choose a goal to see matching services.';
    if (reset) reset.hidden = picked.length === 0;
  }
  box.addEventListener('change', update);
  if (reset) reset.addEventListener('click', function () {
    box.querySelectorAll('input:checked').forEach(function (i) { i.checked = false; });
    update();
    box.querySelector('input').focus();
  });
  update();
});

/* Request a Callback / Opening Updates: front end only. Nothing is sent or stored. */
document.querySelectorAll('form[data-gw-form]').forEach(function (form) {
  var msg = form.querySelector('[data-form-msg]');
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var errors = [];
    form.querySelectorAll('[aria-invalid]').forEach(function (el) { el.removeAttribute('aria-invalid'); });
    form.querySelectorAll('[required]').forEach(function (el) {
      var bad = el.type === 'checkbox' ? !el.checked : !el.value.trim();
      if (!bad && el.type === 'email' && el.value && !el.checkValidity()) bad = true;
      if (bad) { el.setAttribute('aria-invalid', 'true'); errors.push(el); }
    });
    if (form.getAttribute('data-gw-form') === 'opening' || form.getAttribute('data-gw-form') === 'circle') {
      var ph = form.querySelector('[name=phone]'), em = form.querySelector('[name=email]');
      if (!ph.value.trim() && !em.value.trim()) { ph.setAttribute('aria-invalid', 'true'); em.setAttribute('aria-invalid', 'true'); errors.push(ph); }
      else if (em.value.trim() && !em.checkValidity()) { em.setAttribute('aria-invalid', 'true'); errors.push(em); }
    } else {
      var em2 = form.querySelector('[name=email]');
      if (em2.value.trim() && !em2.checkValidity()) { em2.setAttribute('aria-invalid', 'true'); errors.push(em2); }
    }
    msg.hidden = false;
    if (errors.length) {
      msg.className = 'form-msg form-msg--error';
      msg.textContent = 'Please check the highlighted fields.';
      errors[0].focus();
      return;
    }
    msg.className = 'form-msg';
    msg.innerHTML = '<strong>Online requests are coming soon.</strong> Your information was not sent. Please call us at <a href="tel:+13692220979">(369) 222-0979</a>.';
    if (typeof window.gwTrack === 'function') { try { window.gwTrack('form_attempt', { form: form.getAttribute('data-gw-form'), page: location.pathname }); } catch (err) {} }
  });
});
