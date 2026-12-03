"use strict";
const B=require("./segmented_cone_bridge.cjs"),{q,parse}=B;
const O=q(1),Z=q(0),two=q(2);
function explicit(j,t,special){
 const r=O.sub(t);
 if(special){
  const a=q(1,64),c=a.div(O.sub(a));
  if(t.cmp(a)<=0){const v=t.div(a);return O.sub(c.mul(v.pow(3))).add(c.mul(v.pow(4)).div(two));}
  if(t.cmp(O.sub(a))<=0)return O.sub(c.div(two)).sub(t.sub(a).div(O.sub(a)));
  const v=O.sub(t).div(a);return c.mul(v.pow(3)).sub(c.mul(v.pow(4)).div(two));
 }
 if(j===0)return r.pow(3).mul(O.add(t.mul(q(3))).add(t.pow(2).mul(q(6))));
 if(j===1)return t.mul(r.pow(3)).mul(O.add(t.mul(q(3))));
 return t.pow(2).mul(r.pow(3)).div(two);
}
function run(){
 let checks=0;
 for(const [j,special]of [[0,false],[0,true],[1,false],[2,false]]){
  const width=q(3,10),at0=B.exactKernelValues(j,Z,width,special),at1=B.exactKernelValues(j,width,width,special);
  for(let d=0;d<=2;d++){if(at0[d].cmp(d===j?O:Z)!==0||at1[d].cmp(Z)!==0)throw Error("C2 Hermite endpoint identity failed");checks++;}
  for(let k=0;k<=32;k++){const t=q(k,32),v=B.exactKernelValues(j,t.mul(width),width,special)[0];if(v.cmp(explicit(j,t,special).mul(width.pow(j)))!==0)throw Error("Independent factored kernel failed");checks++;}
 }
 const tiny=q(1,1000000000000000n),widths=[["1/10000","1/4"],["1/100000","1/100000"],["1/100000","1/100000"]];
 const n=[tiny,tiny.mul(q(2)),tiny.mul(q(3))],t=[tiny.mul(q(4)),tiny.mul(q(5)),tiny.mul(q(6))];
 const ports={normal_derivative_bounds:["0/1","0/1"],bounds:n.map((a,j)=>({normal_scalar:[a,a.mul(two),a.mul(q(4))].map(x=>x.toString()),tangent_vector:[t[j],t[j],t[j]].map(x=>x.toString())}))};
 const result=B.certify(ports,{widths,radius_lower:"1/1",base_radius:"2/1",base_support:"0/1",base_curvature:"0/1",subdivisions:8});
 // Independent exact metric of a polar plane plus radial and vertical graphs.
 // Every quarter-angle case uses rational cos(2u), sin(2u); no trigonometric
 // sampling is used in the certificate itself.
 for(const row of result.rows){
  const x=parse(row.left).add(parse(row.right)).div(two),r=O.sub(x);let es=Z,eu=Z,ns=Z,nu=Z;
  for(let j=0;j<3;j++){
   const N=B.exactKernelValues(j,x,parse(widths[j][0])),T=B.exactKernelValues(j,x,parse(widths[j][1]),j===0);
   es=es.sub(T[1].mul(t[j]));eu=eu.add(T[0].mul(t[j]).div(r));ns=ns.add(N[1].mul(n[j]));nu=nu.sub(N[0].mul(n[j]).mul(two).div(r));
  }
  for(const [cc,ss]of [[O,Z],[Z,O],[q(3,5),q(4,5)]]){
   const a=es.mul(two).add(es.pow(2)).add(ns.mul(cc).pow(2)),c=eu.mul(two).add(eu.pow(2)).add(nu.mul(ss).pow(2)),b=ns.mul(cc).mul(nu.mul(ss));
   const spectral=a.add(c).abs().div(two).add(B.sqrtUp(a.sub(c).div(two).pow(2).add(b.pow(2))));
   if(spectral.cmp(parse(row.metric))>0)throw Error("Polar graph metric escaped its continuous enclosure");checks++;
  }
 }
 return {checks,independent_factored_kernels:true,exact_polar_graph_gram:true,actual_original_bridge_certificate:false};
}
module.exports={run};
if(require.main===module)process.stdout.write(JSON.stringify(run())+"\n");
