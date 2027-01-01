(function(){
  var root=document.documentElement, KEY='ast-theme';
  try{var saved=localStorage.getItem(KEY); if(saved) root.setAttribute('data-theme',saved);}catch(e){}
  function isDark(){
    var t=root.getAttribute('data-theme');
    if(t) return t==='dark';
    return window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches;
  }
  var btn=document.getElementById('themeBtn');
  function sync(){ if(!btn) return; btn.textContent=isDark()?'浅色模式':'深色模式'; btn.title=isDark()?'切换到浅色模式':'切换到深色模式'; btn.setAttribute('aria-pressed', isDark()?'true':'false'); }
  if(btn){ sync(); btn.addEventListener('click',function(){
    var next=isDark()?'light':'dark';
    root.setAttribute('data-theme',next);
    try{localStorage.setItem(KEY,next);}catch(e){}
    sync();
  });}

  var input=document.getElementById('filter');
  if(input){
    var items=[].slice.call(document.querySelectorAll('article.md ul > li'));
    var count=document.getElementById('filterCount');
    var total=items.length;
    if(count) count.textContent='共 '+total+' 条';
    var timer=null;
    input.addEventListener('input',function(){
      clearTimeout(timer);
      timer=setTimeout(function(){
        var q=input.value.trim().toLowerCase(), shown=0;
        items.forEach(function(li){
          var ok=!q||li.textContent.toLowerCase().indexOf(q)!==-1;
          li.classList.toggle('hidden',!ok);
          if(ok) shown++;
        });
        if(count) count.textContent=q?('匹配 '+shown+' / '+total+' 条'):('共 '+total+' 条');
      },90);
    });
  }

  var top=document.getElementById('toTop');
  if(top){
    var onScroll=function(){ top.classList.toggle('show', window.scrollY>620); };
    window.addEventListener('scroll',onScroll,{passive:true}); onScroll();
    top.addEventListener('click',function(){ window.scrollTo({top:0,behavior:'smooth'}); });
  }
})();
