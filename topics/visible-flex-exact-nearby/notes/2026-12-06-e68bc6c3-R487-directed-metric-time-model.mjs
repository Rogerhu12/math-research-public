/* Directed normalized-time Taylor models for both R487 physical controls.
 * Flat switch tails are uniform u/k fees, not derivative guesses. */
import {ONE,I,Z,U,fromHex,fromFloat,add,sub,neg,mul,div,sq,sqrt,exp,log,scale,abs,hull,jets} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const norm=a=>[0n,abs(a)],plus=(...a)=>a.reduce(add,Z);
export class MetricSplit extends Error{}
export function directedR487Metric(data,{eta=0,lambda=0,order=9}={}){
 const J=jets(order+2),E=fromFloat(eta),LM=fromFloat(lambda),south=sqrt(sub(U,sq(I('.998')))),e4=exp(I(4)),southJoin=log(div(add(e4,sqrt(sub(sq(e4),sq(I('.998'))))),add(U,south))),cuts=[];
 const charts=[data,data.amplitude.minus,data.amplitude.plus].map(spec=>{
  const P=spec.knots.map(r=>r.map(fromHex)),n=P.length-1,B=spec.bump.map(fromHex),pieces=[],polys=[];
  for(let i=0;i<n;i++){const h=sub(P[i+1][0],P[i][0]),b=mul(P[i][2],h),d=mul(P[i+1][2],h),delta=sub(P[i+1][1],P[i][1]);polys.push({t:P[i][0],h,c:[P[i][1],b,sub(sub(scale(delta,3),scale(b,2)),d),sub(add(b,d),scale(delta,2))]});}
  const tr=[];for(let i=0;i<=n;i++){const c=P[i][0],d=P[i][3];let l=i?sub(c,d):c,r=i<n?add(c,d):c;if(i===spec.seam){if(spec.weakLeft){l=add(c,div(d,I(5)));r=add(c,d);}else{l=sub(c,d);r=sub(c,div(d,I(5)));}}tr.push({l,r,i});cuts.push(l,r,add(l,div(sub(r,l),I(32))),sub(r,div(sub(r,l),I(32))));}
  pieces.push({l:null,r:tr[0].l,kind:'south'});for(let i=0;i<=n;i++){pieces.push({kind:'blend',...tr[i]});if(i<n)pieces.push({l:tr[i].r,r:tr[i+1].l,kind:'poly',i});}pieces.push({l:tr[n].r,r:null,kind:'north'});
  const bc=div(add(B[0],B[1]),I(2)),br=div(sub(B[1],B[0]),I(2));for(const z of [-1,-.995,.995,1])cuts.push(add(bc,mul(fromFloat(z),br)));
  return{P,n,B,polys,pieces,bc,br};
 });
 const repairC=I('.02732'),repairR=I('.001'),physicalC=fromFloat(.8505963599276036),physicalR=fromFloat(.717374442700289);
 for(const [c,r] of [[repairC,repairR],[physicalC,physicalR]])for(const z of [-1,-.995,.995,1])cuts.push(add(c,mul(fromFloat(z),r)));
 for(const [l,r] of [[I(1/64),I(1/16)],[I(2),I(17/8)]])cuts.push(l,r,add(l,div(sub(r,l),I(32))),sub(r,div(sub(r,l),I(32))));
 function evaluate(center,h,domain){
  const JH=I(h),T=J.variable(center,JH),empty=j=>({j,e0:Z,e1:Z}),C=x=>empty(J.c(x)),
   val=x=>norm(x.j[0]),der=x=>norm(div(x.j[1],JH)),
   A=(x,y)=>({j:J.add(x.j,y.j),e0:add(x.e0,y.e0),e1:add(x.e1,y.e1)}),
   S=(x,y)=>A(x,{j:J.scale(y.j,I(-1)),e0:y.e0,e1:y.e1}),
   M=(x,y)=>({j:J.mul(x.j,y.j),e0:plus(mul(val(x),y.e0),mul(val(y),x.e0),mul(x.e0,y.e0)),e1:plus(mul(der(x),y.e0),mul(val(x),y.e1),mul(der(y),x.e0),mul(val(y),x.e1),mul(x.e1,y.e0),mul(x.e0,y.e1))}),
   SC=(x,c)=>({j:J.scale(x.j,c),e0:mul(x.e0,norm(c)),e1:mul(x.e1,norm(c))});
  function step(l,r){const width=sub(r,l),box=div(sub(domain,l),width),x=J.scale(J.sub(T,J.c(l)),div(U,width));
   if(box[1]<=0n)return C(0);if(box[0]>=ONE)return C(1);
   if(box[1]<=ONE/32n)return{j:J.c(0),e0:I('5e-14'),e1:div(I('5e-11'),width)};
   if(box[0]>=31n*ONE/32n)return{j:J.c(1),e0:I('5e-14'),e1:div(I('5e-11'),width)};
   if(box[0]<=0n||box[1]>=ONE)throw new MetricSplit('split flat switch gate');
   const q=J.sub(J.inv(x),J.inv(J.sub(J.c(1),x))),qm=(q[0][0]+q[0][1])>>1n;
   if(q[0][0]<-128n*ONE||q[0][1]>128n*ONE)throw new MetricSplit('wide switch exponent');
   const z=J.exp(J.scale(q,I(qm>=0n?-1:1))),s=qm>=0n?J.div(z,J.add(J.c(1),z)):J.inv(J.add(J.c(1),z));return empty(s);
  }
  function bump(c,r,a=1,derivative=false){const box=div(sub(domain,c),r),edge=fromFloat(.995),x=J.scale(J.sub(T,J.c(c)),div(U,r));
   if(box[1]<=-ONE||box[0]>=ONE)return C(0);
   if(box[0]>=edge[1]||box[1]<=-edge[1])return derivative?{j:J.c(0),e0:div(I('1e-37'),r),e1:div(I('1e-32'),sq(r))}:{j:J.c(0),e0:I('1e-42'),e1:div(I('1e-37'),r)};
   if(box[0]<=-ONE||box[1]>=ONE)throw new MetricSplit('split bump endpoint');
   const g=J.exp(J.scale(J.sub(J.c(1),J.inv(J.sub(J.c(1),J.mul(x,x)))),I(a)));
   return empty(derivative?J.scale(J.derivative(g),div(U,JH)):g);
  }
  function chart(ch){
   function poly(i){const p=ch.polys[i],x=J.scale(J.sub(T,J.c(p.t)),div(U,p.h));let v=J.c(p.c[3]);for(let j=2;j>=0;j--)v=J.add(J.c(p.c[j]),J.mul(x,v));return empty(v);}
   function low(){const ex=J.exp(J.scale(T,I(2))),a=J.c(add(U,south)),b=J.scale(ex,sub(U,south));return empty(J.div(J.sub(a,b),J.add(a,b)));}
   function high(){const s=J.sub(T,J.c(ch.P[ch.n][0])),ex=J.exp(J.scale(s,I(2))),em=J.inv(ex),co=J.scale(J.add(ex,em),I(.5)),si=J.scale(J.sub(ex,em),I(.5)),y=J.add(J.c(I('.4175')),J.add(J.scale(co,I('.5825')),J.scale(si,I('.75'))));return empty(J.scale(J.div(J.add(J.scale(si,I('.5825')),J.scale(co,I('.75'))),y),I(-1)));}
   let out=null;for(const p of ch.pieces){if(p.l&&center[1]<p.l[0]||p.r&&center[0]>p.r[1])continue;let v;if(p.kind==='south')v=low();else if(p.kind==='north')v=high();else if(p.kind==='poly')v=poly(p.i);else{const a=p.i?poly(p.i-1):low(),b=p.i<ch.n?poly(p.i):high();v=A(a,M(step(p.l,p.r),S(b,a)));}if(out)out={j:out.j.map((x,i)=>hull(x,v.j[i])),e0:hull(out.e0,v.e0),e1:hull(out.e1,v.e1)};else out=v;}
   if(!out)throw Error('uncovered metric chart');return S(out,SC(bump(ch.bc,ch.br,4),ch.B[2]));
  }
  let u=chart(charts[0]);
  if(abs(E)){const chi=M(step(I(1/64),I(1/16)),S(C(1),step(I(2),I(17/8)))),column=SC(M(chi,S(chart(charts[2]),chart(charts[1]))),I(16384));u=A(u,SC(column,E));}
  u=A(u,SC(bump(repairC,repairR,1,true),I('1.1e-10')));
  if(abs(LM))u=A(u,SC(bump(physicalC,physicalR,1,true),LM));
  return {u:u.j,k:J.scale(J.derivative(u.j),neg(div(U,JH))),uError:u.e0,kError:u.e1};
 }
 function model(l,r){const c=div(add(l,r),I(2)),h=div(sub(r,l),I(2)),domain=[l[0],r[1]],point=evaluate(c,h,domain),range=evaluate(domain,h,domain),N=order;return{l,r,c,h,u:point.u.slice(0,N),k:point.k.slice(0,N),uRemainder:add(norm(range.u[N]),range.uError),kRemainder:add(norm(range.k[N]),range.kError),flatUError:range.uError,flatKError:range.kError,range};}
 return{southJoin,order,charts,cuts:cuts.sort((a,b)=>a[0]<b[0]?-1:1),evaluate,model};
}
