import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {ONE,I,Z,U,fromHex,fromFloat,add,sub,neg,mul,div,sq,sqrt,exp,log,scale,abs,hull,jets,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
/* Directed normalized-time jets for both R487 controls.
 * Logistic flat tails carry explicit normalized derivatives through order 8. */

const norm=a=>[0n,abs(a)],plus=(...a)=>a.reduce(add,Z);
class MetricSplit extends Error{}
function directedR487Metric(data,{eta=0,lambda=0,order=9}={}){
 const J=jets(order+2),E=fromFloat(eta),LM=fromFloat(lambda),south=sqrt(sub(U,sq(I('.998')))),e4=exp(I(4)),southJoin=log(div(add(e4,sqrt(sub(sq(e4),sq(I('.998'))))),add(U,south))),cuts=[];
 const charts=[data,data.amplitude.minus,data.amplitude.plus].map(spec=>{
  const P=spec.knots.map(r=>r.map(fromHex)),n=P.length-1,B=spec.bump.map(fromHex),pieces=[],polys=[];
  for(let i=0;i<n;i++){const h=sub(P[i+1][0],P[i][0]),b=mul(P[i][2],h),d=mul(P[i+1][2],h),delta=sub(P[i+1][1],P[i][1]);polys.push({t:P[i][0],h,c:[P[i][1],b,sub(sub(scale(delta,3),scale(b,2)),d),sub(add(b,d),scale(delta,2))]});}
  const tr=[];for(let i=0;i<=n;i++){const c=P[i][0],d=P[i][3];let l=i?sub(c,d):c,r=i<n?add(c,d):c;if(i===spec.seam){if(spec.weakLeft){l=add(c,div(d,I(5)));r=add(c,d);}else{l=sub(c,d);r=sub(c,div(d,I(5)));}}tr.push({l,r,i});cuts.push(l,r,add(l,div(sub(r,l),I(64))),sub(r,div(sub(r,l),I(64))));}
  pieces.push({l:null,r:tr[0].l,kind:'south'});for(let i=0;i<=n;i++){pieces.push({kind:'blend',...tr[i]});if(i<n)pieces.push({l:tr[i].r,r:tr[i+1].l,kind:'poly',i});}pieces.push({l:tr[n].r,r:null,kind:'north'});
  const bc=div(add(B[0],B[1]),I(2)),br=div(sub(B[1],B[0]),I(2));for(const z of [-1,-.995,.995,1])cuts.push(add(bc,mul(fromFloat(z),br)));
  return{P,n,B,polys,pieces,bc,br};
 });
 const repairC=I('.02732'),repairR=I('.001'),physicalC=fromFloat(.8505963599276036),physicalR=fromFloat(.717374442700289);
 for(const [c,r] of [[repairC,repairR],[physicalC,physicalR]])for(const z of [-1,-.995,.995,1])cuts.push(add(c,mul(fromFloat(z),r)));
 for(const [l,r] of [[I(1/64),I(1/16)],[I(2),I(17/8)]])cuts.push(l,r,add(l,div(sub(r,l),I(64))),sub(r,div(sub(r,l),I(64))));
 function evaluate(center,h,domain){
  const JH=I(h),T=J.variable(center,JH),empty=j=>({j,e0:Z,e1:Z}),C=x=>empty(J.c(x)),
   val=x=>norm(x.j[0]),der=x=>norm(div(x.j[1],JH)),
   A=(x,y)=>({j:J.add(x.j,y.j),e0:add(x.e0,y.e0),e1:add(x.e1,y.e1)}),
   S=(x,y)=>A(x,{j:J.scale(y.j,I(-1)),e0:y.e0,e1:y.e1}),
   M=(x,y)=>({j:J.mul(x.j,y.j),e0:plus(mul(val(x),y.e0),mul(val(y),x.e0),mul(x.e0,y.e0)),e1:plus(mul(der(x),y.e0),mul(val(x),y.e1),mul(der(y),x.e0),mul(val(y),x.e1),mul(x.e1,y.e0),mul(x.e0,y.e1))}),
   SC=(x,c)=>({j:J.scale(x.j,c),e0:mul(x.e0,norm(c)),e1:mul(x.e1,norm(c))});
  function switchTail(value,width){
   if(order+2>8)throw Error('the full flat-jet bound is proved through order eight');
   const jj=J.c(value),denBase=10n**60n;
   for(let n=0;n<jj.length;n++){const num=ONE*(JH[1]**BigInt(n)),den=denBase*(width[0]**BigInt(n)),er=(num+den-1n)/den;jj[n]=n?[-er,er]:value?[ONE-er,ONE]:[0n,er];}
   return empty(jj);
  }
  function step(l,r){const width=sub(r,l),box=div(sub(domain,l),width),x=J.scale(J.sub(T,J.c(l)),div(U,width));
   if(box[1]<=0n)return C(0);if(box[0]>=ONE)return C(1);
   if(box[1]<=ONE/256n)return switchTail(0,width);
   if(box[0]>=255n*ONE/256n)return switchTail(1,width);
   if(box[0]<=0n||box[1]>=ONE)throw new MetricSplit('split flat switch gate');
   const q=J.sub(J.inv(x),J.inv(J.sub(J.c(1),x))),qm=(q[0][0]+q[0][1])>>1n;
   if(q[0][0]<-512n*ONE||q[0][1]>512n*ONE)throw new MetricSplit('wide switch exponent');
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



function powerJet(a,p,n=3){
 const J=jets(n),d=J.div(J.derivative(a),a),l=J.c(log(a[0]));
 for(let j=1;j<=n;j++)l[j]=scale(d[j-1],1,j);
 return J.exp(J.scale(l,p));
}
function sqrtJet(a){
 const out=[sqrt(a[0])];
 for(let n=1;n<a.length;n++){let t=Z;for(let j=1;j<n;j++)t=add(t,mul(out[j],out[n-j]));out.push(div(sub(a[n],t),scale(out[0],2)));}
 return out;
}
export function nonlinearLangerGerms(data,original,current,{distance=['.0005','.0005'],cells=256}={}){
 const eta=[original.eta-1.336e-10,original.eta+1.336e-10];
 if(sub(I(original.eta),I(eta[0]))[0]<I('1.335e-10')[1]||sub(I(eta[1]),I(original.eta))[0]<I('1.335e-10')[1])throw Error('amplitude margin');
 const models=eta.map(e=>directedR487Metric(data,{eta:e,lambda:original.lambdaMetric,order:6})),out=[];
 const m={southJoin:models[0].southJoin,evaluate(center,h,domain){
    const [a,b]=models.map(model=>model.evaluate(center,h,domain));
    if(a.kError[1]||b.kError[1]||a.uError[1]||b.uError[1])throw Error('a complete analytic Taylor jet is required');
    return {k:a.k.map((r,i)=>hull(r,b.k[i])),kError:Z};
 }};
 for(let side=0;side<2;side++){
  const dist=Array.isArray(distance)?distance[side]:distance,a=I(dist),r=[BigInt(current.roots[side].intervalQ160[0])-m.southJoin[1],BigInt(current.roots[side].intervalQ160[1])-m.southJoin[0]],root=m.evaluate(r,U,r);
  if(root.kError[1])throw Error('nonanalytic turning germ');
  const sign=(j,v)=>side||!(j%2)?v:neg(v),ranges=Array(4).fill(null);
  let subdivisions=0;
  function cover(l,h,depth=0){
   const t=side?[r[0]+l[0],r[1]+h[1]]:[r[0]-h[1],r[1]-l[0]];
   let e;
   try{e=m.evaluate(t,U,t);}catch(error){
    if(!String(error).includes('split ')&&!String(error).includes('wide switch exponent'))throw error;
    if(depth>=32)throw Error('incomplete Langer subdivision '+String(error));
    subdivisions++;const mid=scale(add(l,h),1,2);cover(l,mid,depth+1);cover(mid,h,depth+1);return;
   }
   if(e.kError[1])throw Error('unpaid collar jet remainder');
   for(let j=0;j<4;j++){const q=sign(j+1,e.k[j+1]);ranges[j]=ranges[j]?hull(ranges[j],q):q;}
  }
  for(let i=0;i<cells;i++)cover(scale(a,i,cells),scale(a,i+1,cells));
  if(ranges[0][0]<=0n)throw Error('lost positive inward slope');
  // k(t)=t*kappa(t), kappa^(j)/j! is a positive unit-mass average
  // of the (j+1)-st normalized inward Taylor coefficient of k.
  const z=sqrtJet(ranges).map((v,j)=>scale(v,3,2*j+3));
  const A=powerJet(z,div(I(2),I(3))),t=[0n,a[1]],
   p=add(A[0],mul(t,A[1])),dp=add(scale(A[1],2),scale(mul(t,A[2]),2)),ddp=add(scale(A[2],6),scale(mul(t,A[3]),6));
  if(p[0]<=0n)throw Error('Langer coordinate is not monotone');
  const p2=sq(p),v=sub(div(scale(ddp,1,2),mul(p2,p)),div(scale(sq(dp),3,4),sq(p2))),positiveDp=[0n,dp[1]>0n?dp[1]:0n],
   farNegative=div(positiveDp,scale(p2,2)),xA=mul(a,A[0]),k1=sign(1,root.k[1]),k2=sign(2,root.k[2]),k3=sign(3,root.k[3]),
   first=exp(scale(log(k1),1,3)),shift=div(k2,scale(k1,5)),
   v0=div(sub(div(scale(k3,3),scale(k1,7)),div(scale(sq(k2),9),scale(sq(k1),35))),sq(first));
  out.push({side,distance:dist,cells,subdivisions,scaleBits:160,rootKappa:[k1,k2,k3].map(q=>q.map(String)),kappaJets:ranges.map(x=>x.map(String)),coordinateDerivative:p.map(String),coordinateSecond:dp.map(String),coordinateThird:ddp.map(String),xAtFar:xA.map(String),potential:v.map(String),farNegativeRobin:farNegative.map(String),rootScale:first.map(String),rootShift:shift.map(String),rootPotential:v0.map(String),
   display:{kprime:toFloat(ranges[0]),p:toFloat(p),dp:toFloat(dp),ddp:toFloat(ddp),xAtFar:toFloat(xA),potential:toFloat(v),farNegativeRobin:toFloat(farNegative),rootScale:toFloat(first),rootShift:toFloat(shift),rootPotential:toFloat(v0)}});
 }
 return {status:'Actual R556 whole amplitude interval and moving-root Langer bounds for the fixed projected nonlinear physical lock',baseState:original.stateSha256,etaRadius:'1.335e-10',rows:out};
}

export const widerCollars=[
 {side:0,distance:'.002',A:'.0054769006463739',V:'1.136446',R:'.414353'},
 {side:0,distance:'.0035',A:'.0095844025531652',V:'1.303991',R:'.417977'},
 {side:0,distance:'.00375',A:'.0102689713820609',V:'1.364696',R:'.418558'},
 {side:1,distance:'.00065',A:'.0008546953877178',V:'67.731520',R:'3.230858'}
];
export function encloseWiderCollars(data,original,current){
 const rows=[];
 for(const c of widerCollars){
  const distance=c.side?['.002',c.distance]:[c.distance,'.00065'];
  const out=nonlinearLangerGerms(data,original,current,{distance,cells:256}).rows[c.side];
  if(BigInt(out.xAtFar[0])<=I(c.A)[1])throw Error('lower width failed');
  if(abs(out.potential.map(BigInt))>=I(c.V)[0])throw Error('potential bound failed');
  if(BigInt(out.farNegativeRobin[1])>=I(c.R)[0])throw Error('Robin bound failed');
  rows.push({side:c.side,distance:c.distance,A:c.A,V:c.V,R:c.R,rootScaleUpper:out.display.rootScale[1],subdivisions:out.subdivisions});
 }
 return {status:'Same actual P3 amplitude window and moving roots; complete flat switch jets through order eight',cells:256,rows};
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const read=f=>JSON.parse(readFileSync(new URL(f,import.meta.url),'utf8'));
 console.log(JSON.stringify(encloseWiderCollars(
  read('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),
  read('./2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json'),
  read('./2026-12-07-e68bc6c3-R556-current-two-turns-receipt.json'))));
}

export {directedR487Metric,sqrtJet};
