// One page view, one count, no cookie and no third party script that tracks anyone.
// The page can only WRITE a view: it calls a counting pixel that answers with an empty 1x1 GIF.
// The number itself lives behind a login on a private dashboard, so reading the page source
// gets you no way to read the count. The old endpoint (abacus) answered every anonymous GET
// with the number, which is why it went.
(function () {
  try {
    if (navigator.doNotTrack === '1' || window.doNotTrack === '1') return;
    if (/bot|crawler|spider|preview|headless|monitor|lighthouse|pingdom/i.test(navigator.userAgent)) return;
    var p = location.pathname;
    if (!p) return;
    var img = new Image(1, 1);
    img.referrerPolicy = 'no-referrer-when-downgrade';
    img.src = 'https://datrix-mechanics.goatcounter.com/count?p=' + encodeURIComponent(p) +
      '&t=' + encodeURIComponent(document.title || '') + '&_=' + Date.now();
  } catch (e) {}
})();
