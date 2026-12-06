import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {ONE,I,as,fd,cd,zero,one,two,add,sub,mul,div,sq,neg,max,absTop,upper}=pairedFieldPrimitives();
const pt=n=>[n,n],sym=n=>[-n,n],sum=a=>a.reduce(add,zero),iNum=(x)=>typeof x==='bigint'?pt(x):as(x);
function bound(x){if(Array.isArray(x))return[iNum(x[0])[0],iNum(x[1])[1]];return iNum(x);}
function sqrtInteger(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const normUpper=x=>upper(sqrtInteger(max(0n,x[1])*ONE)+1n),report=x=>({loQ128:String(x[0]),hiQ128:String(x[1]),absoluteUpper:upper(absTop(x))});
/* A normalized moment is <f cos(3j theta)>, including the factor 1/2
 * for a nonconstant material cosine coefficient. l[k][j], h[k][j]
 * enclose symmetric-cell power coefficients, error[j] is a value error. */
export function makeSignedForcingObserver(endTime,maximumMode=7,options={}){
 if(!Number.isFinite(endTime)||endTime<=0||!Number.isInteger(maximumMode)||maximumMode<0)throw Error('invalid signed forcing range');
 const left=new Map(),right=new Map(),T=as(endTime),m=maximumMode+1,bits=options.fractionBits??128;let leaves=0;
 if(!Number.isInteger(bits)||bits<0||bits>4096)throw Error('invalid fixed polynomial input scale');
 function input(x){if(typeof x!=='bigint')return as(x);if(bits<=128)return pt(x<<BigInt(128-bits));const den=1n<<BigInt(bits-128);return [fd(x,den),cd(x,den)];}
 function errorBox(x){return Array.isArray(x)?[input(x[0])[0],input(x[1])[1]]:input(x);}
 function summarize(l,r,polys){
  if(!Number.isFinite(l)||!Number.isFinite(r)||l<0||r>endTime||!(r>l)||!polys.l.length||polys.l.length!==polys.h.length)throw Error('invalid time leaf');
  const h=sub(as(r),as(l)),H=div(h,two),mid=div(add(as(l),as(r)),two),degree=polys.l.length-1,
   avg=Array.from({length:2*degree+3},(_,j)=>j%2?zero:div(one,I(j+1))),
   vals=Array.from({length:m},(_,j)=>{
    const c=polys.l.map((row,k)=>[input(row[j])[0],input(polys.h[k][j])[1]]),e=pt(absTop(errorBox(polys.error[j])));
    if(c.some(z=>z[0]>z[1]))throw Error('invalid signed forcing coefficient');
    const P=[zero];for(let k=0;k<c.length;k++){const p=div(mul(H,c[k]),I(k+1));P.push(p);P[0]=k%2?sub(P[0],p):add(P[0],p);}
    const integral=add(mul(h,sum(c.map((v,k)=>mul(v,avg[k])))),sym(mul(h,e)[1])),
     v0=sum(P.map((v,k)=>mul(v,avg[k]))),v1=sum(P.map((v,k)=>mul(v,avg[k+1]))),er=div(mul(sq(h),e),two),
     first=add(mul(h,v0),sym(er[1])),weighted=add(mul(h,add(mul(mid,v0),mul(H,v1))),sym(mul(pt(absTop(as(r))),er)[1]));
    let second=zero;for(let a=0;a<P.length;a++)for(let b=0;b<=a;b++){
     if((a+b)%2)continue;const prod=a===b?sq(P[a]):mul(two,mul(P[a],P[b]));second=add(second,mul(prod,avg[a+b]));}
    const maxP=pt(P.reduce((v,z)=>v+absTop(z),0n)),er2=add(mul(sq(h),mul(e,maxP)),div(mul(mul(sq(h),h),sq(e)),I(3))),ss=add(mul(h,second),sym(er2[1]));
    return {i:integral,p:first,tp:weighted,pp:[max(0n,ss[0]),ss[1]]};
   });
  return {l,r,vals};
 }
 function merge(a,b){
  if(a.r!==b.l)throw Error('nonconsecutive signed-source panels');const h=sub(as(b.r),as(b.l)),moment=mul(h,div(add(as(b.l),as(b.r)),two));
  return {l:a.l,r:b.r,vals:a.vals.map((x,j)=>{const y=b.vals[j],p2=add(add(x.pp,y.pp),add(mul(mul(two,x.i),y.p),mul(h,sq(x.i))));
   return {i:add(x.i,y.i),p:add(add(x.p,y.p),mul(x.i,h)),tp:add(add(x.tp,y.tp),mul(x.i,moment)),pp:[max(0n,p2[0]),p2[1]]};})};
 }
 function addLeaf(l,r,polys){let s=summarize(l,r,polys);if(left.has(l)||right.has(r))throw Error('overlapping or duplicate signed time cell');
  const a=right.get(l),b=left.get(r);if(a){left.delete(a.l);right.delete(a.r);s=merge(a,s);}if(b){left.delete(b.l);right.delete(b.r);s=merge(s,b);}
  left.set(s.l,s);right.set(s.r,s);leaves++;
 }
 function finish(cuts={}){
  const body=left.get(0);if(left.size!==1||right.size!==1||body?.r!==endTime)throw Error('incomplete signed radial source traversal');
  let total=zero;const rows=body.vals.map((u,j)=>{const bs=bound(cuts.south?.[j]??0),bn=bound(cuts.north?.[j]??0),m0=div(u.i,T),M=div(add(u.i,add(bs,bn)),T),
   pnorm=sub(add(u.pp,div(mul(T,sq(u.i)),I(3))),mul(mul(two,m0),u.tp)),pT=sub(div(u.tp,T),div(mul(T,u.i),I(3))),p0=sub(sub(u.p,div(mul(T,u.i),two)),pT),
   polar2=div(mul(T,sub(add(sq(bs),sq(bn)),mul(bs,bn))),I(3)),combined=add(add(pnorm,polar2),mul(two,sub(mul(bs,p0),mul(bn,pT)))),
   c=div(one,I(j?2:1)),s=div(add(div(mul(T,sq(M)),I(1+9*j*j)),[max(0n,combined[0]),combined[1]]),c);
   if(combined[1]<0n||pnorm[1]<0n)throw Error('inconsistent signed antiderivative energy');total=add(total,s);
   return {j,integral:report(u.i),centeredPrimitiveL2Upper:normUpper(pnorm),primitiveTimesOneMinusTOverEnd:report(p0),primitiveTimesTOverEnd:report(pT),south:report(bs),north:report(bn),withPolarPrimitiveL2Upper:normUpper(combined),modeWeakUpper:normUpper(s)};});
  return {maximumPhysicalMode:3*maximumMode,maximumMode,leaves,endTime,normalizedMaterialAngle:true,completeLowWeakDualUpper:normUpper(total),rows};
 }
 return {add:addLeaf,finish};
}
