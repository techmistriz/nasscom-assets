/* GCC & Talent Regional Summit 2027 */
(function () {
  var header = document.getElementById('site-header');
  var menuButton = header.querySelector('.menu-button');

  var chapters = header.querySelector('.has-dropdown');

  /* Mobile menu */
  function setChapters(open) {
    chapters.classList.toggle('is-expanded', open);
  }
  function setMenu(open) {
    if (open) {
      header.style.setProperty('--scrollbar', window.innerWidth - document.documentElement.clientWidth + 'px');
    }
    header.classList.toggle('is-open', open);
    document.documentElement.classList.toggle('menu-open', open);
    menuButton.setAttribute('aria-expanded', open);
    menuButton.setAttribute('aria-label', open ? 'Close menu' : 'Menu');
    setChapters(false);
  }
  menuButton.addEventListener('click', function () {
    setMenu(!header.classList.contains('is-open'));
  });
  document.getElementById('site-nav').addEventListener('click', function (e) {
    var link = e.target.closest('a');
    if (!link) return;
    /* In the mobile menu, Chapters opens its list instead of leaving the menu */
    if (link.parentNode === chapters && header.classList.contains('is-open')) {
      e.preventDefault();
      setChapters(!chapters.classList.contains('is-expanded'));
      return;
    }
    setMenu(false);
    /* After a mouse click, drop focus so the Chapters dropdown closes */
    if (e.detail) link.blur();
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && header.classList.contains('is-open')) {
      setMenu(false);
      menuButton.focus();
    }
  });
  window.matchMedia('(min-width: 1200px)').addEventListener('change', function () { setMenu(false); });

  /* The header slides away on scroll down and returns on scroll up */
  var last = window.scrollY;
  window.addEventListener('scroll', function () {
    var y = Math.max(0, window.scrollY);
    if (Math.abs(y - last) < 5) return;
    header.classList.toggle('is-hidden', y > last && y > 100);
    last = y;
  }, { passive: true });

  /* Chapter tabs */
  var tabs = document.querySelectorAll('.pill[data-chapter]');
  tabs.forEach(function (tab) {
    tab.addEventListener('click', function () {
      tabs.forEach(function (t) {
        var active = t === tab;
        t.classList.toggle('is-active', active);
        t.setAttribute('aria-pressed', active);
        document.getElementById(t.dataset.chapter).hidden = !active;
      });
    });
  });
})();
