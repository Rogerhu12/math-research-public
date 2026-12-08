'use strict';
const S=require('./c3_two_collar'),W=require('./c3_weak_codazzi_world'),J=require('./c3_mirror_jacobi'),D=require('./c3_collar_contact'),F=require('./c3_phase_contact'),C=require('./c3_cap_height_band');
const opts={Q:64,rad:67,steps:170,K:16,J:5,cut:1.65,south:.52,modes:3,blocks:4,gaussWeight:.00035,weakWeight:.0012,mirrorWeight:.000075,dWeight:.028,dTarget:4.875,phaseWeight:2,phaseGoal:.028,phaseRings:32,target:1.989,goal:.029,cw:14,reference:.039,iters:12,disp:.13,Cmax:2.028,damp:.018};
function compile(seed,g,prior,read,o){
 const G={make:(r,m,s,cut,K,knots)=>S.make(r,m,s,prior,o.south,cut,K,knots)},P=require('./threefold_receiver_north'),sp=P.scalar({C:C.input.S[0],b0:C.input.S[1],S:o.south,radial:2048}).rows.at(-1),initial=[C.input.lambda*sp.r,sp.p];
 const ws={setup(M,modes,blocks){const w=W.setup(M,modes,blocks),j=J.setup(M,o.cut,initial),d=D.setup(M,o.south,o.cut,o),p=F.setup(M,o);
 return {evaluate(z,lin){const a=w.evaluate(z,lin),b=j.evaluate(z,lin),c=d.evaluate(z,lin),e=p.evaluate(z,lin),terms=a.terms.slice();let sq=a.sq;
 for(const [r,mu,label] of [[b,o.mirrorWeight,'mirror'],[c,o.dWeight,'diameter'],[e,o.phaseWeight,'phase']]){const f=mu/o.weakWeight;sq+=f*r.sq;for(const row of r.terms)terms.push({...row,j:0,field:label,scale:row.scale*Math.sqrt(f)});}
 return {terms,max:a.max,sq,weak:a.sq,mirrors:b.states,diameter:c.D,dsites:c.sites,phase:e.max,pair:e.at};}};}};
 const code=read('c3_weak_codazzi_fit'),sig='weakSq:b.sq';if(!code.includes(sig))throw Error('weak reader signature');const m={exports:{}};
 new Function('module','require','process',code.replace(sig,'weakSq:b.weak,mirrors:b.mirrors,D:b.diameter,dsites:b.dsites,phase:b.phase,pair:b.pair'))(m,n=>n.endsWith('c3_weak_codazzi_world')?ws:n.endsWith('c3_released_gauss_shape')?G:require(n),{argv:[]});
 const af={exports:{}},Cap={...C,input:{...C.input,S:[C.input.S[0],C.input.S[1],o.south]}};
 new Function('module','require','process',read('c3_released_world_audit'))(af,n=>n.endsWith('c3_released_gauss_shape')?G:n.endsWith('c3_cap_height_band')?Cap:require(n),{argv:[]});
 return {fit:m.exports.fit,prep:G.make(read,g,seed,o.cut,o.K).prep,inspect:ws.setup,audit:af.exports.audit,initial};}
const fine={...opts,Q:128,rad:107,steps:270,rays:36,raySteps:310,cloudRings:100};
function stage(name,get,read){
 const j=get('joint'),seed=get('peak'),g=get('target'),prior=get('weak').z;
 const B=compile(seed,g,prior,read,opts);
 if(name==='fit')return B.fit(j,seed,g,Array(opts.K*(4+3*opts.J)).fill(0),read,opts);
 const z=get('both').z;
 if(name==='audit')return B.audit(j.x,j,seed,g,z,read,fine);
 if(name==='rows'){
  const M=S.make(read,g,seed,prior,opts.south,opts.cut,opts.K,true).prep(j.x,j,read,fine);
  const w=W.setup(M,3,4).evaluate(z),m=J.setup(M,opts.cut,B.initial).evaluate(z);
  return {weak:{max:w.max,sq:w.sq,terms:w.terms.map(v=>[v.block,v.j,v.field,v.value])},
          mirrors:m.states,phase:require('./c3_pairwise_gram_floor').inspect(M,z)};
 }
 throw Error('Use fit, audit, or rows');
}
module.exports={compile,opts,fine,stage};
if(require.main===module){
 const fs=require('fs'),path=require('path'),folder=process.argv[2],mode=process.argv[3];
 const get=n=>JSON.parse(fs.readFileSync(path.join(folder,n+'.json'),'utf8'));
 const read=n=>fs.readFileSync(path.join(__dirname,n+'.js'),'utf8');
 const r=stage(mode,get,read);
 if(mode==='fit'){
  const p=path.join(folder,'both.json');fs.writeFileSync(p+'.part',JSON.stringify(r)+'\n');
  fs.renameSync(p+'.part',p);console.log(JSON.stringify(r.logs));
 }else console.log(JSON.stringify(r));
}