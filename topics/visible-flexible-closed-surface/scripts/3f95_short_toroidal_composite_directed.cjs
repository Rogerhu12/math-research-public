'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const K=require('./3f95_short_toroidal_arch_bounds.cjs'),P=require('./3f95_short_toroidal_incoming_bounds.cjs');
const F=require('./3f95_short_toroidal_fitted_bounds.cjs'),C=require('./3f95_short_toroidal_correlated_gram.cjs');
const R=require('./3f95_short_toroidal_curvature_residual.cjs'),N=require('./3f95_short_toroidal_donor_jets.cjs'),A=require('./3f95_short_toroidal_composite_jets.cjs');
const shared=require('./3f95_short_toroidal_shared_row.cjs');
const sizes=require('./3f95_short_toroidal_size_rows.cjs');
const [mp,fp,cp,work,mode='pilot',nl='5',nr='320',na='512',goalText='.001',capText='16384',supportFile,supportSHA]=process.argv.slice(2);
const priorWork=mode==='currentpoint'?null:supportFile,priorSHA=mode==='currentpoint'?null:supportSHA;
if(!work)throw Error('Usage: manifest.json fitted96.json chart-position.json workdir oracle|cachecheck|currentpoint|pilot|geometry|metric|both [levels radial angular gram-limit max-angular [prior-work prior-final-sha256]]');
const hash=x=>crypto.createHash('sha256').update(x).digest('hex'),read=p=>fs.readFileSync(p);
const mb=read(mp),fb=read(fp),cb=read(cp),man=JSON.parse(mb),base=JSON.parse(fb),full=JSON.parse(cb),bytes=read(path.join(path.dirname(mp),man.payload_file));
const binary=x=>{const b=Buffer.alloc(x.length*8);x.forEach((v,j)=>b.writeDoubleLE(v,8*j));return b};
if(hash(mb)!=='7953a3b79fa2f372e34bb7fca033b4b7aaebe7fb72b235f1c3cd17861673531e'||hash(bytes)!=='5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90'||
 bytes.length!==385*9*961*8||base.donor!==man.payload_sha256||base.donor!==hash(bytes)||base.kind!=='pairs'||full.donor!==base.donor||full.base_packet!==hash(fb)||
 full.schema!=='complete-physical-native-local-and-chart-position-v1'||full.target!==base.target||full.reference!==base.reference_archive||
 full.spectral!==base.fitted_archive||full.spectral_coefficient!==base.fitted_coefficient||full.chart.at(-1).field!==full.actual||
 full.chart.at(-1).coefficient!==full.final_coefficient||full.atoms.length!==24||hash(binary(full.atoms))!==full.atom_coefficient||
 base.phys.cut!==.7292||base.phys.length!==1.4679531693636219||base.phys.fraction!==.44||base.phys.rate!==.6||base.phys.threshold!==12||base.phys.width!==.0001)
 throw Error('Incorrect complete physical or frozen target provenance');
const levels=Number(nl),start=Number(nr),angles=Number(na),goal=Number(goalText),cap=Number(capText);
if(!['oracle','cachecheck','currentpoint','pilot','geometry','metric','both'].includes(mode)||!Number.isInteger(levels)||levels<1||levels>10||start<32||!Number.isInteger(start)||
 !Number.isInteger(angles)||angles<512||(angles&(angles-1))||!Number.isInteger(cap)||cap<angles||cap>32768||(cap&(cap-1))||!(goal>0))throw Error('Invalid physical coverage options');
