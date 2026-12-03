'use strict';
function verify(core,rule,support,rawInput,joint,fixed,options={}){
 const K=options.order||12,radial=options.radial||145,end=1.5949426040405668,raw=JSON.parse(JSON.stringify(rawInput));
 for(const [component,words]of Object.entries(joint.words))for(const [mode,word]of Object.entries(words)){
  const modes=component==='z_even_cos_hex'?raw.even:raw.odd;const i=modes.indexOf(+mode);if(i<0)throw Error('Unknown raw word');raw[component][i]=word;
 }
 const signature=[raw.R_hex,raw.W_hex,raw.z_mean_hex,raw.odd,raw.even,raw.x_odd_cos_hex,raw.y_odd_sin_hex,raw.z_even_cos_hex];
 if(options.hash&&options.hash(JSON.stringify(signature)+'\n')!==joint.canonical_sha256)throw Error('Different complete original curve');
 const profile=core.makeProfile(fixed),grid=[...new Set([...Array.from({length:radial+1},(_,i)=>i*end/radial),.8,...profile.knots.filter(x=>x>0&&x<end)])].sort((a,b)=>a-b),d=2*K+1;
 const control=Array(K).fill(0);for(const [mode,word]of Object.entries(joint.support_delta_hex)){const i=support.core_frequencies.indexOf(+mode);if(i<0||i>=K)throw Error('Unsupported original support word');control[i]=core.hex(word);}
 const y=grid.map(t=>{const [r,rp]=profile.at(t),row=Array(d).fill(0);row[K]=-r*Math.sqrt(1-rp*rp);return row;});
 const prior={K,grid,y,c:control,z:Array(K).fill(0)},selected=new Set([0,Math.floor((grid.length-2)/2),grid.length-2]),results=[];let index=0;
 const maximum=a=>a.reduce((m,v)=>Math.max(m,Math.abs(v)),0),difference=(a,b)=>maximum(a.map((v,i)=>v-b[i]));
 function probe(args,base,i){
  const h=args.t1-args.t0,c=rule.c,A=rule.A,n=2*d;
  const D0=Float64Array.from({length:d},(_,k)=>{const m=k<K?k+1:k-K+1;return 2e-4*Math.sin(1.37*(k+1))/(m*m);});
  const D1=Float64Array.from({length:d},(_,k)=>{const m=k<K?k+1:k-K+1;return 2e-4*Math.cos(.91*(k+2))/(m*m);});
  const action=(matrix,vector)=>Float64Array.from({length:d},(_,r)=>vector.reduce((v,x,k)=>v+matrix[r*d+k]*x,0));
  const F0=action(args.left.A,D0),F1=action(args.right.A,D1),J=base.stage_y.map((v,a)=>args.evaluate(v,args.t0+c[a+1]*h,true).A);
  const S=new Float64Array(n*n),rhs=new Float64Array(n);
  for(let a=0;a<2;a++)for(let k=0;k<d;k++){
   const row=a*d+k;rhs[row]=D0[k]+h*A[a+1][0]*F0[k]+h*A[a+1][3]*F1[k];
   for(let b=0;b<2;b++)for(let l=0;l<d;l++)S[row*n+b*d+l]=+(a===b&&k===l)-h*A[a+1][b+1]*J[b][k*d+l];
  }
  const derivative=rule.luSolve(rule.luFactor(S,n),rhs,1),bubble=[new Float64Array(d),new Float64Array(d)];
  const hermite=(t,k)=>(1-t)**2*(1+2*t)*D0[k]+t*(1-t)**2*h*F0[k]+t*t*(3-2*t)*D1[k]+t*t*(t-1)*h*F1[k];
  for(let k=0;k<d;k++){
   const p=(derivative[k]-hermite(c[1],k))/(c[1]*c[1]*(1-c[1])**2),q=(derivative[d+k]-hermite(c[2],k))/(c[2]*c[2]*(1-c[2])**2);
   bubble[1][k]=(q-p)/(c[2]-c[1]);bubble[0][k]=p-c[1]*bubble[1][k];
  }
  const tests=[];
  for(const scale of [8,4,2]){
   const displaced=sign=>rule.lobatto6Cell({...args,y0:Array.from(args.y0,(v,k)=>v+sign*scale*D0[k]),y1:Array.from(args.y1,(v,k)=>v+sign*scale*D1[k]),left:null,right:null,jacobian:false});
   const plus=displaced(1),minus=displaced(-1),stageFD=plus.stage_y.flatMap((row,j)=>Array.from(row,(v,k)=>(v-minus.stage_y[j][k])/(2*scale))),bubbleFD=plus.bubble.flatMap((row,j)=>Array.from(row,(v,k)=>(v-minus.bubble[j][k])/(2*scale)));
   tests.push({scale,stage_error:difference(stageFD,Array.from(derivative)),bubble_error:difference(bubbleFD,bubble.flatMap(v=>Array.from(v))),plus_residual:plus.stage_residual,minus_residual:minus.stage_residual});
  }
  results.push({cell:i,t0:args.t0,t1:args.t1,original_stage_residual:base.stage_residual,derivative_size:maximum(Array.from(derivative)),bubble_direction_size:maximum(bubble.flatMap(v=>Array.from(v))),tests,stage_ratios:[tests[0].stage_error/tests[1].stage_error,tests[1].stage_error/tests[2].stage_error],bubble_ratios:[tests[0].bubble_error/tests[1].bubble_error,tests[1].bubble_error/tests[2].bubble_error]});
 }
 function local(args){const i=index++,base=rule.lobatto6Cell(args);if(selected.has(i))probe(args,base,i);return base;}
 const original=core.originalFull(support,raw,fixed,K,radial,control,prior,null,ctx=>ctx.read(ctx.y,ctx.endpoints(ctx.co),1,true),()=>{},undefined,local);
 return {scope:'Original local Lobatto equations at rotational reference node data on the fixed original meridian; not a solved bf82 global BVP',order:K,radial,nodes:grid.length,prototype_global_row_peak:maximum(original.F),selected:results};
}
module.exports={verify};

