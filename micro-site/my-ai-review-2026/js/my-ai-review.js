/* My AI Review 2026: details form (index), 4-step review (share-your-review)
   and the card on result.html. Data is kept in sessionStorage in the
   browser only; nothing is sent anywhere from these pages. */
(function () {
  var KEY = 'myAiReview2026';
  var MAX_WORDS = 200;

  function load() {
    try { return JSON.parse(sessionStorage.getItem(KEY)) || {}; } catch (e) { return {}; }
  }
  function save(data) {
    try { sessionStorage.setItem(KEY, JSON.stringify(data)); } catch (e) { /* private mode */ }
  }
  function words(text) {
    var t = (text || '').trim();
    return t ? t.split(/\s+/).length : 0;
  }
  function showError(el, msg) {
    var box = el.parentNode.querySelector('.field_error');
    if (!box) {
      box = document.createElement('p');
      box.className = 'field_error';
      box.setAttribute('role', 'alert');
      el.parentNode.appendChild(box);
    }
    box.textContent = msg || '';
    el.classList.toggle('is_invalid', !!msg);
    el.setAttribute('aria-invalid', msg ? 'true' : 'false');
  }

  /* index.html: details form */
  function initDetails() {
    var form = document.querySelector('.review_form');
    if (!form) return;
    var btn = form.querySelector('.quiz_button a');
    var data = load();
    ['name', 'email', 'company', 'designation'].forEach(function (n) {
      var el = form.querySelector('[name="' + n + '"]');
      if (el && data[n]) el.value = data[n];
    });
    btn.setAttribute('href', 'share-your-review.html');
    btn.addEventListener('click', function (e) {
      var ok = true;
      var next = load();
      ['name', 'email', 'company', 'designation'].forEach(function (n) {
        var el = form.querySelector('[name="' + n + '"]');
        var v = el.value.trim();
        var msg = '';
        if (!v) msg = 'This field is required';
        else if (n === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)) msg = 'Please enter a valid email';
        showError(el, msg);
        if (msg) ok = false;
        next[n] = v;
      });
      next.featureConsent = form.querySelector('[name="feature_consent"]').checked;
      next.creditName = form.querySelector('[name="credit_name"]').checked;
      if (!ok) {
        e.preventDefault();
        var first = form.querySelector('.is_invalid');
        if (first) first.focus();
        return;
      }
      save(next);
    });
    form.addEventListener('input', function (e) {
      if (e.target.classList.contains('is_invalid') && e.target.value.trim()) showError(e.target, '');
    });
  }

  /* share-your-review.html: 4-step form */
  function initSteps() {
    var root = document.querySelector('.review_steps');
    if (!root) return;
    var steps = root.querySelectorAll('.review_step');
    var prev = root.querySelector('.review_prev');
    var next = root.querySelector('.review_next');
    var current = 0;
    var data = load();
    data.answers = data.answers || [];

    steps.forEach(function (s, i) {
      var ta = s.querySelector('textarea');
      if (data.answers[i]) ta.value = data.answers[i];
      ta.addEventListener('input', function () {
        if (ta.getAttribute('aria-invalid') === 'true') validate(i);
      });
    });

    function validate(i) {
      var ta = steps[i].querySelector('textarea');
      var n = words(ta.value);
      var msg = '';
      if (!n) msg = 'Please answer this question to continue.';
      else if (n > MAX_WORDS) msg = 'Please keep your answer to ' + MAX_WORDS + ' words (you have ' + n + ').';
      showError(ta, msg);
      return !msg;
    }

    function show(i) {
      current = i;
      steps.forEach(function (s, k) {
        s.hidden = k !== i;
      });
      prev.hidden = i === 0;
      next.textContent = i === steps.length - 1 ? 'SUBMIT' : 'PROCEED';
      root.querySelector('.review_count').textContent = (i + 1) + '/' + steps.length;
    }

    prev.addEventListener('click', function (e) {
      e.preventDefault();
      if (current > 0) {
        show(current - 1);
        steps[current].querySelector('textarea').focus();
      }
    });

    next.addEventListener('click', function (e) {
      e.preventDefault();
      if (!validate(current)) {
        steps[current].querySelector('textarea').focus();
        return;
      }
      data.answers[current] = steps[current].querySelector('textarea').value.trim();
      save(data);
      if (current < steps.length - 1) {
        show(current + 1);
        steps[current].querySelector('textarea').focus();
      } else {
        window.location.href = 'result.html';
      }
    });

    show(0);
  }

  /* result.html: fill the card */
  function fitCard(card) {
    var wrap = card.parentNode;
    var fit = function () {
      var w = wrap.getBoundingClientRect().width;
      /* 1px of bleed on every side (see the CSS translate), so subpixel
         rounding never shows the box behind the card's edges. */
      if (w) wrap.style.setProperty('--card-scale', ((w + 2) / 741.63).toFixed(5));
    };
    fit();
    window.addEventListener('resize', fit);
  }

  function initCard() {
    var card = document.querySelector('.review_card');
    if (!card) return;
    fitCard(card);
    var data = load();
    var set = function (sel, val) {
      var el = card.querySelector(sel);
      if (el && val) el.textContent = val;
    };
    set('.review_card_name', data.name);
    var role = [data.designation, data.company].filter(Boolean).join(', ');
    set('.review_card_role', role);
    (data.answers || []).forEach(function (a, i) {
      set('.review_card_box:nth-child(' + (i + 1) + ') .review_card_answer', a);
    });

    var url = 'https://nasscom.in/MyAIReview2026';
    var text = 'My AI Review 2026. Share yours with #MyAIReview2026';
    var li = document.querySelector('.share_linkedin');
    if (li) li.href = 'https://www.linkedin.com/sharing/share-offsite/?url=' + encodeURIComponent(url);
    var more = document.querySelector('.share_more');
    if (more) more.addEventListener('click', function (e) {
      if (navigator.share) {
        e.preventDefault();
        navigator.share({ title: 'My AI Review 2026', text: text, url: url }).catch(function () {});
      }
    });

    var dl = document.querySelector('.download_review');
    if (dl) dl.addEventListener('click', function (e) {
      e.preventDefault();
      if (!window.html2canvas) return;
      window.html2canvas(card, { scale: 2, backgroundColor: null, useCORS: true, onclone: function (doc) { var c = doc.querySelector('.review_card'); c.style.transform = 'none'; } }).then(function (canvas) {
        var a = document.createElement('a');
        a.download = 'my-ai-review-2026.png';
        a.href = canvas.toDataURL('image/png');
        a.click();
      });
    });
  }

  document.addEventListener('DOMContentLoaded', function () {
    initDetails();
    initSteps();
    initCard();
  });
})();

/* Mobile menu: put the close (X) icon exactly where the hamburger icon is,
   so the icon swaps in place when the menu opens. */
(function () {
  function placeClose() {
    var toggle = document.querySelector('.top-head .hamburger_icon .toggle_icon');
    var wrap = document.querySelector('.hamburger_close_icon');
    var close = wrap && wrap.querySelector('.close_icon');
    if (!toggle || !close) return;
    var t = toggle.getBoundingClientRect();
    if (!t.width) return;
    /* The menu panel is fixed to the viewport, so viewport coordinates work
       even while it is still sliding open. */
    wrap.style.top = t.top + 'px';
    wrap.style.right = (document.documentElement.clientWidth - t.right) + 'px';
    wrap.style.left = 'auto';
    wrap.style.transform = 'none';
    wrap.style.lineHeight = '0';
    close.style.width = t.width + 'px';
    close.style.height = t.height + 'px';
    close.style.margin = '0';
  }
  document.addEventListener('click', function (e) {
    if (e.target.closest && e.target.closest('.top-head .hamburger_icon')) {
      setTimeout(placeClose, 0);
    }
  });
  window.addEventListener('resize', placeClose);
})();
