'use strict';

// Fixed-point interval arithmetic. All displayed integer endpoints have
// denominator 2^112. Square roots are bracketed by integer square roots.
const scale = 1n << 112n;
function floor(a, b) {
  if (b <= 0n) throw new RangeError('floor needs positive denominator');
  return a < 0n ? -((-a + b - 1n) / b) : a / b;
}
function ceil(a, b) { return -floor(-a, b); }
function isqrt(n) {
  if (n < 0n) throw new RangeError('negative radicand');
  if (n < 2n) return n;
  let a = 1n << BigInt(Math.ceil(n.toString(2).length / 2));
  for (;;) {
    const b = (a + n / a) / 2n;
    if (b >= a) return a;
    a = b;
  }
}
function frac(x, y = 1) {
  const a=BigInt(x)*scale,b=BigInt(y);
  return [floor(a,b),ceil(a,b)];
}
function hull(a,b){ return [a[0],b[1]]; }
function add(a,b){ return [a[0]+b[0],a[1]+b[1]]; }
function sub(a,b){ return [a[0]-b[1],a[1]-b[0]]; }
function mul(a,b){
  const p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];
  return [floor(p.reduce((x,y)=>x<y?x:y),scale),ceil(p.reduce((x,y)=>x>y?x:y),scale)];
}
function div(a,b){
  if(b[0]<=0n)throw new RangeError('strictly positive denominator required');
  return mul(a,[floor(scale*scale,b[1]),ceil(scale*scale,b[0])]);
}
function sqr(a){
  const q=mul(a,a);
  if(a[0]<=0n&&a[1]>=0n)q[0]=0n;
  return q;
}
function sqrt(a){const u=isqrt(a[1]*scale);return [isqrt(a[0]*scale),u*u===a[1]*scale?u:u+1n];}
function times(n,a){return mul(frac(n),a);}
function power(a,n){let out=frac(1);for(let i=0;i<n;++i)out=mul(out,a);return out;}
function band(v,P,bar) {
  const one=frac(1),two=frac(2), R=frac(28,25), p=power(R,4), c=frac(5,4), d=frac(9,200);
  const a=frac(3,4), b=hull(frac(-3883029695,10000000000),frac(-3883029692,10000000000));
  const w=sqrt(sub(two,sqr(v))),y=mul(v,w), t=sub(one,sqr(v));
  const yv=div(times(2,t),w),yvv=sub(div(times(2,mul(v,t)),power(w,3)),div(times(4,v),w));
  const r=add(add(R,mul(a,y)),mul(b,power(y,6))), ry=add(a,times(6,mul(b,power(y,5))));
  const rv=mul(ry,yv),rw=add(mul(ry,yvv),times(30,mul(mul(b,power(y,4)),sqr(yv))));
  const F=add(sub(sqr(v),mul(d,v)),mul(frac(2,7),sqr(d))), Fv=sub(times(2,v),d);
  const be=div(F,Fv),al=div(times(2,F),sqr(Fv));
  const pv=div(times(8,mul(sub(mul(rv,al),mul(rw,be)),bar)),r);
  const B=times(-1,mul(mul(c,p),mul(F,bar)));
  const Bv=times(-1,mul(mul(c,p),mul(Fv,P)));
  const Bw=times(-1,mul(mul(c,p),add(times(2,P),mul(Fv,pv))));
  const C=mul(div(p,frac(3)),add(mul(r,P),times(8,mul(mul(rv,be),bar))));
  const Cv=times(3,mul(p,mul(rv,P))),Cw=times(3,mul(p,add(mul(rw,P),mul(rv,pv))));
  const zv=times(-1,mul(c,Fv)),zw=times(-2,c),ep=frac(1,320000);
  const E=add(add(sqr(rv),sqr(zv)),mul(ep,add(times(10,sqr(Bv)),sqr(Cv))));
  const G=add(sqr(r),mul(ep,add(times(64,sqr(B)),times(9,sqr(C)))));
  const Et=times(2,add(add(mul(rv,rw),mul(zv,zw)),mul(ep,add(times(10,mul(Bv,Bw)),mul(Cv,Cw)))));
  const Gt=times(2,add(mul(r,rv),mul(ep,add(times(64,mul(B,Bv)),times(9,mul(C,Cv))))));
  const Gtt=times(2,add(add(sqr(rv),mul(r,rw)),mul(ep,add(times(64,add(sqr(Bv),mul(B,Bw))),times(9,add(sqr(Cv),mul(C,Cw)))))));
  const term=add(sub(div(sqr(Gt),times(2,mul(E,G))),div(Gtt,times(2,E))),div(mul(Et,Gt),times(4,sqr(E))));
  return {E,G,term,fp:div(Gt,times(2,sqrt(mul(E,G)))),kg:div(sub(term,div(sqr(Gt),times(4,mul(E,G)))),G)};
}
function parts(v,early){
  const one=frac(1),two=frac(2),d=frac(9,200),root=hull(frac(-3883029695,10000000000),frac(-3883029692,10000000000));
  const w=sqrt(sub(two,sqr(v))), y=mul(v,w),t=sub(one,sqr(v));
  const yp=div(times(2,t),w),ypp=sub(div(times(2,mul(v,t)),power(w,3)),div(times(4,v),w));
  const r=add(add(frac(28,25),mul(frac(3,4),y)),mul(root,power(y,6)));
  const ry=add(frac(3,4),times(6,mul(root,power(y,5)))),rv=mul(ry,yp),rw=add(mul(ry,ypp),times(30,mul(mul(root,power(y,4)),sqr(yp))));
  let ff,be,al;
  if(early){
    const x=div(v,d),qa=add(sub(one,x),mul(frac(2,7),sqr(x))),qb=add(sub(frac(5),times(6,x)),times(2,sqr(x)));
    const qc=add(sub(frac(20),times(30,x)),times(12,sqr(x)));
    ff=mul(sqr(d),mul(power(x,5),qa));be=div(mul(v,qa),qb);al=div(mul(qa,qc),sqr(qb));
  }else{
    ff=add(sub(sqr(v),mul(d,v)),mul(frac(2,7),sqr(d)));
    const fp=sub(times(2,v),d);be=div(ff,fp);al=div(times(2,ff),sqr(fp));
  }
  return {A:div(times(8,sub(mul(rv,al),mul(rw,be))),r),F:ff};
}
// The fixed-point recurrence below encloses the original R395 shooting solution.
// On an interval with A >= 0, B = (integral F' P)/F is a convex past average,
// P' = A B, and 1 <= B <= P. The right P is first bounded by P_left/(1-h A).
// New B lies between the old weighted average and a convex combination with
// the running P interval. Integrating P' with this enclosure gives nextP.
// The two regimes share their true endpoint at d and start with P=B=1.
function boundP(steps){
  const one=frac(1),end=frac(1261007895663739n,2251799813685248n),d=frac(9,200);
  let l=frac(0),fl=frac(0),P=one,B=one;
  for(let sec=0;sec<2;sec++){
    const start=sec===0?frac(0):d,stop=sec===0?d:end;
    for(let j=1;j<=steps;j++){
      const r=add(start,mul(frac(j,steps),sub(stop,start))),h=sub(r,l),cell=parts(hull(l,r),sec===0);
      const fr=parts(r,sec===0).F,lam=div(fl,fr),a=cell.A;
      if(a[0]<0n||h[0]<=0n||lam[1]>=scale)throw Error('monotonicity or time partition');
      const provisional=div(P,sub(one,mul(h,a)));
      const upperB=add(mul(lam,B),mul(sub(one,lam),provisional));
      const nextP=add(P,mul(h,mul(a,hull(B,upperB))));
      B=add(mul(lam,B),mul(sub(one,lam),hull(P,nextP)));
      P=nextP;l=r;fl=fr;
    }
  }
  const vals=band(end,P,B);
  const out={P,B,f:sqrt(vals.G),fp:vals.fp,K:vals.kg};
  return {bits:112,steps,intervals:Object.fromEntries(Object.entries(out).map(([k,v])=>[k,v.map(String)])),
    displays:Object.fromEntries(Object.entries(out).map(([k,v])=>[k,v.map(x=>Number(x)/2**112)]))};
}

if (require.main === module) {
  const count = process.argv[2] === undefined ? 4096 : Number(process.argv[2]);
  if (!Number.isSafeInteger(count) || count < 1) throw Error('positive integer panels per regime required');
  const result = boundP(count);
  const lowerK = BigInt(result.intervals.K[0]);
  if (lowerK * 18399n * 5000n <= 2613n * 50000n * scale) throw Error('curvature comparison unresolved');
  result.reach = '18399/50000';
  result.necessary_absolute_normal_curvature_strictly_above = '2613/5000';
  process.stdout.write(JSON.stringify(result, null, 2) + '\n');
}
module.exports = {boundP};
module.exports.fixedPoint = {scale,frac,add,sub,mul,div,sqrt,sqr,times,power,hull,parts};
