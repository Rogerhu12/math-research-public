'use strict';
// Pair two complete latitude prisms. No common translation or orthogonal frame
// is imposed on the two end regions. Metric b11c and zero R447 exterior only.
const T=require('./3f95_strong_waist_equatorial_target_and_increments.cjs');
const {frac:F,add,sub,mul,div,sqr,sqrt,times,power}=T.V;
const eps=F(1,400),zero=F(0),one=F(1);
function cap(i){const x=F(i-806,100),b=sub(one,sqr(x));return b[1]<=0n?zero:mul(F(1,2000),power(b,3));}
function point(d,i,sgn){const g=T.radial(F(i,1000)),o=d.states[i],P=i===1000?zero:o.P;
 const b=mul(F(-5,4),mul(T.p,mul(g.f,o.B)));
 const c=mul(div(T.p,F(3)),add(mul(g.r,P),times(8,mul(mul(g.rv,div(g.f,g.fv)),o.B))));
 return {r:add(add(g.r,cap(i)),times(-3*sgn,mul(eps,b))),z:add(mul(F(5,4),sub(T.radial(one).f,g.f)),times(sgn,mul(eps,c)))};
}
function pair(d,a,b,sgn){const l=T.radial(F(a,1000)),r=T.radial(F(b,1000));
 let B=zero,C=zero,L=zero;for(const p of d.pieces)if(p.l>=a&&p.r<=b){B=add(B,p.db);C=add(C,p.dc);L=add(L,p.L);}
 const dr=add(sub(add(r.r,cap(b)),add(l.r,cap(a))),times(-3*sgn,mul(eps,B))),dz=add(mul(F(-5,4),sub(r.f,l.f)),times(sgn,mul(eps,C)));
 const x=point(d,a,sgn),y=point(d,b,sgn);
 if(x.r[0]<=0n||y.r[0]<=0n||x.z[0]<0n||y.z[0]<0n)throw Error('unproved nonnegative prism covariance');
 const dist=sqrt(add(sqr(dr),sqr(dz))),debt=sub(div(sqr(dist),sqr(L)),one);
 return {a,b,sgn,dist,L,debt,displacement:sub(dist,mul(L,sqrt(add(one,F(1,1000000)))))};
}
function run(d=T.run(65536)){
 return [[640,973,1],[640,973,-1],[902,973,1],[902,973,-1]].map(x=>pair(d,...x));
}
module.exports={run,pair};if(require.main===module)console.log(JSON.stringify(run(),(k,x)=>typeof x==='bigint'?String(x):x));