const useDirectional=process.env.ASTRA_TORUS_DIRECTIONAL_GRAM==='1';
const directional=useDirectional?{...require('./3f95_short_toroidal_directional_gram.cjs'),rotateAtOrAbove:goal}:null;
const sj=man.s.findIndex((r,i)=>r<=base.phys.cut&&man.s[i+1]>base.phys.cut),raw=man.s.slice(sj,sj+2);
const get=(i,a,x,k)=>bytes.readDoubleLE(8*(i*8649+(3*a+x)*961+k));
for(const i of [sj,sj+1])raw.push(Array.from({length:8649},(_,k)=>bytes.readDoubleLE(8*(i*8649+k))));
const make=A.bind(K,P,F,N,base,full,raw,man.s,get),names=['area','rho','z','W','norm','mixed','sylvester','offset'];
const init=()=>[Infinity,Infinity,Infinity,Infinity,0,0,Infinity,0],outer=(a,b)=>a.map((x,k)=>([4,5,7].includes(k)?Math.max:Math.min)(x,b[k]));
const passes=b=>b.every(Number.isFinite)&&b[0]>.015&&b[1]>.115&&b[2]>.348&&b[3]>.115&&b[4]<1.879&&b[5]<3.759&&b[6]>0&&b[7]<1;
const identity={field:full.actual,coefficient:full.final_coefficient,target:full.target,donor:full.donor,base:hash(fb),packet:hash(cb),native:full.native,local:full.local,
 charts:full.chart.map(x=>x.field),source:hash(read(__filename)),modules:['arch_bounds','incoming_bounds','fitted_bounds','correlated_gram','curvature_residual','donor_jets','composite_jets','shared_row'].map(n=>hash(read(require.resolve('./3f95_short_toroidal_'+n+'.cjs')))),
 mode,start,angles,goal,cap,size_kernel:hash(read(require.resolve('./3f95_short_toroidal_size_rows.cjs')))};
