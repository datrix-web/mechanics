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
