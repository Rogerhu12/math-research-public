import {I,U,Z,rat,add,sub,mul,div,sq,sqrt,neg,exp,abs,max,min,scale,toFloat,fromFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {profileIntegrationPrimitives} from './2026-12-06-e68bc6c3-amplitude-scalar-witness-coordinate-intervals.mjs';
import {readScalarNodes} from './2026-12-06-e68bc6c3-R487-46-scalar-nodes.mjs';

const qbox=a=>[fromFloat(a[0])[0],fromFloat(a[1])[1]],sym=x=>[-x,x];
function smoothWeight(X){
 const c=I(32),r=rat(32n,31n),u=mul(c,r),tail=exp(I(-28)),v1=mul(tail,sq(u)),v2=mul(tail,add(sq(sq(u)),add(scale(sq(u),2),scale(mul(sq(u),u),2))));
 if(X[1]<=rat(1n,32n)[1]||X[0]>=rat(31n,32n)[0])return [[0n,tail[1]],sym(abs(v1)),sym(abs(v2))];
 const q=div(U,mul(X,sub(U,X))),p=exp(sub(I(4),q)),z=sub(U,scale(X,2)),q2=sq(q),term=mul(z,q2);
 return [p,mul(p,term),mul(p,sub(sub(sq(term),scale(q2,2)),scale(mul(sq(z),mul(q,q2)),2)))];
}
export function positiveMeanColumn(nodes,clock,{n=1024,nuMax=0.00000035}={}){
 const {box,plus,minus,times,divi,absmax,widen,up,rowsOf,unhexR,hullR}=profileIntegrationPrimitives(),ts=clock.nodes.map(unhexR);
 if(nodes.length!==848||ts.length!==848||(n%32||(n & (n-1))))throw Error('reference identity');
 const t0=I('-2.5'),t1=I('-.05'),l=sub(t1,t0),nu=sym(abs(fromFloat(nuMax))),K=sq(I('.998')),us=sqrt(sub(U,K)),south=add(U,us),
  G0=I('4.42'),Aerr=I('.0000401'),Perr=I('.0001301'),verr=I('.0000401'),gradErr=add(mul(I('3.024'),Perr),add(mul(I('1.026'),Aerr),add(sq(Aerr),sq(Perr))));
 let last=-1,active=null,whole=Z,fees=[0n,0n,0n],parents=0,loK=I(100)[0],span=Z;
 function coefficients(i) {
  if(last!==i){const dt=minus(box(ts[i+1]),box(ts[i]));active=rowsOf(nodes,i,dt);active.dt=dt;parents++;last=i;}return active;
 }
 function valueOn(B,mid,dx) {
  let peak=0,level=B;for(let j=1;j<B.length;j++)peak=Math.max(peak,absmax(minus(B[j],B[j-1])));
  while(level.length>1){const next=[];for(let j=1;j<level.length;j++)next.push(plus(level[j-1],times(mid,minus(level[j],level[j-1]))));level=next;}
  return qbox(widen(level[0],up(up((B.length-1)*peak)*dx)));
 }
 function rows(i,tlo,thi) {
  const r=coefficients(i),s=divi(minus(toFloat([tlo,thi]),box(ts[i])),r.dt),mid=box(.5*(s[0]+s[1])),dx=up(Math.max(mid[1]-s[0],s[1]-mid[0]));
  let pv=Z,mean=Z;for(let j=0;j<129;j++){const v=valueOn(r.V[j],mid,dx),p=valueOn(r.P[j],mid,dx);
   if(!j){mean=v;pv=add(pv,sq(p));}else pv=add(pv,scale(add(sq(p),scale(sq(v),9*j*j)),1,2));}
  return [mean,pv];
 }
 let i=0;
 for(let j=0;j<n;j++){
  const X=[rat(BigInt(j),BigInt(n))[0],rat(BigInt(j+1),BigInt(n))[1]],T=add(t0,mul(l,X)),wt=smoothWeight(X),
   z=mul(exp(scale(T,2)),sub(U,us)),u=div(sub(south,z),add(south,z)),w2=div(sub(U,sq(u)),K),k=mul(K,w2),
   p=wt[0],p1=div(wt[1],l),p2=div(wt[2],sq(l)),m=mul(w2,p),mp=mul(w2,add(mul(scale(u,2),p),p1)),
   mpp=mul(w2,add(mul(sub(scale(sq(u),4),scale(k,2)),p),add(mul(scale(u,4),p1),p2))),
   znu=mul(nu,m),ex=exp(scale(znu,2)),wnew=mul(w2,ex),knew=sub(k,mul(nu,mpp));
  loK=min(loK,div(knew,wnew)[0]);fees=fees.map((f,b)=>max(f,abs(b===0?znu:b===1?div(mul(nu,mp),sqrt(wnew)):div(mul(nu,mpp),wnew))));
  while(i+1<847&&fromFloat(ts[i+1])[1]<=T[0])i++;
  let t=T[0],idx=i;
  while(t<T[1]){
   const end=min(T[1],fromFloat(ts[idx+1])[1]);if(end<t)throw Error('ordered radial clock');
   const [v,h]=rows(idx,t,end),H=div(add(div(h,w2),sym(abs(gradErr))),ex),V=add(v,sym(abs(verr))),
    integrand=add(mul(sub(scale(wnew,2),scale(mul(knew,H),3)),m),mul(sub(sub(scale(V,2),G0),scale(H,3,2)),mpp));
   // Every chosen T boundary has a one-dyadic-ulp enclosure. Charge an extra width per split.
   const dt=[max(0n,end-t-4n),end-t+4n];whole=add(whole,mul(dt,integrand));span=add(span,dt);t=end;if(t<T[1])idx++;
  }
 }
 return {stateSha256:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',nodes:848,cosineModes:129,shells:n,
  activeParents:parents,localTime:[-2.5,-.05],scalarMeanDerivative:toFloat(whole),nuMax,logRadiusAndSlopeAndCurvatureFee:fees.map(x=>toFloat([x,x])[1]),
  positiveKLower:toFloat([loK,loK])[0],fullShellWidth:toFloat(span),signedMeanHalfExcursionLower:whole[1]<0n?toFloat(mul(I(nuMax),[-whole[1],-whole[1]]))[0]:0};
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('amplitude-positive-only-mean-column.mjs')){
 const{readFile}=await import('node:fs/promises'),clock=JSON.parse(await readFile(new URL('./2026-12-06-e68bc6c3-amplitude-scalar-witness-R487-848-clock.json',import.meta.url),'utf8'));
 console.log(JSON.stringify(positiveMeanColumn(await readScalarNodes(),clock),null,2));}