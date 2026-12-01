'use strict';
const fs=require('node:fs'),crypto=require('node:crypto');
const Previous=require('./3f95_short_waist_d2_continue_open_positions.cjs');
const Complete=require('./3f95_short_waist_d2_open_outer_band_certificate.cjs');
const Proof=require('./3f95_short_waist_d2_sixth_physical_group.cjs');
const Gram=require('./3f95_short_waist_d2_marked_meridian_complete_gram.cjs');
const Ref=require('./3f95_short_waist_d2_complete_meridian_reference.cjs');
const Sharp=require('./3f95_short_waist_d2_separated_chart_marker.cjs');
const Size=require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs');
const Mark=require('./3f95_short_waist_d2_curved_marker_chords.cjs');
const hash=c=>crypto.createHash('sha256').update(Buffer.from(Float64Array.from(c).buffer)).digest('hex');
function input(dir,first,second,last){
 const {b:parent}=Previous.pair(dir,first,second),p=JSON.parse(fs.readFileSync(last));
 if(p.controls!=='187bcfde4b7a91a702799ee78d67cf340c14ef938fb39ec61e1023f096eea8d8'||hash(p.coefficients)!==p.controls||p.origin!==parent.tags.at(-1)||p.native!==parent.tags[0]||p.material!==hash(parent.chart.c)||p.R!==20||p.M!==7||p.coefficients.length!==437)throw Error('different complete position');
 const child={...parent,physical:[...parent.physical,{R:p.R,M:p.M,c:p.coefficients,inner_equator_free:true}],tags:[...parent.tags,p.controls]};
 return {parent,child};
}
function run(mode,dir,first,second,last,out,levels=15){
 const {parent,child}=input(dir,first,second,last);
 if(mode==='tube')return Complete.geomData(child,out,levels,.375,.85);
 if(mode==='gram'){
  const o=Gram.create(parent.field,parent.physical,parent.chart,128,8192,true,true),w=Gram.pointWitness(o,4320,.41284403669724773,true);
  if(!(w.lower>.07079120))throw Error('missing actual parent witness');
  Proof.certify(child,child.chart,parent.chart,parent.physical,4320,.41284403669724773,.0475,out,null,Sharp.allowance);
 }else if(mode==='size'){
  const s=Size.correlatedDiameter(child.field,child.physical,Ref,512,2048),I=Size.interval;
  if(child.field.charts[2].knots.at(-1)!==1||s.charts.length!==3)throw Error('the outer annulus must be included');
  // The three radius enclosures span this child's complete three native charts.
  // Allow the stationary height markers on both endpoints of any diameter chord.
  const D=I.um(2,I.ua(Math.max(...s.charts),I.up(4e-7)));
  const material=Size.material([child.ring.rows[0]]),marks=Mark.marker(child.field,child.physical,2048);
  fs.writeFileSync(out,JSON.stringify({fields:child.tags,D,charts:s.charts,material,marks})+'\n');
 }else throw Error('unknown operation');
}
module.exports={input,run};
if(require.main===module){
 const [mode,dir,first,second,last,out,levels]=process.argv.slice(2);if(!out)throw Error('usage: gram|size|tube DIR 54a7.json 1962.json 187b.json OUTPUT [levels]');
 run(mode,dir,first,second,last,out,Number(levels??15));
}
