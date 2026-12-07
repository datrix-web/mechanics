// scroll reveals + light parallax (transform only, phone-friendly)
(function(){
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var els = [].slice.call(document.querySelectorAll('.card,.row,.sec-head,.stat,figure,.callout,.simwrap,.honest,.lesson h1,.lesson .sub,.audio'));
  els.forEach(function(el){ el.classList.add('reveal'); });
  if (reduce || !('IntersectionObserver' in window)) { els.forEach(function(el){ el.classList.add('in'); }); return; }
  var io = new IntersectionObserver(function(entries){
    entries.forEach(function(e){
      if (e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); }
    });
  }, {rootMargin:'0px 0px -6% 0px', threshold:0.06});
  els.forEach(function(el){ io.observe(el); });

  var mesh = document.querySelector('.bgfx .mesh');
  if (!mesh) return;
  var ticking = false;
  window.addEventListener('scroll', function(){
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(function(){
      var y = window.scrollY || 0;
      mesh.style.transform = 'translate3d(0,' + (y * 0.05) + 'px,0)';
      ticking = false;
    });
  }, {passive:true});
})();

/* click-to-play video: the poster is one image, the YouTube player only loads when it is asked for */
document.addEventListener('click', function (e) {
  var b = e.target.closest && e.target.closest('.ytf');
  if (!b) return;
  var id = b.getAttribute('data-id'), t = b.getAttribute('data-title') || '';
  var f = document.createElement('iframe');
  f.src = 'https://www.youtube-nocookie.com/embed/' + id + '?rel=0&modestbranding=1&autoplay=1';
  f.title = t;
  f.setAttribute('loading', 'lazy');
  f.setAttribute('allow', 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture');
  f.setAttribute('allowfullscreen', '');
  f.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;border:0;display:block';
  b.parentNode.replaceChild(f, b);
});
document.addEventListener('keydown', function (e) {
  if (e.key !== 'Enter' && e.key !== ' ') return;
  var b = document.activeElement;
  if (b && b.classList && b.classList.contains('ytf')) { e.preventDefault(); b.click(); }
});
