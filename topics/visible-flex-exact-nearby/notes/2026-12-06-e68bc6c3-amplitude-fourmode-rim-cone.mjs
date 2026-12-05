/* Directed support of the actual entrance rim of a future bridge, using a steeper direction than the old disk. */
import {readFileSync} from "node:fs";
const name=(s)=>readFileSync(new URL("./2026-12-06-e68bc6c3-amplitude-"+s+".mjs",import.meta.url),"utf8");
const ref=name("fourmode-shoulder"),base=name("exact-annulus");
const arithmetic=base.slice(0,base.indexOf("function field("))+base.slice(base.indexOf("const decimalPi="),base.indexOf("function yaw("));
const original=ref.split("String.raw\x60")[1].split("\x60;")[0];
const parameters=original.slice(0,original.indexOf("let minJ"));
new Function(arithmetic+parameters+String.raw`
const N=4096,dt=div(pi,rat(4*N)),sl=[dec("1"),dec("1.2"),dec("1.4")];
const dx=mul(sub(R,one),sqrt(sub(E,sq(add(a,b))))),x0=sub(I(dec("1.3688")[0],dec("1.36983")[1]),dx);
const Y=I(dec("1.64456")[0],dec("1.64530")[1]),zY=add(neg(f),mul(sub(R,one),sub(a,b))),wpt=sl.map(t=>sub(Y,mul(t,zY)));
let yaw=zero,dr=zero,ey=zero,hi=sl.map(()=>-10n*S);
function box(x,y,z){
 for(let k=0;k<sl.length;k++) hi[k]=mx(hi[k],sub(I(mx(abs(x),abs(y))),mul(sl[k],z))[1]);
}
for(let j=0;j<N;j++){
 const th=hull(mul(dt,rat(j)),mul(dt,rat(j+1))),[s0,c0]=sc(th),ss=mul(rat(4),mul(mul(s0,c0),sub(sq(c0),sq(s0)))),cc=sub(one,mul(rat(8),mul(sq(s0),sq(c0)))),speed=sqrt(sub(one,mul(rat(16),mul(sq(f),sq(ss))))),Z=add(a,mul(b,cc)),U=div(Z,g),V=mul(rat(-4),mul(f,ss)),nz=sqrt(sub(sq(speed),sq(U)));
 const rate=div(sub(one,div(mul(rat(16),mul(f,mul(Z,cc))),sq(speed))),mul(g,nz)); const ny=add(yaw,mul(dt,rate)),[sn,co]=sc(hull(yaw,ny));
 const D=add(A,mul(W,cc)),be=mul(B,ss),dn=sqrt(add(sq(D),sq(be))),cb=div(D,dn),sb=div(be,dn),ell=mul(g,sub(sqrt(sub(add(sq(cb),sq(R)),one)),cb));
 const nx=add(dr,mul(dt,mul(speed,sn))),yy=add(ey,mul(dt,mul(speed,co)));
 const hx=sub(mul(sb,speed),div(mul(cb,mul(U,V)),speed)),normal=div(mul(cb,nz),speed);
 const vx=sub(mul(normal,co),mul(hx,sn)),vy=add(mul(normal,sn),mul(hx,co)),vz=add(mul(cb,U),mul(sb,V));
 const x=add(sub(x0,hull(dr,nx)),mul(ell,vx)),y=add(hull(ey,yy),mul(ell,vy)),z=add(mul(f,cc),mul(ell,vz));box(x,y,z);yaw=ny;dr=nx;ey=yy;
}
const answer=sl.map((t,k)=>div(sub(wpt[k],I(hi[k])),sqrt(add(one,sq(t)))));
let minU=S;
for(let j=0;j<8192;j++){
 const c=hull(rat(j-4096,4096),rat(j+1-4096,4096)),s2=pos(sub(one,sq(c))),D=add(A,mul(W,c)),dn=sqrt(add(sq(D),mul(sq(B),s2))),cb=div(D,dn),l=sub(sqrt(sub(add(sq(cb),sq(R)),one)),cb);
 const U=div(add(a,mul(b,c)),g),Vsb=neg(div(mul(rat(4),mul(f,mul(B,s2))),dn));
 const endU=div(add(mul(add(one,mul(l,cb)),U),mul(l,Vsb)),R);minU=mn(minU,endU[0]);
}
need(answer[0][0]>dec(".28748")[1]&&answer[1][0]>dec(".26370")[1]&&answer[2][0]>dec(".24174")[1]&&minU>dec(".786")[1],"rim gate");
console.log(JSON.stringify({lowerOnly:answer.map(x=>show(I(x[0]))[0]),minU:show(I(minU))[0]}));
`)();

