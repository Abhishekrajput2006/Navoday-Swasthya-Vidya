(function(){
const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
const WA='919424983461';
const root=document.documentElement;

// ---------- language ----------
function setLang(l){
  root.lang=l;
  try{localStorage.setItem('lang',l)}catch(e){}
  $$('[data-ph-en]').forEach(e=>e.placeholder=e.dataset[l==='hi'?'phHi':'phEn']);
  $$('option[data-en]').forEach(e=>e.textContent=e.dataset[l==='hi'?'hi':'en']);
  const t=$('title');if(t&&t.dataset.hi)t.textContent=l==='hi'?t.dataset.hi:t.dataset.en;
  const s=$('#lang');if(s)s.value=l;
}
let cur='en';try{cur=localStorage.getItem('lang')||'en'}catch(e){}
setLang(cur);
const ls=$('#lang');if(ls)ls.addEventListener('change',()=>setLang(ls.value));

// ---------- nav ----------
const bg=$('.burger'),ul=$('nav>.wrap>ul');
bg&&bg.addEventListener('click',()=>ul.classList.toggle('open'));

// ---------- hero slider ----------
$$('.hero').forEach(h=>{
  const s=$$('.sl',h),d=$('.dots',h);let i=0,t;
  s.forEach((_,k)=>{const e=document.createElement('i');e.onclick=()=>go(k);d.appendChild(e)});
  function go(n){i=(n+s.length)%s.length;s.forEach((x,k)=>x.classList.toggle('on',k==i));$$('i',d).forEach((x,k)=>x.classList.toggle('on',k==i));clearInterval(t);t=setInterval(()=>go(i+1),5000)}
  $('.p',h).onclick=()=>go(i-1);$('.n',h).onclick=()=>go(i+1);go(0);
});

// ---------- testimonials ----------
const tt=$$('.tm .t');
if(tt.length){let k=0;const sh=n=>{k=(n+tt.length)%tt.length;tt.forEach((x,j)=>x.classList.toggle('on',j==k))};sh(0);setInterval(()=>sh(k+1),6000);
$$('.tarr').forEach(b=>b.onclick=()=>sh(k+ +b.dataset.d))}

// ---------- reveal with stagger ----------
// Ensure section headings and prominent visual blocks animate consistently on every page.
$$('section').forEach((sec,i)=>{
  const title=$('.ttl',sec);
  if(title&&!title.classList.contains('rv'))title.classList.add('rv');
  $$('.fit,.pic,.mem,.ob,.map',sec).forEach((el,j)=>{
    if(!el.classList.contains('rv'))el.classList.add('rv');
    el.style.transitionDelay=((j%5)*75)+'ms';
  });
  sec.dataset.sectionIndex=i+1;
});
$$('.grid,.cols,.steps,.obj,.stats,.msonry').forEach(g=>$$(':scope>.rv',g).forEach((e,i)=>e.style.transitionDelay=(i%6)*90+'ms'));
const io=new IntersectionObserver(e=>e.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}}),{threshold:.1});
$$('.rv').forEach(e=>io.observe(e));

// ---------- counters ----------
$$('[data-n]').forEach(e=>{const o=new IntersectionObserver(a=>{if(a[0].isIntersecting){let n=+e.dataset.n,c=0,st=Math.max(1,Math.ceil(n/50));const v=setInterval(()=>{c=Math.min(n,c+st);e.textContent=c+'+';if(c>=n)clearInterval(v)},30);o.disconnect()}});o.observe(e)});

// ---------- lightbox (prev / next / keyboard) ----------
const lb=$('.lb');
if(lb){
  const im=$('img',lb),ct=$('.ct',lb);
  const items=$$('.mi');let k=0;
  const show=n=>{k=(n+items.length)%items.length;im.src=$('img',items[k]).src;ct.textContent=(k+1)+' / '+items.length;lb.classList.add('on')};
  items.forEach((g,i)=>g.onclick=()=>show(i));
  $('.x',lb).onclick=()=>lb.classList.remove('on');
  $('.lp',lb).onclick=e=>{e.stopPropagation();show(k-1)};
  $('.ln',lb).onclick=e=>{e.stopPropagation();show(k+1)};
  lb.onclick=e=>{if(e.target===lb)lb.classList.remove('on')};
  document.addEventListener('keydown',e=>{if(!lb.classList.contains('on'))return;if(e.key==='Escape')lb.classList.remove('on');if(e.key==='ArrowRight')show(k+1);if(e.key==='ArrowLeft')show(k-1)});
}

// ---------- donate chips ----------
$$('.chips button').forEach(b=>b.onclick=()=>{$$('.chips button').forEach(x=>x.classList.remove('on'));b.classList.add('on');const a=$('#amt');if(a)a.value=b.dataset.a});

// ---------- forms -> WhatsApp ----------
$$('form[data-wa]').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();
  if(!f.reportValidity())return;
  let m='*'+f.dataset.wa+'*%0A';
  $$('input,select,textarea',f).forEach(x=>{if(x.name&&x.type!='file')m+=encodeURIComponent(x.name+': '+x.value)+'%0A'});
  window.open('https://wa.me/'+WA+'?text='+m,'_blank');
}));

// ---------- back to top ----------
const up=$('.up');
if(up){addEventListener('scroll',()=>up.classList.toggle('on',scrollY>400),{passive:true});up.onclick=()=>scrollTo({top:0,behavior:'smooth'})}

// ---------- button ripple ----------
$$('.btn').forEach(b=>b.addEventListener('click',e=>{
  const r=b.getBoundingClientRect(),s=Math.max(r.width,r.height),sp=document.createElement('span');
  sp.className='ripple';sp.style.cssText='width:'+s+'px;height:'+s+'px;left:'+(e.clientX-r.left-s/2)+'px;top:'+(e.clientY-r.top-s/2)+'px';
  b.appendChild(sp);setTimeout(()=>sp.remove(),600);
}));
})();


// Five-item mobile dock: only the selected destination receives the active animation.
(function(){
 const links=[...document.querySelectorAll('.mobile-dock a[data-dock]')];
 const current=(location.pathname.split('/').pop()||'index.html').toLowerCase();
 links.forEach(a=>{
   const active=a.dataset.dock===current;
   a.classList.toggle('active',active);
   if(active)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');
   a.addEventListener('click',()=>{
     links.forEach(x=>x.classList.remove('active'));
     a.classList.add('active');
   });
 });
})();
