'use strict';
const B=require('./c3_dynamic_material'),A=require('./c3_dynamic_shoulder_case'),W=require('./c3_dynamic_whole_movie');
function compile(read){
 let m=read('c3_dynamic_material');const from=(a,b)=>{if(!m.includes(a))throw Error('inherited material source signature '+a.slice(0,40));m=m.replace(a,b);};
 from('function arc(Y,ft,angles){','function arc(Y,ft,angles,clock){');
 from('for(let k=0;k<Q;k++){const a=d.map',`const ref=clock||Y,dx=[0,1,2].map(j=>ft.op(ref.map(y=>y[0][j]),1)),ex=[0,1,2].map(j=>ft.op(ref.map(y=>y[1][j]),1)),fx=[0,1,2].map(j=>ft.op(ref.map(y=>y[2][j]),1));
 for(let k=0;k<Q;k++){const a=dx.map`);
 from('b=e.map(x=>x[k]),c=f.map(x=>x[k])','b=ex.map(x=>x[k]),c=fx.map(x=>x[k])');
 from('const a=arc(Y,ft,angle);','const a=r.clockY?arc(Y,ft,angle,r.clockY):{out:Y,err:0,min:1,R:0};');
 from('circle=Math.max(circle,Math.abs(Math.hypot(...V)/a.R-1));','if(a.R>0)circle=Math.max(circle,Math.abs(Math.hypot(...V)/a.R-1));');
 from('M=X.make(read,g,seed','M=X.make(markSource,g,seed');
 from('M=X.make(markSource,g,seed',`markSource=n=>{const s=read(n),tag='for(const row of rows){const rr=oldM.radial(row.s);';if(n!=='c3_released_gauss_shape')return s;if(!s.includes(tag))throw Error('original arclength donor lost');return s.replace(tag,tag+'row.clockY=row.y.map(v=>v.map(w=>w.slice()));');},M=X.make(markSource,g,seed`);
 const out={exports:{}};new Function('module','require','process',m)(out,require,{argv:[]});
 const adapted=(src)=>{const t={exports:{}};new Function('module','require','process',src)(t,n=>n.endsWith('c3_dynamic_material')?out.exports:require(n),{argv:[]});return t.exports;};
 return {disc:adapted(read('c3_dynamic_shoulder_case')),movie:adapted(read('c3_dynamic_whole_movie')),data:out.exports.data};
}
module.exports={compile};