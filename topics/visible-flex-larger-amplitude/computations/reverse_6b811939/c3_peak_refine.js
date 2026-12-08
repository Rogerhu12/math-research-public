'use strict';
function prepare(read,K){
 const src=read('c3_polar_pair_redesign'),key='rawRows=B.build(w,4*N),rows=rawRows.filter((v,i)=>i%4===0||i<=16||i>=rawRows.length-17)';
 const points=[...Array.from({length:K+4},(_,i)=>i/(K+3)),0,.065,.15,.025,.24,.09,.35,.18,.49,.28,.59,.38,.69,.46,.77,.55,.86,.65,.95,.75,.86,.945,1];
 const replacement='rawRows=B.build(w,16*N),tK='+JSON.stringify(points)+',nearest=new Set(tK.flatMap(t=>{let k=0;for(let j=1;j<rawRows.length;j++)if(Math.abs(rawRows[j].s-t*rawRows.at(-1).s)<Math.abs(rawRows[k].s-t*rawRows.at(-1).s))k=j;return [k-2,k-1,k,k+1,k+2];})),rows=rawRows.filter((v,i)=>nearest.has(i)||i%16===0||(i<=64||i>=rawRows.length-65)&&i%4===0)';
 if(!src.includes(key))throw Error('radial generator signature');const p={exports:{}};new Function('module','require','process',src.replace(key,replacement))(p,require,{argv:[]});
 const mr=read('c3_metric_shape_spline'),mod={exports:{}},repl=n=>n.endsWith('c3_polar_pair_redesign')?p.exports:require(n);new Function('module','require','process',mr)(mod,repl,{argv:[]});
 const rd=n=>{let s=read(n);if(n==='c3_frozen_arc_design'){const key='loss+=cw*price*price*wq;if(!lin)continue;';if(!s.includes(key))throw Error('curvature weight signature');s=s.replace(key,'loss+=cw*(price*price+900*price**4)*wq;if(!lin)continue;').replace('let w=cw*wq*ds[i]','let w=cw*(1+1800*price*price)*wq*ds[i]');}return s;};return mod.exports.compile(rd);
}
module.exports={prepare};