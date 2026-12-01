'use strict';
// Complete three-chart half-meridian and its antipodal reflection.
// The 216 outer spans use the exact frozen 9ac coefficients as their base.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const Open=require('./3f95_short_waist_d2_open_outer_band_positions.cjs'),Ref=require('./3f95_short_waist_d2_complete_meridian_reference.cjs');
const G=require('./3f95_short_waist_d2_marked_meridian_complete_gram.cjs'),Size=require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs');
const Certified=require('./3f95_short_waist_d2_sixth_physical_group.cjs'),Sharp=require('./3f95_short_waist_d2_separated_chart_marker.cjs');
const Mark=require('./3f95_short_waist_d2_curved_marker_chords.cjs'),Sparse=require('./3f95_short_waist_d2_sparse_normal_rows.cjs'),Tiles=require('./3f95_short_waist_d2_tiled_meridian_tube.cjs');
const hash=b=>crypto.createHash('sha256').update(b).digest('hex'),coeffHash=c=>hash(Buffer.from(Float64Array.from(c).buffer));
const known='54a7156f0ed3b85c366aef9c234ce64fe1907f33fa406ea361bc6ed2476f961f';
function input(dir,params){
 const {data,marked}=Open.complete(dir),p=JSON.parse(fs.readFileSync(params));
 if(p.controls!==known||coeffHash(p.coefficients)!==known||p.R!==28||p.M!==9||p.inner!==true||p.full_outer!==true||p.coefficients.length!==783||p.native!==data.tags[0]||p.band!==data.tags[1]||p.material!==coeffHash(marked.c)||p.parents.join()!==data.tags.slice(3).join())throw Error('unknown new physical field');
 const upper=data.field.charts[2],ring=data.field.body,cut=ring.end;
 if(JSON.stringify(ring.rows.at(-1))!==JSON.stringify(upper.rows.at(-1)))throw Error('C2 base mismatch');
 const meridian={...upper,knots:[...upper.knots,...ring.knots.slice(0,-1).reverse()],rows:[...upper.rows,...ring.rows.slice(0,-1).reverse()]};
 const field={charts:[...data.field.charts.slice(0,2),meridian]},range=Ref.asNumber(Ref.table(cut,2048,true,true).Q);
 const chart={...marked,normalizationRange:range},prior=data.physical.map(g=>({...g,normalizationRange:range}));
 return {field,chart,prior,physical:[...prior,{R:p.R,M:p.M,c:p.coefficients,inner_equator_free:true}],tags:[...data.tags,p.material,known],cut,ring,native:data};
}
function geomData(d,out,limit,radius=.3833,axis=.8625){
 const seen={...Sparse},I=Size.interval;
 const shell=require('./3f95_short_waist_d2_marked_meridian_normal_tube.cjs').shell(radius,axis);
 let inBand=false;
 seen.six=(o,j,i,l,r,T)=>{inBand=j===5&&l>=d.cut;return Sparse.six(o,j,i,l,r,T);};
 seen.shapeGate=x=>{
  const g=Sparse.shapeGate(x,'tube',shell,radius);
  if(inBand){
   // On the outer annulus V_z>0, z(1)=0 and rho>axis prove that
   // this equatorial circle supplies the unique positive meridian ray.
   const [p,v]=x,lower=p.slice(0,2).map(z=>Math.max(0,z[0],-z[1]));
   const rho=I.sqrtLo(I.down(I.down(lower[0]*lower[0])+I.down(lower[1]*lower[1])));
   g.ray=Math.min(v[2][0],I.down(rho-axis));
  }
  return g;
 };
 const modules=Object.fromEntries(Object.keys(require.cache).filter(k=>path.basename(k).startsWith('3f95_')).sort().map(k=>[path.basename(k),hash(fs.readFileSync(k))]));
 const key=hash(JSON.stringify([d.tags,modules,2048,radius,axis])),rows=d.field.charts.flatMap((ch,j)=>ch.knots.slice(1).map((b,i)=>[j+3,i,ch.knots[i],b,[[0,64]]]));
 let state={key,fields:d.tags,sources:modules,radius,axis,alwaysDouble:true,progress:null,rows,history:[{level:-1,angles:64,paid_numerator:'0',paid_bounds:{k:Infinity,normal:Infinity,rad:Infinity,ray:Infinity}}]};
 if(fs.existsSync(out)){state=JSON.parse(fs.readFileSync(out));if(state.key!==key)throw Error('different geometric forest');}
 if(!state.rows.length)return;
 for(let level=0;level<limit&&state.rows.length;level++){
  const o=Sparse.setup(d.field,d.physical,2048,state.rows);
  state=Tiles.step(o,state,m=>console.log(JSON.stringify(m)),32,Infinity,seen);
  fs.writeFileSync(out+'.tmp',JSON.stringify(state)+'\n');fs.renameSync(out+'.tmp',out);
 }
 if(state.rows.length)process.exitCode=1;
}
function geom(dir,params,out,limit){return geomData(input(dir,params),out,limit);}
module.exports={input,geom,geomData};
if(require.main===module){
 const [mode,dir,params,out,arg]=process.argv.slice(2);
 if(!out)throw Error('usage: gram|tube|size INPUT PHYSICAL.json OUTPUT [TUBE_LEVELS]');
 if(mode==='tube')geom(dir,params,out,Number(arg??15));
 else{
  const d=input(dir,params);
  if(mode==='gram'){
   const oldChart={...d.chart};delete oldChart.normalizationRange;
   const previous=G.create(d.native.field,d.native.physical,oldChart,128,8192,true,true);
   const w=G.pointWitness(previous,12080,.5170851370851371,true);
   if(!(w.lower>.08254469))throw Error('missing direct material-parent comparison');
   // Both the old and new coordinate normalizations enclose the true common lengths.
   Certified.certify(d,d.chart,d.chart,d.prior,12080,.5170851370851371,.079,out,null,Sharp.allowance);
  }else if(mode==='size'){
   const diameter=Size.correlatedDiameter(d.field,d.physical,Ref,512,2048),material=Size.material([d.ring.rows[0]]),marks=Mark.marker(d.field,d.physical,2048);
   fs.writeFileSync(out,JSON.stringify({fields:d.tags,diameter,material,marks})+'\n');
  }else throw Error('unknown mode');
 }
}
