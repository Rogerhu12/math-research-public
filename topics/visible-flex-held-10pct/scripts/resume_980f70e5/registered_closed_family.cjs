/* R212 fixed-material family and a material-labelled closed mesh.
   This module does not certify an unmarked provider.  It requires its north map in
   PHYSICAL material angle; the shoulder computational angle is a different chart.
   First reflect the UNMARKED map, then add the north-three/south-one fixed graphs. */
"use strict";
const BASE_METRIC="c9ab14177a91a7cd49d5ba95f401032abee0d36fb0c2a9395ab4087d480a5159";
const MARKED_METRIC="8cbc474e6fba2c4b536974621eb27e6bc9c84af78ed846acba1cc7548ad78991";
const abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):abs(a);
function rational(s){if(typeof s!=="string"||!/^[-+]?\d+(\/[1-9]\d*)?$/.test(s))throw Error("Expected an exact rational string");
 let [n,d="1"]=s.split("/");n=BigInt(n);d=BigInt(d);const g=gcd(n,d);return [n/g,d/g];}
function word(n,d=1n){if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return d/g===1n?String(n/g):String(n/g)+"/"+String(d/g);}
function number(s){const [n,d]=rational(s);return Number(n)/Number(d);}
function same(a,b){const x=rational(a),y=rational(b);return x[0]*y[1]===y[0]*x[1];}
function compare(a,b){const x=rational(a),y=rational(b),d=x[0]*y[1]-y[0]*x[1];return d<0n?-1:d>0n?1:0;}
function markerDefinition(){
 const E=10n**36n,rb2=1024n*E*E,k1=3326397n,h=word(k1,8000000n*rb2),centers=[[word(1n,4n*E),"0"],["0",word(1n,4n*E)],[word(-1n,4n*E),"0"],["0","0"]];
 return {schema:"held10.fixed_marked_metric.v1",base_metric_sha256:BASE_METRIC,
 polar_material_coordinates:"q=(r*cos(theta),r*sin(theta)) on the fixed north and south material caps",
 outside_supports:"g",on_support_j:"g+db_j tensor db_j",bump_formula:"b_j(q)=h*max(1-|q-p_j|^2/r_j^2,0)^4",
 markers:centers.map((center,i)=>({side:i<3?"north":"south",center,radius_squared:word(k1,rb2*(k1+BigInt(i))),height:h}))};
}
function validateMarkers(m){
 const q=markerDefinition();if(!m||m.schema!==q.schema||m.base_metric_sha256!==BASE_METRIC||m.markers?.length!==4)throw Error("Different fixed marked metric");
 for(let j=0;j<4;j++){const a=m.markers[j],b=q.markers[j];if(a.side!==b.side||a.center?.length!==2||!a.center.every((x,k)=>same(x,b.center[k]))||!same(a.radius_squared,b.radius_squared)||!same(a.height,b.height))throw Error("Marker words changed: "+j);}
 return q;
}
function rotate(x,a){const c=Math.cos(a),s=Math.sin(a);return [c*x[0]-s*x[1],s*x[0]+c*x[1],x[2]];}
function materialXY(radius,index,count){
 const r=number(radius),m=((index%count)+count)%count;
 if(m===0)return [r,0];if(4*m===count)return [0,r];if(2*m===count)return [-r,0];if(4*m===3*count)return [0,-r];
 const u=2*Math.PI*m/count;return [r*Math.cos(u),r*Math.sin(u)];
}
function bump(markers,side,xy){
 let z=0;for(const m of markers.markers)if(m.side===side){const dx=xy[0]-number(m.center[0]),dy=xy[1]-number(m.center[1]),q=1-(dx*dx+dy*dy)/number(m.radius_squared);if(q>0)z+=number(m.height)*q**4;}
 return side==="south"?-z:z;
}
function oldMaterialPhase(s,psi){
 const warp=4080261262397669/9007199254740992,L=4314921964400839/2251799813685248;
 if(!(s>=0&&s<=L))throw Error("Original material chart outside its fixed interval");
 const x=Math.max(0,Math.min(1,4*s/L-3)),eta=warp*(1-x*x*x*(10-15*x+6*x*x));
 return psi-eta*Math.sin(2*psi)/2;
}
function inverseComputationalAngle(physical,ell,frequencies,coefficients,chartEnd,jacobianLower){
 if(!(chartEnd>0&&jacobianLower>0&&jacobianLower<=1)||frequencies.length!==coefficients.length)throw Error("Missing certified angular chart");
 const t=Math.max(0,Math.min(1,ell/chartEnd)),eta=1-t*t*t*(10-15*t+6*t*t);if(!eta)return {value:physical,residual:0,iterations:0,jacobian:1};
 const a=coefficients.map((v,i)=>(1-frequencies[i]**2)*v/frequencies[i]),amplitude=a.reduce((s,v)=>s+Math.abs(v),0);
 function f(x){let q=0,d=0;for(let k=0;k<a.length;k++){q+=a[k]*Math.sin(frequencies[k]*x);d+=a[k]*frequencies[k]*Math.cos(frequencies[k]*x);}return [x+eta*q-physical,1+eta*d];}
 let lo=physical-eta*amplitude,hi=physical+eta*amplitude,x=physical,iterations=0;
 for(;iterations<80;iterations++){const [e,j]=f(x);if(!(j>0))throw Error("Numerical angular chart lost monotonicity");if(Math.abs(e)<=8*Number.EPSILON*(1+Math.abs(physical)))return {value:x,residual:e,iterations,jacobian:j};
  if(e<0)lo=x;else hi=x;const y=x-e/j;x=y>lo&&y<hi?y:(lo+hi)/2;
 }
 throw Error("Angular inverse failed its evaluation tolerance");
}
function makeFamily(provider,marked=markerDefinition()){
 validateMarkers(marked);if(!provider||typeof provider.unmarkedAt!=="function"||typeof provider.poleHeight!=="number"||!Number.isFinite(provider.poleHeight)||provider.poleHeight<=0)throw Error("Unmarked north provider required");
 const flat=provider.exactFlatRadius;if(compare(flat,"0")<=0)throw Error("No true Cartesian cuff");
 if(compare(flat,word(9n,32n*10n**36n))<=0)throw Error("Marker supports not strictly inside the exact cuff");
 return function at(label,t){
  if(!(t>=0&&t<=1)||!["north","south","equator"].includes(label.side))throw Error("Time/material side");
  const alpha=t*Math.PI/2,u=label.angular_index<0?0:2*Math.PI*label.angular_index/label.angular_count,radial=label.chart==="r",pole=label.angular_index<0;
  let base,xy=null,inCuff=radial&&compare(label.coordinate_exact,flat)<=0;
  if(inCuff){xy=pole?[0,0]:materialXY(label.coordinate_exact,label.angular_index,label.angular_count);base=[xy[0],xy[1],provider.poleHeight];}
  else {base=rotate(provider.unmarkedAt({chart:label.chart,coordinate_exact:label.coordinate_exact},u-alpha),alpha);if(base.length!==3||!base.every(Number.isFinite))throw Error("Non-finite original unmarked evaluator");}
  if(label.side==="south")base=[base[0],base[1],-base[2]];
  if(label.side==="equator"&&base[2]!==0)throw Error("Equator must be the exact mirror plane, not flattened numerically");
  const dz=inCuff&&label.side!=="equator"?bump(marked,label.side,xy):0;
  return {base,marker_z_offset:dz,xyz:[base[0],base[1],base[2]+dz]};
 };
}
function topology(rings,n){
 if(!Number.isInteger(rings)||rings<1||!Number.isInteger(n)||n<8||n%4)throw Error("Mesh ring count");
 const faces=[],V=2+rings*n,last=V-1,at=(r,j)=>1+r*n+(j+n)%n;
 for(let j=0;j<n;j++)faces.push([0,at(0,j),at(0,j+1)]);
 for(let r=0;r+1<rings;r++)for(let j=0;j<n;j++)faces.push([at(r,j),at(r+1,j),at(r,j+1)],[at(r,j+1),at(r+1,j),at(r+1,j+1)]);
 for(let j=0;j<n;j++)faces.push([at(rings-1,j+1),at(rings-1,j),last]);
 return {vertex_count:V,faces};
}
function materialLabels(northRings,n){
 if(!Number.isInteger(n)||n<16||n%16)throw Error("Use a material angular count divisible by 16");
 if(!Array.isArray(northRings)||!northRings.length)throw Error("Explicit fixed meridian mesh rings required");
 const seen=new Set();let leftRadial=false,lastRad="0",lastEll=null;
 for(const p of northRings){if(!["r","ell"].includes(p.chart)||compare(p.coordinate_exact,"0")<=0)throw Error("North rings must exclude both poles and the equator");
 const key=p.chart+":"+word(...rational(p.coordinate_exact));if(seen.has(key))throw Error("Duplicate material ring");seen.add(key);
 if(p.chart==="r"){if(leftRadial||compare(p.coordinate_exact,lastRad)<=0)throw Error("Radial rings must increase");lastRad=p.coordinate_exact;}
 else {leftRadial=true;if(lastEll!==null&&compare(p.coordinate_exact,lastEll)>=0)throw Error("Shoulder arclength rings must decrease");lastEll=p.coordinate_exact;}}
 const peak="1/"+String(4n*10n**36n);if(!northRings.some(x=>x.chart==="r"&&same(x.coordinate_exact,peak)))throw Error("Mesh must contain the original north marker centers");
 const pole=side=>({side,chart:"r",coordinate_exact:"0",angular_index:-1,angular_count:n,marker_id:side==="south"?4:0,axis_id:0});
 const rings=northRings.map(p=>({...p,side:"north"})).concat([{chart:"ell",coordinate_exact:"0",side:"equator"}],northRings.slice().reverse().map(p=>({...p,side:"south"})));
 const labels=[pole("north")];for(const p of rings)for(let j=0;j<n;j++){
 let marker=0;if(p.side==="north"&&p.chart==="r"&&same(p.coordinate_exact,peak))marker=j===0?1:4*j===n?2:2*j===n?3:0;
 labels.push({...p,angular_index:j,angular_count:n,marker_id:marker,axis_id:p.side==="equator"&&j%(n/4)===0?1+j/(n/4):0});}
 labels.push(pole("south"));labels.forEach((x,i)=>x.material_id=i);
 const topo=topology(rings.length,n);if(topo.vertex_count!==labels.length)throw Error("Mesh topology mismatch");
 return {labels,faces:topo.faces,rings};
}
function meshStates(provider,northRings,n=96,marked=markerDefinition()){
 const layout=materialLabels(northRings,n),at=makeFamily(provider,marked),states=Array.from({length:5},(_,i)=>({time_exact:i+"/4",vertices:layout.labels.map(l=>at(l,i/4))}));
 return {...layout,states,angular_count:n,marked_metric_sha256:MARKED_METRIC,base_metric_sha256:BASE_METRIC};
}
module.exports={BASE_METRIC,MARKED_METRIC,rational,word,number,same,compare,markerDefinition,validateMarkers,rotate,materialXY,bump,oldMaterialPhase,inverseComputationalAngle,makeFamily,topology,materialLabels,meshStates};
