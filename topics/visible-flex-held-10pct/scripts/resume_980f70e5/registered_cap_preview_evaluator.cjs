/* Finite preview evaluator for the authenticated R293 cap and its original cone.
   Continuous definitions and their certificates remain the cited original sources.
   This reader never solves a primal field or invents a shoulder-cone seam. */
"use strict";
const BASE="bf5e0d8d767f1eb58a012865a5642cbbc1c88d9ca7d1906af3bbf25af4d7ecb9";
const ASSETS="13eccad9d1081df5dcd01395ef43449c7c2cede5fbb4c7f0cfcd5878f610fcbe";
const PRIMITIVE="2ae66f1f15d978f9a77ea06d77f2cbdb37f04383121bf7650bf9746cb7d98fb9";
const dot=(a,b)=>a.reduce((s,x,k)=>s+x*b[k],0),add=(a,b)=>a.map((x,k)=>x+b[k]),sub=(a,b)=>a.map((x,k)=>x-b[k]),scale=(a,c)=>a.map(x=>c*x);
const cross=(a,b)=>a.map((_,j)=>a[(j+1)%3]*b[(j+2)%3]-a[(j+2)%3]*b[(j+1)%3]);
const HLEFT=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5]];
const HRIGHT=[[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]];
function polynomial(a,t,d=0){let x=0;for(let i=a.length-1;i>=d;i--){let c=a[i];for(let k=0;k<d;k++)c*=i-k;x=x*t+c;}return x;}
function hermite(a,b,h){const v=a[0],d=h*a[1],dd=h*h*a[2]/2,D=b[0]-v-d-dd,V=h*b[1]-d-2*dd,A=h*h*b[2]-2*dd;return[v,d,dd,10*D-4*V+A/2,-15*D+7*V-A,6*D-3*V+A/2];}
function splitNormal(v,n){const N=scale(n,dot(v,n));return {normal:N,tangent:sub(v,N)};}
function unitNormal(jet){const n=cross(jet[1],jet[2]),l=Math.hypot(...n);if(!(l>0&&Number.isFinite(l)))throw Error("Degenerate finite reference normal");return scale(n,1/l);}
function bridgeCorrection(delta,n,distance,widths,sign,order=0){
 if(delta.length!==3||widths.length!==3||![1,-1].includes(sign)||![0,1,2].includes(order))throw Error("Complete physical Hermite correction required");
 const parts=delta.map(v=>splitNormal(v,n));let answer=[0,0,0];
 for(let j=0;j<3;j++)for(const kind of["normal","tangent"]){const width=widths[j][kind],t=sign*distance/width;if(!(width>0))throw Error("Nonpositive physical width");if(t<0||t>1)continue;
  answer=add(answer,scale(parts[j][kind],sign**(j+order)*width**(j-order)*polynomial(HLEFT[j],t,order)));
 }
 return answer;
}
function makeSeries(values,fft){
 const n=values.length,re=Float64Array.from(values),im=new Float64Array(n);fft(re,im,false);
 const size=(Math.abs(re[0])+Math.abs(re[n/2])+2*Array.from(re.slice(1,n/2),(v,k)=>Math.hypot(v,im[k+1])).reduce((a,b)=>a+b,0))/n;
 return {size,value(theta,order=0){let x=order?0:re[0];if(!order)x+=re[n/2]*Math.cos(n/2*theta);else x+=re[n/2]*(n/2)**order*Math.cos(n/2*theta+order*Math.PI/2);
  for(let k=1;k<n/2;k++){const a=k*theta+order*Math.PI/2;x+=2*k**order*(re[k]*Math.cos(a)-im[k]*Math.sin(a));}return x/n;}};
}
function createCapEvaluator(assetDirectory,primitiveDirectory){
 const fs=require("node:fs"),path=require("node:path"),zlib=require("node:zlib"),crypto=require("node:crypto"),{rationalHelpers}=require("./sample_registered_shoulder_trial.cjs"),Q=rationalHelpers();
 const hash=b=>crypto.createHash("sha256").update(b).digest("hex"),read=p=>JSON.parse(fs.readFileSync(p)),checked=(p,sha)=>{const b=fs.readFileSync(p);if(hash(b)!==sha)throw Error("Different paid preview asset "+p);return JSON.parse(b);};
 const assets=checked(path.join(assetDirectory,"assets.json"),ASSETS),primitive=checked(path.join(primitiveDirectory,"primitive-preview.json"),PRIMITIVE);
 if(assets.identity.canonical!==BASE||primitive.fixed_metric_sha256!=="c9ab14177a91a7cd49d5ba95f401032abee0d36fb0c2a9395ab4087d480a5159")throw Error("Different fixed candidate or deep metric");
 const component=Object.fromEntries(Object.entries(assets.cap_components).map(([name,item])=>[name,checked(path.join(assetDirectory,"own-cap",name),item.sha256)]));
 const inDir=path.join(assetDirectory,"inputs"),rawPath=path.join(inDir,"raw-original.json"),geoPath=path.join(inDir,"macro-metric.json"),controlPath=path.join(inDir,"parameters/keep-shared-cap/joint-full72-axis-return-cap.json");
 const data=require("./common_cap_quintic_trial.cjs").load(rawPath,geoPath,controlPath),fieldBytes=zlib.gunzipSync(fs.readFileSync(path.join(inDir,"quintic.json.gz"))),w=JSON.parse(fieldBytes);
 if(hash(fieldBytes)!==assets.identity.cap_field||data.identity.canonical!==BASE||data.identity.control!==assets.identity.cap_control||data.identity.shared!==assets.identity.shared)throw Error("Different original cap words");
 require("./common_cap_quintic_trial.cjs").validate(w,data.identity);
 const chart=checked(path.join(assetDirectory,"cartan-preview.json"),assets.cartan_preview_sha256),kernel=require("./raw100_inward_height.cjs"),hex=kernel.hex,{capTerms,polynomialTrace}=require("./common_cap_cartesian_development.cjs"),terms=capTerms(data.control.polar_delta_hex.map(hex)),R=hex(data.raw.R_hex),S=Math.sqrt(1+hex(data.raw.W_hex)**2),zmean=hex(data.raw.z_mean_hex);
 if(chart.identity.field!==assets.identity.cap_field||chart.identity.canonical!==BASE||chart.angles!==1024||chart.splits!==4||chart.requested_angles.length!==128||!chart.transparent_same_node_baseline)throw Error("Different paid finite Cartan samples");
 const macroOrigin=terms[2].filter(([a,b])=>a===0&&b===0).reduce((s,[a,b,c])=>s+c,0),r0=Q.num(Q.rat(primitive.radial_zero_macro)),K=Q.num(Q.rat(primitive.original_K));
 const primitiveRows=new Map(primitive.rows.map(q=>[q.radius_exact,q])),poleRow=primitiveRows.get("0"),midpoint=word=>Q.num(Q.div(Q.add(Q.rat(word[0]),Q.rat(word[1])),[2n,1n])),poleOffset=midpoint(poleRow.rotational_height_from_macro_zero),rho=midpoint(primitive.true_cuff_bounds);
 const a=.018,b=.2566,collar=component["collar.json"],innerWidths=component["inner-bridge.json"].widths,outerWidths=component["outer-bridge.json"].widths;
 function parseWidths(v,side){
  if(!Array.isArray(v)||v.length!==6)throw Error("Missing actual "+side+" bridge width records");
  const out=Array.from({length:3},()=>({}));
  for(const row of v){if(![0,1,2].includes(row.d)||!["normal","tangent"].includes(row.type)||!Array.isArray(row.width)||row.width.length!==2||out[row.d][row.type]!==undefined)throw Error("Unknown actual bridge width schema");
   const word=Q.word(Q.rat(row.width.join("/")));if(Q.cmp(Q.rat(word),[0n,1n])<=0)throw Error("Nonpositive actual bridge width");out[row.d][row.type]=Q.num(Q.rat(word));out[row.d][row.type+"_exact"]=word;
  }
  if(out.some(row=>row.normal===undefined||row.tangent===undefined))throw Error("Incomplete actual bridge widths");return out;
 }
 const IW=parseWidths(innerWidths,"inner"),OW=parseWidths(outerWidths,"outer"),chartCache=new Map();
 function angleIndex(u){let x=((u/(2*Math.PI))%1+1)%1*128,j=Math.round(x),v=j*2*Math.PI/128;return Math.abs(x-j)<=64*Number.EPSILON*Math.max(1,Math.abs(x))?(j%128):null;}
 for(let j=0;j<128;j++){const sample=chart.samples[j],points=new Map(chart.points.filter(p=>angleIndex(p.theta)===j).map(p=>[p.index,p.point]));if(points.size!==chart.original_node_indices.length)throw Error("Incomplete paid radial samples");chartCache.set("grid:"+j,{sample,points});}
 let fallback=null;
 function cartan(u){
  const j=angleIndex(u),key=j===null?"angle:"+String(u):"grid:"+j;if(chartCache.has(key))return chartCache.get(key);
  if(!fallback)fallback=require("./sample_registered_cap_chart.cjs").factory(w,data.raw,data.geo,{angles:1024,splits:4});
  const q=fallback([u],chart.original_node_indices),value={sample:q.samples[0],points:new Map(q.points.map(p=>[p.index,p.point]))};chartCache.set(key,value);return value;
 }
 const radialIndex=new Map(chart.original_node_indices.map(i=>[Q.word(Q.rat(w.radial[i].join("/"))),i])),collarCache=new Map(),coneCache=new Map();
 const tick=x=>Math.round(x*2**110)/2**110,knots=collar.knots.map(x=>x===.28?Q.rat("7/25"):x===.285?Q.rat("57/200"):Q.binary(x));
 function collarTrace(radius,u){
  const r=typeof radius==="string"?Q.rat(radius):Q.binary(radius);let i=0;while(i+2<knots.length&&Q.cmp(r,knots[i+1])>0)i++;
  if(Q.cmp(r,knots[0])<0||Q.cmp(r,knots.at(-1))>0)throw Error("Outside authenticated finite collar");
  const width=Q.sub(knots[i+1],knots[i]),h=Q.num(width),t=Q.num(Q.div(Q.sub(r,knots[i]),width)),rv=Q.num(r),g=Array.from({length:6},()=>[0,0,0]);
  for(let axis=0;axis<3;axis++)for(let k=0;k<collar.axes[axis][i][0].length;k++){
   const mode=2*k+(axis===2?0:1),key=i+":"+axis+":"+k;let p=collarCache.get(key);
   if(!p){p=hermite(collar.axes[axis][i].map(v=>tick(v[k])),collar.axes[axis][i+1].map(v=>tick(v[k])),h);collarCache.set(key,p);}
   const z=polynomial(p,t),zr=polynomial(p,t,1)/h,zrr=polynomial(p,t,2)/(h*h),c=axis===1?Math.sin(mode*u):Math.cos(mode*u),dc=mode*(axis===1?Math.cos(mode*u):-Math.sin(mode*u));
   for(const [j,v]of[z*c,zr*c,z*dc,zrr*c,zr*dc,-mode*mode*z*c].entries())g[j][axis]+=v;
  }
  const co=Math.cos(u),si=Math.sin(u),ident=[[rv*co,rv*si,zmean],[co,si,0],[-rv*si,rv*co,0],[0,0,0],[-si,co,0],[-rv*co,-rv*si,0]];
  return g.map((v,j)=>add(v,ident[j]));
 }
 function coneAt(radius,u){
  const r=typeof radius==="string"?Q.num(Q.rat(radius)):radius,key=String(r);let value=coneCache.get(key);
  if(!value){
   const rows=require("./analytic_raw_cone_derivatives.cjs").rightPortDirection(data.raw,0,r,null,1024).base.values,fft=kernel.lattice(1024).fft;
   const ph=makeSeries(rows.map((v,j)=>v[0]-2*Math.PI*j/1024),fft),jets=Array.from({length:6},(_,j)=>Array.from({length:3},(_,k)=>makeSeries(rows.map(v=>j===0?v[4][k]:j===1?-S*v[5][k]:j===2?v[6][k]:j===3?S*S*v[7][k]:j===4?-S*v[8][k]:v[9][k]),fft)));
   value={phase:ph,jets};coneCache.set(key,value);
  }
  let theta=u,lo=u-value.phase.size,hi=u+value.phase.size;
  for(let n=0;n<60;n++){const err=theta+value.phase.value(theta)-u,der=1+value.phase.value(theta,1);if(!(der>0))throw Error("Finite cone material map lost monotonicity");if(Math.abs(err)<=16*Number.EPSILON*(1+Math.abs(u)))return value.jets.map(row=>row.map(q=>q.value(theta)));
   if(err<0)lo=theta;else hi=theta;const t=theta-err/der;theta=t>lo&&t<hi?t:(lo+hi)/2;}
  throw Error("Finite cone angular inverse failed");
 }
 function macroPoint(r,u){const x=r*Math.cos(u),y=r*Math.sin(u);return terms.map(row=>row.reduce((s,[p,q,c])=>s+c*x**p*y**q,0));}
 function J(r){return K*(r*r/2-r**4/(6*R*R)+r**6/(30*R**4));}
 function deepPoint(label,r,u){
  const row=primitiveRows.get(Q.word(Q.rat(label)));if(!row)throw Error("Deep preview requires one of the authenticated primitive radii");
  const z=midpoint(row.rotational_height_from_macro_zero),base=[r*Math.cos(u),r*Math.sin(u),macroOrigin+z],t=r?Math.max(0,Math.min(1,Math.log(r/rho)/6)):0,H=t*t*t*(10-15*t+6*t*t),reference=[base[0],base[1],macroOrigin-J(r)],delta=sub(macroPoint(r,u),reference);
  return add(base,scale(delta,H));
 }
 function bridged(baseJet,endReference,endActual,r,radius,widths,sign){
  return add(baseJet[0],bridgeCorrection([0,1,3].map(j=>sub(endActual[j],endReference[j])),unitNormal(endReference),r-radius,widths,sign));
 }
 function collarWithLift(label,r,u){
  let point=collarTrace(label,u)[0],end=collarTrace(Q.word(Q.hex(data.raw.R_hex)),u),target=coneAt(R,u),widths=[.01,.002,.0004];
  for(let j=0;j<3;j++){const t=(r-(R-widths[j]))/widths[j];if(t<0||t>1)continue;point=add(point,scale(sub(target[[0,1,3][j]],end[[0,1,3][j]]),widths[j]**j*polynomial(HRIGHT[j],t)));}
  return point;
 }
 function point(radiusExact,u){
  const label=Q.word(Q.rat(radiusExact)),rq=Q.rat(label),r=Q.num(rq);if(Q.cmp(rq,[0n,1n])<0)throw Error("Negative material radius");
  if(Q.cmp(rq,Q.rat(primitive.radial_zero_macro))<0)return deepPoint(label,r,u);
  if(Q.cmp(rq,Q.rat("9/500"))<0)return bridged(polynomialTrace(terms,r,u),polynomialTrace(terms,a,u),cartan(u).sample.inner.base,r,a,IW,-1);
  if(Q.cmp(rq,Q.rat("1283/5000"))<=0){const i=radialIndex.get(label);if(i===undefined)throw Error("Cap preview requires an authenticated original radial node");return cartan(u).points.get(i).slice();}
  if(Q.cmp(rq,Q.hex(data.raw.R_hex))<0){const base=collarTrace(label,u);let p=bridged(base,collarTrace("1283/5000",u),cartan(u).sample.outer.base,r,b,OW,1);
   const lifted=collarWithLift(label,r,u);return add(p,sub(lifted,base[0]));}
  return coneAt(r,u)[0];
 }
 return {identity:{canonical:BASE,cap_field:assets.identity.cap_field,assets:ASSETS,primitive:PRIMITIVE},
  poleHeight:macroOrigin+poleOffset,point,coneAt,collarTrace,macroPoint,cartan,innerWidths:IW,outerWidths:OW,
  data:{raw:data.raw,geometry:data.geo,terms,primitive,chart,collar},scope:"Finite authenticated cap/cone preview only; common exterior displacement is deliberately applied by the assembled provider once. No shoulder seam, final closure, or total floating point enclosure is supplied."};
}
module.exports={BASE,ASSETS,PRIMITIVE,HLEFT,HRIGHT,polynomial,hermite,splitNormal,unitNormal,bridgeCorrection,makeSeries,createCapEvaluator};
