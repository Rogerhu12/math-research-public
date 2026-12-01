'use strict';

// Consume the rational J5 point from the exact 13691c finite patch and the
// actual 9ac rim. Each proposed radius is below the preceding diameter / 10.
const fs=require('node:fs');
const prefix=require('./3f95_root_material_margin_d2_prefix.cjs');
const observer=require('./3f95_r262_d2_planar_band_observe.cjs');
const cap=require('./3f95_r262_d2_three_marked_normal_caps.cjs');
const I=cap.interval;
const exactField='13691cc25e1ba7b472141cc606398ad5dd84f79082e71b59f0d9f1c8c1fc7e19';
const decimalBounds=[
  [167006124948n,167006124949n],
  [16670669539165854n,16670669539165855n],
  [-9315376651749898n,-9315376651749897n]
];

function prove(body) {
  const [p,n]=cap.rim(body),flip=v=>v.map(x=>[-x[1],-x[0]]);
  const q=decimalBounds.map(([l,h])=>[I.rat(l,10n**16n)[0],I.rat(h,10n**16n)[1]]);
  // D > 3.82532585 comes independently from the two R443 cuts.
  let oldLower=382532585n;
  const stages=[];
  for(const [rNumerator,Dnumerator] of [[38253258n,382649000n],[38264900n,382650280n]]) {
    if(10n*rNumerator>oldLower)
      throw Error('radius is not justified by the previous strict lower bound');
    const r=I.rat(rNumerator,100000000n), D=I.rat(Dnumerator,100000000n);
    const [v,b]=cap.caps(q,p,n,r,D)[2];
    const [u,c]=cap.caps(q,flip(p),flip(n),r,D)[0];
    const a=I.plus(I.scale(v,I.rat(287)),I.scale(u,I.rat(100)));
    const rhs=I.add(I.mul(I.rat(287),b),I.mul(I.rat(100),c));
    const excess=I.sub(I.sq(rhs),I.norm(a));
    if(rhs[0]<=0n || excess[0]<=0n)throw Error('normal-cap separation failed');
    stages.push({r:rNumerator.toString()+'/100000000',diameter:Dnumerator.toString()+'/100000000',
      rhs_lower_numerator:rhs[0].toString(),squared_gap_lower_numerator:excess[0].toString()});
    oldLower=Dnumerator;
  }
  return {field:exactField,band:prefix.registered,point:'J5, t=2012/4096, u=pi/2, phase=0',
    near_outside_weight:287,far_inside_diameter_weight:100,precision_bits:128,stages};
}

if(require.main===module) {
  if(process.argv.length!==3)throw Error('expected exact finite patch directory');
  const path=require('node:path'), proc=require('node:child_process');
  const patch=process.argv[2];
  const head=JSON.parse(fs.readFileSync(path.join(patch,'identity.json'),'utf8'));
  if(head.root_prefix!==prefix.registered || head.sha256!==exactField)throw Error('different materials');
  const checker=path.join(__dirname,'3f95_short_waist_d2_joint_ball_point.py');
  const checked=fs.readFileSync(checker);
  const gitBlob=require('node:crypto').createHash('sha1').update('blob '+checked.length+'\0').update(checked).digest('hex');
  if(gitBlob!=='d4e74a4582dbea2d1b45046a72a85bcdd2c24b4a')throw Error('different exact point consumer');
  const r=proc.spawnSync('python3',[checker,patch],
    {encoding:'utf8'});
  if(r.status!==0)throw Error('the exact finite point was not authenticated');
  // Read only the small identity and coordinates as decimal text. Python has
  // already checked every integer endpoint before writing its report.
  const receipt=JSON.parse(r.stdout);
  if(receipt.field!==exactField || receipt.chart!==5 || receipt.t!=='2012/4096'
    || receipt.u!=='pi/2' || receipt.phase!==0 || receipt.decimal_scale!=='1e-16')
    throw Error('wrong finite point');
  const body=prefix.build();
  if(observer.coefficientDigest(body)!==prefix.registered)throw Error('different retained band');
  console.log(JSON.stringify(prove(body)));
}
module.exports={prove};