if(require.main===module){
 const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),hash=data=>crypto.createHash('sha256').update(data).digest('hex');
 const src=path.resolve(process.argv[2]||__dirname),jointFile=process.argv[3]||path.join(src,'parameters/common-full-space-r256/keep-shared-shoulder/joint-full72-axis-return.json'),out=process.argv[4],joint=JSON.parse(fs.readFileSync(jointFile)),input={};
 for(const [key,name]of Object.entries({support:'keep-shared-shoulder/equator-support.json',fixed:'keep-shoulder/fixed-target.json',raw:'keep-shared-cap/raw-100.json',physical:'keep-shoulder/physical.json'})){
  const bytes=fs.readFileSync(path.join(src,'parameters',name));if(hash(bytes)!==joint.inputs[key])throw Error('Changed original '+key);input[key]=JSON.parse(bytes);
 }
 const result=verify(require(path.join(src,'shared_raw_shoulder.cjs')),require(path.join(src,'lobatto6_shoulder_cell.cjs')),input.support,input.raw,joint,input.fixed,{hash,order:Number(process.argv[5]||12),radial:Number(process.argv[6]||145)});
 result.source=hash(fs.readFileSync(__filename));result.original_sources=Object.fromEntries(['shared_raw_shoulder.cjs','lobatto6_shoulder_cell.cjs'].map(name=>[name,hash(fs.readFileSync(path.join(src,name)))]));result.joint=hash(fs.readFileSync(jointFile));result.canonical=joint.canonical_sha256;
 if(out)fs.writeFileSync(out,JSON.stringify(result,null,2)+'\n');else console.log(JSON.stringify(result));
}
