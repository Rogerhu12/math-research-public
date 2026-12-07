import {readFileSync} from 'node:fs';
import {I,add,div,sqrt,scale} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {amplitudeCells,generateAlignedCaps} from './2026-12-07-e68bc6c3-R549-projected-finite-part.mjs';
function priceMiddleMetric(data,old) {
 const et=1.3351e-10,get=amplitudeCells(data),caps=generateAlignedCaps(data,old,{eta:'1.3351e-10',southShift:'2.501e-11',northShift:'4.501e-10'});
 const mid=(4.671418214845624+6.230920331077978)*.5;
 const abs=v=>Math.max(-v[0],v[1]),safe=1.00000001;
 return caps.map((rows,side)=>{
  let dku=0,dudu=0;const totals=[0,0,0,0,0,0,0],zones=[0,0],minimum=[1,1];
  const acc=(dt,q,Q,rate,dq,dr,zone)=>{
   const z=Math.sqrt(q),inv3=1/(q*z),dv=[1/z,Math.sqrt(Q),rate*inv3,(2*rate*dr+2.5*rate**2*dq/q)*inv3/(32*q),.5*dq*inv3,.5*dq/z,(dr+1.5*rate*dq/q)*inv3];
   for(let n=0;n<7;n++)totals[n]+=dt*dv[n]+1e-23;
   zones[zone]++;minimum[zone]=Math.min(minimum[zone],q);
  };
  for(let n=4;n<181;n++){let row=rows[n],t0=n*.000005,t1=(n+1)*.000005,dk=abs(row.deltaKap[0])+1e-16,dp=abs(row.deltaKap[1])+1e-16;
   dku=Math.max(dku,t1*dk);dudu=Math.max(dudu,abs(row.deltaU[0]));const mu=(row.kap[0][0]-dk)/safe,muM=(row.kap[0][1]+dk)*safe,q=t0*mu/safe,Q=t1*muM*safe;
   acc((t1-t0)*safe,q,Q,(muM+t1*(abs(row.kap[1])+dp))*safe,t1*dk*safe,(dk+t1*dp)*safe,0);
  }
  const root=side?6.230920331077978:4.671418214845624,caller=side?-1:1;
  const work=(l,r,d)=>{
    if(d>33)throw Error('subdivision');
    const rec=()=>{let m=(l+r)*.5;work(l,m,d+1);work(m,r,d+1)};
    if((r-l)>.00032)return rec();
    const a=get(l,r),dq=et*abs(a.eta[1])*safe+1e-17,dp=et*abs(a.eta[2])*safe+1e-17,q=(-a.k[1]-dq)/safe,Q=(-a.k[0]+dq)*safe,rt=(abs(a.kp)+dp)*safe;
    dku=Math.max(dku,dq);dudu=Math.max(dudu,et*abs(a.eta[0]));if(q<.0017||rt>29||Q>.92||Q/q>1.06||dp>1e-3)return rec();
    acc((r-l)*safe,q,Q,rt,dq,dp,1);
  };
  const cut=root+caller*.0009;
  work(Math.min(cut,mid)-2e-14,Math.max(cut,mid)+2e-14,0);
  return {side,maxDeltaK:dku*safe,maxDeltaU:dudu*safe,cells:zones,minimum,integrals:totals.map(v=>v*safe+1e-12)};
 });}
