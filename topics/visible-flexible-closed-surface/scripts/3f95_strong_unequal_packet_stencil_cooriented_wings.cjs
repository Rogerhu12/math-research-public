"use strict";
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const file='3f95_strong_unequal_packet_cooriented_slope_sections.cjs';
const p=fs.readFileSync(path.join(__dirname,file),'utf8');
if(crypto.createHash('sha256').update(p).digest('hex')!=='d25f49d8f60b205bc3c0b629e71f8d4ef0e65068836ba8a486ecdeabdd04d472')throw Error('literal slope parent');
function change(s,a,b){if(s.split(a).length!==2)throw Error(a);return s.replace(a,b);}
const lower=change(p,'bias=.006*(1-p)*cfg.a','bias=.035*(1-p)*cfg.a');
const complete=change(lower,"const A=X.map(x=>ajet4(x)[0]);kg[0]=kg[1];","const A=X.map(x=>ajet4(x)[0]);\n for(let i=0;i<X.length;i++)kg[i]=Y.map((v,j)=>{let a=-Infinity;\n  for(let p=Math.max(1,i-3);p<=Math.min(X.length-1,i+3);p++)for(let q=Math.max(0,j-2);q<=Math.min(Y.length-1,j+2);q++)a=Math.max(a,D.kg[p][q]);\n  return a;\n });");
if(crypto.createHash('sha256').update(complete).digest('hex')!=='2b1040178acf3c9da74c2cc66a38107ff67cac892b7e210ee439a0a4f08c0f86')throw Error('assembled field');
module.exports=Function('module','require','__dirname',complete+'\nreturn module.exports;')({},require,__dirname);
