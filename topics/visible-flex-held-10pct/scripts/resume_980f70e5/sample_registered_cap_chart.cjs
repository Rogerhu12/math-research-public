/* Finite sampling adapter for the already paid original continuous-quintic cap.
   The default whole-chart algorithm is not edited.  A byte-guarded transparent
   callback records selected original radial nodes.  Off-grid angles use the
   trigonometric interpolants of its original initial arrays; these previews are
   not a continuous enclosure or a new surface definition. */
"use strict";
const ORIGINAL="17f35e5cbf765480a03787d9b6915d8b4ba00f4790ef84f04e688228442b6ee1";
function once(s,a,b){if(s.split(a).length!==2)throw Error("Changed original Cartan insertion point");return s.replace(a,b);}
function transform(s){
 s=once(s,'indices.some(i=>!Number.isInteger(i)||i<0||i>=angles)','indices.some(i=>!Number.isFinite(i)||i<0||i>=angles)');
 const old='function at(q,j,kind){return [kind==="phase"?phase[j]:q.a[j]-q.a[angles/2]/2,q.d[j]+(kind==="phase"?1:0),q.dd[j],kind==="phase"?q.ha[j]:q.ha[j]-q.ha[angles/2]/2,q.hd[j],q.hdd[j]];}';
 const interp='const interpolationCache=new WeakMap(); function interpolateInitial(a,j){let c=interpolationCache.get(a);if(!c){const re=Float64Array.from(a),im=new Float64Array(angles);lat.fft(re,im,false);c=[re,im];interpolationCache.set(a,c);}const [re,im]=c,u=2*Math.PI*j/angles;let x=re[0]+re[angles/2]*Math.cos(Math.PI*j);for(let k=1;k<angles/2;k++)x+=2*(re[k]*Math.cos(k*u)-im[k]*Math.sin(k*u));return x/angles;}\n'+
 'function at(q,j,kind){if(Number.isInteger(j))return [kind==="phase"?phase[j]:q.a[j]-q.a[angles/2]/2,q.d[j]+(kind==="phase"?1:0),q.dd[j],kind==="phase"?q.ha[j]:q.ha[j]-q.ha[angles/2]/2,q.hd[j],q.hdd[j]];return [kind==="phase"?Math.PI/2+2*Math.PI*j/angles+interpolateInitial(q.a,j):interpolateInitial(q.a,j)-q.a[angles/2]/2,interpolateInitial(q.d,j)+(kind==="phase"?1:0),interpolateInitial(q.dd,j),kind==="phase"?interpolateInitial(q.ha,j):interpolateInitial(q.ha,j)-q.ha[angles/2]/2,interpolateInitial(q.hd,j),interpolateInitial(q.hdd,j)];}';
 s=once(s,old,interp);
 s=once(s,'const inner=observe(values(0,0,cs),phi,x,y);','const inner=observe(values(0,0,cs),phi,x,y);\n  if(options.onNode&&options.wantNode(0))options.onNode({theta,index:0,point:inner.base[0].slice()});');
 s=once(s,'   }\n  }\n  const outer=observe(values(p.length-1,1,cs),phi,x,y);',
 '   }\n   if(options.onNode&&options.wantNode(i+1)){const vv=values(i,1,cs);options.onNode({theta,index:i+1,point:[x[0],y[0],vv.z[0]]});}\n  }\n  const outer=observe(values(p.length-1,1,cs),phi,x,y);');
 return s;
}
function factory(w,raw,geo,options={}){
 const fs=require("node:fs"),crypto=require("node:crypto"),source=fs.readFileSync(require.resolve("./common_cap_cartan_full_jet.cjs"),"utf8"),sha=x=>crypto.createHash("sha256").update(x).digest("hex");
 if(sha(source)!==ORIGINAL)throw Error("Changed original closed-phase Cartan sampler");
 const full=new Function("require","module",transform(source)+"\nreturn fullChart;")(require,{exports:{}}),zero={jets:w.jets.map(n=>n.map(a=>a.map(()=>0))),base_shift:0};
 const angles=options.angles||1024,splits=options.splits||4;
 return function sample(theta,nodeIndices){
  if(!Array.isArray(theta)||!theta.length||!Array.isArray(nodeIndices)||nodeIndices.some(i=>!Number.isInteger(i)||i<0||i>=w.radial.length))throw Error("Original radial node indices required");
  const nodeSet=new Set(nodeIndices),indices=theta.map(u=>{let x=((u/(2*Math.PI))%1+1)%1*angles,k=Math.round(x);if(Math.abs(x-k)<1e-10)x=k;return x===angles?0:x;}),points=[];
  const value=full(w,raw,geo,zero,{angles,splits,indices,wantNode:i=>nodeSet.has(i),onNode:q=>points.push({...q,radius_exact:w.radial[q.index].join("/")})});
  if(points.length!==theta.length*nodeSet.size)throw Error("Missing original radial sample");
  return {original_source_sha256:ORIGINAL,angles,splits,requested_angles:theta,original_node_indices:[...nodeSet],samples:value.samples,points,
   scope:"Finite evaluations of the unchanged original field, recording only its actual radial nodes. Off-grid angular positions use original initial trigonometric interpolants; no new primal solve, rigorous point enclosure, or closed-surface certificate."};
 };
}
function run(rawPath,geoPath,controlPath,annulus,paidCartesian,out){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),sha=b=>crypto.createHash("sha256").update(b).digest("hex"),read=p=>JSON.parse(fs.readFileSync(p));
 const data=require("./common_cap_quintic_trial.cjs").load(rawPath,geoPath,controlPath),w=read(path.join(annulus,"quintic.json"));require("./common_cap_quintic_trial.cjs").validate(w,data.identity);
 const field=sha(fs.readFileSync(path.join(annulus,"quintic.json"))),paid=read(paidCartesian),canonical="bf5e0d8d767f1eb58a012865a5642cbbc1c88d9ca7d1906af3bbf25af4d7ecb9";
 if(field!=="47297f5f5c5a04616143ed35e617bf4c2ebf9f1998099cd7abe4f69381bf157a"||data.identity.canonical!==canonical||paid.identity.canonical!==canonical||paid.identity.field!==field||paid.identity.angles!==1024||paid.identity.splits!==2||paid.identity.sources["common_cap_cartan_full_jet.cjs"]!==ORIGINAL)throw Error("Different paid cap or original finite reader");
 const q=[0,128,256],base=factory(w,data.raw,data.geo,{angles:1024,splits:2})(q.map(j=>j*2*Math.PI/1024),[0,w.radial.length-1]);
 const zero={jets:w.jets.map(n=>n.map(a=>a.map(()=>0))),base_shift:0},original=require("./common_cap_cartan_full_jet.cjs").fullChart(w,data.raw,data.geo,zero,{angles:1024,splits:2,indices:q});
 const mismatches=[];
 for(let j=0;j<q.length;j++)for(const side of ["inner","outer"])for(let k=0;k<6;k++)for(let d=0;d<3;d++){
  const a=base.samples[j][side].base[k][d],b=paid.sides[side].actual[q[j]][k][d],c=original.samples[j][side].base[k][d];
  if(!Object.is(a,b)||!Object.is(a,c))mismatches.push({j:q[j],side,jet:k,axis:d,adapter:a,paid:b,unmodified:c,paid_difference:a-b,unmodified_difference:a-c});
 }
 const diagnostic={identity:data.identity,field,paid_runtime:paid.identity.runtime,current_runtime:{node:process.version,v8:process.versions.v8},q,adapter_equals_unmodified:mismatches.every(x=>Object.is(x.adapter,x.unmodified)),paid_equal:!mismatches.some(x=>!Object.is(x.adapter,x.paid)),mismatches,
  actual_source_sha256:Object.fromEntries(["common_cap_cartan_full_jet.cjs","raw100_inward_height.cjs","joint_radial_development.cjs","common_cap_quintic_trial.cjs"].map(n=>[n,sha(fs.readFileSync(require.resolve("./"+n)))]))};
 fs.mkdirSync(path.dirname(out),{recursive:true});fs.writeFileSync(out+".baseline-check.json",JSON.stringify(diagnostic)+"\\n");
 process.stdout.write(JSON.stringify({baseline_check:diagnostic,source_sha256:sha(fs.readFileSync(__filename))})+"\\n");
 if(!diagnostic.adapter_equals_unmodified||!diagnostic.paid_equal)throw Error("Changed paid original Cartesian endpoint bytes; exact differences preserved in baseline-check");

 const selected=[...new Set([0,...Array.from({length:Math.ceil((w.radial.length-1)/20)},(_,j)=>20*j),w.radial.length-1])].sort((a,b)=>a-b);
 const result=factory(w,data.raw,data.geo,{angles:1024,splits:4})(Array.from({length:128},(_,j)=>j*2*Math.PI/128),selected);
 Object.assign(result,{identity:{...data.identity,field,paid_cartesian:sha(fs.readFileSync(paidCartesian))},transparent_same_node_baseline:true,source_sha256:sha(fs.readFileSync(__filename))});
 fs.mkdirSync(path.dirname(out),{recursive:true});fs.writeFileSync(out,JSON.stringify(result)+"\n");
 process.stdout.write(JSON.stringify({canonical,field,sha256:sha(fs.readFileSync(out)),transparent_baseline:true,angular_rays:128,radial_nodes:selected.length,position_rows:result.points.length})+"\n");return result;
}
module.exports={ORIGINAL,transform,factory,run};
if(require.main===module)run(...process.argv.slice(2));
