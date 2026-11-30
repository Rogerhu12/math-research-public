'use strict';
// Rational bounds for the complete frozen 69d non-reflected transverse position.
const assert=require('assert');
const prev=require('./3f95_short_unequal_nonreflected_bounds.cjs')();
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){const k=a%b;a=b;b=k;}return a||1n;}
class Q{
 constructor(a,b=1n){a=BigInt(a);b=BigInt(b);if(!b)throw Error('zero');const c=gcd(a,b)*(b<0n?-1n:1n);this.n=a/c;this.d=b/c;}
 add(y){return new Q(this.n*y.d+y.n*this.d,this.d*y.d);}
 sub(y){return new Q(this.n*y.d-y.n*this.d,this.d*y.d);}
 mul(y){return new Q(this.n*y.n,this.d*y.d);}
 div(y){return new Q(this.n*y.d,this.d*y.n);}
 pow(k){return new Q(this.n**BigInt(k),this.d**BigInt(k));}
 gt(y){return this.n*y.d>this.d*y.n;}
 show(){return Number(this.n*1000000000000000n/this.d)*1e-15;}
}
const q=(a,b=1)=>new Q(a,b),old=k=>new Q(prev[k][0],prev[k][1]),O=q(1);
function run(){
 const theta=q(406,10000),w=q(97,10000),r=q(673,1000),pad=q(8,10000),av=q(2),pv=q(9387,1000);
 const h=q(1,4000),wide=q(1,800),rise=q(476,1000),ease=q(15,1000),k=O.div(rise.mul(O.sub(ease)));
 const slope=k.div(w),ap=q(5387,1000),app=q(169),appp=q(13761);
 const s2=O.add(r.pow(2)).div(q(4)),m=old('m2'),qm=old('q0'),ym=old('shape_beta_hi');
 const q2=m,s4=O.add(r.pow(4)).div(q(4)),m4=m,q4=m;
 const cosh=q(1004,1000);
 const zmax=av.mul(theta.add(pad));
 // (2j)! >= 2^j, hence cosh z <= 1/(1-z^2/2).
 assert(cosh.gt(O.div(O.sub(zmax.pow(2).div(q(2))))));
 const dl=qm.sub(av.pow(2).mul(theta.pow(2)).mul(s2).mul(q2).mul(cosh).div(q(2)));
 const n0=theta.pow(2).mul(s2).mul(m).div(q(2));
 const bh=n0.mul(cosh).div(dl),B=av.pow(2).mul(bh),lambda=O.add(B);
 const b1=theta.pow(2).mul(cosh).mul(s2).mul(m.add(B.mul(q2))).div(dl);
 const tau=q(4).mul(w).mul(lambda).mul(cosh.pow(2)).mul(b1.add(lambda.mul(theta.pow(2))).add(theta.pow(2).mul(av.pow(2).mul(b1).add(lambda))));
 const eta=pv.mul(tau);
 const spread=av.pow(2).mul(theta.pow(4)).mul(cosh).mul(s4).div(q(24)).mul(m4.div(dl).add(n0.mul(av.pow(2)).mul(q4).div(dl.pow(2))));
 const z2=av.pow(2).mul(q(2).add(B).mul(bh).add(q(2).mul(eta.pow(2))));
 assert(O.gt(z2));
 const lm=z2.div(q(2).sub(z2));  // 1+Re sqrt(1+u)>=2-|u|
 const LD=q(4).mul(lambda).mul(spread).add(q(2).mul(eta.pow(2))).div(q(2).sub(lm).sub(B));
 const u0=q(96,97),u1=q(19965,20000),dh=q(2).mul(k).mul(h).mul(q(32,35));
 const span=u1.add(wide).sub(u0.sub(h)).div(q(4)),pm=k.mul(O.sub(u0.sub(h))),vm=pm.add(dh);
 const jm=s2.mul(m).sub(span.mul(dh).mul(q(2).mul(pm).add(dh)));
 const f0=LD.mul(cosh).add(O.add(lm).mul(theta.pow(2)).mul(cosh).mul(span).mul(vm).mul(dh));
 const fp=pad.mul(O.add(lm)).mul(cosh).add(theta.mul(lm.mul(cosh).add(zmax.pow(2).mul(cosh).div(q(6)))));
 const rouche=pad.mul(theta.mul(jm).sub(fp));
 assert(rouche.gt(f0));
 const cfirst=f=>f.mul(ap.add(app.div(q(4))));
 const csecond=f=>f.mul(q(2).mul(ap.pow(2)).add(ap.mul(app).div(q(2))).add(app.pow(2).div(q(8))).add(app).add(appp.div(q(4))));
 const alx=ap.mul(ym).add(cfirst(pad)),alxx=app.mul(ym).add(q(2).mul(ap).mul(cfirst(pad))).add(csecond(pad));
 const realLm=old('bhi').add(old('eta').pow(2));
 const realLmax=O.add(realLm),floor=old('lFloor'),wr=old('eta');
 const Lx=q(2).mul(wr).mul(old('wx')).add(O.add(old('bhi')).mul(old('b1')).mul(ap)).div(floor);
 const Lxx=csecond(lm);
 const Xx=O.add(cfirst(pv.mul(q(4)).mul(w).mul(av).mul(tau)));
 const Xxx=csecond(pv.mul(q(4)).mul(w).mul(av).mul(tau));
 // On the return bump p' is the cubic eased speed. The other bump is within exact linear p.
 const z=O.sub(u1.sub(wide)).div(rise.mul(ease));
 const recover=z.pow(2).mul(q(3).sub(q(2).mul(z))).add(q(2).mul(h).div(wide));
 assert(O.gt(recover));
 // Every partial signed primitive is within a chord of the four cumulative complex endpoints.
 const maxPrefix=q(953,1000);
 assert(maxPrefix.pow(2).gt(q(2).mul(r.pow(2)))&&maxPrefix.pow(2).gt(q(2).mul(O.sub(r).pow(2)))&&maxPrefix.pow(2).gt(r.pow(2).add(O.sub(r).pow(2))));
 const vp=w.mul(q(524,1000)).mul(maxPrefix).add(q(4).mul(w).mul(span).mul(dh));
 const width=q(4).mul(w);
 const xh=width.mul(Lx.add(realLmax.mul(alx).mul(ym)));
 const xz=width.mul(Lx).mul(ym).add(alx.mul(vp.add(width.mul(realLm.add(realLmax.mul(ym.pow(2)).div(q(2)))))));
 const gx=xh.add(xz);
 const F=Xx.mul(wr).add(realLmax.mul(xh.add(ym.mul(xz))));
 const J=q(999,1000).mul(floor).sub(wr.mul(gx));
 const jxy=q(999,1000).mul(floor).mul(O.sub(ym.pow(2).div(q(2)))).sub(wr.mul(xh));
 const A=xz.add(ym.mul(xh));
 const nx=A.mul(realLmax).div(J),ny=ym.add(A.mul(wr).div(J));
 const gap=J.div(realLmax.add(wr)); // norm of V after projection perpendicular to U
 const gy=floor.pow(2);
 const kyy=realLmax.mul(ym).mul(slope).add(A.mul(wr.mul(old('ly')).add(realLmax.mul(old('wy')))).div(J)).div(gy);
 const mixed=old('wx').mul(nx).add(Lx).add(realLmax.mul(alx));
 const kuu=nx.mul(Xxx).add(width.mul(Lxx.add(realLmax.mul(alx.pow(2).add(alxx))).add(q(2).mul(Lx).mul(alx))));
 const kxy=mixed.add(F.mul(kyy)).div(gap.mul(floor));
 const kxx=kuu.add(q(2).mul(F).div(gy).mul(mixed)).add(F.pow(2).div(gy).mul(kyy)).div(gap.pow(2));
 const ht=ym.mul(vp.add(width.mul(realLm.add(realLmax.mul(ym.pow(2)).div(q(6))))));
 const supp=O.sub(nx.pow(2)).sub(ny.pow(2)).mul(q(11394034610,100000000000).sub(ht)).sub(q(425,1000).mul(nx)).sub(q(4,100).mul(ny));
 const K=q(9025,1000),rad=q(1107,10000),diam=q(1106523579,1000000000).add(q(2).mul(old('c0')));
 assert(jxy.gt(q(998,1000))&&J.gt(q(998,1000))&&K.gt(kxx)&&K.gt(kyy));
 assert(K.sub(kxx).mul(K.sub(kyy)).gt(kxy.pow(2))&&O.gt(K.mul(rad))&&supp.gt(rad)&&rad.gt(diam.div(q(10))));
 return Object.fromEntries(Object.entries({f0,rouche,tau,eta,bh,spread,lm,alx,alxx,Lx,Lxx,Xx,Xxx,recover,vp,xh,xz,nx,ny,ht,gap,kxx,kxy,kyy,supp,reach:rad,D:diam,ratio:rad.div(diam)}).map(([k,v])=>[k,v.show()]));
}
if(typeof module!=='undefined')module.exports=run;
if(typeof require!=='undefined'&&require.main===module)console.log(JSON.stringify(run()));
