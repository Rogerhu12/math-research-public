'use strict';
const fs=require('node:fs'),path=require('node:path'),v8=require('node:v8'),crypto=require('node:crypto');
const R=require('./3f95_strong_waist_paired_wing_geometry_replay.cjs');
const W=require('./3f95_strong_waist_paired_wing_full_gn_observer.cjs');
const Q=require('./3f95_strong_waist_paired_wing_project_full_gn.cjs');
const K=require('./3f95_strong_waist_paired_wing_tensor_gn_step.cjs');
const T=require('./3f95_strong_waist_paired_wing_chebyshev.cjs');
const C=require('./3f95_strong_waist_paired_krylov_checkpoint.cjs');
function hash(data){return crypto.createHash('sha256').update(data).digest('hex');}
function bytes(x){return Buffer.from(x.buffer,x.byteOffset,x.byteLength);}
function commitBytes(file,b){
 const tmp=file+'.tmp-'+process.pid,fd=fs.openSync(tmp,'w',0o600);
 try{fs.writeFileSync(fd,b);fs.fsyncSync(fd);}finally{fs.closeSync(fd);}
 fs.renameSync(tmp,file);
 const dir=fs.openSync(path.dirname(file),'r');try{fs.fsyncSync(dir);}finally{fs.closeSync(dir);}
}
function localStore(dir,code){
 return function(name,make){
  const file=path.join(dir,name+'.bin');
  function write(record){
   const body=v8.serialize({code,record});
   commitBytes(file,Buffer.concat([Buffer.from(hash(body),'ascii'),body]));
  }
  if(fs.existsSync(file)){
   const data=fs.readFileSync(file),body=data.subarray(64);
   if(hash(body)!==data.toString('ascii',0,64))throw Error('damaged local checkpoint: '+name);
   const x=v8.deserialize(body);if(x.code!==code)throw Error('source closure changed: '+name);
   return {record:x.record,write};
  }
  const record=make();write(record);return {record,write};
 };
}
function sources(){
 const scripts=Object.keys(require.cache).filter(f=>path.dirname(f)===__dirname).sort();
 return hash(JSON.stringify(scripts.map(f=>[path.basename(f),hash(fs.readFileSync(f))])));
}
function operatorBinding(op,code){
 const probe=Float64Array.from({length:op.unknowns},(_,i)=>Math.cos(.7143*i+.123)+.47*Math.sin(.328*i+.11));
 const hx=op.normalDense(probe);
 return hash(JSON.stringify([code,op.metadata,...[op.rhs,op.diagonal,op.residual,...op.equalities,hx].map(x=>hash(bytes(x)))]));
}
function minimal(field){return {nr:field.nr,mu:field.mu,c:Float64Array.from(field.c),sha:hash(bytes(field.c))};}
function run(directory,limit=1600){
 fs.mkdirSync(directory,{recursive:true,mode:0o700});
 const code=sources(),store=localStore(directory,code),log=x=>console.log(JSON.stringify(x));
 const parent=store('physical-four-step',()=>minimal(R.replay(4).b)).record;
 if(hash(bytes(parent.c))!==parent.sha)throw Error('wrong actual four-step parent');
 log({stage:'four-step',sha:parent.sha});
 const first=store('first-actual-full-normal',()=>{
  const s=W.prepare(parent,parent.sha),b=operatorBinding(s.op,code),prefix='first-krylov-'+parent.sha;
  const ck=store(prefix,()=>C.create(s.op,b)),r=C.advance(s.op,ck.record,b,240,ck.write,40),report=C.audit(s.op,r);
  const trial=W.accept(parent,s,r.x);if(!trial.accepted)throw Error('first physical line search rejected every candidate');
  log({stage:'first-full-normal',linear:report,alpha:trial.accepted.alpha});
  return {parent:parent.sha,field:minimal({...parent,c:trial.accepted.c}),direction:r.x};
 }).record;
 if(first.parent!==parent.sha||hash(bytes(first.field.c))!==first.field.sha)throw Error('foreign first field');
 const secondRecord=store('projected-geometry-step',()=>{
  const p=Q.run(first.field,first.direction,T.spectral(8));
  if(!p.c)throw Error('contact projection did not produce an accepted actual second field');
  const field=minimal({...first.field,c:p.c});log({stage:'contact-child',sha:field.sha,independent:p.independent});
  return {parent:first.field.sha,direction:hash(bytes(first.direction)),field};
 }).record;
 if(secondRecord.parent!==first.field.sha||secondRecord.direction!==hash(bytes(first.direction)))throw Error('foreign contact parent or price direction');
 const second=secondRecord.field;
 if(hash(bytes(second.c))!==second.sha)throw Error('wrong actual contact child');
 const s=K.prepare(second),binding=operatorBinding(s.op,code),ck=store('child-krylov-'+second.sha,()=>C.create(s.op,binding,first.direction));
 log({stage:'resume',actual_parent:second.sha,binding,start:ck.record.iterations,complete_operator_check:K.check(s.op)});
 const state=C.advance(s.op,ck.record,binding,Math.max(limit,ck.record.iterations),r=>{
  ck.write(r);log({stage:'checkpoint',iterations:r.iterations,recursive_relative:r.history.at(-1),
   min_pNp:r.minPAP,max_pNp:r.maxPAP,field:second.sha});
 },50);
 const report=C.audit(s.op,state);log({stage:'child-linear',field:second.sha,report});
 if(!report.linear_converged)return {parent:second.sha,report};
 const trial=K.accept(second,s,state.x);
 if(trial.accepted){
  const field=minimal({...second,c:trial.accepted.c});
  store('full-tensor-accepted-'+field.sha,()=>field);
  log({stage:'nonlinear-accepted',sha:field.sha,alpha:trial.accepted.alpha,independent:trial.accepted.independent,point_pair:trial.point_pair});
 }
 return {parent:second.sha,report,accepted:!!trial.accepted};
}
module.exports={run,operatorBinding,localStore};
if(require.main===module){
 if(!process.argv[2])throw Error('provide a private local checkpoint directory');
 run(path.resolve(process.argv[2]),Number(process.argv[3]||1600));
}