if(directional)identity.directional_gram_kernel=hash(read(require.resolve('./3f95_short_toroidal_directional_gram.cjs')));
if(mode==='currentpoint')identity.suggestion_sha256=supportSHA;
let prior=null;
if(priorWork||priorSHA){
 if(mode!=='geometry'||!priorWork||!/^[a-f0-9]{64}$/.test(priorSHA)||path.resolve(priorWork)===path.resolve(work))
  throw Error('Geometry-only continuation requires a separate original receipt and output');
 const pb=read(path.join(priorWork,'final.json'));if(hash(pb)!==priorSHA)throw Error('Incorrect original coverage receipt');
 prior=JSON.parse(pb);
 const pi=prior.identity,keys=['field','coefficient','target','donor','base','packet','native','local','charts'];
 if(!['both','geometry'].includes(pi.mode)||keys.some(k=>JSON.stringify(identity[k])!==JSON.stringify(pi[k]))||
    identity.modules.slice(0,7).some((v,j)=>v!==pi.modules[j])||
    prior.oracle.actual!==identity.field||prior.oracle.target!==identity.target||prior.oracle.material_sites!==15||
    prior.oracle.coordinates!==270||prior.oracle.miss>5e-10||prior.oracle.target_miss>5e-10)
  throw Error('Previous proof and present physical two-jet evaluator differ');
 const pp=prior.remaining_children;
 if(!Number.isSafeInteger(prior.finest)||prior.finest<32||start!==2*prior.finest||angles<(prior.history.at(-1)?.nu??pi.angles)||
    !Array.isArray(pp)||pp.length%2||pp.some((v,j)=>!Number.isSafeInteger(v)||v<0||v>=start||(j&&v<=pp[j-1])||(j%2?v!==pp[j-1]+1:v%2))||
    !Number.isSafeInteger(prior.units)||prior.units+pp.length/2!==prior.finest||prior.whole!==(pp.length===0)||
    !Number.isSafeInteger(prior.cells)||prior.cells<0||
    (prior.units>0&&(!prior.geometry_bounds||!passes(names.map(k=>prior.geometry_bounds[k])))))
  throw Error('Original actual geometry partition is incomplete');
 identity.prior_geometry_sha256=priorSHA;
}
fs.mkdirSync(work,{recursive:true});const meta=path.join(work,'identity.json'),id=JSON.stringify(identity);
if(fs.existsSync(meta)){if(read(meta).toString().trim()!==id)throw Error('Wrong cached physical identity')}else fs.writeFileSync(meta,id+'\n');
function oracle(){
 const nt=1280,nu=1024,m=make(nt,nu),sites=new Map(full.sites.map(q=>[q.i,q])),keep=new Set(sites.keys());
 if(keep.size!==15||full.sites.some(q=>q.nt!==nt||q.nu!==nu))throw Error('Real six-jet oracle changed');
 const domain=new Map();let seen=0,widest=0,miss=0,tmiss=0,where=null;
 const samp=(i,n,a)=>m.actual[1](i,n,a);samp.onlyRows=keep;samp.centerOnly=true;samp.domainCache=domain;samp.metricOnly=true;
 samp.jetCell=(i,j,J)=>{const q=sites.get(i);if(j!==q.j)return;seen++;
  for(let a=0;a<6;a++)for(let x=0;x<3;x++){const [lo,hi]=J[a][x],v=q.jets[a][x];if(!Number.isFinite(v)||!Number.isFinite(lo)||!Number.isFinite(hi)||lo>hi)throw Error('Nonfinite actual field comparison');
   widest=Math.max(widest,hi-lo);const gap=Math.max(0,lo-v,v-hi);if(gap>miss){miss=gap;where=[i,j,a,x]}}
 };
 // Row callbacks clear source arrays while preserving the shared angular table.
 for(const i of keep){samp.onlyRows=new Set([i]);K.prove(nt,nu,m.actual.kind,samp);m.clear()}
 const ref=(i,n,a)=>m.reference[0](i,n,a);ref.metricOnly=true;ref.domainCache=domain;
 ref.capture=(i,e,g)=>{for(const [q,b] of [[sites.get(i).target[0],e],[sites.get(i).target[1],g]])tmiss=Math.max(tmiss,b[0]-q,q-b[1])};
 for(const i of keep){ref.onlyRows=new Set([i]);K.prove(nt,nu,m.reference.kind,ref);m.clear()}
 const out={stage:'actual_composite_six_jet_crosscheck',actual:full.actual,target:full.target,material_sites:seen,coordinates:18*seen,widest,miss,target_miss:tmiss,where};
 console.log(JSON.stringify(out));if(seen!==15||miss>5e-10||tmiss>5e-10)throw Error('Independent actual full physical evaluator disagrees');
 return out;
}
const chk=prior?prior.oracle:oracle();if(mode==='oracle')process.exit(0);
if(mode==='currentpoint'){
 if(!supportFile||!/^[a-f0-9]{64}$/.test(supportSHA)||start!==8192||angles!==4096)
  throw Error('Expected the actual parent site file and its SHA-256 on the registered point mesh');
 const sb=read(supportFile),sites=JSON.parse(sb);
 if(hash(sb)!==supportSHA||sites.field!==full.actual||sites.target!==full.target||sites.coefficient!==full.final_coefficient||
    !Array.isArray(sites.sites)||sites.sites.length!==6||sites.sites.some(z=>!(z.gram>=0)||!Array.isArray(z.at)||z.at.length!==2||
      !z.at.every(Number.isFinite))||Math.max(...sites.sites.map(z=>z.gram))!==sites.peak)
  throw Error('The actual composite position differs from its six original physical observers');
 const lower=require('./3f95_short_toroidal_current_point.cjs').lower;
 const witness=lower(K,make,base,start,angles,sites.sites.map(z=>z.at[0]),directional);
 const receipt={stage:'true_current_composite_parent_point',target:full.target,reference:full.reference,field:full.actual,
  coefficient:full.final_coefficient,packet:hash(cb),fitted:hash(fb),site_source:supportSHA,stage_receipt:sites.stage_receipt,
  physical_receipt:sites.terminal_receipt,parent_sampled_maximum:sites.peak,witness,oracle:chk,directional_gram_kernel:identity.directional_gram_kernel,
  source:hash(read(__filename)),kernel:hash(read(require.resolve('./3f95_short_toroidal_current_point.cjs')))};
 const result=JSON.stringify(receipt)+'\n',out=path.join(work,'point.json');
 if(fs.existsSync(out)&&read(out).toString()!==result)throw Error('A different actual parent witness already exists');
 fs.writeFileSync(out,result);console.log(JSON.stringify({...receipt,receipt:hash(result)}));process.exit(0);
}
if(mode==='cachecheck'){
 const nt=1280,nu=1024,rows=[3,94,615];
 const fit=F.compareFittedAngles(K,[['actual',base.actual],['reference',base.reference],['combined',full.correction]],base.phys.length,nt,nu,94);
 console.log(JSON.stringify({stage:'same_actual_packed_fitted_angles',actual:full.actual,coefficient:full.final_coefficient,target:full.target,packet:hash(cb),fitted:hash(fb),...fit}));
 const result=shared.compare(K,C,base,make,nt,nu,rows,R.sylvester);
 console.log(JSON.stringify({stage:'same_actual_composite_full_row_bit_check',actual:full.actual,target:full.target,nt,nu,rows:result}));
 process.exit(0);
}
let pending=prior?[...prior.remaining_children]:mode==='pilot'?[0,.025,.075,.142,.166,.207,.24,.38,.483,.78,.96].map(x=>Math.floor(x*start)):Array.from({length:start},(_,i)=>i);
pending=[...new Set(pending)];let good=[],history=[],lower=0,lowerCell=null;
const geom=mode!=='metric',metric=mode!=='geometry',last=mode==='pilot'?1:levels;
for(let lev=0;lev<last&&pending.length;lev++){
 const nt=start*2**lev,nu=Math.min(cap,angles*2**lev),m=geom&&metric?shared.bind(make(nt,nu)):make(nt,nu),domain=new Map(),wrapped=Object.create(K);
 wrapped.prove=(n,a,k,src)=>{src.domainCache=domain;return K.prove(n,a,k,src)};
 const file=path.join(work,'rows-'+nt+'-'+nu+'.jsonl'),known=new Map();
 if(fs.existsSync(file))for(const line of read(file).toString().trim().split('\n').filter(Boolean)){const q=JSON.parse(line);if(known.has(q.i))throw Error('duplicate saved row');known.set(q.i,q)}
 for(const i of pending){if(known.has(i))continue;let box=init(),okay=true,count=0,lastJ,upper=null,low=null,lowcell=null;
  const size=geom?sizes.start(K):null;
  if(geom){const actual=(r,n,a)=>m.actual[0](r,n,a);actual.onlyRows=new Set([i]);actual.domainCache=domain;
   actual.jetCell=(r,j,J)=>{lastJ=J};actual.inspect=(r,j,b)=>{if(r!==i)throw Error('different material row');count++;
    size.addCell(j,lastJ[0],b);
    if(!b){okay=false;return}if(!(b[6]>0))b[6]=Math.max(b[6],R.sylvester(K,lastJ));box=outer(box,b);okay=okay&&passes(b)};
   K.prove(nt,nu,m.actual.kind,actual);if(count!==nu)throw Error('incomplete angular geometry');m.clear();
  }
  if(metric){const r=C.correlatedLevel(wrapped,()=>m,base,nt,nu,new Set([i]),goal,1,directional);upper=r.upper;low=r.lower;lowcell=r.lower_cell;if(!Number.isFinite(upper)||!Number.isFinite(low))throw Error('invalid directed metric');okay=okay&&upper<goal}
  const q={i,pass:okay,bounds:geom?box:null,size:size?size.finish(nu):null,upper,lower:low,lower_cell:lowcell};known.set(i,q);fs.appendFileSync(file,JSON.stringify(q)+'\n');m.clear();if(m.releaseRow)m.releaseRow();
 }
 const rows=pending.map(i=>known.get(i)),yes=rows.filter(q=>q.pass),no=rows.filter(q=>!q.pass);
 if(rows.some((q,j)=>q.i!==pending[j])||yes.some(q=>(geom&&!passes(q.bounds))||(metric&&!(q.upper<goal))))throw Error('invalid saved classification');
 for(const q of rows)if(metric&&q.lower>lower){lower=q.lower;lowerCell=[nt,nu,...q.lower_cell]}
 good.push(...yes.map(q=>({...q,nt,nu})));history.push({nt,nu,checked:rows.length,paid:yes.length,remaining:no.length,
  upper:metric?Math.max(...rows.map(x=>x.upper)):null,geometry_unpaid:geom?rows.filter(x=>!x.bounds||!passes(x.bounds)).length:null});
 if(process.env.ASTRA_TORUS_COMPACT_FRONTIER==='1'&&mode==='both'&&!prior){
  // Every preceding accepted interval already passed both constituent checks.
  // Save the exact current radial indexing even if the next long level times out.
  const signedBits=list=>{const b=Buffer.alloc(Math.ceil(nt/8));for(const q of list)b[q.i>>3]|=1<<(q.i&7);return b.toString('base64')};
  const badGeometry=rows.filter(q=>!q.bounds||!passes(q.bounds)),badMetric=rows.filter(q=>q.upper>=goal);
  const earlier=good.slice(0,good.length-yes.length),allUpper=rows.reduce((v,q)=>Math.max(v,q.upper),earlier.reduce((v,q)=>Math.max(v,q.upper),0));
  const record={stage:'complete_composite_level_frontier',field:full.actual,coefficient:full.final_coefficient,
   target:full.target,reference:full.reference,packet:hash(cb),fitted:hash(fb),source:hash(read(__filename)),
   nt,nu,goal,checked:rows.length,completed_evaluations:history.reduce((v,x)=>v+x.checked*x.nu,0),
   whole_gram_upper:allUpper,geometry_missing:badGeometry.length,metric_above_goal:badMetric.length,
   joint_remaining:no.length,bit_format:'base64 bytes; bit (i mod 8) of byte floor(i/8) marks row i',
   checked_bits:signedBits(rows),missing_geometry_bits:signedBits(badGeometry),
   metric_above_goal_bits:signedBits(badMetric),joint_remaining_bits:signedBits(no)};
  console.log(JSON.stringify({...record,checkpoint_sha256:hash(JSON.stringify(record)+'\n')}));
 }
 console.log(JSON.stringify({stage:'true_composite_directed_level',...history.at(-1)}));pending=no.flatMap(x=>[2*x.i,2*x.i+1]);
}
const finest=history.at(-1)?.nt??prior?.finest;
if(!Number.isSafeInteger(finest))throw Error('Missing final physical partition');
const inheritedUnits=prior?prior.units*(finest/prior.finest):0;
const units=good.reduce((v,q)=>v+finest/q.nt,inheritedUnits),whole=mode!=='pilot'&&units===finest;
const inheritedBounds=prior?.geometry_bounds?names.map(k=>prior.geometry_bounds[k]):init();
const totalBounds=good.reduce((acc,q)=>q.bounds?outer(acc,q.bounds):acc,inheritedBounds);
if(mode!=='pilot'&&(units+pending.length/2!==finest||whole!==!pending.length))throw Error('Incomplete radial partition check');
const out={identity,oracle:chk,history,whole,finest,units,cells:good.reduce((v,q)=>v+q.nu,prior?.cells??0),remaining_children:pending,geometry_bounds:geom&&units>0?Object.fromEntries(names.map((k,i)=>[k,totalBounds[i]])):null,
 paid_gram_upper:metric&&good.length?Math.max(...good.map(q=>q.upper)):null,point_lower:metric?lower:null,point_cell:lowerCell};
if(prior){
 out.prior_geometry_work=path.relative(path.resolve(work),path.resolve(priorWork));
 out.prior_geometry_receipt=priorSHA;
 console.log(JSON.stringify({stage:'retained_original_physical_geometry',field:identity.field,target:identity.target,
  original_finest:prior.finest,original_paid_units:prior.units,original_paid_cells:prior.cells,
  original_remaining_leaves:prior.remaining_children.length/2,new_geometric_cells:out.cells-prior.cells,
  original_receipt:priorSHA}));
}
const result=JSON.stringify(out)+'\n';fs.writeFileSync(path.join(work,'final.json'),result);console.log(JSON.stringify({stage:'actual_composite_directed_cover',actual:full.actual,target:full.target,mode,whole,finest,units,
 cells:out.cells,remaining_children:pending.length,geometry_bounds:out.geometry_bounds,paid_gram_upper:out.paid_gram_upper,point_lower:out.point_lower,receipt:hash(result)}));
if(!whole&&mode!=='pilot')process.exitCode=1;
