"use strict";
// Uniform analytic extension on the original R395 fixed metric, all circumference.
// The radial variable is r; the angular label is xi so no complex inverse of u is taken.
function pay(q,waist){
 const z=q(0),o=q(1),R=q(1,500),L=q(1,10),s=R.over(L),Y=q(1,5),U=q(1,100),H=q(1,100000),
   add=(...a)=>a.reduce((t,x)=>t.plus(x),z),mul=(...a)=>a.reduce((t,x)=>t.times(x),o),
   pow=(x,n)=>{let t=o;while(n--)t=t.times(x);return t;},abs=x=>x.n<0n?z.minus(x):x,
   ck=(b,k)=>{if(!b)throw Error(k);},max=(...a)=>a.reduce((x,y)=>x.less(y)?y:x),D=a=>a.slice(1).map((v,i)=>v.times(q(i+1)).over(L));
 const val=(p,t)=>p.reduceRight((x,v)=>x.times(t).plus(abs(v)),z);
 const v=waist(q),emin=o.minus(val(v.E.slice(1),s).times(s)),emax=val(v.E,s),gmin=v.G[0].minus(val(v.G.slice(1),s).times(s)),
   gmax=val(v.G,s),K=val(v.N,s).over(mul(q(4),pow(emin,2),pow(gmin,2))),speed=q(101,100),fr=q(101,100);
 ck(emax.less(pow(speed,2).times(gmin))&&pow(val(D(v.G),s),2).less(mul(q(4),pow(fr,2),emin,gmin)),"true radial coefficients");
 // On |Im xi|<=.2 use cosh(.6)<1.2 and sin/cos of v0 within .01875.
 const alpha=q(1,64),amp=alpha.times(q(6,5)),d=amp.times(q(3)),hh=amp.times(q(1001,1000)),cc=q(1001,1000),w=q(997,1000),kHi=q(1001,1000);
 ck(o.minus(add(pow(hh,2),pow(d,2))).n>0n&&pow(w,2).less(o.minus(add(pow(hh,2),pow(d,2)))),"square root on strip");
 const logw=mul(d,add(mul(cc,hh),mul(q(9),amp))).over(pow(w,2));
 const uabs=add(mul(add(pow(cc,2),q(2).times(pow(d,2))),hh),mul(q(9),cc,amp)),
   up=mul(d,add(mul(cc,add(q(8),q(3).times(pow(hh,2)),q(2).times(pow(d,2)))),mul(q(27),hh,amp))),
   cmin=q(3119,100000).over(v.left).minus(U),cmax=q(313,10000).over(v.left).plus(U),
   b=mul(kHi,uabs).over(mul(v.left,pow(w,3))).plus(U),
   bx=mul(kHi,add(up,mul(q(3),uabs,logw))).over(mul(v.left,pow(w,3))),
   kg=K.plus(pow(b,2)),a=kg.over(cmin),rate=kHi.over(w),q1=mul(q(2),b).over(cmin),q2=kg.over(pow(cmin,2));
 const source=mul(speed,max(add(mul(rate,q1,bx),mul(q(2),fr,b)),add(mul(rate,bx),mul(fr,add(a,cmax))))),
   dcoef=mul(speed,rate,max(o,q1,q2)),AP=mul(source,R).over(U),BP=mul(dcoef,R).over(Y),
   m=max(o,q(8).times(AP),q(4).times(BP)),width=R.over(mul(q(8),m)),inc=mul(U,m,H).over(q(2).times(R));
 ck(H.less(width),"requested noncharacteristic half-band");
 const realK=val(v.N,H.over(L)).over(mul(q(4),pow(emin,2),pow(gmin,2))),
  br=q(404,100).times(q(313,10000)).over(v.left).plus(inc),cr=q(313,10000).over(v.left).plus(inc),cl=q(3119,100000).over(v.left).minus(inc),
  ar=realK.plus(pow(br,2)).over(cl),cur=max(ar.plus(br),cr.plus(br));
 ck(cur.less(q(7,10))&&q(3,100).less(cl),"new real normal envelope");
 return {holomorphic_radial:R.number(),holomorphic_angle:Y.number(),source_normalized:AP.number(),
 derivative_normalized:BP.number(),majorant:m.number(),convergence_radius_lower:width.number(),
 actual_registered_width:H.number(),curvature_bound:cur.number(),angular_curvature_lower:cl.number(),
 radial_K_bound:realK.number(),norm_unknown_increment:inc.number()};
}
function main(){const fs=require("fs"),path=require("path"),h=require("crypto"),read=(f,id)=>{const s=fs.readFileSync(path.join(__dirname,f),"utf8");if(h.createHash("sha256").update(s).digest("hex")!==id)throw Error("wrong source "+f);return s;};
 const s=read("3f95_r262_unequal_grip_preserved_strip.cjs","8308e824f65ebc3bf832f5955208636a70de37f2440aa239c47965c46524e8b5"),
 w=read("3f95_r262_waist_elliptic_planar_annulus.cjs","b83d894f54f8271bdefbd4b44a3bfee33552ecf8bc3b489122ff198d55660437");
 return pay(Function("module","require",s+"\nreturn q;")({},undefined),Function("module","require",w+"\nreturn waist;")({exports:{}},{}));}
module.exports={pay,main};if(require.main===module)console.log(JSON.stringify(main()));
