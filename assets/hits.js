// One page view, counted twice while the private counter is unproven:
//  - abacus: the number the daily report reads (publicly readable with the key, see below)
//  - GoatCounter: a private dashboard, write-only from the page
// No cookie, no third-party tracking script. The day key is Cairo-local.
(function () {
  try {
    if (navigator.doNotTrack === '1' || window.doNotTrack === '1') return;
    if (/bot|crawler|spider|preview|headless|monitor|lighthouse|pingdom/i.test(navigator.userAgent)) return;
    var day = new Intl.DateTimeFormat('en-CA', { timeZone: 'Africa/Cairo', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date());
    var img = new Image(1, 1);
    img.src = 'https://abacus.jasoncameron.dev/hit/eng-datrix-mechanics/' + day + '?_=' + Date.now();
    var p = location.pathname;
    if (!p) return;
    var img2 = new Image(1, 1);
    img2.referrerPolicy = 'no-referrer-when-downgrade';
    img2.src = 'https://datrix-mechanics.goatcounter.com/count?p=' + encodeURIComponent(p) +
      '&t=' + encodeURIComponent(document.title || '') + '&_=' + Date.now();
  } catch (e) {}
})();
