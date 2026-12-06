// ENG:Datrix — small interactions
document.addEventListener('DOMContentLoaded', function(){
  // close mobile nav after a link click
  document.querySelectorAll('.nav a').forEach(function(a){
    a.addEventListener('click', function(){ document.querySelector('.nav').classList.remove('open'); });
  });
  // audio: if a file is missing, mark the card instead of showing a dead player
  document.querySelectorAll('audio').forEach(function(au){
    au.addEventListener('error', function(){
      var c = au.closest('.audio'); if(!c) return;
      c.classList.add('pending');
      var t = c.querySelector('.ap-t'); if(t) t.textContent = 'التعليق الصوتي بيتسجل';
    });
  });
});

// real video: jump links seek the embedded player to the creator's chapter markers
document.addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('.jump');
  if (!b) return;
  const box = b.closest('.vidbox'); if (!box) return;
  const f = box.querySelector('iframe'); if (!f) return;
  const t = parseInt(b.dataset.t, 10) || 0;
  f.src = 'https://www.youtube-nocookie.com/embed/' + box.dataset.vid + '?rel=0&modestbranding=1&autoplay=1&start=' + t;
  box.scrollIntoView({behavior:'smooth', block:'center'});
});
