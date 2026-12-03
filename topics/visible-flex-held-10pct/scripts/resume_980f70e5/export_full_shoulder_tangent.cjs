"use strict";
// Export one original Schur solve, its nodal directions and the exact inputs
// of the original Cartesian reader. Generated arrays stay outside git.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),zlib=require('node:zlib');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const read=p=>JSON.parse(fs.readFileSync(p));
function main(argv){
 const [sourceDir,jointFile,fieldFile,edgeFile,outDir]=argv;
 if(!outDir)throw Error('source-directory joint.json field.json original-edge.json output-directory');
 const src=path.resolve(sourceDir),get=f=>require(path.join(src,f)),out=path.resolve(outDir);
 fs.mkdirSync(out,{recursive:true});
 const shared=get('shared_raw_shoulder.cjs'),{endpointResponse}=get('free_raw_joint_schur.cjs'),{structuredSolve}=get('structured_shoulder_linear.cjs'),{freeGeometry}=get('free_equator_geometry.cjs'),{runAxes}=get('terminal_shoulder_axis_response.cjs'),{rightPortDirection}=get('analytic_raw_cone_derivatives.cjs');
 const joint=read(jointFile),saved=read(fieldFile),edge=read(edgeFile),{field,binding}=saved,input={};
 for(const [k,f]of Object.entries({raw:'keep-shared-cap/raw-100.json',support:'keep-shared-shoulder/equator-support.json',fixed:'keep-shoulder/fixed-target.json',physical:'keep-shoulder/physical.json'})){
  const bytes=fs.readFileSync(path.join(src,'parameters',f));
  if(sha(bytes)!==joint.inputs[k]||sha(bytes)!==binding.inputs[k])throw Error('Changed original '+k);
  input[k]=JSON.parse(bytes);
 }
 const {raw,support,fixed}=input;
 for(const [side,words]of Object.entries(joint.words))for(const [m,w]of Object.entries(words)){
  const index=(side==='z_even_cos_hex'?raw.even:raw.odd).indexOf(+m);if(index<0)throw Error('Absent raw mode');raw[side][index]=w;
 }
 const signature=[raw.R_hex,raw.W_hex,raw.z_mean_hex,raw.odd,raw.even,raw.x_odd_cos_hex,raw.y_odd_sin_hex,raw.z_even_cos_hex];
 const id=sha(JSON.stringify(signature)+'\n');
 if(id!==joint.canonical_sha256||binding.raw!==id||edge.binding.raw!==id||edge.field_sha256!==sha(fs.readFileSync(fieldFile))||binding.equator!=='free'||field.dense||field.final.f>2e-10||field.z.some(x=>x!==0))throw Error('Not the identical original free field');
 const K=field.K,d=2*K+1,modes=Array.from({length:36},(_,i)=>2*i+2),count=edge.rays,sub=edge.minimum_RK4_substeps||6;
 if(count!==1024)throw Error('Require the paid 1024-ray original edge');
 const columns=[...modes.map(m=>['z',m]),...modes.map(m=>['p',m])];
 const units=columns.map(([type,m])=>m>=64?(type==='z'?1e-13:1e-14):m>=50?(type==='z'?1e-11:1e-13):(type==='z'?1e-9:1e-11));
 const control=Array(K).fill(0);
 for(const [m,w]of Object.entries(joint.support_delta_hex)){const i=support.core_frequencies.indexOf(+m);if(i<0||i>=K)throw Error('Missing support');control[i]=shared.hex(w);}
 if(control.some((x,i)=>x!==field.c[i]))throw Error('Different original support');
 const body=shared.audit(field,support,raw,fixed,count,sub,x=>x,freeGeometry),free=freeGeometry(support,field.y[0],body.u,shared.hex),pr=body.pr;
 if(body.u.some((x,i)=>x!==edge.u[i]))throw Error('Original material labels changed');
 const q0=new Float64Array(32768),q1=q0.slice(),ww=2*Math.PI/q0.length,c=support.core_coefficients_hex.map(shared.hex),freq=support.core_frequencies;
 for(let i=0;i<q0.length;i++)for(let j=0;j<freq.length;j++){
  const t=i*ww,w=(1-freq[j]**2)*c[j];q0[i]+=w*Math.sin(freq[j]*t)/freq[j];q1[i]+=w*Math.cos(freq[j]*t);
 }
 function qdata(t){
  const base=t/ww,lo=Math.floor(base),f=base-lo,a=(lo%q0.length+q0.length)%q0.length,b=(a+1)%q0.length;
  return [(1-f)**2*(1+2*f)*q0[a]+f*(1-f)**2*ww*q1[a]+f*f*(3-2*f)*q0[b]+f*f*(f-1)*ww*q1[b],6*f*(f-1)*(q0[a]-q0[b])/ww+(1-4*f+3*f*f)*q1[a]+(3*f*f-2*f)*q1[b]];
 }
 const ng=12*K+32,pa=Array.from({length:ng},(_,j)=>2*Math.PI*(j+.37)/ng),projection={angles:pa,phase:pa.map(qdata),S:pa.map(t=>Array.from({length:K},(_,k)=>Math.sin(2*(k+1)*t))),C:pa.map(t=>Array.from({length:K+1},(_,k)=>Math.cos(2*k*t)))};
 const profiles=field.grid.slice(0,-1).map((t,i)=>{
  const h=field.grid[i+1]-t,n=Math.max(sub,Math.ceil(h/.001));
  return {parts:n,at:Array.from({length:2*n+1},(_,j)=>pr.at(t+(j/(2*n))*h))};
 });
 const tail={columns:columns.map(x=>x.join('')),M:[],N:[]},portData=new Float64Array(columns.length*count*22);let right;
 const radius=pr.at(field.grid.at(-1))[0],portSource=sha(fs.readFileSync(path.join(src,'analytic_raw_cone_derivatives.cjs')));
 // Complete and checkpoint each column before allocating the original Schur
 // factors. A stopped export can reuse every completed analytic raw column.
 for(let j=0;j<columns.length;j++){
  const col=columns[j],file=path.join(out,'port-'+col.join('')+'.json.gz');
  const key={canonical:id,column:col,radius,count,unit:units[j],source:portSource};let cache;
  if(fs.existsSync(file)){
   cache=JSON.parse(zlib.gunzipSync(fs.readFileSync(file)));if(JSON.stringify(cache.key)!==JSON.stringify(key))throw Error('Foreign raw port checkpoint');
  }else{
   const v=rightPortDirection(raw,96,radius,col,count);
   cache={key,M:Array.from(v.derivative.M),N:Array.from(v.derivative.N),base:{M:Array.from(v.base.M),N:Array.from(v.base.N)},
          data:v.derivative.values.flatMap(row=>row.flat().map(x=>x*units[j])),...(j===0?{right:v.base.values}:{})};
   fs.writeFileSync(file+'.partial',zlib.gzipSync(Buffer.from(JSON.stringify(cache)+'\n')));fs.renameSync(file+'.partial',file);
  }
  if(!tail.base){tail.base=cache.base;right=cache.right;}
  tail.M.push(cache.M);tail.N.push(cache.N);portData.set(cache.data,j*count*22);
  process.stderr.write('original raw column '+(j+1)+'/72 checkpointed\n');
  if(global.gc)global.gc();
 }
 fs.writeFileSync(path.join(out,'port-directions.f64.gz'),zlib.gzipSync(Buffer.from(portData.buffer)));
 let providerIndex=0;
 function provider(raw,k,r,col){
  const j=providerIndex++;if(r!==radius||col.join('')!==columns[j].join(''))throw Error('Wrong cached raw port');
  return {M:tail.M[j].slice(0,k),N:tail.N[j].slice(0,k+1)};
 }
 let axes;
 const endpoint=shared.originalFull(support,raw,fixed,K,edge.radial,control,field,null,ctx=>endpointResponse(ctx,modes,(state,directions,cols)=>{
  const data=new Float64Array(directions.length*columns.length);
  for(let i=0;i<directions.length;i++)for(let j=0;j<columns.length;j++)data[i*columns.length+j]=directions[i][j]*units[j];
  const binary=Buffer.from(data.buffer,data.byteOffset,data.byteLength);
  fs.writeFileSync(path.join(out,'directions.f64.gz'),zlib.gzipSync(binary));
  axes=runAxes(state,directions,cols,pr.at,6);axes.columnScale=units;
  axes.scaled_jacobian=axes.jacobian.map(row=>row.map((v,j)=>v*units[j]));
 },provider),freeGeometry,structuredSolve);
 const identity={binding,field_sha256:sha(fs.readFileSync(fieldFile)),edge_sha256:sha(fs.readFileSync(edgeFile)),joint_sha256:sha(fs.readFileSync(jointFile)),count,sub,K,columns,units,source:sha(fs.readFileSync(__filename)),sources:Object.fromEntries(['shared_raw_shoulder.cjs','free_raw_joint_schur.cjs','free_equator_geometry.cjs','analytic_raw_cone_derivatives.cjs'].map(f=>[f,sha(fs.readFileSync(path.join(src,f)))]))};
 const bundle={identity,grid:field.grid,y:field.y,fy:body.fy.map(x=>Array.from(x)),u:body.u,meanShift:body.meanShift,free,projection,profileNodes:field.grid.map(t=>pr.at(t)),profiles,warp:{q0:Array.from(q0),q1:Array.from(q1),width:ww},equator:{frequencies:freq,coefficients:c},right,edge};
 fs.writeFileSync(path.join(out,'state.json.gz'),zlib.gzipSync(Buffer.from(JSON.stringify(bundle)+'\n')));
 fs.writeFileSync(path.join(out,'response.json'),JSON.stringify({...identity,endpoint,axis6:axes,cone:tail})+'\n');
 console.log(JSON.stringify({raw:id,out,original_residual:endpoint.interior,files:Object.fromEntries(['directions.f64.gz','port-directions.f64.gz','state.json.gz','response.json'].map(f=>[f,sha(fs.readFileSync(path.join(out,f)))]))}));
}
if(require.main===module)main(process.argv.slice(2));
module.exports={main};
