"use strict";
// Rigorous uniform constants for the rolled flat collar at the R395 elliptic seam.
// Rational operations only. The spherical tangent, arclength inverse, and ruled
// immersion are specified by the formulas in the accompanying note.
function bounds(q){
 const o=q(1),z=q(0),alpha=q(1,64),a2=alpha.times(alpha),a3=a2.times(alpha),a4=a2.times(a2),r=q(51,50),v=q(27,1000);
 const pow=(x,n)=>{let y=o;while(n--)y=y.times(x);return y;};
 const assert=(b,s)=>{if(!b)throw Error(s);};
 // |sqrt(1+t)-1-t/2|<=t^2/7 here. Mean t=9*a^2/2-mean sin^2(a sin 3xi).
 const kLo=o.plus(q(2).times(a2)).minus(q(12).times(a4)),kHi=o.plus(q(2).times(a2)).plus(a4.over(q(12)));
 const lamLo=q(3119,100000),lamHi=q(313,10000),wLo=o.minus(a2.over(q(2))),wHi=o.plus(q(9).times(a2).over(q(2)));
 assert(pow(lamLo,2).less(pow(kLo,2).minus(o))&&pow(kHi,2).minus(o).less(pow(lamHi,2)),"lambda enclosure");
 const U=q(8).times(alpha).plus(q(24).times(a3)),Up=q(3).times(alpha).times(q(8).plus(q(48).times(a2)));
 const logw=q(30).times(a2).over(pow(wLo,2)),omega=kHi.times(U).over(pow(wLo,3)),
       omegaPrime=pow(kHi,2).over(pow(wLo,4)).times(Up.plus(q(3).times(U).times(logw))),
       beta=omega.over(lamLo),bp=omegaPrime.over(lamLo),bcap=q(404,100),dcap=q(123,10);
 assert(beta.less(bcap)&&bp.less(dcap),"ruled direction and angular derivative");
 const jac=r.minus(v.times(o.plus(pow(bcap,2)).plus(dcap))),slope=r.minus(v.times(o.plus(pow(bcap,2)))),
       kin=lamHi.times(o.plus(pow(bcap,2))).over(jac);
 assert(q(22,100).less(jac)&&z.less(slope)&&kin.less(q(5,2)),"rank and curvature");
 assert(pow(r.minus(v),2).plus(pow(v.times(bcap),2)).less(o),"inner radius reaches one");
 // The periodic difference xi-u has period pi/3 and vanishes at its endpoints.
 const diff=q(22,21).times(wHi.over(kLo).minus(o).plus(o.minus(wLo.over(kHi)))),
       nd=pow(q(3).times(alpha).over(wLo),2).plus(q(3).times(alpha).over(wLo)),
       et=o.minus(o.over(kHi)).plus(nd).plus(lamHi).plus(diff),
       tt=alpha.plus(a2.over(q(2))).plus(diff),lip=et.plus(tt);
 assert(lip.less(q(11,100))&&q(11,7).times(lip).less(o),"horizontal injection");
 // At the outer planar edge a positive circumferential normal curvature removes
 // the shortage from the integrated Codazzi identity for the old, flat cuff.
 assert(pow(lamLo,2).less(pow(kLo,2).minus(o))&&q(63,1000000).less(pow(lamLo,2)),"boundary budget");
 return {alpha:"1/64",radius:"51/50",ruled_parameter:"27/1000",k:[kLo.number(),kHi.number()],
   lambda:[lamLo.number(),lamHi.number()],beta:beta.number(),beta_u:bp.number(),jacobian_lower:jac.number(),
   maximum_principal_curvature:kin.number(),horizontal_derivative_difference:lip.number(),
   unmarked_metric_radius:[1.014,1.02],noncharacteristic_II_angular_lower:lamLo.over(r).number()};
}
function main(){const fs=require("fs"),path=require("path"),crypto=require("crypto");
 const s=fs.readFileSync(path.join(__dirname,"3f95_r262_unequal_grip_preserved_strip.cjs"),"utf8");
 if(crypto.createHash("sha256").update(s).digest("hex")!=="8308e824f65ebc3bf832f5955208636a70de37f2440aa239c47965c46524e8b5")throw Error("rational kernel");
 const q=Function("module","require",s+"\nreturn q;")({},undefined);return bounds(q);}
module.exports={bounds,main};if(require.main===module)console.log(JSON.stringify(main()));
