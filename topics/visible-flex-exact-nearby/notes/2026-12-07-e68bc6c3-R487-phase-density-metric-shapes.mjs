import {inverseCubicMaterialTime} from './2026-12-06-e68bc6c3-amplitude-continuous-material-trace-and-orientation.mjs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
import {prepareDirectedMetricClock} from './2026-12-06-e68bc6c3-R487-directed-metric-primitive.mjs';
import {I as I160,Z as Z160,add as add160,sub as sub160,div as div160,mul as mul160,scale as scale160} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {cubicElementPrimitives,roundedMaterialTurns,materialRootGerm,cubicMaterialCoordinates} from './2026-12-06-e68bc6c3-amplitude-physical-cubic-cell-models.mjs';
const {ONE,I,as,absTop,cd,fd,add,sub,mul,div,neg,zero,one,qr,scalar,sqr}=pairedFieldPrimitives();
const {compose,scl,cosinePacket,t128}=cubicElementPrimitives(),abs=x=>x<0n?-x:x,cp=(x,y)=>cd(x*y,ONE);
const root=x=>{let q=x?1n<<BigInt((x.toString(2).length+1)>>1):0n;if(!x)return 0n;for(;;){const p=(q+x/q)>>1n;if(p>=q)return q;q=p;}};
function squareRoot(a){if(a[0]<=0n)throw Error('nonpositive scalar');return [root(a[0]*ONE),root(a[1]*ONE)+1n];}
const sym=x=>[-x,x],hull=(a,b)=>[a[0]<b[0]?a[0]:b[0],a[1]>b[1]?a[1]:b[1]];
function polynomialBounds(p){return add(p[0],sym(p.slice(1).reduce((s,a)=>s+absTop(a),0n)));}
export function scalarTimeRange(P){if(P.K!==0)throw Error('radial packet required');return add([P.re[0][0],P.re[0][0]],sym(P.error+P.re.slice(1).reduce((a,r)=>a+abs(r[0]),0n)));}
export function prepareShapeColumns(runtime,data){
 const m=directedR487Metric(data,{eta:runtime.state.gamma,lambda:runtime.state.lambda_metric,order:9}),[tL,tR]=roundedMaterialTurns(),
  grid=[...new Set([...runtime.times.filter(t=>t<=Number(tR[1])/Number(ONE)+.05),5.05,6])].sort((a,b)=>a-b),
  D=prepareDirectedMetricClock(m,grid,{tolerance:'1e-14'}),M0=directedR487Metric(data,{eta:0,lambda:0,order:9}),
  profiles=[directedR487Metric(data,{eta:1,lambda:0,order:9}),directedR487Metric(data,{eta:0,lambda:1,order:9})],
  sums=[Z160,Z160],out=new Map(),germs=[0,1].map(j=>materialRootGerm(m,j,'0.000001'));
 for(const base of D.pieces){const b=base.model;
  if(b.r[1]<=I160(1/64)[0]||b.l[0]>=I160(17/8)[1])continue;
  const a=M0.model(b.l,b.r),pair=profiles.map((M,index)=>{
   const v=M.model(b.l,b.r),u=v.u.map((c,i)=>sub160(c,a.u[i])),k=v.k.map((c,i)=>sub160(c,a.k[i])),
    eu=add160(v.uRemainder,a.uRemainder)[1],ek=add160(v.kRemainder,a.kRemainder)[1],
    G=[Z160,...u.map((c,j)=>scale160(mul160(b.h,c),1,j+1))],rem=mul160(scale160(b.h,2),[-eu,eu]);
   let left=Z160,inc=Z160;for(let j=1;j<G.length;j++){left=add160(left,j%2?[-G[j][1],-G[j][0]]:G[j]);if(j%2)inc=add160(inc,scale160(G[j],2));}
   G[0]=sub160(sums[index],left);sums[index]=add160(sums[index],add160(inc,rem));
   return {g:G.map(t128),du:u.map(t128),dk:k.map(t128),rg:t128(rem)[1],ru:t128([0n,eu])[1],rk:t128([0n,ek])[1]};
  });
  out.set(base.a+'|'+base.b,pair);
 }
 function shapes(T,par,clock){
  const key=par.a+'|'+par.b,p=out.get(key);if(!p)throw Error('metric shape primitive has missing active negative panel '+key);
  const x=clock.scaled(as(par.a),as(par.b));
  return p.map(v=>({g:cosinePacket(T,[compose(v.g,x)],v.rg),du:cosinePacket(T,[compose(v.du,x)],v.ru),dk:cosinePacket(T,[compose(v.dk,x)],v.rk)}));
 }
 function timeOverRoot(T,{q,ph,speed}){
  const clock=q.clock,P=v=>cosinePacket(T,[v]),w2=scalarTimeRange(ph.invW2);
  for(const e of germs){const delta=e.which?clock.northDelta:clock.southDelta;
   if(absTop(polynomialBounds(delta))>e.width[0])continue;
   const x=scl(delta,div(one,e.width)),r=absTop(polynomialBounds(x)),R=polynomialBounds(compose(e.p,x));
   let power=ONE;for(let j=0;j<e.n-1;j++)power=cp(power,r);
   const ratio=add(R,sym(cp(e.fee,power))),v=polynomialBounds(e.which?clock.northFactor:clock.southFactor),remain=polynomialBounds(e.which?clock.s:clock.minus);
   return div(mul(scalar(sub(tR,tL),6),remain),squareRoot(mul(mul(v,ratio),w2)));
  }
  const n=scalarTimeRange(speed);if(n[0]<=0n)throw Error('nonpositive separated physical frequency');
  return div(scalarTimeRange(ph.clockDerivative),n);
 }
 let gapWidth=0n,gapClock=0n;
 for(let i=1;i<D.times.length-1;i++){
  const t=as(D.times[i]);if(t[0]<=tL[1]||t[1]>=tR[0])continue;const s=inverseCubicMaterialTime([tL,tR],t);
  const width=s[1]-s[0];if(width===0n)continue;gapWidth+=width;
  const ck=cubicMaterialCoordinates([s[0],s[0]],[s[1],s[1]],[tL,tR]),tau=polynomialBounds(ck.tau),dt=polynomialBounds(ck.tauS);
  const germ=germs.find(g=>absTop(polynomialBounds(g.which?ck.northDelta:ck.southDelta))<=g.width[0]);let ratio;
  if(germ){const de=germ.which?ck.northDelta:ck.southDelta,x=scl(de,div(one,germ.width)),rad=absTop(polynomialBounds(x));
   let power=ONE;for(let m=0;m<germ.n-1;m++)power=cp(power,rad);
   const dK=add(polynomialBounds(compose(germ.p,x)),sym(cp(germ.fee,power))),factor=polynomialBounds(germ.which?ck.northFactor:ck.southFactor),
    remain=polynomialBounds(germ.which?ck.s:ck.minus);
   ratio=div(mul(mul(scalar(sub(tR,tL),6),remain),I('1.723')),squareRoot(mul(dK,factor)));
  }else{
   let kb=null;for(const par of [D.pieces[i-1],D.pieces[i]]){
    const l=as(par.a),r=as(par.b),xb=div(sub(scalar(tau,2),add(l,r)),sub(r,l)),x=[xb[0]<-ONE?-ONE:xb[0],xb[1]>ONE?ONE:xb[1]];
    if(x[0]>x[1])continue;const a=par.model.k.map(t128);let y=a.at(-1);for(let j=a.length-2;j>=0;j--)y=add(a[j],mul(x,y));
    y=add(y,sym(t128(par.model.kRemainder)[1]));kb=kb?hull(kb,y):y;
   }
   if(kb===null||kb[1]>=0n)throw Error('unresolved physical clock gap');ratio=div(mul(dt,I('1.723')),squareRoot(neg(kb)));
  }if(ratio[1]>gapClock)gapClock=ratio[1];
 }
 return {shapes,timeOverRoot,leaves:D.pieces.length,gapWidth,gapClock};
}
export function materialAngularBasis(T,warp,K=7,L=104){
 const a=(as(warp)[0]+as(warp)[1])>>1n,coeffs=[],blank=()=>Array(L+1).fill(0n);
 let prev=blank(),prop=0n;prev[0]=ONE;
 for(let j=0;j<=K;j++){
  const c=Array(2*L+1).fill(0n),s=c.slice(),z=c.slice();c[L]=prev[0];let rc=prop,rs=prop;
  for(let n=1;n<=L;n++){const b=prev[n]>>1n;c[L-n]=c[L+n]=b;s[L-n]=b;s[L+n]=-b;rc+=abs(prev[n]-2n*b);rs+=abs(prev[n]-2n*b);}
  coeffs.push([T.model([c],[z],rc),T.model([z],[s],rs)]);
  if(j===K)break;
  const next=blank();let rem=0n;for(let n=0;n<=L;n++){const num=a*prev[n]+(n?ONE*prev[n-1]-a*next[n-1]:0n);next[n]=fd(num,ONE);rem+=abs(num-next[n]*ONE);}
  rem+=abs(a*next[L]-ONE*prev[L]);prop+=cd(rem,ONE-a);prev=next;
 }
 // dx/dy is the Poisson kernel with coefficients (-a)^n.
 const re=Array(2*L+1).fill(0n),im=re.slice();re[L]=ONE;let h=one,fee=0n;
 for(let n=1;n<=L;n++){h=mul(h,[-a,-a]);const v=(h[0]+h[1])>>1n;re[L-n]=re[L+n]=v;fee+=2n*(h[1]-v);}
 fee+=2n*cd(absTop(h)*a,ONE-a);
 return {waves:coeffs,jac:T.model([re],[im],fee)};
}