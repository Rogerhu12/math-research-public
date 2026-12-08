'use strict';
const args=process.argv.slice(2);
const Complement=require('./c2_tangent_mirror_complement');
const Imp=require('./c2_tangent_impedance_full');
const Bands=require('./c2_tangent_even_band_screen');
const Continue=require('./c2_tangent_even_band_continuation');
// Reproduce the two selected physical seed words. All seven parameter draws per
// earlier index advance the same original LCG; those earlier designs are not solved.
function selected(id){
  let s=712967;
  const rng=(a,b)=>(s=(Math.imul(s,1664525)+1013904223)>>>0,a+(b-a)*s/4294967296);
  let w;
  for(let i=0;i<=id;i++)w={L:rng(.32,.83),k0:rng(.48,1.70),edge:rng(.035,.72),k6:rng(-.043,.049),bump:rng(-.07,.07),dens:[0,rng(-2.6,1),rng(-1.3,1.3)]};
  const det=t=>{w.dens[0]=t;return Imp.spectrum(Bands.make(w),2,75).mixed;};
  let a=-2.9,b=3.65,l=det(a),h=det(b);if(l*h>0)throw Error('selected seed lost its original bracket');
  for(let it=0;it<15;it++){const c=(a+b)/2,m=det(c);if(l*m<=0)b=c;else{a=c;l=m;}}
  w.dens[0]=(a+b)/2;return {i:id,w};
}
function run(route){
 if(route==='fourth')return Complement.branch({density:[0,-1.5,0]});
 if(!['band69','band28'].includes(route))throw Error('invalid continuation budget');
 const a=Continue.single(selected(route==='band69'?69:28),'curvature');
 const n=a.r.rows.filter(x=>x.x).length;if(!n)throw Error('no evaluated physical amplitude');
 return {a,fine:Continue.audit(a,[Math.min(3,n-1),Math.min(6,n-1),n-1])};
}
if(require.main===module)console.log(JSON.stringify(run(args[0])));
module.exports={run,selected};
