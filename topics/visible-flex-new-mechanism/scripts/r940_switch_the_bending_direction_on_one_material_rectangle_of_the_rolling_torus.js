"use strict";
const {envelope,cs}=require("./r940_free_a_curved_diagonal_face_through_the_entire_closed_rolling_torus_motion.js");
const {certify}=require("./r940_enclose_the_area_on_both_physical_edges_of_the_moving_rolling_torus.js");
const C=2.012,S=1.001,lo=Math.min;
function plane(t,T,box,{o,u,wide,sub,add,mul,I}){
 const s=t=>Math.max(0,Math.min(1,(t-.82)/.03)),f=wide(s(t),s(T));
 const b=add(wide(box.x.a,box.x.b),mul(I(.6),[box.u,box.U]));
 return {o:add(o,mul(f,sub(I(.6),o))),u:add(u,mul(f,sub(b,u)))};
}
function gate(n=8192) {
 const min={};
 function take(tag,x) {
   if(!(x>1e-7))throw Error([tag,x].join(","));
   min[tag]=Math.min(min[tag]??100,x);
 }
 for(let j=0;j<n;j++){
  const t=j/n,T=(j+1)/n,{x,y,u,m,M,k,K,d}=envelope(t,T);
  const b=C*(1-cs(x.hi)[0]);
  if(T>=.82){
   take("nonnegative d",d);
   take("new plane",.60*(u-.010)-b);
   take("crest order",y.z-x.Z);
  }
  if(t<=.85){
   const alpha=Math.max(0,(.501-x.h)/(C-S));
   take("before bend",x.lo-alpha);
   const extra=C*(1-cs(alpha)[0]),height=x.g+C*cs(alpha)[1];
   take("diagonal extension",u-M*extra+lo(0,d)*height*height-.401);
   take("old plane extension",C*(1-cs(x.lo)[0])+.005-K*.401-extra);
   if(T>=.82)take("new plane extension",.6*(u-.401)-extra);
  }else take("vertical",x.h-.501);
 }
 return {n,min};
}
function verify(){
 return {gate:gate(),area:certify(4096,plane,3358)};
}
if(require.main===module)console.log(JSON.stringify(verify()));
module.exports={verify,plane};