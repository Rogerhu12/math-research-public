'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const Replay=require('./3f95_short_waist_d2_r450_geometry_replay.cjs');
const graph=require('./3f95_short_waist_d2_finite_cooriented_positions.cjs');
const input=require('./3f95_short_waist_d2_prefix_closed_production.cjs');
const F=require('./3f95_short_waist_d2_prefix_finite.cjs');
const Six=require('./3f95_short_waist_d2_prefix_six.cjs');
const Graph=require('./3f95_short_waist_d2_cooriented_graph.cjs');
const Material=require('./3f95_short_waist_d2_finite_material_chart.cjs');
const Price=require('./3f95_short_waist_d2_material_chart_rayleigh.cjs');
const R=require('./3f95_short_waist_d2_project_material_positions.cjs');
const jac=require('./3f95_short_waist_d2_flat_graph_jacobian.cjs');
const cryptoHash=x=>crypto.createHash('sha256').update(x).digest('hex');
const cfg=[.024,.54,.55,1.196],dot=(u,v)=>u.reduce((z,x,i)=>z+x*v[i],0);
function inspect(field,sites){
 let g=0,k=0,D=0,wp,wk,last=-1,spectrum;
 for(const node of sites){
   const {id,e,endg,eg=0}=node,t=node.x*node.end,u=node.u,h=node.h||0;
   if(t!==last){spectrum=F.fieldAt(field,id,t);last=t;}
   const jets=Graph.jets(Six.six(spectrum,id,t,u,h,false),id,t,...cfg);
   Six.addMark(id,t,u,jets);
   const [p,v,w,a,b,c]=jets,cr=v.map((_,i)=>v[(i+1)%3]*w[(i+2)%3]-w[(i+1)%3]*v[(i+2)%3]);
   const root=Math.hypot(...cr),n=cr.map(x=>x/root),E=dot(v,v),G=dot(w,w),f=dot(v,w);
   const fc=eg/e,gc=endg-eg*fc,A=E/e-1,B=(f-fc*E)/Math.sqrt(e*gc),C=(G-2*fc*f+fc*fc*E)/gc-1;
   const op=(Math.abs(A+C)+Math.hypot(A-C,2*B))/2;
   const l=dot(n,a),m=dot(n,b),o=dot(n,c),tr=(l*G+o*E-2*m*f)/(root*root),det=(l*o-m*m)/(root*root);
   const K=(Math.abs(tr)+Math.sqrt(Math.max(0,tr*tr-4*det)))/2;
   if(op>g){g=op;wp=[id,t,u,h];}if(K>k){k=K;wk=[id,t,u,h];}
   D=Math.max(D,2*Math.hypot(...p));
 }
 if(!Number.isFinite(g+k+D)||g<=0||k<=0)throw Error('invalid physical scores');
 return {g,k,D,wp,wk};
}
function flatSites(field,nr,nu){
 const D=require('./3f95_short_waist_d2_fixed_prefix_positions.cjs'),M=require('./3f95_short_waist_d2_full_complement.cjs');
 const out=[];
 for(const id of [1,4]){
   const xs=Array.from({length:nr},(_,i)=>(i+.411)/nr).concat([0,1,1/12,11/12]);
   const vs=xs.map(t=>Six.coordinate(id,t).v),r=Array.from({length:6},()=>[]);r[5-id]=vs;
   const t=M.full({...D.section(field.body),angles:8,offset:0,chartRadii:r,junctions:2,flatSamples:2});
   const by=new Map(t.tables.filter(q=>q.chart===5-id).map(q=>[q.v,q]));
   xs.forEach((x,j)=>{
     const q=by.get(vs[j]),angles=Array.from({length:nu},(_,i)=>2*Math.PI*(i+.713)/nu);
     if(Math.abs(vs[j]-1.01)<.0031)for(const a of [0,2*Math.PI/3,4*Math.PI/3])angles.push(a,a+.0011,a-.0013);
     for(const u of angles){const m=Array.from({length:6},()=>[0,0,0]);Six.addMark(id,x,u,m);
       for(const h of [0,Math.PI/4,Math.PI/2])out.push({id,x,end:1,u,h,e:q.e*.12*.12+m[1][2]**2,endg:q.g+m[2][2]**2,eg:m[1][2]*m[2][2]});
     }
   });
 }
 return out;
}
function all(field,grids,flat){
 const a=[flat,...grids.map(g=>inspect(field,g))];
 return {gram:Math.max(...a.map(v=>v.g)),K:Math.max(...a.map(v=>v.k)),D:Math.max(...a.map(v=>v.D)),parts:a};
}
function run(band,graphdir,out){
 const {tag,bare,delta,bandTag}=Replay;
 const current=fs.readFileSync(path.join(graphdir,'graph.json'));
 if(cryptoHash(current)!==tag)throw Error('R450 complete identity');
 const field=graph.read(graphdir,input.literalBand(band),bare,delta);
 const controls={};
 for(const j of [3,5]){
   const fit=Material.fit(field,j,6),r=Price.solve(field,j,fit.c,5);
   controls[j]=r.c;
   console.log(JSON.stringify({stage:'R450-material-proposal',chart:j,fit:fit.history.length-1,priced:r.history.length,hold:r.independent}));
 }
 const grids=(nr,nu,dr,du)=>[3,5].map(j=>Material.targets(field,j,nr,nu,dr,du));
 const g1=grids(66,137,.317,.613),g2=grids(101,181,.511,.371),test=grids(129,240,.731,.541);
 const flat=inspect(field,flatSites(field,47,107));
 const a=all(field,g1,flat),b=all(field,g2,flat),ref=all(field,test,flat);
 let best;const cap=1/.3833;
 for(const scale of [1,.75,.5,.25,.125,.0625]){
   const candidate=R.projected(field,controls,scale,192),A=all(candidate,g1,flat),B=all(candidate,g2,flat);
   console.log(JSON.stringify({stage:'finite-material-physical-trial',scale,g:[A.gram,B.gram],K:[A.K,B.K],D:[A.D,B.D]}));
   if(A.gram>=a.gram||B.gram>=b.gram||Math.max(A.K,B.K)>=cap||Math.max(A.D,B.D)>=3.833)continue;
   const score=Math.max(A.gram,B.gram);
   if(!best||score<best.score)best={scale,candidate,score};
 }
 const rec={accepted:0,entity:tag,bare,delta};fs.mkdirSync(out,{recursive:true});
 const rows=[rec];
 if(best){
   const next=all(best.candidate,test,flat);
   console.log(JSON.stringify({stage:'actual-third-position-grid',parent:ref,child:next}));
   if(next.gram<ref.gram&&next.K<cap&&next.D<3.833){
     const dir=path.join(out,'step-1'),c=controls[3].concat(controls[5],best.scale),raw=Buffer.alloc(c.length*8);c.forEach((v,i)=>raw.writeDoubleLE(v,i*8));
     const sha=cryptoHash(raw),head=F.write(best.candidate,dir,sha,bandTag,7,17),old=JSON.parse(current);
     const m={...old,parent:tag,underlying_table:head.sha256,position_increment:sha,material_source:cryptoHash(fs.readFileSync(require.resolve('./3f95_short_waist_d2_project_material_positions.cjs'))),angular_projection:192};
     const bytes=JSON.stringify(m)+'\n';fs.writeFileSync(path.join(dir,'graph.json'),bytes);fs.writeFileSync(path.join(dir,'delta.f64le'),raw);
     const r={accepted:1,entity:cryptoHash(bytes),bare:head.sha256,delta:sha,scale:best.scale,flat:jac.flatJacobian(best.candidate.charts[1]),hold:next};
     rows.push(r);console.log(JSON.stringify({stage:'selected-new-finite-material-physical-position',...r}));
   }
 }
 fs.writeFileSync(path.join(out,'actual-position-records.json'),JSON.stringify(rows)+'\n');
}
if(require.main===module)run(...process.argv.slice(2));
module.exports={inspect,flatSites,run};
