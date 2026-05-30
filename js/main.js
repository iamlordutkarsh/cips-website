// CIPS Website - shared JS
(function(){
  // Mobile menu toggle
  document.addEventListener('click', e=>{
    if(e.target.closest('.menu-toggle')){
      document.querySelector('nav ul')?.classList.toggle('show');
    } else if(!e.target.closest('nav')){
      document.querySelector('nav ul')?.classList.remove('show');
    }
  });

  // Lightbox - any img with [data-lb] attribute or inside .gallery-grid/.activity-photos
  const lb = document.createElement('div');
  lb.className='lightbox';
  lb.innerHTML='<button class="close" aria-label="Close">&times;</button><button class="nav-btn prev" aria-label="Prev">&#10094;</button><img alt=""><button class="nav-btn next" aria-label="Next">&#10095;</button>';
  document.body.appendChild(lb);
  const lbImg = lb.querySelector('img');
  let imgs=[],idx=0;
  function collect(){
    imgs = Array.from(document.querySelectorAll('.gallery-grid img,.activity-photos img,[data-lb]'));
  }
  function show(i){
    if(!imgs.length)return;
    idx=(i+imgs.length)%imgs.length;
    lbImg.src = imgs[idx].dataset.full || imgs[idx].src;
    lb.classList.add('open');
  }
  document.addEventListener('click',e=>{
    const t = e.target;
    if(t.matches('.gallery-grid img,.activity-photos img,[data-lb]')){
      collect();
      show(imgs.indexOf(t));
    } else if(t.matches('.lightbox .close')||t===lb){
      lb.classList.remove('open');
    } else if(t.matches('.lightbox .next')){
      show(idx+1);
    } else if(t.matches('.lightbox .prev')){
      show(idx-1);
    }
  });
  document.addEventListener('keydown',e=>{
    if(!lb.classList.contains('open'))return;
    if(e.key==='Escape')lb.classList.remove('open');
    else if(e.key==='ArrowRight')show(idx+1);
    else if(e.key==='ArrowLeft')show(idx-1);
  });

  // Filter chips (placements page)
  document.addEventListener('click',e=>{
    const c = e.target.closest('.chip');
    if(!c)return;
    const group = c.parentElement;
    group.querySelectorAll('.chip').forEach(x=>x.classList.remove('active'));
    c.classList.add('active');
    const f = c.dataset.filter;
    document.querySelectorAll('[data-cat]').forEach(el=>{
      el.style.display = (f==='all'||el.dataset.cat===f)?'':'none';
    });
  });

  // Counter animation
  const stats = document.querySelectorAll('h3[data-count]');
  if(stats.length){
    const io = new IntersectionObserver(es=>{
      es.forEach(en=>{
        if(en.isIntersecting){
          const el=en.target, target=+el.dataset.count;
          let n=0; const step=Math.max(1,Math.ceil(target/40));
          const tick=()=>{n+=step;if(n>=target){el.textContent=target+ (el.dataset.suffix||'');return;}el.textContent=n+(el.dataset.suffix||'');requestAnimationFrame(tick);};
          tick(); io.unobserve(el);
        }
      });
    });
    stats.forEach(s=>io.observe(s));
  }

  // Scroll reveal
  const revealIO = new IntersectionObserver(es=>{
    es.forEach(en=>{ if(en.isIntersecting){ en.target.classList.add('visible'); revealIO.unobserve(en.target);} });
  },{threshold:.1,rootMargin:'0px 0px -60px 0px'});
  document.querySelectorAll('[data-reveal]').forEach(el=>revealIO.observe(el));

  // Header shadow on scroll
  const hdr = document.querySelector('header');
  if(hdr){
    const onScroll=()=>{ hdr.style.boxShadow = window.scrollY>10 ? '0 8px 30px rgba(5,41,32,.08)' : 'none'; };
    window.addEventListener('scroll',onScroll,{passive:true}); onScroll();
  }

  // Year
  const y = document.getElementById('year');
  if(y) y.textContent = new Date().getFullYear();
})();

  // Hero slider
  (function(){
    const root = document.getElementById('heroSlider');
    if(!root) return;
    const slides = root.querySelectorAll('.slide');
    const dots = root.querySelectorAll('.slider-dots .dot');
    const prog = root.querySelector('.slider-progress span');
    const prev = root.querySelector('.slider-nav.prev');
    const next = root.querySelector('.slider-nav.next');
    let cur = 0, timer = null, progTimer = null, DUR = 6500, paused = false;
    function go(i){
      cur = (i + slides.length) % slides.length;
      slides.forEach((s,j)=>s.classList.toggle('active', j===cur));
      dots.forEach((d,j)=>d.classList.toggle('active', j===cur));
      restart();
    }
    function restart(){
      clearTimeout(timer); clearInterval(progTimer);
      if(prog){prog.style.width='0%';}
      if(paused) return;
      let start = Date.now();
      progTimer = setInterval(()=>{
        if(prog) prog.style.width = Math.min(100,(Date.now()-start)/DUR*100)+'%';
      },80);
      timer = setTimeout(()=>go(cur+1), DUR);
    }
    prev?.addEventListener('click',()=>go(cur-1));
    next?.addEventListener('click',()=>go(cur+1));
    dots.forEach(d=>d.addEventListener('click',()=>go(+d.dataset.go)));
    root.addEventListener('mouseenter',()=>{paused=true;clearTimeout(timer);clearInterval(progTimer);});
    root.addEventListener('mouseleave',()=>{paused=false;restart();});
    document.addEventListener('keydown',e=>{
      if(e.key==='ArrowLeft') go(cur-1);
      else if(e.key==='ArrowRight') go(cur+1);
    });
    // touch swipe
    let tx=0;
    root.addEventListener('touchstart',e=>{tx=e.touches[0].clientX;},{passive:true});
    root.addEventListener('touchend',e=>{
      const dx = e.changedTouches[0].clientX - tx;
      if(Math.abs(dx)>40) go(cur + (dx<0?1:-1));
    });
    restart();
  })();

  // ===== Dark mode toggle =====
  (function(){
    var btn = document.getElementById('themeToggle');
    if(!btn) return;
    function apply(t){
      if(t==='dark') document.documentElement.setAttribute('data-theme','dark');
      else document.documentElement.removeAttribute('data-theme');
      btn.setAttribute('aria-pressed', t==='dark');
    }
    var saved = (function(){try{return localStorage.getItem('cips-theme')}catch(e){return null}})();
    apply(saved || 'light');
    btn.addEventListener('click', function(){
      var cur = document.documentElement.getAttribute('data-theme')==='dark' ? 'dark':'light';
      var nxt = cur==='dark' ? 'light' : 'dark';
      apply(nxt);
      try{localStorage.setItem('cips-theme', nxt)}catch(e){}
    });
  })();

  // ===== Language toggle (Google Translate EN <-> HI) =====
  (function(){
    var btn = document.getElementById('langToggle');
    if(!btn) return;
    function setLang(lang){
      // Set the googtrans cookie for current host and parent domain, then reload.
      var v = '/en/' + lang;
      var host = location.hostname;
      document.cookie = 'googtrans=' + v + '; path=/';
      document.cookie = 'googtrans=' + v + '; path=/; domain=' + host;
      var parts = host.split('.');
      if(parts.length > 1){
        var parent = '.' + parts.slice(-2).join('.');
        document.cookie = 'googtrans=' + v + '; path=/; domain=' + parent;
      }
      try{localStorage.setItem('cips-lang', lang)}catch(e){}
      location.reload();
    }
    function currentLang(){
      var m = document.cookie.match(/googtrans=\/en\/(\w+)/);
      return m ? m[1] : 'en';
    }
    function paint(){
      var l = currentLang();
      btn.classList.toggle('is-hi', l==='hi');
      btn.setAttribute('aria-label', l==='hi' ? 'Switch to English' : 'Switch to Hindi');
    }
    paint();
    btn.addEventListener('click', function(){
      setLang(currentLang()==='hi' ? 'en' : 'hi');
    });
  })();
