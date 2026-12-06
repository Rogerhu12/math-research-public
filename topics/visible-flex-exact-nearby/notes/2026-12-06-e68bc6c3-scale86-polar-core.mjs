/* New exact .86-amplitude polar core; reuses only the R433 method, not its old execution. */
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
const base=readFileSync(new URL("./2026-12-06-e68bc6c3-amplitude-exact-annulus.mjs",import.meta.url),"utf8");
if(createHash("sha1").update("blob "+Buffer.byteLength(base)+"\0").update(base).digest("hex")!=="632ac4030ed6600fdee62ded283645cfce44d82d")throw Error("R424 arithmetic source identity");
const arithmetic=base.slice(0,base.indexOf("function field("))+base.slice(base.indexOf("const decimalPi="),base.indexOf("function yaw("));
const sharpArithmetic=arithmetic.replace("(S>>154n)","(abs(mid)<S/100n?4n:(S>>154n))");
const cert=String.raw`
const sq=x=>mul(x,x), half=x=>div(x,rat(2)), intersectUnit=x=>I(mx(0n,x[0]),mn(S,x[1]));
const r0=one,f0=dec(".01892"),b0=dec(".10406"),e0=dec("3.4");
const mid=dec("1.56691139066994837119375329595063815945235115812352605341661911660735239"),tol=rat(1,10n**47n)[1],a0=add(mid,I(-tol,tol));
function period(a){
 const n=4096,[ds,dc]=sc(div(mul(rat(2),pi),rat(n)));let s=zero,c=one,total=zero;
 for(let i=0;i<n;i++){
  const d=add(a,mul(b0,c)),U=mul(rat(16),sq(div(mul(f0,s),r0))),k=sub(one,U);
  const numerator=sub(one,div(mul(rat(16),mul(d,mul(div(f0,r0),c))),k));
  total=add(total,div(numerator,sqrt(sub(mul(e0,k),sq(d)))));
  [s,c]=[add(mul(s,dc),mul(c,ds)),sub(mul(c,dc),mul(s,ds))];
 }
 const err=rat(1,10n**63n)[1];return add(sub(div(total,rat(n)),one),I(-err,err));
}
function field(r,y,ops=op,mode=false){
 const [A,B,M,D,K]=ops,[p,v,H,E]=y,one=K(1),t=M(r,r),F=M(r,M(t,p)),a=M(r,H),d=A(K(3),v),k=A(K(4),v);
 const inv=D(one,E),w=B(M(k,inv),K(16)),w2=M(w,w),Q=M(F,F);
 const G=B(M(w2,B(one,M(K(16),Q))),M(K(16),M(M(M(a,a),inv),B(K(16),inv))));
 const factor=D(M(K(16),M(d,d)),G),g=M(factor,B(M(M(H,inv),M(H,inv)),M(M(t,t),M(M(p,p),w2))));
 const dv=A(M(inv,B(M(v,A(K(8),v)),M(K(16),B(E,one)))),M(K(16),M(t,g)));
 const vx=D(M(d,dv),B(K(0),w));
 const L=B(M(factor,B(inv,M(K(256),Q))),one);
 return mode?[g,vx,L]:[D(M(p,v),r),D(vx,r),D(M(H,L),r),M(K(2),M(r,M(E,g)))];
}
function series(t,y,n){
 const tv=[t],v=y.map(a=>[a]);
 for(let k=0;k<n;k++){let f=field(tv,v,jets(k+1));
  for(let j=0;j<4;j++)v[j].push(div(f[j][k],rat(k+1)));
  tv.push(k===0?one:zero);}
 return v;
}
function advance(rt,t,step,y,n){
 const F=field(t,y),duration=hull(zero,step);
 let box=y.map((z,i)=>{let h=2n*abs(F[i])*abs(step)/S+abs(step)/32n;return add(z,I(-h,h));});
 let success=false;
 for(let j=0;j<8;j++){
  const du=field(rt,box),trial=y.map((z,i)=>add(z,mul(duration,du[i])));
  if(trial.every((v,i)=>box[i][0]<=v[0]&&v[1]<=box[i][1])){success=true;break;}
  box=box.map((b,i)=>{let u=trial[i],h=(u[1]-u[0])/10n;return hull(b,add(u,I(-h,h)));});
 }
 need(success,"Picard");const lo=series(t,y,n-1),hi=series(rt,box,n);
 return [lo.map((v,i)=>{let z=hi[i][n];for(let j=n-1;j>=0;j--)z=add(v[j],mul(step,z));return z;}),box];
}
function geo(r,y){
 let [p,v,H,E]=y, [g,V,L]=field(r,y,op,true),A=mul(r,H),F=mul(mul(r,sq(r)),p),k=add(rat(4),v),d=add(rat(3),v),b=mul(F,k),B=div(mul(F,add(mul(k,d),V)),r);
 const ap=mul(H,add(one,L)),gamma=mul(r,g),K=div(g,E);
 let bound=0n,minNorm=S,minYaw=S,minC=100n*S,shapeMax=0n,hessMin=100n*S;
 const n=32;
 for(let j=0;j<n;j++){
  const c=hull(rat(2*j-n,n),rat(2*(j+1)-n,n)),s2=intersectUnit(sub(one,sq(c))),sn=I(0n,isqrt(s2[1]*S)+1n),dZ=add(A,mul(b,c));
  const nz=sqrt(sub(sub(one,div(sq(dZ),E)),mul(rat(16),mul(sq(F),s2))));
  const IIr=div(sub(add(ap,mul(B,c)),mul(gamma,dZ)),E);
  const IIa=div(sub(div(dZ,E),mul(rat(16),mul(F,c))),r);
  const mix=div(mul(rat(4),mul(mul(div(F,r),d),sn)),sqrt(E));
  const row=add(I(mx(abs(IIr),abs(IIa))),I(abs(mix)));
  const cost=div(row,sq(nz)),shape=div(row,nz),hess=div(mul(K,sq(nz)),row);
  shapeMax=mx(shapeMax,shape[1]);hessMin=mn(hessMin,hess[0]);
  const yaw=sub(one,div(mul(rat(16),mul(mul(dZ,F),c)),sub(one,mul(rat(16),mul(sq(F),s2)))));
  bound=mx(bound,cost[1]);minNorm=mn(minNorm,nz[0]);minYaw=mn(minYaw,yaw[0]);minC=mn(minC,IIa[0]);
 }
 return [bound,minNorm,minYaw,minC,K[0],shapeMax,hessMin,K[1]];
}
const signs=[period(I(a0[0])),period(I(a0[1]))];need(signs[0][1]<0n&&signs[1][0]>0n,"period signs");
let y=[div(f0,sq(sq(r0))),sub(div(mul(r0,b0),f0),rat(4)),div(a0,r0),e0];
let peak=0n,minNorm=S,minYaw=S,minC=100n*S,minK=100n*S,peakShape=0n,minHess=100n*S,maxK=0n;
let sums=[zero,zero,zero],stages=[];
for(const [start,end,count,ord] of [[100,85,180,15],[85,70,160,15],[70,55,180,15],[55,35,230,15],[35,20,180,15],[20,10,160,15],[10,5,120,15],[5,2,170,15],[2,1,120,15]]){
 const time=i=>rat(count*start+i*(end-start),100*count),step=rat(end-start,100*count);
 for(let j=0;j<count;j++){
  const rt=hull(time(j),time(j+1));let box;[y,box]=advance(rt,time(j),step,y,ord);
  const [k,n,w,C,K,shape,hess,Kupper]=geo(rt,box);peak=mx(peak,k);minNorm=mn(minNorm,n);minYaw=mn(minYaw,w);minC=mn(minC,C);minK=mn(minK,K);peakShape=mx(peakShape,shape);minHess=mn(minHess,hess);maxK=mx(maxK,Kupper);
  const [p,v,H,E]=box,a=mul(rt,H),b=mul(mul(rt,mul(sq(rt),p)),add(rat(4),v));
  const vals=[a,sqrt(sub(E,sq(add(a,b)))),sqrt(sub(E,sq(sub(a,b))))];
  sums=sums.map((x,i)=>add(x,mul(neg(step),vals[i])));
 }
 stages.push([end,...y.map(show)]);console.error("stage",end,"section",show(I(peak))[0],"widths", y.map(z=>Number(z[1]-z[0])/Number(S)));
}
console.log(JSON.stringify({signs:signs.map(show),stages,compact:[peak,minNorm,minYaw,minC,minK,peakShape,minHess,maxK].map(z=>show(I(z))[0]),integrals:sums.map(show),dyadic:{bits:224,period:signs.map(v=>v.map(String)),compact:[peak,minNorm,minYaw,minC,minK,peakShape,minHess,maxK].map(String),tail:y.map(v=>v.map(String)),integrals:sums.map(v=>v.map(String))}}));
need(peak<dec("5.44")[0]&&minNorm>dec(".409")[1]&&minYaw>dec(".49")[1]&&minC>dec(".18")[1]&&minK>dec(".465")[1]&&peakShape<dec("2.5")[0]&&minHess>0n&&maxK<rat(3)[0],"compact section "+[peak,minNorm,minYaw,minC,minK].map(z=>show(I(z))[0]));
need(y[0][0]>dec(".0118")[1]&&y[0][1]<dec(".0121")[0]&&abs(y[1])<dec(".000063")[0]&&y[2][0]>dec(".9856")[1]&&y[2][1]<dec(".9861")[0]&&y[3][0]>one[1]&&y[3][1]<dec("1.00011")[0],"tail entry");

`;
new Function(sharpArithmetic+cert)();

