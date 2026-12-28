
const q=document.getElementById('q'),cards=[...document.querySelectorAll('.card')],chips=[...document.querySelectorAll('.chip')];let cat='All';
function filt(){const s=(q.value||'').toLowerCase();let n=0;cards.forEach(c=>{const ok=(cat==='All'||c.dataset.cat===cat)&&c.dataset.search.includes(s);c.classList.toggle('hidden',!ok);if(ok)n++});document.getElementById('count').textContent=n+' free study guide'+(n===1?'':'s')+' shown';}
q&&q.addEventListener('input',filt);chips.forEach(ch=>ch.onclick=()=>{cat=ch.dataset.cat;chips.forEach(x=>x.setAttribute('aria-pressed',x===ch));filt()});filt();
