'use strict';
const Field=require('./c3_marked_cartesian_collocation'),Pins=require('./c3_transport_geometry'),Cap=require('./c3_cap_height_band');
const Map2=require('./c3_full_material_rechart'),Solver=require('./c3_frozen_arc_refine'),Bend=require('./c3_bending_latitudes'),Perimeter=require('./c3_protected_perimeter'),Clock=require('./c3_integral_clock');
const dot=(u,v)=>u[0]*v[0]+u[1]*v[1]+u[2]*v[2],P=Map2.period;
function prepare(b,F,w,o){
 const st=[...new Set([...Array.from({length:o.N+1},(_,i)=>b.L*i/o.N),b.mark,...(o.extraS||[])])].sort((a,b)=>a-b),rows=[],geometry=o.phases.map(time=>({time,C:b.capC,support:Infinity,minDet:Infinity,pairs:[]}));
 for(const s of st){
  const mc=new Map(),g=(ss,p)=>{if(ss!==s)return F.geom(ss,p);if(!mc.has(p))mc.set(p,F.geom(ss,p));return mc.get(p);},source=Clock.clock(g,s,o.arc);
  for(const [ti,time] of o.phases.entries()){const h=Math.PI*time/3,weights=w.x.map(t=>t*(1-Math.cos(Math.PI*time))/8),bend=Bend.ringGeom({b,g},s,weights,w.ms),fixed=Perimeter.normalize(bend,s,source,o.arc,true),to=Clock.clock(fixed.at,s,o.arc);
   for(let j=0;j<o.Q;j++){const y=(j+(o.offset||0))/o.Q,p=P*y,J=to.lift(p,h,0,0,source),Y=J.us,Z=J.vq;
    if(o.geometry){const f=geometry[ti],v=Field.obs([J.x,Y,Z,J.ss,J.sp,J.pp],J.target);f.C=Math.max(f.C,v.C);f.minDet=Math.min(f.minDet,v.det);f.support=Math.min(f.support,dot(v.N,[J.x[0],J.x[1],J.x[2]-2.4]));if(s===b.mark&&(j===0||j*2===o.Q))f.pairs.push([source.at(p).v.X,J.x]);}
    rows.push({x:s/b.L,y,time,g:[dot(Y,Y)*b.L**2,dot(Y,Z)*b.L*P,dot(Z,Z)*P**2]});}
  }
 }
 if(o.geometry)for(const f of geometry){f.seven=Math.max(Pins.seven(f.pairs,0),Pins.seven(f.pairs,Cap.input.H));delete f.pairs;}return {b,F,w,o,rows,geometry,N:st.length,def:Map2.layout(o.K,o.J,o.M)};
}
function obs(ref,metric){const diff=metric.map((v,i)=>v-ref[i]),r=Map2.whiten(ref,diff);
 const [a,b,c]=r,m=(a+c)/2,z=Math.hypot((a-c)/2,b),hi=m+z,lo=m-z;
 if(!(1+lo>0))throw Error('nonpositive pullback');
 const s0=Math.abs(hi/(1+hi)),s1=Math.abs(lo/(1+lo)),top=s0>=s1?hi:lo,angle=.5*Math.atan2(2*b,a-c)+(s1>s0?Math.PI/2:0),C=Math.cos(angle),S=Math.sin(angle),
 gg=Math.sign(top)/((1+top)*(1+top));
 return {r:[a,Math.SQRT2*b,c],g:Math.max(s0,s1),physicalSquare:(hi/(1+hi))**2+(lo/(1+lo))**2,gradient:[gg*C*C,gg*Math.SQRT2*C*S,gg*S*S]};
}
function evaluate(m,v,linear=false){
 const {b,o,def,F}=m,mark=b.mark/b.L,continuity=Map2.bound(def,v,mark),n=def.n,H=linear?Array.from({length:n},()=>new Float64Array(n)):null,
 rhs=linear?new Float64Array(n):null,by=o.phases.map(time=>({time,g:0,rms:0,n:0,at:null})),phase=new Map(by.map(r=>[r.time,r]));
 if(!(continuity.ux<.96&&continuity.vy<.96))throw Error('continuous chart monotonicity budget');
 let minDet=Infinity,displacement=0,loss=0,rms=0,max=0;
 for(const a of m.rows){
  const map=Map2.map(def,a.x,a.y,a.time,mark,v,linear);
  if(!(map.det>1e-9))throw Error('bad material determinant');
  const p=Map2.pull(F.geom,b.L,map),z=obs(a.g,p.metric),rw=phase.get(a.time);
  const goal=o.goal||.06,boost=o.peakWeight||5,pk=boost*Math.max(0,z.g-goal);
  loss+=dot(z.r,z.r)+pk*pk;rms+=z.physicalSquare;rw.rms+=z.physicalSquare;rw.n++;
  if(z.g>rw.g){rw.g=z.g;rw.at=[a.x*b.L,a.y*P];}max=Math.max(max,z.g);minDet=Math.min(minDet,map.det);displacement=Math.max(displacement,Math.hypot(map.X-a.x,map.Y-a.y));
  if(!linear)continue;const dr=map.cols.map(row=>{const a0=Map2.whiten(a.g,p.direction(row));a0[1]*=Math.SQRT2;return [row[0],a0,pk?boost*dot(z.gradient,a0):0];});
  dr.sort((a,b)=>a[0]-b[0]); // released columns interleave global IDs
  for(let j=0;j<dr.length;j++){const [id,u,g]=dr[j];rhs[id]-=dot(z.r,u)+pk*g;for(let l=0;l<=j;l++){const [i,q,h]=dr[l];H[id][i]+=dot(u,q)+g*h;}}
 }
 for(const t of by)t.rms=Math.sqrt(t.rms/t.n);
 const h=Map2.map(def,mark,0,1,mark,v),k=Map2.map(def,mark,.5,1,mark,v),pinError=Math.max(Math.abs(h.X-mark),Math.abs(h.Y),Math.abs(k.X-mark),Math.abs(k.Y-.5));
 return {g:max,rms:Math.sqrt(rms/m.rows.length),loss:loss/m.rows.length,minDet,displacement,pinError,continuity,phases:by,...(linear?{H,rhs}:{})};
}
function fit(m,steps,x=Array(m.def.n).fill(0),emit=()=>{}){
 let r=evaluate(m,x),mu=.001;const initial=r,history=[];
 for(let k=0;k<steps;k++){const j=evaluate(m,x,true);let ok=false;
  for(let repl=0;repl<4&&!ok;repl++){const d=Solver.factor(j.H,x.length-1,mu)(j.rhs),step=Math.min(1,.016/Math.max(1e-15,...d.map(Math.abs)));
   for(let f=step;f>=step/64;f/=2){const y=x.map((v,i)=>v+f*d[i]);let q;try{q=evaluate(m,y);}catch{continue;}
    if(q.loss<r.loss*(1-1e-8)&&q.g<=Math.max(m.o.goal||0,r.g+.0001)){x=y;r=q;mu=Math.max(.000001,mu*.65);history.push([k,f,q.loss,q.g,q.rms,q.minDet,q.continuity.ux,q.continuity.vy]);emit(history.at(-1));ok=true;break;}}
   if(!ok)mu*=8;
  }if(!ok)break;
 }
 return {x,initial,history,final:r};
}
module.exports={prepare,obs,evaluate,fit};