function fieldChanges(v){
 const {p,a,w,wl,umean,cm,W,Wt,C,M,S,k,F,dp,da,du,dl,dS,dM,dC,dW,dk}=v;
 const qi=Math.sqrt(Wt)/(wl*cm),dQI=qi*(.5*dW/W+dC/cm+dl),dw2=2*w*w*dl,
 dF=C*dS+S*dC+2*M*dM+Wt*(dk+2*k*dl)/wl**2+k*dW/wl**2,
 g=umean+2*p*(k/wl**2+F/W)/cm;
 const dg=du+2*dp*(S+M*M/cm)/W+2*p/W*(dS+2*M*dM/cm+M*M*dC/cm**2)+(g+umean)*dW/W;
 const m=umean*S/cm+p*F/(cm*W),dm=du*S/cm+umean*(dS/cm+S*dC/cm**2)+(dp*F+p*dF)/(cm*W)+p*F/(cm*W)*(dC/cm+dW/W);
 const ell=2*(p*M+a*C)/W,dell=2*(dp*M+p*dM+da*C+a*dC)/W+ell*dW/W;
 const z=1/cm+ell**2*qi**2/8,dz=dC/cm**2+(ell*dell*qi**2+ell**2*qi*dQI)/4;
 const invz=g**2/8+1.5*w*w*F/(cm*W),dinvz=g*dg/4+1.5*(dw2*F+w*w*dF+w*w*F*(dC/cm+dW/W))/(cm*W);
 const dc0=dM/cm+M*dC/cm**2;
 return {g,dg,m,dm,ell,dell,z,dz,invz,dinvz,dc0,qi,dQI,dF};
}
function directionalReal(metric,shell){
 const arrays=[
  [1.215,1.619,25.345,1.058,4.041,28.051,.000397,.00028363],
  [2.100,1.890,37.311,3.358,2.392,3.217,.000630,.00058001]];
 function field(v){
  const {p,a,w,wl,cm,W,Wt,C,M,S,k,F,dp,da,du,dl,dq,daa,dpa,dk,deltaV}=v;
  const ug=.403, iw=1/wl**2,dC=(daa+p*du+ug*dp)*iw+2.01*dl*(C+1),dM=(dpa+a*du+ug*da)*iw+2.01*dl*M,dS=(dq+p*du+ug*dp)*iw+2.01*dl*(S+1);
  const dW=2*deltaV+(2*p*dp+2*a*da+2.01*dl*(p*p+a*a))*iw;
  return fieldChanges({...v,umean:ug,dS,dM,dC,dW});
 }
 const whole=(side)=>{
  const [p,pa,paa,q,qa,qt]=arrays[side],dt=side?4.502e-10:2.502e-11;
  return field({p:2.620,a:.891,w:1.725,wl:.992,cm:.385,W:.627,Wt:7.04,C:7.57,M:1.17,S:8.19,k:.922,F:.001,
   du:1.5e-9,dl:3.55e-10,dk:3e-8,deltaV:1.34e-8+2.852e-12+8.961e-11+dt*p,
   dp:1.725*3.461e-7+3.542e-11+dt*q,da:1.725*2.151e-8+4.203e-12+dt*pa,
   dq:1.725**2*.00002019+.401*1.725*3.461e-7+3.072e-9+dt*qt,
   dpa:1.725**2*.000001901+.401*1.725*2.151e-8+9*3.542e-11+dt*qa,
   daa:1.725**2*.000000225+.401*1.725*3.461e-7+3.09e-9+dt*paa});
 };
 const x=3.25001e-6,d=x*.003418,g=x*.003418**2;
 const sh=field({p:2.101,a:.240,w:1.603,wl:1.575,cm:.385,W:1.14,Wt:4.46,C:1.107,M:.224,S:.065,k:.030,F:.001,
  du:d,dl:g,dk:x,deltaV:g*2.31948,dp:d*2.31948,da:g*.78837,dq:x*2.31948,dpa:d*.78837,daa:g*3.13173});
 const sidePrices=[];
 for(let i=0;i<2;i++){
  const z=whole(i),arr=arrays[i],[inv,speed,grad,rad,dinv,ds,dr]=metric[i].integrals;
  const f0=i?.014:.0047,f1=i?1.246:.12,B=i?5.152:1.617,Ba=i?2.723:5.461,t0=.00002,T=.782;
  const Ta=Ba+.00282/Math.sqrt(t0),Tv=T*B+2*f0/Math.sqrt(t0)+2*f1*Math.sqrt(T);
  const reg=rad+(grad*z.dg+dr*z.g)/8+inv*z.dinvz+dinv*z.invz+speed*z.dz+ds*z.z+Tv*z.dm+Ta*(T*z.dc0+speed*z.dQI+ds*z.qi);
  const dk0=i?7.06e-8:5.50e-8,muk=i?2.26:20.4,df0=dk0/(96*muk**1.5);
  const ini=arr[6]+.000012514+df0/t0**1.5+arr[7]/Math.sqrt(t0);
  const stitch=(i?4.502e-10:2.502e-11);
  const qCut=i?.00199:.018,qr=i?2.274:20.55;
  const sourceCut=qr**2/(32*qCut**2.5)+z.g*qr/(8*qCut**1.5)+z.invz/Math.sqrt(qCut)+z.z;
  const trialCut=B+f0/.000899**1.5+f1/Math.sqrt(.000899);
  const bridge=stitch*(sourceCut+z.m*trialCut+Ta*(1.17/.385+z.qi));
  let pulse=0;
  if(i){
   const early=2/2048-1e-12,len=30/2048;
   const [dxz,dxi,dxg]=shell.speedInverseGradient;
   const zp=.175,ip=1/Math.sqrt(.00217),tt=B+f0/early**1.5+f1/Math.sqrt(early);
   pulse=shell.signed+(.08*len/(1-.08*len))*shell.absolute
    +(shell.speedInverseGradient[2]*sh.g+(grad+dxg)*sh.dg)/8+dxi*sh.invz+len*ip*sh.dinvz+dxz*sh.z+len*zp*sh.dz
    +len*tt*sh.dm+Ta*(len*sh.dc0+len*zp*sh.dQI+dxz*sh.qi);
  }
  const old=(i?.002324341:.001726152)*1.31;
  // Inward old residual traversed at most twice, plus its small overlap
  // for the fixed-angle comparison of the explicit old trial at the splice.
  const end=1.30*(ini+reg+pulse+bridge+3*old);
  sidePrices.push({ini,reg,pulse,bridge,old,end,global:z,sh:i?sh:null});
 }
 const Qb=2.65126,dQ=Qb*4e-5;
 const mid=.012990471+2.653*(sidePrices[0].end+sidePrices[1].end)+dQ*9;
 return {sides:sidePrices,materialMid:mid};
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
 const S1=1000,C1=1000,M1=1000,W1=2*(p*S+a*M),pt=w*w*(S+1)+ug*p;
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
function sparseBudget(){
  const period=Math.PI, J=2**26,K=75318,T=8,B=7.8,s=10,b=.775,delt=.000015;
  const P=1n<<160n,alpha=div(add(I('-1114'),scale(sqrt(I('3')),3)),I('1693'));
  let minimum=1n<<160n, index=0;
  for(let k=1;k<=K;k++){
    const v=scale(alpha,k),j=(v[0]+P/2n)/P,dist=(x)=>x<0n?-x:x;
    // Check the integers on each side as truncating integer division is toward zero.
    for(let n=j-2n;n<=j+2n;n++){
      const d=v[0]-n*P,e=v[1]-n*P,lo=d<=0n&&e>=0n?0n:(dist(d)<dist(e)?dist(d):dist(e));
      if(lo<minimum){minimum=lo;index=k;}
    }
  }
  if(minimum<=I('.00001302626468416')[1]||index!==7387)throw Error('angular distinction');
  const floor=.00001302626468416-T/J-b*K/(J*J), chord=x=>2*J*(period*x-(period*x)**3/6);
  const ordinary=chord(T/J), separated=chord(floor);
  const r=.00075,v=Math.exp(-r), beta=Math.asinh(2*Math.sqrt(v)/(1-v))/(2*Math.sqrt(v));
  const fourierTail=2*4.01e18*beta*Math.exp(-r*(K+1));
  const arithmeticHead=Math.floor(.09615*J/(2*(T+b)))-1;
  const direct=4e23*Math.exp(-r*arithmeticHead)/(1-v);
  if(fourierTail>delt||direct>1e-86)throw Error('analytic separation');
  const cost=c=>{
    const beta0=2.435;
    const known=((s+beta0)*B+2*s*beta0)/(J-s)+2*beta0**3/(3*J**2);
    const H=c/(1-s/J)+known+1e-12;
    return H+direct+((B+delt)/Math.sqrt(separated)+(H+delt)/Math.sqrt(ordinary))**2/(1-(B+H)/ordinary);
  };
  const shell={signed:.591834,absolute:1.546591,speedInverseGradient:[2.008e-7,.000022423,.048491]};
  const metric=priceMiddleMetric(data,old), result=directionalReal(metric,shell);
  const rlo=.9744*(1-.0032/(.567294/1.00002714))/1.00002714;
  const rhi=1.0258*(1+.0032/(.567294/1.00002714))/.99997286;
  const body=result.materialMid/.548+8.479*Math.max(1/rlo-1,1-1/rhi)+70.431*.000416;
  const symbol=.4515+(2/3)*body+(4.18+.796623)/3+2*period*.0762;
  const box=analyticBounds();
  if(box.q>=6e18||body>=7.528||symbol>=7.8||cost(.128)>=.146195)throw Error('whole price');
  const higher=[];
  for(const [power,threshold,raw] of [[26,42,.1325],[27,84,.1395],[28,166,.1430],[29,329,.1447]]){
    const N=2**power,lo=.00001302626468416-threshold/N-b*K/N**2;
    const lower=d=>2*N*(period*d-(period*d)**3/6),D0=lower(threshold/N),D1=lower(lo);
    const split=Math.floor(.09615*N/(2*(threshold+b)))-1;
    const e=2*4.01e18*beta*Math.exp(-r*split)+1e-15;
    const h=raw/(1-s/N)+((s+2.435)*B+2*s*2.435)/(N-s)+2*2.435**3/(3*N**2)+1e-12;
    const spent=e+h+((B+delt)/Math.sqrt(D1)+(h+delt)/Math.sqrt(D0))**2/(1-(B+h)/D0);
    if(split<=K||spent>=.1464809701)throw Error('sparse threshold');
    higher.push([power,threshold,raw,spent]);
  }
  return {higher,cells:metric.map(z=>z.cells),initial:result.sides.map(z=>z.ini),middle:result.materialMid,body,symbol,strip:box.q,closest:index,fourierTail,direct,ordinary,separated,schur:cost(.128)};
}
const read=name=>JSON.parse(readFileSync(new URL(name,import.meta.url),'utf8'));
const data=read('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),old=read('2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json');
console.log(JSON.stringify(sparseBudget(),null,2));
