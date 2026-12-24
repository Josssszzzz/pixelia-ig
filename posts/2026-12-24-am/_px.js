// Dibuja un mapa de caracteres con celdas: map = {'#': color, ...}; '.' = vacío
function grid(el, rows, pitch, gap, map){
  rows.forEach((r,y)=>[...r].forEach((c,x)=>{ if(map[c]){ const i=document.createElement('i');
    Object.assign(i.style,{left:x*pitch+'px',top:y*pitch+'px',width:(pitch-gap)+'px',height:(pitch-gap)+'px',background:map[c]}); el.appendChild(i);} }));
}
