'use strict';
const assert=require('assert');
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let r=a%b;a=b;b=r;}return a||1n;}
class Q{
 constructor(a,b=1n){a=BigInt(a);b=BigInt(b);if(!b)throw Error('zero denominator');let c=gcd(a,b)*(b<0n?-1n:1n);this.n=a/c;this.d=b/c;}
 add(y){return new Q(this.n*y.d+y.n*this.d,this.d*y.d);}
 sub(y){return new Q(this.n*y.d-y.n*this.d,this.d*y.d);}
 mul(y){return new Q(this.n*y.n,this.d*y.d);}
 div(y){return new Q(this.n*y.d,this.d*y.n);}
 pow(k){return new Q(this.n**BigInt(k),this.d**BigInt(k));}
 val(){return Number(this.n*1000000000000000000n/this.d)/1e18;}
 gt(y){return this.n*y.d>y.n*this.d;}
}
const q=(a,b=1)=>new Q(a,b),one=q(1),zero=q(0),sum=v=>v.reduce((a,b)=>a.add(b),zero);
const scale=(v,c)=>v.map(x=>x.mul(c));
function mul(a,b){let out=Array(a.length+b.length-1).fill(zero);for(let j=0;j<a.length;j++)for(let k=0;k<b.length;k++)out[j+k]=out[j+k].add(a[j].mul(b[k]));return out;}
function moment(){
 const e=q(3,200),ell=q(119,250),den=one.sub(e);
 const p0=[zero,zero,zero,e.div(den),q(-1,2).mul(e).div(den)];
 const p1=[e.div(q(2)).div(den),one.sub(q(2).mul(e)).div(den)];
 const p2=[one,...scale(p0.slice(1),q(-1))];
 let rows=[p0,p1,p2].map(p=>{let pp=[one],v=[];for(let i=0;i<=6;i++){v.push(sum(pp.map((a,k)=>a.div(q(k+1)))));pp=mul(pp,p);}return v;});
 return rows[0].map((_,k)=>one.sub(q(2).mul(ell)).add(q(2).mul(ell).mul(e.mul(rows[0][k].add(rows[2][k])).add(one.sub(q(2).mul(e)).mul(rows[1][k])))));
}
function run(){
 const m=moment(),qmom=Array.from({length:5},(_,j)=>q(4).mul(m[j+1].sub(m[j+2])));
 const r=q(673,1000),th=q(406,10000),s2=one.add(r.pow(2)).div(q(4)),s4=one.add(r.pow(4)).div(q(4));
 const n0=th.pow(2).mul(s2).mul(m[2]).div(q(2));
 const nlo=n0.sub(th.pow(4).mul(s4).mul(m[4]).div(q(24)));
 const d0=qmom[0].sub(th.pow(2).mul(s2).mul(qmom[2]).div(q(2)));
 const dhi=d0.add(th.pow(4).mul(s4).mul(qmom[4]).div(q(24)));
 assert(d0.gt(zero)&&nlo.gt(zero));
 const blo=nlo.div(dhi),bhi=n0.div(d0),B=bhi.sub(blo);
 const rel=q(1,20000),lo=th.mul(one.sub(rel)),hi=th.mul(one.add(rel));
 // G(beta)=integral L cos(beta p c); -G' >= beta(1-beta^2/6) S2 m2 on this interval.
 const slope=lo.mul(one.sub(hi.pow(2).div(q(6)))).mul(s2).mul(m[2]);
 const error=B.mul(qmom[0]);
 assert(slope.mul(th).mul(rel).gt(error));
 const b1=th.pow(2).mul(s2).mul(m[2].add(bhi.mul(qmom[2]))).div(d0);
 const h=one.add(bhi),w=q(97,10000),ap=q(5387,1000);
 const eta=ap.mul(q(4)).mul(w).mul(h).mul(b1.add(h.mul(th.pow(2))).add(th.pow(2).mul(b1.add(h))));
 const d4=th.pow(4).mul(s4).mul(qmom[4]).div(q(24));
 const n4=th.pow(4).mul(s4).mul(m[4]).div(q(24));
 const bSpread=n4.div(d0).add(n0.mul(d4).div(d0.pow(2)));
 const lFloor=one.sub(eta.pow(2));
 const xLoss=eta.pow(2).div(one.add(lFloor));
 const total=bSpread.mul(qmom[0]).add(xLoss);
 const sr=q(3,2000),sl=th.mul(one.sub(sr)),sh=th.mul(one.add(sr));
 const slope2=lFloor.mul(sl).mul(one.sub(sh.pow(2).div(q(6)))).mul(s2).mul(m[2]);
 assert(slope2.mul(th).mul(sr).gt(total));
 const center=q(96,97),half=q(1,4000),recover=q(19965,20000),wide=q(1,800);
 const ell=q(119,250),ease=q(3,200),kappa=one.div(ell.mul(one.sub(ease)));
 const amin=center.sub(half),amax=recover.add(wide),pmax=kappa.mul(one.sub(amin));
 assert(center.add(half).gt(amin) && recover.sub(wide).gt(center.add(half)));
 assert(amin.gt(one.sub(ell)) && one.sub(ell.mul(ease)).gt(center.add(half)) && one.gt(amax));
 const dh=q(2).mul(kappa).mul(half).mul(q(32,35));
 const span=amax.sub(amin).div(q(4)),vm=pmax.add(dh);assert(one.gt(vm));
 const delta2=span.mul(dh).mul(q(2).mul(pmax).add(dh));
 const extra=span.mul(th.pow(2)).mul(h.add(eta.pow(2))).mul(vm).mul(dh);
 const jm=s2.mul(m[2]).sub(delta2);
 const slope_new=lFloor.mul(sl).mul(one.sub(sh.pow(2).div(q(6)))).mul(jm);
 assert(slope_new.mul(th).mul(sr).gt(total.add(extra)));
 const slope_central=lo.mul(one.sub(hi.pow(2).div(q(6)))).mul(jm);
 assert(slope_central.mul(th).mul(rel).gt(error.add(extra)));
 // On the whole inlay obtain absolute first derivatives and normal-sign margins.
 const theta2=th.pow(2), M=b1.add(h.mul(theta2)),Z=th.mul(b1.add(h));
 const b2=theta2.mul(s2).mul(m[2].add(bhi.mul(qmom[2])).add(q(2).mul(b1).mul(qmom[2]))).div(d0);
 const M2=b2.add(h.mul(theta2)).add(q(2).mul(b1).mul(theta2));
 const Z2=th.mul(b2.add(h.mul(theta2)).add(q(2).mul(b1)));
 const ua=q(4).mul(w).mul(h.mul(M2.add(th.mul(Z2))).add(M.pow(2)).add(Z.pow(2)));
 const wx=q(169).mul(eta.div(ap)).add(ap.pow(2).mul(ua));
 const LyOld=q(4).mul(bhi).mul(kappa.div(w));
 const wy=ap.mul(b1.mul(h).add(q(4).mul(w).mul(LyOld.mul(M.add(th.mul(Z))).add(h.mul(th).mul(kappa.div(w)).mul(Z.add(th.mul(M)))))));
 const lx=q(2).mul(eta).mul(wx).add(h.mul(b1).mul(ap)).div(lFloor);
 const ly=q(2).mul(eta).mul(wy).add(h.mul(LyOld)).div(lFloor);
 const ax=lx.div(slope_new),lmax=h.add(eta.pow(2)),gx=q(4).mul(w).mul(lx.add(lmax.mul(ax)));
 const det=q(999,1000).mul(lFloor).mul(one.sub(sh.pow(2).div(q(2)))).sub(eta.mul(gx));
 const J=q(999,1000).mul(lFloor).sub(eta.mul(gx));
 const ratio=gx.mul(eta.mul(ly).add(lmax.mul(wy))).div(J.mul(lFloor).mul(sl).mul(q(1,5)).mul(kappa.div(w)));
 // At x=.252: a(x)>.1 follows already from integrating |a'|<5.387 across .141.
 const acrit=one.sub(ap.mul(q(141,1000)));assert(acrit.gt(ratio));
 const c0=q(4).mul(w).mul(total.add(extra).add(lmax.mul(sh.sub(th).add(sh.mul(dh)))));
 assert(c0.gt(zero)&&q(1,100000).gt(c0)&&det.gt(q(99,100)));
 return Object.fromEntries(Object.entries({central_extra:extra,slope_new,gx,wx,wy,ly,det,acrit,ratio,c0,b1,eta,bSpread,lFloor,total,root_motion:sr,slope2,margin2:slope2.mul(th).mul(sr),shape_beta_lo:sl,shape_beta_hi:sh,m2:m[2],q0:qmom[0],blo,bhi,spread:B,mean_closure_error:error,slope_margin:slope.mul(th).mul(rel),beta_minus:lo,beta_plus:hi}).map(([k,v])=>[k,[String(v.n),String(v.d),v.val()]]));
}
if(typeof module!=='undefined')module.exports=run;
if(typeof require!=='undefined'&&require.main===module)console.log(JSON.stringify(run()));
