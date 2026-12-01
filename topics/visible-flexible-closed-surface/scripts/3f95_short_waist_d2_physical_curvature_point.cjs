'use strict';
// A fixed material tangent tests one signed normal curvature at a true point.
const Tube=require('./3f95_short_waist_d2_marked_meridian_normal_tube.cjs');
const I=require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs').interval;
const G=require('./3f95_short_waist_d2_marked_meridian_complete_gram.cjs').geometry;
const {c,zero,add,sub,mul,neg,scale,trig,up,sqrtLo,sqrtUp}=I;
const dot=(a,b)=>a.reduce((z,x,i)=>add(z,mul(x,b[i])),zero);
const mid=a=>(a[0]+a[1])/2;
function check(field,physical,t,k,panels=4096){
 const n=16384,circle=trig(n),cs=[],sn=[];let err=0;
 for(let h=0;h<=40;h++){
   const [a,b]=circle[(k*h)%n];cs.push([mid(a)]);sn.push([mid(b)]);err=Math.max(err,up(a[1]-a[0]),up(b[1]-b[0]));
 }
 const o=Tube.setup(field,physical,panels,true);
 const i=o.spans[2].findIndex(s=>s.a<=t&&t<=s.b);
 if(i<0)throw Error('test outside the physical outer chart');
 const [p,v,u,a,b,d]=Tube.six(o,5,i,t,t,{n,m:1,err,cs,sn})[0],
  w=v.map((_,i)=>sub(mul(v[(i+1)%3],u[(i+2)%3]),mul(v[(i+2)%3],u[(i+1)%3]))),w2=dot(w,w);
 const area=[sqrtLo(w2[0]),sqrtUp(w2[1])],normal=w.map(z=>G.intervalDiv(z,area));
 const e=dot(v,v),f=dot(v,u),g=dot(u,u),l=dot(normal,a),m=dot(normal,b),o2=dot(normal,d);
 // Literals (1,q) or (q,1) with q=j/256. The quotient is homogeneous.
 let best=0,ray=null;
 for(let j=-256;j<=256;j++)for(const [x,y] of [[1,j/256],[j/256,1]]){
   const form=(a,b,c)=>add(add(scale(x*x,a),scale(2*x*y,b)),scale(y*y,c));
   const den=form(e,f,g),kk=G.intervalDiv(form(l,m,o2),den);
   const lo=Math.max(kk[0],-kk[1]);if(lo>best){best=lo;ray=[x,y];}
 }
 return {chart:5,t,angle_index:k,angle_count:n,phase:0,reference_panels:panels,ray,absolute_curvature_lower:best,opposite_chord_lower:scale(2,[sqrtLo(dot(p,p)[0]),sqrtUp(dot(p,p)[1])])[0]};
}
module.exports={check};
if(require.main===module){
 const [dir,file,expected,t,k]=process.argv.slice(2);
 const {data,p}=require('./3f95_short_waist_d2_inner_equator_continuation.cjs').input(dir,file,expected);
 data.physical.push({R:p.radial_spans,M:p.angular_order,c:p.coefficients,inner_equator_free:true});
 console.log(JSON.stringify({physical:p.controls,point:check(data.field,data.physical,Number(t),Number(k))}));
}
