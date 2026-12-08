// One page view, one count, no cookie and no third party script that tracks anyone.
// The day key is Cairo-local so the number matches the day the reader lives in.
(function () {
  try {
    if (navigator.doNotTrack === '1' || window.doNotTrack === '1') return;
    if (/bot|crawler|spider|preview|headless|monitor|lighthouse|pingdom/i.test(navigator.userAgent)) return;
    var day = new Intl.DateTimeFormat('en-CA', { timeZone: 'Africa/Cairo', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date());
    var img = new Image(1, 1);
    img.src = 'https://abacus.jasoncameron.dev/hit/eng-datrix-mechanics/' + day + '?_=' + Date.now();
  } catch (e) {}
})();
