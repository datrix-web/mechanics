// One page view, counted once, privately: GoatCounter records the hit and only
// a signed-in dashboard can read it. No cookie, no third-party tracker script.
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
