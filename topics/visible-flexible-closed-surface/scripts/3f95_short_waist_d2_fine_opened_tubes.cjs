'use strict';
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const closed = require('./3f95_short_waist_d2_full_contact_certificate.cjs');
const sparse = require('./3f95_short_waist_d2_sparse_normal_rows.cjs');
const tiled = require('./3f95_short_waist_d2_tiled_meridian_tube.cjs');
const tube = require('./3f95_short_waist_d2_marked_meridian_normal_tube.cjs');
const I = require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs').interval;

const inputs = {
  '1962':{field:'196262a58025aae63874672fb92ab19eca7b9931342de49b5e42c44adc7339eb',r:.3833,a:.8625,
    frontier:'d3d9c60d36955d0c04f9a80ea264fd9797fa0567fa532cbd6f0cdf003b4858de'},
  '187b':{field:'187bcfde4b7a91a702799ee78d67cf340c14ef938fb39ec61e1023f096eea8d8',r:.375,a:.85,
    frontier:'912da45ae53f0735eed68ebed95ab2ebb11bf0762f60ad8e4b3eb3b67ce5e108'}
};
const digest = bytes => crypto.createHash('sha256').update(bytes).digest('hex');

function tests(d, r, axis) {
  const shell=tube.shell(r,axis);
  let onAnnulus=false;
  return {...sparse,
    six(o,j,i,l,b,grid) {
      onAnnulus=j===5 && l>=d.cut;
      return sparse.six(o,j,i,l,b,grid);
    },
    shapeGate(x) {
      const g=sparse.shapeGate(x,'tube',shell,r);
      if(onAnnulus) {
        const [p,v]=x;
        const low=p.slice(0,2).map(z=>Math.max(0,z[0],-z[1]));
        const rho=I.sqrtLo(I.down(I.down(low[0]*low[0])+I.down(low[1]*low[1])));
        g.ray=Math.min(v[2][0],I.down(rho-axis));
      }
      return g;
    }
  };
}
function run(dir, which, previous, out) {
  const specs=inputs[which], pre=fs.readFileSync(previous);
  if(!specs||digest(pre)!==specs.frontier)throw Error('different initial frontier');
  const z=closed.input(dir,...['open-outer-band-group.json','open-outer-band-1962.json','1962-to-contact-GN.json'].map(n=>path.join(dir,n)));
  const d=which==='1962'?z.parent:z.child, orig=JSON.parse(pre);
  if(d.tags.join()!==orig.fields.join()||d.tags.at(-1)!==specs.field||orig.radius!==specs.r||orig.axis!==specs.a||orig.alwaysDouble!==true)throw Error('different geometric field or budget');
  for(const name of ['sparse_normal_rows','rotated_normal_margin','marked_meridian_normal_tube','tiled_meridian_tube','marked_meridian_complete_gram','complete_meridian_reference','marked_meridian_size_and_material']){
    const s='3f95_short_waist_d2_'+name+'.cjs';
    if(digest(fs.readFileSync(path.join(__dirname,s)))!==orig.sources[s])throw Error('different geometric enclosure: '+s);
  }
  // The partial queue retains its paid cells. Both reference integrations enclose
  // the same fixed target and the same true cumulative meridional arclength.
  const panels=8192,seen=tests(d,specs.r,specs.a),identity=digest(JSON.stringify([specs,panels,orig.fields,orig.sources,digest(fs.readFileSync(__filename))]));
  let state=orig;
  if(fs.existsSync(out)){
    state=JSON.parse(fs.readFileSync(out));
    if(state.continuation!==identity)throw Error('different saved continuation');
  }
  while(state.rows.length && state.history.length<17) {
    const o=sparse.setup(d.field,d.physical,panels,state.rows,true);
    const level=state.history.length;
    while(state.rows.length && state.history.length===level) {
      state=tiled.step(o,state,row=>console.log(JSON.stringify(row)),32,32,seen);
      state.directedReferencePanels=panels;
      state.continuation=identity;
      fs.writeFileSync(out+'.tmp',JSON.stringify(state)+'\n');fs.renameSync(out+'.tmp',out);
    }
  }
  if(state.rows.length)return false;
  const last=state.history.at(-1);
  if(state.progress!==null||last.remaining!==0||BigInt(last.paid_numerator)!==3n*2n**112n*BigInt(last.angular_denominator)||
     Object.values(last.paid_bounds).some(x=>!(x>0&&Number.isFinite(x))))throw Error('incomplete terminal tube');
  return true;
}
module.exports={tests,run};
if(require.main===module){
  const [dir,which,previous,out]=process.argv.slice(2);
  if(!run(dir,which,previous,out))process.exitCode=1;
}
