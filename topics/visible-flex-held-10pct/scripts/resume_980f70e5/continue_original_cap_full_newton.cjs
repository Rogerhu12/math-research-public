/* Continue the unchanged cap equation with its complete original Jacobian.
   The old collocationTrial mean blocks are only a preconditioner here.
   Every accepted step must lower the original full-angle residual and keep B>0. */
"use strict";
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),zlib=require("node:zlib");
const {install,canonical}=require("./joint_cap_extended_dirichlet.cjs");
const {hash,words}=require("./joint_positive_height.cjs");
const encode=x=>JSON.stringify(x)+"\n",read=p=>JSON.parse(fs.readFileSync(p));
const sha=p=>crypto.createHash("sha256").update(fs.readFileSync(p)).digest("hex");
const digest=x=>crypto.createHash("sha256").update(x).digest("hex");
const ORIGINAL_JAC="6c1190f6c8f3f76e8b8894630999056f2a918c80596d1d5ec1c01e80d09ca9af";
const ORIGINAL_F="5366e9bdb6c45ae4b0344a5e3a05e12904ad1fdb1e50256d666a4802438c0fb0";
const dot=(a,b)=>{let v=0;for(let j=0;j<a.length;j++)v+=a[j]*b[j];return v;};
const norm=a=>Math.sqrt(dot(a,a));
const peak=a=>{let v=0;for(const x of a)v=Math.max(v,Math.abs(x));return v;};
function requireThat(ok,message){if(!ok)throw Error(message);}
function save(file,value,gzip=false){
 fs.mkdirSync(path.dirname(file),{recursive:true});
 const bytes=gzip?zlib.gzipSync(encode(value)):encode(value);
 fs.writeFileSync(file+".partial",bytes);fs.renameSync(file+".partial",file);
}
let factory;
function exactModel(v,raw,geo,angles){
 if(!factory){
  const file=require.resolve("./common_cap_quintic_tangent.cjs"),text=fs.readFileSync(file,"utf8");
  requireThat(digest(text)===ORIGINAL_JAC&&sha(require.resolve("./joint_quintic_equation.cjs"))===ORIGINAL_F,"Changed paid original F or full Jacobian");
  const marker=" return {base_residual:base.max,minimum_B:base.minden,angles:Nt,modes:M,cells:N,scale,apply,decode,encode,boundary,solve,centeredCheck};";
  requireThat(text.split(marker).length===2,"Original return observation point is not unique");
  const extension=`
 const forcing=new Float64Array(size);
 for(let pidx=0;pidx<points.length;pidx++)for(let k=0;k<Q;k++)forcing[pidx*Q+k]=base.rows[pidx].rhs[k];
 function newtonTrial(delta,step){
  const U=decode(delta),next=J.map((node,i)=>node.map((row,d)=>Float64Array.from(row,(x,k)=>d===0&&(i===0||i===N)?x:x+step*U[i][d][k])));
  const val=evaluate(next,false);let projected=0,changed=0;
  for(let pidx=0;pidx<points.length;pidx++)if(points[pidx].cell>=0)for(let k=0;k<Q;k++)projected=Math.max(projected,Math.abs(val.rows[pidx].rhs[k])/scale2);
  for(let i=0;i<=N;i++)for(let d=0;d<3;d++)for(let k=0;k<Q;k++)if(next[i][d][k]!==J[i][d][k])changed++;
  return {jets:next.map(node=>node.map(row=>Array.from(row,x=>-x))),maximum:val.max,minimum_B:val.minden,projected_max:projected,changed_words:changed};
 }
 return {base_residual:base.max,minimum_B:base.minden,angles:Nt,modes:M,cells:N,scale,scale2,apply,decode,encode,boundary,solve,centeredCheck,precondition,forcing,newtonTrial};
`;
  factory=new Function("require","module",text.replace(marker,extension)+"\nreturn module.exports.prepare;")(require,{exports:{}});
 }
 return factory(v,raw,geo,{angles});
}
function gmres(model,forcing,{tolerance=2e-11,restart=20,cycles=4,onIteration=null}={}){
 const size=forcing.length,initial=norm(forcing),correction=new Float64Array(size),history=[];
 requireThat(Number.isFinite(initial),"Nonfinite original Newton RHS");
 if(initial===0)return {direction:correction,relative:0,projected_residual:0,history};
 let residual=forcing.slice(),relative=1;
 for(let cycle=0;cycle<cycles&&relative>tolerance;cycle++){
  const beta=norm(residual),V=[residual.map(x=>x/beta)],P=[],H=Array.from({length:restart+1},()=>new Float64Array(restart)),G=new Float64Array(restart+1),cs=[],sn=[];
  G[0]=beta;let m=0;
  for(let k=0;k<restart;k++){
   const p=model.precondition(V[k]),v=model.apply(p).vector;P.push(p);
   for(let pass=0;pass<2;pass++)for(let j=0;j<=k;j++){const h=dot(v,V[j]);H[j][k]+=h;for(let i=0;i<size;i++)v[i]-=h*V[j][i];}
   H[k+1][k]=norm(v);if(H[k+1][k])V.push(v.map(x=>x/H[k+1][k]));
   for(let j=0;j<k;j++){const a=H[j][k],b=H[j+1][k];H[j][k]=cs[j]*a+sn[j]*b;H[j+1][k]=-sn[j]*a+cs[j]*b;}
   const a=H[k][k],b=H[k+1][k],n=Math.hypot(a,b);requireThat(n>0&&Number.isFinite(n),"Singular original Newton GMRES step");
   cs[k]=a/n;sn[k]=b/n;H[k][k]=n;H[k+1][k]=0;G[k+1]=-sn[k]*G[k];G[k]*=cs[k];m=k+1;
   if(onIteration)onIteration({cycle,iteration:k+1,estimated_relative:Math.abs(G[k+1])/initial});
   if(Math.abs(G[k+1])<=tolerance*initial||V.length<=k+1)break;
  }
  const y=new Float64Array(m);
  for(let j=m-1;j>=0;j--){let a=G[j];for(let k=j+1;k<m;k++)a-=H[j][k]*y[k];y[j]=a/H[j][j];for(let i=0;i<size;i++)correction[i]+=y[j]*P[j][i];}
  const applied=model.apply(correction).vector;
  residual=forcing.map((x,i)=>x-applied[i]);relative=norm(residual)/initial;
  history.push({cycle,steps:m,relative});
 }
 return {direction:correction,relative,projected_residual:peak(residual)/model.scale2,history};
}
function run(rawPath,geoPath,controlPath,inputPath,expectedSHA,out,stepsWord="6"){
 const steps=Number(stepsWord),inputBytes=fs.readFileSync(inputPath),parent=digest(inputBytes),original=JSON.parse(inputBytes),c=read(controlPath),shared=path.resolve(path.dirname(controlPath),c.shared_definition.file),geo=read(geoPath);
 requireThat(parent===expectedSHA&&Number.isSafeInteger(steps)&&steps>0,"Different paid field or Newton budget");
 const raw=install(read(rawPath),c,read(shared)),curve=hash(encode(canonical(raw))),angles=original.collocation.angular_nodes||original.collocation.angular_half_period_nodes,M=original.jets[0][0].length-1;
 requireThat(curve===original.canonical&&curve===c.complete_cartesian_words_sha256&&sha(controlPath)===original.control&&sha(shared)===original.shared&&sha(shared)===c.shared_definition.sha256&&sha(rawPath)===original.raw&&sha(geoPath)===original.geometry,"Different physical cap input");
 requireThat(Number.isInteger(Math.log2(angles))&&angles>3*M,"The full-J Newton continuation requires unaliased retained original rows");
 requireThat(original.collocation.history.at(-1)[1]>0,"The paid original field is not on the positive branch");
 fs.mkdirSync(out,{recursive:true});
 const identity={canonical:curve,control:sha(controlPath),shared:sha(shared),raw:sha(rawPath),geometry:sha(geoPath),parent_field:parent,parent_stored_jet:hash(words(original.jets.flat(2))),original_equation:ORIGINAL_F,original_full_jacobian:ORIGINAL_JAC,source:sha(__filename),cells:original.radial.length-1,cosine_order:M,angular_nodes:angles,fixed_height_trace_cutoff:96};
 const fieldPath=path.join(out,"quintic.json"),ledgerPath=path.join(out,"full-newton-ledger.json");
 let w=original,ledger={identity,attempts:[],accepted_values:[original.collocation.history.at(-1)],accepted_steps:0,scope:"Only the nonlinear solver changes: every row and positive branch, the complete physical input, both height traces and scalar mean are fixed. Full-angle and projected residuals remain distinct."};
 if(fs.existsSync(ledgerPath)){
  ledger=read(ledgerPath);requireThat(encode(ledger.identity)===encode(identity),"Different continuation checkpoint identity");
  if(fs.existsSync(fieldPath)){w=read(fieldPath);requireThat(w.canonical===curve&&w.control===identity.control&&w.shared===identity.shared,"Different saved physical field");}
 }else{fs.writeFileSync(fieldPath,inputBytes);save(ledgerPath,ledger);}
 for(let iteration=ledger.attempts.length;iteration<steps;iteration++){
  let model=exactModel({rat:w.radial,jets:w.jets},raw,geo,angles);
  requireThat(model.base_residual===w.collocation.history.at(-1)[0]&&model.minimum_B===w.collocation.history.at(-1)[1],"Original residual replay changed");
  const old=model.base_residual,row={iteration,input_field:sha(fieldPath),input_stored_jet:hash(words(w.jets.flat(2))),full_angle_before:old,projected_before:peak(model.forcing)/model.scale2,minimum_B_before:model.minimum_B, trials:[]};
  if(old<1e-11){ledger.tolerance_already_reached=true;break;}
  const solved=gmres(model,model.forcing,{onIteration:q=>{if(q.iteration===1||q.iteration%5===0)console.log(encode({stage:"original_full_newton_linear",iteration,...q}).trim());}});
  row.linear={relative:solved.relative,projected_residual:solved.projected_residual,history:solved.history};
  requireThat(solved.relative<1e-8&&solved.direction.every(Number.isFinite),"The true original Newton linear system did not solve");
  const directionPath=path.join(out,"newton-direction-"+iteration+".json.gz");
  save(directionPath,{identity,input_field:row.input_field,scale:model.scale,scaled_direction:Array.from(solved.direction),linear:row.linear},true);row.direction_gzip_sha256=sha(directionPath);
  let accepted=null;
  for(let step=1;step>=1/32;step/=2){
   const trial=model.newtonTrial(solved.direction,step),receipt={step,full_angle_max:trial.maximum,projected_max:trial.projected_max,minimum_B:trial.minimum_B,changed_words:trial.changed_words};
   row.trials.push(receipt);console.log(encode({stage:"original_full_newton_actual_trial",iteration,...receipt}).trim());
   if(trial.minimum_B>0&&trial.maximum<old){accepted={trial,step};break;}
  }
  row.accepted=Boolean(accepted);ledger.attempts.push(row);
  if(!accepted){ledger.stopped="No step in the original full-angle positive-branch line search decreased the original maximum";save(ledgerPath,ledger);break;}
  const trial=accepted.trial;
  for(const i of [0,w.jets.length-1])requireThat(encode(trial.jets[i][0])===encode(original.jets[i][0]),"A Newton step changed a fixed boundary height word");
  ledger.accepted_values.push([trial.maximum,trial.minimum_B]);ledger.accepted_steps++;
  w={...original,jets:trial.jets,collocation:{input_jet:identity.parent_stored_jet,cosine_order:M,angular_nodes:angles,maximum_steps:steps,history:ledger.accepted_values,method:"complete original Jacobian GMRES Newton with the original full-angle line search",original_equation:ORIGINAL_F,original_full_jacobian:ORIGINAL_JAC},newton_continuation:{identity,parent_collocation:original.collocation,accepted_steps:ledger.accepted_steps}};
  const memory=w.jets.flat(2);save(fieldPath,w);w=read(fieldPath);const stored=w.jets.flat(2);let negativeZeroWords=0;
  requireThat(memory.length===stored.length,"Saved Newton field changed dimension");
  for(let j=0;j<memory.length;j++)if(!Object.is(memory[j],stored[j])){requireThat(Object.is(memory[j],-0)&&Object.is(stored[j],0),"Saved Newton field changed a nonzero word");negativeZeroWords++;}
  save(path.join(out,"quintic-identity.json"),{memory_jet:hash(words(memory)),stored_jet:hash(words(stored)),negative_zero_words:negativeZeroWords});
  row.output_field=sha(fieldPath);row.output_stored_jet=hash(words(stored));save(ledgerPath,ledger);
  console.log(encode({stage:"original_full_newton_accepted",iteration,step:accepted.step,field:row.output_field,F:trial.maximum,minimum_B:trial.minimum_B}).trim());
  model=null;if(typeof globalThis.gc==="function")globalThis.gc();
 }
 ledger.output_field=sha(fieldPath);ledger.output_stored_jet=hash(words(w.jets.flat(2)));ledger.final=w.collocation.history.at(-1);ledger.below_original_iteration_tolerance=ledger.final[0]<1e-11;ledger.geometrical_field_changed=ledger.output_stored_jet!==identity.parent_stored_jet;
 const boundary=require("./common_cap_quintic_trial.cjs").boundary(w);save(path.join(out,"edge.json"),boundary);ledger.boundary=boundary.difference_sizes;
 save(ledgerPath,ledger);console.log(encode({stage:"original_full_newton_complete",...ledger}).trim());return ledger;
}
if(require.main===module)run(...process.argv.slice(2));
module.exports={exactModel,gmres,run};
