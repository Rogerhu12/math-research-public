/* Integer angular certificate. The seed bracket is the radial certificate's period bracket. */
import {readFileSync} from "node:fs";
const base=readFileSync(new URL("./2026-12-06-e68bc6c3-amplitude-exact-annulus.mjs",import.meta.url),"utf8");
const arithmetic=base.slice(0,base.indexOf("function field("))+base.slice(base.indexOf("const decimalPi="),base.indexOf("function yaw("));
const cert=String.raw`
const sq=x=>mul(x,x),pos=x=>I(mx(0n,x[0]),mn(S,x[1]));
const E=dec("3.4"),g=sqrt(E),f=dec(".022"),b=dec(".121"),R=dec("1.55");
const mid=dec("1.573517928122735054622103629335035769640541295276263230090942645"),tol=rat(1,10n**47n)[1],a=add(mid,I(-tol,tol));
const A=div(a,E),W=sub(div(b,E),mul(rat(16),f)),B=div(mul(rat(4),sub(b,f)),g);
let minJ=S,minCb=S,minNz=S,maxSec=0n,heights=null,support=null;
for(let i=0;i<8192;i++){
 const c=hull(rat(i-4096,4096),rat(i+1-4096,4096)),s2=pos(sub(one,sq(c))),D=add(A,mul(W,c)),den=add(sq(D),mul(sq(B),s2)),cb=div(D,sqrt(den));
 const psi=add(div(one,g),div(mul(rat(4),mul(B,add(mul(A,c),W))),den));
 const ell=mul(g,sub(sqrt(sub(add(sq(cb),sq(R)),one)),cb)),J=add(cb,mul(ell,psi));
 const ur=div(add(a,mul(b,c)),g),nz=sqrt(sub(sub(one,sq(ur)),mul(rat(16),mul(sq(f),s2))));
 const sec=div(D,mul(sq(nz),sq(cb))),outer=div(mul(sec,cb),J);
 const zd=add(mul(f,c),mul(ell,sub(mul(ur,cb),div(mul(rat(4),mul(f,mul(B,s2))),sqrt(den)))));
 heights=heights?hull(heights,zd):zd;
 maxSec=mx(maxSec,mx(sec[1],outer[1]));minJ=mn(minJ,J[0]);minCb=mn(minCb,cb[0]);minNz=mn(minNz,nz[0]);
}
need(minJ>dec(".337")[1]&&minCb>dec(".842")[1]&&minNz>dec(".393")[1]&&maxSec<dec("5.87")[0],"shoulder J,n,section "+[minJ,minCb,minNz,maxSec].map(x=>show(I(x))[0]));
const N=3200,dt=div(pi,rat(4*N)),unit=div(one,sqrt(rat(2)));let yaw=zero,Ix=zero,Iy=zero;
for(let j=0;j<N;j++){
 const th=hull(mul(dt,rat(j)),mul(dt,rat(j+1))),[s,c]=sc(th),cs=sub(one,mul(rat(8),mul(sq(s),sq(c)))),ss=pos(sub(one,sq(cs))),Z=add(a,mul(b,cs)),fac=sub(one,mul(rat(16),mul(sq(f),ss)));
 const rate=div(sub(one,div(mul(rat(16),mul(f,mul(Z,cs))),fac)),sqrt(sub(mul(E,fac),sq(Z))));
 const next=add(yaw,mul(dt,rate)),[sn,co]=sc(hull(yaw,next)),speed=sqrt(fac);
 Ix=add(Ix,mul(dt,mul(speed,sn)));Iy=add(Iy,mul(dt,mul(speed,co)));yaw=next;
}
const y0=div(Iy,unit),x0=add(mul(y0,unit),Ix),x=add(x0,mul(sub(R,one),sqrt(sub(E,sq(add(a,b)))))),y=add(y0,mul(sub(R,one),sqrt(sub(E,sq(sub(a,b))))));
const gap=sub(y,x);
need(gap[0]>dec(".274")[1]&&x[1]<dec("1.371")[0]&&y[0]>dec("1.644")[1],"support "+[x,y,gap].map(show));
const slopes=[dec(".30"),dec(".40")], dz=mul(rat(2),add(f,mul(sub(R,one),b))),cot=div(sqrt(sub(E,sq(add(a,b)))),add(a,b));
const inclined=slopes.map(t=>div(add(gap,mul(t,dz)),sqrt(add(one,sq(t)))));
need(cot[0]>dec(".429")[1]&&inclined[0][0]>dec(".31405")[1]&&inclined[1][0]>dec(".32087")[1],"inclined terminal supports");
console.log(JSON.stringify({cot:show(cot),inclined:inclined.map(show),cut:[x0,y0].map(show),rim:[x,y].map(show),gap:show(gap),hRelative:show(heights),J:show(I(minJ))[0],cosBeta:show(I(minCb))[0],Nz:show(I(minNz))[0],section:show(I(maxSec))[0]}));
`;
new Function(arithmetic+cert)();
