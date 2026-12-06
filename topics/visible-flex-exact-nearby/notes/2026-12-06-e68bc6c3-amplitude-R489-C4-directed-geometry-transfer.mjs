/** Full-clock geometry comparison, fixed-point arithmetic with 128 fractional bits. */
import {readFileSync} from 'node:fs';
import {pairedFieldPrimitives,packBalancedTrial} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {scalarParts,decodeScalarNodes} from './2026-12-06-e68bc6c3-R487-46-scalar-nodes.mjs';
import {supportMetricLadder} from './2026-12-06-e68bc6c3-amplitude-scalar-witness-global-metric-enclosures.mjs';
const {ONE,I,qr,as,hex,fd,cd,add,sub,mul,div,sq,absTop,zero,one,min,max,scalar,originals,restrict,split,upper}=pairedFieldPrimitives();
const up=(x,d=ONE)=>cd(x,d),mag=x=>absTop(x),prod=(x,y)=>up(x*y),point=x=>[x,x];
const prefix='2026-12-06-e68bc6c3-',read=n=>JSON.parse(readFileSync(new URL('./'+n,import.meta.url),'utf8'));
const sqrtFloor=n=>{if(n<0n)throw Error('negative square root');if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}};
function oldData(){
 const parts=scalarParts.map(read),scale=[1e14,1e13,1e12];
 for(const p of parts)if(p.scale!==scale[['v','vt','vtt'].indexOf(p.quantity)])throw Error('unknown scale');
 const old=decodeScalarNodes(parts);return {old,scale};
}
// For each n, the disk automorphism is an inner function. The compressed
// multiplication by (z+a)/(1+a z) has ell2 norm at most one. Rounding the
// coefficient identity adds residual <2 units/entry, amplified by <=1/(1-a).
function projection(a,M){
 const rows=[[ONE,...Array(M).fill(0n)]],A=a[0];if(A!==a[1]||A<0n||A>=ONE/2n)throw Error('warp identity');
 for(let n=1;n<=128;n++){const c=[],b=rows.at(-1);for(let j=0;j<=M;j++)c.push(fd(A*(b[j]-(j?c[j-1]:0n)),ONE)+(j?b[j-1]:0n));rows.push(c);}
 const fee=4n*BigInt(Math.ceil(Math.sqrt(M+1)))*128n;return {rows,fee};
}
function convertNode(raw,scales,M,pr){
 const out=[],rawL=[];
 for(let k=0;k<3;k++){const num=Array(M+1).fill(0n);let norm=0n;
  for(let n=0;n<raw.length;n++){const z=raw[n][k],candidate=Math.round(z*scales[k]);
   if(!Number.isSafeInteger(candidate)||Math.abs(candidate)>=2**50||candidate/scales[k]!==z)throw Error('cannot recover archive integer uniquely');
   if(!candidate)continue;const c=BigInt(candidate);norm+=c<0n?-c:c;for(let j=0;j<=M;j++)num[j]+=c*pr.rows[n][j];}
  const S=BigInt(scales[k]),f=norm*pr.fee;out.push(num.map(x=>[fd(x-f,S),cd(x+f,S)]));rawL.push(qr(norm,S)[1]);
 }return {out,rawL};
}
function oldCurves(a,b,h,M){
 const d=div(h,I(5)),e=div(sq(h),I(20)),g=div(I(20),sq(h));
 const qbez=new Array(M+1);let r0=null,rmode=0n;
 for(let j=0;j<=M;j++){const v=a.out[0][j],w=b.out[0][j],p=mul(a.out[1][j],d),P=mul(b.out[1][j],d),q=mul(a.out[2][j],e),Q=mul(b.out[2][j],e);
  const V=[v,add(v,p),add(add(v,scalar(p,2)),q),add(sub(w,scalar(P,2)),Q),sub(w,P),w];
  const c=[a.out[2][j],mul(g,add(sub(V[3],scalar(V[2],2)),V[1])),mul(g,add(sub(V[4],scalar(V[3],2)),V[2])),b.out[2][j]];
  function elevate(x){const n=x.length;return [x[0],...Array.from({length:n-1},(_,i)=>div(add(scalar(x[i],i+1),scalar(x[i+1],n-i-1)),I(n))),x.at(-1)];}
  qbez[j]=elevate(elevate(c));if(j===0)r0=min(...V.map(x=>x[0]));else rmode+=max(...V.map(mag));
 }
 // The omitted physical-to-Mobius tail uses the original quintic's
 // angular l1 norms before transformation, including time differentiation.
 const Vmax=max(a.rawL[0],b.rawL[0])+prod(2n*d[1],max(a.rawL[1],b.rawL[1]))+prod(e[1],max(a.rawL[2],b.rawL[2]));
 const Pmax=cd(10n*Vmax*ONE,h[0]),Qmax=cd(80n*Vmax*ONE*ONE,h[0]*h[0]);
 return {q:qbez,Vmin:r0-rmode,rawNorm:[Vmax,Pmax,Qmax]};
}
function restrictMatrix(t0,t1,l,r){
 if(l===t0&&r===t1)return null;
 const den=t1-t0,a=qr(r-t0,den),b=qr(l-t0,r-t0);
 return Array.from({length:6},(_,k)=>{let c=Array.from({length:6},(_,j)=>k===j?one:zero);if(r!==t1)c=split(c,a)[0];if(l!==t0)c=split(c,b)[1];return c;});
}
function bubbleBound(packet){
 const e=packet.e,T=packet.times.at(-1),p=Array.from({length:e},(_,j)=>as(packet.start[e+j])),v=Array.from({length:e},(_,j)=>as(packet.start[j]));
 for(let i=0;i+1<packet.times.length;i++){const q=originals(packet,i),h=sub(as(packet.times[i+1]),as(packet.times[i])),h6=div(h,I(6)),h7=div(h,I(7));
  for(let j=0;j<e;j++){v[j]=add(v[j],mul(h7,p[j]));for(let k=0;k<6;k++){p[j]=add(p[j],mul(h6,q[j][k]));v[j]=add(v[j],mul(h7,p[j]));}}}
 const L=as(5.05),R=as(6),ell=sub(R,L),ret=[0n,0n,0n];for(let j=0;j<e;j++){
  const dp=sub(p[j],as(packet.end[e+j])),dv=sub(v[j],as(packet.end[j])),
  ca=div(scalar(dp,-140),ell),cb=div(scalar(sub(dv,mul(sub(as(T),div(add(L,R),I(2))),dp)),2520),sq(ell)),
  a=max(mag(ca),mag(as(packet.balance.accelerationA[j]))),b=max(mag(cb),mag(as(packet.balance.accelerationB[j]))),z=cd(a+b,64n),n=BigInt(j);
  for(let k=0;k<3;k++)ret[k]+=n**BigInt(k)*z;
 }return ret;
}
function projectedTail(a,M){
 const radius=qr(3n,2n),C=div(sub(radius,a),sub(one,mul(a,radius)));
 const pow=(x,n)=>{let p=one;while(n){if(n%2)p=mul(p,x);n=Math.floor(n/2);if(n)x=sq(x);}return p;};
 // Avoid fixed-point underflow: divide the two positive high powers at once.
 const numerator=pow(C,128),denominator=pow(radius,M+1),t=cd(numerator[1]*ONE,denominator[0]),r=qr(2n,3n),b=div(one,sub(one,r)),N=I(M+1);
 const s1=add(mul(N,b),mul(r,sq(b))),s2=add(add(mul(sq(N),b),scalar(mul(mul(N,r),sq(b)),2)),mul(mul(r,add(one,r)),mul(b,sq(b))));
 return [b,s1,s2].map(x=>prod(t,x[1]));
}
export function certifyR489Transfer(runtime,metricData,{modes=448}={}){
 const state=runtime.state,packet=packBalancedTrial(runtime),wint=supportMetricLadder(metricData),old=oldData(),pr=projection(as(state.warp),modes),M=modes;
 const S=as(4.631767316312726)[0],ta=read(prefix+'amplitude-scalar-witness-R487-848-clock.json').nodes.map(k=>hex(k)[0]+S),tb=packet.times.map(t=>as(t)[0]);
 if(ta.length!==848||tb[0]!==ta[0]||tb.at(-1)!==ta.at(-1))throw Error('cut endpoints differ');
 const L=as(5.05)[0],R=as(6)[0],ts=[...new Set([...ta,...tb,L,R])].sort((a,b)=>a<b?-1:a>b?1:0),T=ts.at(-1);
 let ol=convertNode(old.old[0],old.scale,M,pr),or,oc,ia=-1,ib=-1,nc;
 const e=packet.e,z6=Array(6).fill(zero),p=Array.from({length:M+1},(_,j)=>sub(j<e?as(packet.start[e+j]):zero,ol.out[1][j])),v=Array.from({length:M+1},(_,j)=>sub(j<e?as(packet.start[j]):zero,ol.out[0][j]));
 const maxes={},where={},keep=(n,x,c)=>{if(maxes[n]===undefined||x>maxes[n]){maxes[n]=x;where[n]=c;}};
 const tail=projectedTail(as(state.warp),M),acc=bubbleBound(packet),J=I('7.527')[1],Jy=I('3.166')[1],
 eta=mag(as(packet.eta)),lambda=mag(as(packet.lambdaMetric)),logBudget=prod(I('1.234')[1],eta)+lambda,
 du=prod(I('13.261')[1],eta)+prod(I('12')[1],lambda),wRatio=ONE+2n*logBudget,metricH=prod(I(17)[1],5n*logBudget);
 if(eta>I('.00001')[1]||lambda>I('.000103')[1]||M<400||M>600||as(state.warp)[0]!==as(.43)[0])throw Error('outside certified metric');
 const floorFloat=x=>Number(x)/2**128-2e-14,ceilFloat=x=>Number(x)/2**128+2e-14;
 for(let n=0;n+1<ts.length;n++){
  const l=ts[n],r=ts[n+1],h=point(r-l),h6=div(h,I(6)),h7=div(h,I(7));
  if(ia<0||l===ta[ia+1]){if(ia>=0)ol=or;ia++;or=convertNode(old.old[ia+1],old.scale,M,pr);oc=oldCurves(ol,or,point(ta[ia+1]-ta[ia]),M);}
  if(ib<0||l===tb[ib+1])nc=originals(packet,++ib);
  const ma=restrictMatrix(ta[ia],ta[ia+1],l,r),mb=restrictMatrix(tb[ib],tb[ib+1],l,r),tot=[0n,0n,0n,0n,0n,0n];
  for(let j=0;j<=M;j++){const qa=restrict(oc.q[j],ma),qb=j<e?restrict(nc[j],mb):z6;
   let P=p[j],V=v[j],Q=0n,VP=mag(V),PP=mag(P);V=add(V,mul(h7,P));VP=max(VP,mag(V));
   for(let k=0;k<6;k++){const dq=sub(qb[k],qa[k]);Q=max(Q,mag(dq));P=add(P,mul(h6,dq));PP=max(PP,mag(P));V=add(V,mul(h7,P));VP=max(VP,mag(V));}
   p[j]=P;v[j]=V;const m=BigInt(j);tot[0]+=VP;tot[1]+=m*VP;tot[2]+=m*m*VP;tot[3]+=PP;tot[4]+=m*PP;tot[5]+=Q;
  }
  for(let k=0;k<3;k++){tot[k]+=prod(tail[k],oc.rawNorm[0]);if(k<2)tot[3+k]+=prod(tail[k],oc.rawNorm[1]);if(!k)tot[5]+=prod(tail[0],oc.rawNorm[2]);}
  if(r>L){const hpos=r-L,duration=min(hpos,R-L);for(let k=0;k<3;k++){const pc=prod(acc[k],duration),vc=prod(pc,hpos);
   tot[k]+=vc;if(k<2)tot[3+k]+=pc;if(!k&&l<R)tot[5]+=acc[0];}}
  const deltaV=tot[0],A=prod(J,tot[1]),AA=prod(prod(J,J),tot[2])+prod(prod(J,Jy),tot[1]),PA=prod(J,tot[4]),oldV=oc.Vmin-prod(tail[0],oc.rawNorm[0]);
  const rOld=sqrtFloor(2n*oldV*ONE),rNew=sqrtFloor(2n*(oldV-deltaV)*ONE),rDelta=cd(2n*deltaV*ONE,rOld+rNew);
  const t0=floorFloat(l-S),t1=ceilFloat(r-S),W=wint(t0,t1),U=wint.u(t0,t1),
  inv=div(point(wRatio),as(W[0]))[1],inv2=prod(inv,inv),u=max(mag(as(U[0])),mag(as(U[1])))+du;
  const vp=prod(tot[3],inv),va=prod(A,inv);
  const rt=cd((vp+prod(wRatio,rDelta))*ONE,rNew),ra=cd((va+prod(wRatio,rDelta))*ONE,rNew);
  keep('deltaV',deltaV,n);keep('deltaPOverW',vp,n);keep('deltaVaOverW',va,n);
  keep('deltaR',rDelta,n);keep('deltaRtOverW',rt,n);keep('deltaRaOverW',ra,n);
  const dss=prod(tot[5]+prod(u,tot[3]),inv2),dst=prod(PA+prod(u,A),inv2),dtt=prod(AA+prod(u,tot[3]),inv2);
  // The connection difference has eigenvalues +/- |du| |grad_0 v| w_*/w^2.
  // Reference support gives |grad_0 v|<=bar r<2.104 and |Hess_0 v|<17.
  const cost=metricH+prod(prod(du,I('2.104')[1]),prod(inv,wRatio)),hess=max(dss,dtt)+dst+cost;
  keep('hessian',hess,n);
 }
 return {meshIntervals:ts.length-1,originalIntervals:ta.length-1,newIntervals:tb.length-1,modes,
  bounds:Object.fromEntries(Object.entries(maxes).map(([n,x])=>[n,upper(x)])),where,
  amplitudeLogBound:upper(logBudget),amplitudeSlopeBound:upper(du),basisTail:tail.map(upper),
  absoluteCorrectionAccelerationYMoments:acc.map(upper),eta:packet.eta,lambdaMetric:packet.lambdaMetric};
}
