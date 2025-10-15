const canvas = document.getElementById('draw');
const ctx = canvas.getContext('2d');
let drawing = false;
let color = document.getElementById('color').value;
let size = document.getElementById('size').value;

function getPos(e){
  const rect = canvas.getBoundingClientRect();
  const x = (e.touches ? e.touches[0].clientX : e.clientX) - rect.left;
  const y = (e.touches ? e.touches[0].clientY : e.clientY) - rect.top;
  return {x, y};
}

canvas.addEventListener('mousedown', e => { drawing = true; const p=getPos(e); ctx.beginPath(); ctx.moveTo(p.x,p.y); });
canvas.addEventListener('mousemove', e => { if(!drawing) return; const p=getPos(e); ctx.lineTo(p.x,p.y); ctx.strokeStyle=color; ctx.lineWidth=size; ctx.lineCap='round'; ctx.stroke(); });
canvas.addEventListener('mouseup', ()=> drawing=false);
canvas.addEventListener('mouseleave', ()=> drawing=false);

canvas.addEventListener('touchstart', e => { e.preventDefault(); drawing=true; const p=getPos(e); ctx.beginPath(); ctx.moveTo(p.x,p.y); });
canvas.addEventListener('touchmove', e => { e.preventDefault(); if(!drawing) return; const p=getPos(e); ctx.lineTo(p.x,p.y); ctx.strokeStyle=color; ctx.lineWidth=size; ctx.lineCap='round'; ctx.stroke(); });
canvas.addEventListener('touchend', ()=> drawing=false);

document.getElementById('color').addEventListener('change', e => color = e.target.value);
document.getElementById('size').addEventListener('change', e => size = e.target.value);

document.getElementById('clear').addEventListener('click', () => {
  ctx.clearRect(0,0,canvas.width,canvas.height);
  ctx.fillStyle = '#ffffff'; ctx.fillRect(0,0,canvas.width,canvas.height);
});
// init white background so PNG isn't transparent
ctx.fillStyle = '#ffffff'; ctx.fillRect(0,0,canvas.width,canvas.height);
