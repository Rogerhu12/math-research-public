'use strict';
// Exact rational computations for the inward continuation of the R449 rulings.
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){const c=a%b;a=b;b=c;}return a;}
function q(a,b=1){a=BigInt(a);b=BigInt(b);if(!b)throw Error('zero denominator');if(b<0n){a=-a;b=-b;}const d=gcd(a,b);return [a/d,b/d];}
const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]);
const neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),div=(a,b)=>mul(a,[b[1],b[0]]);
const pow=(a,n)=>q(a[0]**BigInt(n),a[1]**BigInt(n)),sq=a=>pow(a,2),lt=(a,b)=>a[0]*b[1]<b[0]*a[1];
const one=q(1),two=q(2);
function check(test,label){if(!test)throw Error(label);}
function run(){
 const R=q(51,50),w=q(9,200),v=q(2,125),C=q(5,4),speed=q(1059,1000);
 const d1=q(5089684,10000000),j1=q(6707418,10000000),curv=q(117794,1000000),rho=q(983,1000);
 // y=-v sqrt(2-v^2). These rational tests cover both |y| and -r' on the entire strip.
 const sqrt2Hi=q(1414214,1000000),sqrt2Lo=q(1414213,1000000);
 check(lt(q(2),sq(sqrt2Hi))&&lt(sq(sqrt2Lo),q(2)),'sqrt2');
 const ymax=mul(v,sqrt2Hi),rmin=sub(one,mul(q(3,4),ymax));
 const ryLo=sub(q(3,4),mul(q(6,5),pow(ymax,5)));
 const speedLo=mul(sqrt2Lo,mul(sub(one,sq(v)),ryLo));
 check(lt(speed,speedLo),'meridian radial speed');
 const a=[q(5,2),q(-3),q(1)],t=div(v,w);
 let integral=q(0);
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){
   const degree=9+i+j;
   integral=add(integral,div(mul(mul(a[i],a[j]),pow(t,degree)),q(degree)));
 }
 const dzScale=mul(two,mul(w,C));
 const loss=div(mul(w,mul(sq(dzScale),integral)),mul(two,speed));
 check(lt(rho,sub(rmin,loss)),'positive continuation radius');
 const defect=div(mul(two,loss),rho);
 check(lt(defect,q(14944,1000000000000)),'arclength field error');
 const firstDelta=sub(sq(R),one),B=div(sub(sq(R),d1),firstDelta);
 const disk=sub(d1,mul(sub(one,sq(rho)),B));
 // For fixed rho, (R+sqrt(D1))/(R+sqrt(D_rho)) decreases with D1:
 // D_rho=(1+c)D1-c R^2 <= D1 and derivative 1+c, c=(1-rho^2)/(R^2-1).
 const sqrtD1Hi=q(71343,100000),sqrtDiskLo=q(25597,100000);
 check(lt(d1,sq(sqrtD1Hi))&&lt(sq(sqrtDiskLo),disk),'discriminants');
 const ratio=mul(div(sub(sq(R),sq(rho)),firstDelta),div(add(R,sqrtD1Hi),add(R,sqrtDiskLo)));
 const jac=sub(R,mul(sub(R,j1),ratio));
 check(lt(q(149,1000),jac),'Jacobian');
 const K=div(mul(curv,R),jac);
 check(lt(K,q(81,100)),'curvature');
 // The first physical input uses unmodified r(v). At v=2/125 its sole defect is z_v^2/E.
 const f1=mul(dzScale,mul(pow(t,4),add(a[0],mul(t,add(a[1],t))))); 
 const absYpHi=div(two,q(1414,1000));
 check(lt(sq(q(1414,1000)),sub(two,sq(v))),'speed upper');
 const rvHi=mul(q(3,4),absYpHi);
 const oldL=div(sq(f1),add(sq(rvHi),sq(f1)));
 check(lt(q(32,10000000),oldL),'unrescaled witness');
 const values={v,minimum_radius:rho,planar_discriminant:disk,jacobian:jac,curvature:K,meridian_length_excess:loss,arclength_upper:defect,original_point_lower:oldL};
 return Object.fromEntries(Object.entries(values).map(([k,vv])=>[k,[vv[0].toString(),vv[1].toString()]]));
}
module.exports={run};
if(require.main===module)console.log(JSON.stringify(run()));
