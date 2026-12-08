'use strict';
const Main=require('./c3_coherent_transport_movie'),Solver=require('./c3_frozen_arc_refine');
function slots(o){
 const {a,b,na,nb,n}=Main.parts(o.J,o.K,o.M),keep=[],map=new Int32Array(n).fill(-1);
 const accept=i=>{map[i]=keep.length;keep.push(i);};
 for(let i=0;i<a.length;i++)if(a[i][2]<=o.sharedJ)accept(i);
 for(let l=1;l<=o.M;l++)for(let i=0;i<b.length;i++){
  const j=b[i][2],anchor=j<=o.freeJ&&l<=o.freeM,travel=j>o.freeJ&&Math.abs(l-j)<=o.band;
  if(anchor||travel)accept(na+(l-1)*nb+i);
 }
 return {keep,map};}
function transfer(x,from,to){
 if(from.K!==to.K)throw Error('Use matching radial spline grids for exact transfer');
 const a=Main.parts(from.J,from.K,from.M),b=Main.parts(to.J,to.K,to.M),z=Array(b.n).fill(0);
 const ix=m=>new Map(m.map((mode,i)=>[mode.join(),i])),ia=ix(b.a),ib=ix(b.b);
 for(const [i,m] of a.a.entries())z[ia.get(m.join())]=x[i];
 for(let l=0;l<from.M;l++)for(const [i,m] of a.b.entries())z[b.na+l*b.nb+ib.get(m.join())]=x[a.na+l*a.nb+i];
 return z;}
// Restrict the normal equations only. The full undropped physical field and its
// true metric and curvature remain the quantities in every trial evaluation.
function compile(read){
 let code=read('c3_coherent_transport_movie');
 const change=(a,b)=>{if(!code.includes(a))throw Error('parent source signature: '+a);code=code.replace(a,b);};
 change('st=radialGrid(b,o.N,o.full),pts=[];', 'st=[...new Set([...radialGrid(b,o.N,o.full),...(o.extraS||[])])].sort((a,b)=>a-b),pts=[];');
 change('w=1+28*actual.gram**2','w=1+28*actual.gram**2+(o.peakWeight||0)*Math.max(0,actual.gram/(o.gramGoal||.05)-1)**2');
 change('const {n,o}=m,H=linear?', 'const {o}=m,n=m.active.keep.length,H=linear?');
 change('for(const [id,V] of pt.A){const row=normRow', 'for(const [id,V] of pt.A){if(m.active.map[id]<0)continue;const row=normRow');
 change('if(t)dr.push([m.na+l*m.nb+id,row.map(v=>t*v),dc*t]);','if(t&&m.active.map[m.na+l*m.nb+id]>=0)dr.push([m.na+l*m.nb+id,row.map(v=>t*v),dc*t]);');
 change('const [id,row,c]=dr[a],hr=H[id];','const [raw,row,c]=dr[a],id=m.active.map[raw],hr=H[id];');
 change('hr[j]+=w*dot(row,v)+c*cv;', 'hr[m.active.map[j]]+=w*dot(row,v)+c*cv;');
 // With shared A frozen, t0 is precisely the changed initial metric. Each
 // whitened linear row therefore gives the exact active generalized-eigenvalue
 // derivative at the worst signed metric error.
 change('loss+=w*rr+cr*cr;', `const boost=o.eigenWeight||0,pg=boost*Math.max(0,actual.gram-(o.gramGoal||.05));let ew=null;
 if(pg){let a=.5*Math.atan2(2*actual.j[1],actual.j[0]-actual.j[2]),sg=1;if(actual.j[0]+actual.j[2]<0){a+=Math.PI/2;sg=-1;}const C=Math.cos(a),S=Math.sin(a);ew=[C*C,Math.SQRT2*C*S,S*S].map(x=>sg*boost*x);}
 loss+=w*rr+cr*cr+pg*pg;`);
 change('bvec[id]-=w*dot(row,r)+c*cr;', 'const de=ew?dot(ew,row):0;bvec[id]-=w*dot(row,r)+c*cr+de*pg;');
 change('hr[m.active.map[j]]+=w*dot(row,v)+c*cv;', 'hr[m.active.map[j]]+=w*dot(row,v)+c*cv+(ew?de*dot(ew,v):0);');
 const box={exports:{}};new Function('module','require','process',code)(box,require,{argv:[]});return box.exports;}
function refine(b,geom,options,prior,read,steps=8,emit=()=>{}){
 const E=compile(read),m=E.prepare(b,geom,options),{keep}=m.active=slots(options);let x=prior;
 if(options.sharedJ<0)for(const p of m.pts)p.t0=Main.form(Main.deformation(p.ph[0].y,p.A,x));
 else if(options.eigenWeight)throw Error('eigen residual requires a frozen initial metric');
 let cur=E.evaluate(m,x),mu=.0008;const initial=cur,history=[];
 for(let j=0;j<steps;j++){const rows=E.evaluate(m,x,true);let hit=false;
  for(let q=0;q<4&&!hit;q++){
   const d=Solver.factor(rows.H,keep.length-1,mu)(rows.b),a=Math.min(1,.025/Math.max(1e-15,...d.map(Math.abs)));
   for(let scale=a;scale>=a/32;scale/=2){
    const y=x.slice();keep.forEach((id,i)=>{y[id]+=scale*d[i];});
    let next;try{next=E.evaluate(m,y);}catch{continue;}
    if(next.loss<cur.loss*(1-1e-8)&&next.minArea>.65&&next.g<=Math.max(cur.g*1.0005,options.gramGoal||0)&&next.C*options.D<=Math.max(options.cdGuard||Infinity,cur.C*options.D*.9998)){x=y;cur=next;history.push([j,scale,cur.loss,cur.g,cur.rms,cur.C*options.D]);emit(history.at(-1));mu=Math.max(.000001,mu/2);hit=true;break;}
   }if(!hit)mu*=6;
  }if(!hit)break;
 }
 return {x,initial,final:cur,history,physical:m.n,active:keep.length};}
module.exports={slots,transfer,compile,refine};
