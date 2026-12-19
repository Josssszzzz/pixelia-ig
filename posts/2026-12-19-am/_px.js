// Dígitos 5x7 dibujados con celdas
const F = {
 '0':['01110','10001','10011','10101','11001','10001','01110'],
 '2':['01110','10001','00001','00010','00100','01000','11111'],
 '3':['11110','00001','00001','01110','00001','00001','11110'],
 '5':['11111','10000','11110','00001','00001','10001','01110'],
 '7':['11111','00001','00010','00100','01000','01000','01000'],
 '8':['01110','10001','10001','01110','10001','10001','01110'],
};
function cells(el, rows, pitch, gap, color){
  rows.forEach((r,y)=>[...r].forEach((c,x)=>{ if(c==='1'){ const i=document.createElement('i');
    Object.assign(i.style,{left:x*pitch+'px',top:y*pitch+'px',width:(pitch-gap)+'px',height:(pitch-gap)+'px',background:color}); el.appendChild(i);} }));
}
function word(s){ // une dígitos con una columna de separación
  const out=Array(7).fill(''); [...s].forEach((d,k)=>F[d].forEach((r,y)=>out[y]+= (k?'0':'')+r)); return out;
}
