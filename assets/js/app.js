(function(){
var q=document.getElementById('q'),grid=document.getElementById('grid'),count=document.getElementById('count'),
empty=document.getElementById('empty'),fieldChips=document.getElementById('fieldChips'),subChips=document.getElementById('subChips');
var cards=Array.prototype.slice.call(grid.querySelectorAll('.card'));
var field='all',sub='all',term='',days=0;
var today=new Date();today.setHours(23,59,59,999);
function subsFor(f){
  var subs=[];cards.forEach(function(c){if(f==='all'||c.dataset.field===f){if(subs.indexOf(c.dataset.sub)<0)subs.push(c.dataset.sub);}});
  return subs;
}
function renderSubChips(){
  subChips.innerHTML='';sub='all';
  if(field==='all')return;
  var subs=subsFor(field);
  if(subs.length<2)return;
  var all=document.createElement('button');all.className='chip active';all.textContent='كل الأقسام';all.dataset.sub='all';subChips.appendChild(all);
  subs.forEach(function(s){var b=document.createElement('button');b.className='chip';b.textContent=s;b.dataset.sub=s;subChips.appendChild(b);});
}
function apply(){
  var n=0;
  cards.forEach(function(c){
    var ok=(field==='all'||c.dataset.field===field)&&(sub==='all'||c.dataset.sub===sub);
    if(ok&&days){var d=new Date(c.dataset.date+'T23:59:59');ok=(today-d)<days*86400000;}
    if(ok&&term){var hay=(c.dataset.title+' '+c.dataset.tags+' '+c.textContent).toLowerCase();ok=hay.indexOf(term)>-1;}
    c.style.display=ok?'':'none';if(ok)n++;
  });
  count.textContent='المعروض: '+n+' من '+cards.length+' عنصرا';
  empty.hidden=n>0;
}
q.addEventListener('input',function(){term=q.value.trim().toLowerCase();apply();});
fieldChips.addEventListener('click',function(e){var b=e.target.closest('.chip');if(!b)return;
  fieldChips.querySelectorAll('.chip').forEach(function(x){x.classList.remove('active');});b.classList.add('active');
  field=b.dataset.field;renderSubChips();apply();});
subChips.addEventListener('click',function(e){var b=e.target.closest('.chip');if(!b)return;
  subChips.querySelectorAll('.chip').forEach(function(x){x.classList.remove('active');});b.classList.add('active');
  sub=b.dataset.sub;apply();});
document.getElementById('dateChips').addEventListener('click',function(e){var b=e.target.closest('.chip');if(!b)return;
  this.querySelectorAll('.chip').forEach(function(x){x.classList.remove('active');});b.classList.add('active');
  days=parseInt(b.dataset.days,10);apply();});
if(location.hash){var h=location.hash.slice(1);var t=fieldChips.querySelector('[data-field="'+h+'"]');if(t)t.click();}
apply();
})();
