// hallach · Click-Dummy
(function(){
  var b=document.body, hdr=document.querySelector('.hdr');
  // Header: transparent über dem Hero, danach weiß
  function onScroll(){ if(!hdr.classList.contains('on-light')) hdr.classList.toggle('solid', window.scrollY>40); }
  window.addEventListener('scroll', onScroll, {passive:true}); onScroll();
  // Mobile-Menü
  var burger=document.querySelector('.burger');
  if(burger) burger.addEventListener('click', function(){ var o=b.classList.toggle('menu-open'); burger.setAttribute('aria-expanded', o); });
  document.querySelectorAll('.mnav a').forEach(function(a){ a.addEventListener('click', function(){ b.classList.remove('menu-open'); }); });
  // Hero-Slideshow
  var slides=document.querySelectorAll('.hero .slide'), ticks=document.querySelectorAll('.hero .ticks button'), i=0, t;
  function show(n){ slides.forEach(function(s,k){ s.classList.toggle('active',k===n); }); ticks.forEach(function(s,k){ s.classList.toggle('active',k===n); }); i=n; }
  function next(){ show((i+1)%slides.length); }
  if(slides.length>1){ t=setInterval(next,5500); ticks.forEach(function(btn,k){ btn.addEventListener('click',function(){ clearInterval(t); show(k); t=setInterval(next,5500); }); }); }
  // Einblenden beim Scrollen
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } }); }, {threshold:.12});
    document.querySelectorAll('.rv').forEach(function(el){ io.observe(el); });
  } else document.querySelectorAll('.rv').forEach(function(el){ el.classList.add('in'); });
  // Kontakt: Termin / Anfrage umschalten
  var tabs=document.querySelectorAll('.tabs button');
  function setTab(name){ tabs.forEach(function(x){ x.classList.toggle('active', x.dataset.tab===name); }); document.querySelectorAll('[data-pane]').forEach(function(p){ p.hidden = p.dataset.pane!==name; }); }
  tabs.forEach(function(btn){ btn.addEventListener('click', function(){ setTab(btn.dataset.tab); }); });
  if(tabs.length){ setTab(location.hash==='#anfrage'?'anfrage':'termin'); window.addEventListener('hashchange',function(){ if(location.hash==='#anfrage'||location.hash==='#termin') setTab(location.hash.slice(1)); }); }
  // Interesse aus URL vorwählen (?interesse=feuer)
  var m=location.search.match(/interesse=(\w+)/);
  if(m) document.querySelectorAll('input[name="interesse"][value="'+m[1]+'"]').forEach(function(x){ x.checked=true; });
  // Formulare: im Dummy wird nichts gesendet
  document.querySelectorAll('form[data-dummy]').forEach(function(f){ f.addEventListener('submit', function(e){ e.preventDefault(); f.parentNode.classList.add('sent'); f.parentNode.scrollIntoView({behavior:'smooth',block:'center'}); }); });
})();
