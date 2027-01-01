
/* Safwa first edit: count-up statistics (light and dark), rerun on theme switch */
(function(){
  function run(){
    var sec=document.getElementById('safwa-numbers'); if(!sec) return;
    sec.querySelectorAll('a span:first-child').forEach(function(el){
      var raw=el.dataset.v||el.textContent.trim(); el.dataset.v=raw;
      var target=parseInt(raw.replace(/[^0-9]/g,''),10); if(!target) return;
      var plus=raw.indexOf('+')>-1, start=null, dur=target<100?1800:target<1000?2000:2500;
      function step(t){ if(!start)start=t; var p=Math.min((t-start)/dur,1);
        el.textContent=(plus?'+':'')+Math.round(target*p).toLocaleString('en-US');
        if(p<1) requestAnimationFrame(step); else el.textContent=raw; }
      requestAnimationFrame(step);
    });
  }
  var sec=document.getElementById('safwa-numbers');
  if(sec && 'IntersectionObserver' in window){
    new IntersectionObserver(function(e,o){ if(e[0].isIntersecting){ run(); o.disconnect(); } },{threshold:0.05}).observe(sec);
  } else if(sec){ run(); }
  new MutationObserver(run).observe(document.documentElement,{attributes:true,attributeFilter:['class']});
})();
