'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const input=require('./3f95_short_waist_d2_prefix_closed_production.cjs');
const A=require('./3f95_short_waist_d2_hermite_positions.cjs');
const graph=require('./3f95_short_waist_d2_cooriented_graph.cjs');
const P=require('./3f95_short_waist_d2_cooriented_position_fit.cjs');
const price=require('./3f95_short_waist_d2_cooriented_position_prices.cjs');
const fine=require('./3f95_short_waist_d2_prefix_finite.cjs');
const D=require('./3f95_short_waist_d2_fixed_prefix_positions.cjs');
const F=require('./3f95_short_waist_d2_closed_position_steps.cjs');
const S=require('./3f95_short_waist_d2_full_complement.cjs');
const jac=require('./3f95_short_waist_d2_flat_graph_jacobian.cjs');
const cfg=[.024,.54,.55,1.196];
const parent='f6d0bf19c409a461fbdebc2b199744a053acc02fa35ea12fde07ae835733e19d';
const controls='59824cb2f29464252248452bf396e4664ad80e9f4fc0a7922882dc43b5238542';
const band='9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e';
const salt='R395-physical-cooriented-graph-v1';
const sha=x=>crypto.createHash('sha256').update(x).digest('hex');
function read(file,body,registered=parent,expectedControls=controls) {
 const h=JSON.parse(fs.readFileSync(path.join(file,'identity.json'),'utf8'));
 const raw=fs.readFileSync(path.join(file,'pva.f64le'));
 if(sha(raw)!==registered||h.sha256!==registered||h.source_controls!==expectedControls||h.root_prefix!==band
    ||h.width!==41||h.curved!==64||h.flat!==48||h.knots.length!==3)throw Error('wrong R445 finite position');
 let i=0;
 const charts=h.knots.map((knots,j)=>({j:j+3,knots,rows:knots.map(()=>Array.from({length:3},()=>
    Array.from({length:3},()=>Array.from({length:41},()=>raw.readDoubleLE(8*i++)))))}));
 if(8*i!==raw.length)throw Error('incorrect finite packet shape');
 return {body,charts,curved:64,flat:48,mode:6,radial:17};
}
function datasets(field,B,degree=6){
 const apply=raw=>P.setup(A.chartGrid(field,B,raw),cfg),body=field.body;
 const grid=(n,r,dr,da)=>apply(D.mesh(body,n,r,15,dr,da,degree,17));
 const cut=(n,r,dr)=>{
   const hi=body.end,lo=.489,vs=Array.from({length:r},(_,i)=>lo+(hi-lo)*(i+dr)/r);
   vs.push(hi,.5319712972085386,.533829010989011,.5341848364888124);
   const opts={...D.section(body),angles:n,offset:0,junctions:2,flatSamples:2,chartRadii:[vs,[],[],[],[],vs]};
   const mesh=F.prepare(S.full(opts),degree,17,n,0);
   mesh.data=mesh.data.filter(s=>s.chart===0||s.chart===5);
   return apply(mesh);
 };
 const combined=(n,r,dr,da,nu,nr,rf)=>{
   const a=grid(n,r,dr,da);
   a.data.push(...cut(nu,nr,rf).data);return a;
 };
 return {grid,cut,combined};
}
function candidate(field,rads,cols,c,dir,parentEntity=parent){
 const material=A.addFinite(field,rads,cols,c),co=Buffer.alloc(8*c.length);
 c.forEach((v,i)=>co.writeDoubleLE(v,8*i));
 const head=fine.write(material,dir,sha(co),band,Math.max(...cols.map(x=>x.k)),17);
 const geometry={schema:salt,parent:parentEntity,retained:band,underlying_table:head.sha256,
  configuration:['3/125','27/50','11/20','299/250','21/20'],phase_over_pi:['0','1/2'],
  original_target:head.target,position_increment:sha(co),graph_source:sha(fs.readFileSync(require.resolve('./3f95_short_waist_d2_cooriented_graph.cjs')))};
 const data=JSON.stringify(geometry)+'\n';fs.writeFileSync(path.join(dir,'graph.json'),data);
 fs.writeFileSync(path.join(dir,'delta.f64le'),co);
 return {entity:sha(data),geometry,jacobian:jac.flatJacobian(material.charts[1]),material};
}
function fixture(field,B) {
 const m=datasets(field,B).grid(26,4,.37,.29),c=m.cols.map((_,i)=>.00003*Math.sin(.23+i));
 const child=A.addFinite(field,B,m.cols,c);const worst=Array(6).fill(0);
 for(let i=0;i<m.data.length;i+=7) {
   const s=m.data[i],[j,t]=A.native(s),{ts,tss}=A.factors(s);
   const q=fine.query(child,j,t,s.theta,0,false);
   const exact=graph.jets(q,j,t,...cfg);
   const newjets=[exact[0],exact[1].map(x=>x*ts),exact[2],
     exact[3].map((x,k)=>x*ts*ts+exact[1][k]*tss),exact[4].map(x=>x*ts),exact[5]];
   const direct=P.act(s,P.cart(s,c));
   for(let a=0;a<6;a++)for(let k=0;k<3;k++)worst[a]=Math.max(worst[a],Math.abs(newjets[a][k]+(k===2?s.mark[a]:0)-direct[a][k]));
 }
 if(worst.some((x,i)=>!(x<[1e-11,1e-9,1e-10,2e-7,2e-9,2e-9][i])))throw Error('finite position fixture '+worst);
 console.log(JSON.stringify({stage:'actual-finite-graph-jets',parent,worst}));
}
function run(b,p,out,steps=8) {
 const field=read(p,input.literalBand(b)),B=A.seal(A.radialField(field));
 fixture(field,B);const build=datasets(field,B),reg=build.grid(24,10,.11,.27);
 const m=build.combined(60,24,.29,.18,192,27,.15),other=build.combined(72,25,.63,.71,144,19,.62);
 const check=build.grid(144,97,.297,.321),hot=build.cut(256,63,.413);
 let c=reg.cols.map(()=>0),count=0,records=[];
 function record(i){
   const hold=P.observe(check,c),outer=P.observe(hot,c),dir=path.join(out,'step-'+i);
   const saved=candidate(field,B,reg.cols,c,dir);
   const meta={accepted:i,hold,cut:outer,entity:saved.entity,bare:saved.geometry.underlying_table,
      delta:saved.geometry.position_increment,positive_flat_belts:saved.jacobian};
   records.push(meta);console.log(JSON.stringify({stage:'new-actual-cooriented-finite-field',...meta}));
 }
 record(0);
 for(let i=0;i<steps;i++){
   const r=price.solve(m,other,reg,c,1);
   if(r.history.length<=1){console.log(JSON.stringify({stage:'real-line-stop',accepted:count}));break;}
   c=r.c;count++;record(count);
 }
 fs.writeFileSync(path.join(out,'actual-position-records.json'),JSON.stringify(records,null,2)+'\n');
}
module.exports={run,read,datasets,candidate,fixture};
if(require.main===module)run(...process.argv.slice(2,5),Number(process.argv[5]||8));
