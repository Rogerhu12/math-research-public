import {readFileSync} from 'node:fs';
import {I,U,Z,ONE,add,sub,mul,div,sq,sqrt,exp,scale,abs,hull,sym,min,max,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
import {amplitudeCells,generateAlignedCaps} from './2026-12-07-e68bc6c3-R549-projected-finite-part.mjs';
function observe(data,old,n=512){
 const root=[BigInt(old.roots[1].lowerQ160),BigInt(old.roots[1].upperQ160)], et=sym(I('1.3351e-10'));
 const kg=[old.eta,0,1].map(eta=>{
  const M=directedR487Metric(data,{eta,lambda:old.lambdaMetric,order:4}),t=sub(root,M.southJoin),zone=sub(t,hull(Z,I(31/2048))),a=M.evaluate(t,U,t),all=M.evaluate(zone,U,zone);
  if(abs(all.kError)||all.k.slice(3).some(c=>abs(c)))throw Error('not a quadratic on the shell');
  return a.k.slice(0,3);
 });
 const k=kg[0].map((x,j)=>add(x,mul(et,sub(kg[2][j],kg[1][j]))));
 const rad=I('3.25e-6'),ang=sym(rad),dt=I(1/(2048*n)),g=[],prefix=[Z];
 function bump(j){if(j===0||j===n)return Z;const x=I(j/n);return exp(sub(I(4),div(U,mul(x,sub(U,x)))));}
 for(let j=0;j<n;j++)g.push(hull(bump(j),bump(j+1)));
 const mass=scale(g.reduce(add,Z),1,n);for(let j=0;j<n;j++){g[j]=div(g[j],mass);prefix.push(add(prefix[j],scale(g[j],1,n)));}
 let total=Z,sumAbs=Z,primAbs=0n,minQ=ONE,other=[Z,Z,Z],legs=[];
 const starts=[2,9,23,30],amps=[1,-2,2,-1];
 for(let j=2*n;j<31*n;j++){
  const t=hull(I(j/(2048*n)),I((j+1)/(2048*n)));let v=Z,d=Z;
  for(let a=0;a<4;a++){let i=j-starts[a]*n;
   if(i>=n)v=add(v,I(amps[a]));
   else if(i>=0){v=add(v,scale(hull(prefix[i],prefix[i+1]),amps[a]));d=add(d,scale(g[i],amps[a]*2048));}}
  const q=add(sub(mul(sub(k[1],mul(k[2],t)),t),k[0]),mul(ang,v)), qp=add(sub(k[1],scale(mul(k[2],t),2)),mul(ang,d));
  minQ=min(minQ,q[0]);const qi=div(U,q),q32=div(qi,sqrt(q)), g25=scale(mul(q32,qi),1,32);
  const a=mul(g25,sub(scale(mul(qp,d),2),scale(mul(mul(sq(qp),qi),v),5,2))),inc=mul(dt,a);
  total=add(total,inc);sumAbs=add(sumAbs,[0n,abs(inc)]);primAbs=max(primAbs,abs(total));
  const b=[scale(div(v,sqrt(q)),1,2),scale(mul(q32,v),1,2),mul(q32,sub(d,scale(mul(mul(qp,qi),v),3,2)))];
  other=other.map((x,m)=>add(x, mul(dt,[0n,abs(b[m])])));
 }
 const upAbs=x=>toFloat(mul(rad,[0n,abs(x)]))[1];
 return {n,cells:29*n,curvatureLower:toFloat([minQ,minQ])[0],derivative:toFloat(total),absolute:upAbs(sumAbs),signed:upAbs(total),prefix:upAbs([0n,primAbs]),speedInverseGradient:other.map(upAbs)};
}
function interior(data){
 const get=amplitudeCells(data);let cells=0,qmin=10,qmax=0,kpmax=0;const lo=4.671418214845624+.999e-6,hi=6.230920331077978-.999e-6;
 const rec=(l,r,depth)=>{
 if(depth>36)throw Error('metric subdivision');
 if(r-l>1/2048){let m=(l+r)/2;rec(l,m,depth+1);rec(m,r,depth+1);return;}
 let a=get(l,r),abs=v=>Math.max(-v[0],v[1]),shell= r>6.230920331077978-31/2048-1e-14 && l<6.230920331077978-2/2048+1e-14,
 dk=1.3351e-10*abs(a.eta[1])+(shell?3.25001e-6:0)+1e-14,
 dkp=1.3351e-10*abs(a.eta[2])+(shell?3.25001e-6*2*5.91*2048:0)+1e-12;
 let q=-a.k[1]-dk,Q=-a.k[0]+dk,kp=abs(a.kp)+dkp;
 if(q<1.9e-6||kp>30||Q>.92){let m=(l+r)/2;rec(l,m,depth+1);rec(m,r,depth+1);return;}
 cells++;qmin=Math.min(qmin,q);qmax=Math.max(qmax,Q);kpmax=Math.max(kpmax,kp);};
 rec(lo,hi,0);return {cells,qmin:qmin*(1-1e-12),qmax:qmax*(1+1e-12),kpmax:kpmax*(1+1e-12)};
}
function analyticBounds(){
 const u0=.0008,r=.00075, material=2.638*u0/.78, phys=2.57*material;
 if(phys>=.007||material>=.0028)throw Error('angle tube');
 const wr=.99,W=.64,B=.45,w=1.73,WT=20,C=20,M=20,S=20,p=6,a=3,ug=.41;
 const qmin=.00000204,qmax=.92,k1=29,kap=2.2,Kp=117,Kpp=8;
 const Qlo=wr*B/Math.sqrt(WT),Qhi=w*C/Math.sqrt(W),Jhi=1.89/Qlo,Jlo=.59/Qhi;
 const det=S*C+M*M,g=ug+2*p*det/(B*W),K=qmax/wr**2,F=det+K*WT,ell=2*(p*M+a*C)/W, WV=2*K/Math.sqrt(W)+3*F/W**1.5;
 const D=Qhi*(k1/(2*qmin)+g)**2/(8*Math.sqrt(qmin))+w**3*WV/(2*Math.sqrt(qmin))+Math.sqrt(qmax)*ell**2/(8*Qlo);
 const gm=ug*S/B+p*F/(B*W), km1=Kp/(2*kap), ht=g+km1;
 // Bounds at fixed material angle, for the root-time derivative.
 const S1=1e21,C1=1e21,M1=1e21,W1=2*(p*S+a*M),pt=w*w*(S+1)+ug*p;
 const det1=S1*C+S*C1+2*M*M1;
 const gt=.92+2*(pt*det+p*det1)/(B*W)+(g+ug)*(C1/B+W1/W);
 const mt=.92*S/B+ug*(S1/B+S*C1/B**2)+(gt+.92)/2+
   pt*K/B+p*(k1+2*ug*qmax)/(wr*wr*B)+p*K*C1/B**2;
 const rt=Math.sqrt(kap),aa=1/(32*rt),a1=aa*Kp/(2*kap), a2=aa*(.75*(Kp/kap)**2+.5*Kpp/kap);
 const ht1=gt+Kpp/(2*kap)+.5*(Kp/kap)**2;
 const f0=2*aa/3, f1=2*(gm*f0+a1+4*aa*ht);
 const f1theta=3*1e10/(.014-.007);
 const P=w**3*WV/(2*Qlo*rt),L=Math.sqrt(21)*ell**2/(8*Qlo**2),ep=1e-6;
 const speed=M/B+Math.sqrt(21*ep)/Qlo;
 const G=2*(a2/2+4*(a1*ht+aa*ht1)+4*aa*ht**2+P+ep*L+f0*mt+speed*f1theta+gm*f1);
 const oneEnd=1.89*(f0/ep**1.5+f1/Math.sqrt(ep)+1.31*Math.sqrt(ep)*G);
 const face=3/(u0-r)*(.5*WT/W+5/36*(Jhi/Jlo+Qhi/Qlo));
 return {material,phys,Qlo,Qhi,Jlo,Jhi,densityMiddle:D,bodyMiddle:1.561*D*Jhi,g,g_t:gt,m_t:mt,f1,G,oneEnd,face,q:2*oneEnd+1.561*D*Jhi+face};
}

const read=name=>JSON.parse(readFileSync(new URL(name,import.meta.url),'utf8'));
const data=read('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),old=read('2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json');
const first=generateAlignedCaps(data,old,{eta:'1.3351e-10',southShift:'2.501e-11',northShift:'4.501e-10'}).map(side=>side[0]);
for(const x of first){
 const k=x.kap.map((row,j)=>Math.max(...row.map(Math.abs))+Math.max(...x.deltaKap[j].map(Math.abs)));
 if(x.kap[0][0]-Math.max(...x.deltaKap[0].map(Math.abs))<=2.2||k[0]>=21||k[1]>=117||2*k[2]>=8)throw Error('local metric enclosure');
}
const record={metric:interior(data),shell:observe(data,old),analytic:analyticBounds()};
if(record.metric.qmin<=.00000204||record.metric.qmax>=.92||record.metric.kpmax>=29||record.analytic.q>9e22)throw Error('enclosure');
console.log(JSON.stringify(record,null,2));
