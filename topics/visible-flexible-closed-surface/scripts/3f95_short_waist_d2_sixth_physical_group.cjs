'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const family=require('./3f95_short_waist_d2_complete_free_equator_tube.cjs');
const ref=require('./3f95_short_waist_d2_complete_meridian_reference.cjs');
const Step=require('./3f95_short_waist_d2_marked_meridian_physical_step.cjs');
const local=require('./3f95_short_waist_d2_localized_mark_certificate.cjs');
const Gram=require('./3f95_short_waist_d2_marked_meridian_complete_gram.cjs');
const tube=require('./3f95_short_waist_d2_tiled_meridian_tube.cjs');
const digest=b=>crypto.createHash('sha256').update(b).digest('hex');
function knots(end){
 const refTab=ref.table(end,2048,true),mid=a=>(a[0]+a[1])/2,unpack=z=>mid(ref.asNumber(z));
 const L=unpack(refTab.Q),radial={3:new Set([.45,.955]),4:new Set([1/6]),5:new Set([.045,.54,.4086272321428572])};
 const cells=refTab.cells.map(rows=>rows.map(z=>[unpack(z.q),unpack(z.qn),unpack(z.a),unpack(z.x)]));
 for(const spans of [24,28,30,36,56])for(let i=1;i<spans;i++){
   const value=L*i/spans;
   for(let j=0;j<3;j++){
     const box=cells[j].find(q=>q[0]<=value&&value<q[1]);
     if(!box)continue;
     const [q0,q1,a,x]=box,ratio=(value-q0)/(q1-q0);
     radial[j+3].add(a+(2*x-2*a)*ratio);break;
   }
 }
 return Object.fromEntries(Object.entries(radial).map(([j,s])=>[j,[...s].sort((a,b)=>a-b)]));
}
function solve(dir,out){
 const data=family.input(dir,'e7c42f'),previous=data.tags.at(-1);
 const steps=knots(data.field.charts[2].knots.at(-1)),physical=data.physical.map(p=>({radial_spans:p.R,angular_order:p.M,coefficients:p.c,inner_equator_free:!!p.inner_equator_free}));
 const chart={R:data.chart.R,M:data.chart.M,c:data.chart.c,Q:data.chart.length};
 const settings={nativeKnots:true,radial:steps,curvatureLimit:2.6005,curvatureGoal:2.596,curvatureWeight:1.2,restoreCurvature:true};
 const result={parent:data.tags[0],material:data.tags[2],ancestors:data.tags.slice(3),previous,radial_spans:56,angular_order:17,inner_equator_free:true,history:[]};
 let c=null;
 for(const grid of [[19,60,0,.09,6,.08],[27,79,.219,.096,11,.08],[32,84,0,.085,15,.07],[33,93,.43,.085,14,.07]])for(let i=0;i<2;i++){
   const [nr,nu,off,ell,passes,bend]=grid;
   const z=Step.run(data.field,chart,nr,nu,off,56,17,1,c,true,true,physical,ell,null,passes,bend,true,true,settings);
   c=z.c;
   const a=z.hist[0],b=z.hist.at(-1),row={grid,accepted:z.hist.length-1,initial:[a.G,a.K,a.kAt],final:[b.G,b.K,b.kAt],source:b.source?.proposal??'signed'};
   result.coefficients=c;result.controls=digest(Buffer.from(Float64Array.from(c).buffer));result.history.push(row);
   fs.writeFileSync(out+'.tmp',JSON.stringify(result)+'\n');fs.renameSync(out+'.tmp',out);console.log(JSON.stringify({controls:result.controls,...row}));
   if(z.hist.length===1)break;
 }
}
function certify(data,chart,parentChart,parentPhysical,k,t,goal,out,expectedWitness=null,markBound=undefined){
 const o=local.setup(data.field,data.physical,chart,1536,2048,goal,markBound);
 const witness=Gram.pointWitness({...o.o,chart:parentChart,physical:parentPhysical},k,t,true);
 if(!(witness.lower>goal)||expectedWitness!==null&&witness.lower!==expectedWitness)throw Error('unpaid actual predecessor point');
 const sources=Object.fromEntries(Object.keys(require.cache).filter(f=>path.basename(f).startsWith('3f95_')).sort().map(f=>[path.basename(f),digest(fs.readFileSync(f))]));
 const actual=v=>digest(Buffer.from(Float64Array.from(v).buffer));
 const id={position:data.tags,chart:actual(chart.c),previousChart:actual(parentChart.c),previousPhysical:parentPhysical.map(p=>actual(p.c)),goal,k,t,sources};
 const key=digest(JSON.stringify(id)),width=rows=>tube.mass(rows.map(row=>[...row,[[0,1]]]),2);
 let rows=o.o.spans.flatMap((s,j)=>s.map((v,i)=>[j+3,i,v.a,v.b])),paid=0n,history=[];
 const total=width(rows);
 if(fs.existsSync(out)){const p=JSON.parse(fs.readFileSync(out));if(p.key!==key||p.total!==String(total)||p.witness.lower!==witness.lower)throw Error('different field or comparison');rows=p.rows;history=p.history;paid=BigInt(p.paid);}
 if(paid+width(rows)!==total)throw Error('incomplete input partition');
 while(rows.length&&history.length<16){
   const next=[];let count=0,marked=0;
   for(const r of rows){const z=local.check(o,r);if(z.paid){paid+=width([r]);count++;marked+=Number(z.charged);}
     else{const [j,i,l,h]=r,m=(l+h)/2;if(!(l<m&&m<h))throw Error('radial subdivision');next.push([j,i,l,m],[j,i,m,h]);}}
   if(paid+width(next)!==total)throw Error('incomplete child cover');
   history.push({tested:rows.length,paid:count,marked,pending:next.length/2});rows=next;
   const report={key,id,witness,history,mark:o.allow,markBand:o.band,paid:String(paid),total:String(total),rows,upper:rows.length?null:Math.max(goal,.000000598751)};
   fs.writeFileSync(out+'.tmp',JSON.stringify(report)+'\n');fs.renameSync(out+'.tmp',out);console.log(JSON.stringify({...history.at(-1),upper:report.upper}));
 }
 if(rows.length)process.exitCode=1;
}
module.exports={knots,solve,certify};
if(require.main===module){
 const [action,dir,out]=process.argv.slice(2);
 if(!out)throw Error('usage: solve|gram FIELD_DIR OUTPUT');
 if(action==='solve')solve(dir,out);
 else if(action==='gram'){
   const data=family.input(dir,'93c5');certify(data,data.chart,data.chart,data.physical.slice(0,-1),12109,.5182006543075246,.08403,out,.08410781402047976);
 }else throw Error('unknown action');
}
