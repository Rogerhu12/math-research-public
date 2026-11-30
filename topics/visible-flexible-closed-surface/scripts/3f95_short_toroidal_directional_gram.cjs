'use strict';
// These two optional operations preserve the physical field and the entire frozen metric.
function meanSample(K, center, slopes, k, j, nu) {
  const {pt, add, sub, mul, div, ball, hull} = K;
  const displacement = mul(K.U, sub(div(pt(k + .5), pt(181)), div(pt(j + .5), pt(nu))));
  const delta = add(displacement, ball(-2e-14, 2e-14));
  return add(center, mul(delta, slopes.reduce(hull)));
}

function rotatedUpper(K, center, radial, angular, e0, g0, ec, gc, ds, du) {
  const {pt, add, sub, mul, div, scale, sq, ball} = K;
  const abs = x => Math.max(-x[0], x[1]);
  const midpoint = x => .5*x[0] + .5*x[1];
  const dot = (x,y) => x.reduce((sum,v,j) => add(sum, mul(v,y[j])),pt(0));

  // Each chosen numerical factor is a fixed dyadic. No eigensystem accuracy is required.
  const ke=pt(1/Math.sqrt(midpoint(e0))), kg=pt(1/Math.sqrt(midpoint(g0)));
  const a=midpoint(center[0])*ke[0]*ke[0], b=midpoint(center[1])*ke[0]*kg[0], d=midpoint(center[2])*kg[0]*kg[0];
  const theta=.5*Math.atan2(2*b,a-d), c=pt(Math.cos(theta)), s=pt(Math.sin(theta));
  const c2=sq(c), s2=sq(s), cs=mul(c,s), aa=sq(ke), bb=mul(ke,kg), dd=sq(kg);
  const weights=[
    [mul(c2,aa),scale(2,mul(cs,bb)),mul(s2,dd)],
    [scale(-1,mul(cs,aa)),mul(sub(c2,s2),bb),mul(cs,dd)],
    [mul(s2,aa),scale(-2,mul(cs,bb)),mul(c2,dd)],
  ];
  const bounds=weights.map(q=>{
    const z=dot(q,center);
    const r=(ds*abs(dot(q,radial))+du*abs(dot(q,angular)))*(1+1e-12)+1e-14;
    return ball(z[0]-r,z[1]+r);
  });
  const [x,y,z]=bounds;
  const metric=mul(add(c2,s2),pt(Math.min(mul(aa,ec)[0],mul(dd,gc)[0])));
  if(!(metric[0]>0))return Infinity;
  function sideMax(left,off,right){
    const halfDifference=scale(.5,sub(pt(left),pt(right)));
    const radicand=add(sq(halfDifference),sq(pt(off)));
    const candidate=Math.sqrt(radicand[1]);
    let root=ball(candidate+2e-14/(candidate+1e-8),candidate+2e-14/(candidate+1e-8))[1];
    if(sq(pt(root))[0]<radicand[1])root=candidate+1e-7;
    if(sq(pt(root))[0]<radicand[1])throw Error('Unverified upper spectral root');
    return add(scale(.5,add(pt(left),pt(right))),pt(root))[1];
  }
  const largest=Math.max(sideMax(x[1],abs(y),z[1]),sideMax(-x[0],abs(y),-z[0]));
  return div(pt(largest),metric)[1];
}

module.exports={meanSample,rotatedUpper};

if(typeof require!=='undefined' && require.main===module){
  const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
  const K=require('./3f95_short_toroidal_arch_bounds.cjs'),P=require('./3f95_short_toroidal_incoming_bounds.cjs'),
    F=require('./3f95_short_toroidal_fitted_bounds.cjs'),C=require('./3f95_short_toroidal_correlated_gram.cjs'),
    Q=require('./3f95_short_toroidal_current_point.cjs');
  const [mp,fp]=process.argv.slice(2);
  if(!mp||!fp)throw Error('Expected the R358 donor manifest and R369 actual 96-span fitted packet');
  const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
  const mb=fs.readFileSync(mp), fb=fs.readFileSync(fp);
  if(sha(mb)!=='7953a3b79fa2f372e34bb7fca033b4b7aaebe7fb72b235f1c3cd17861673531e'||
    sha(fb)!=='b9841f9550467665df4d3f0a946d84224707c78818acdb0281ac601147633498')
    throw Error('Different R369 replay data');
  const manifest=JSON.parse(mb),data=JSON.parse(fb);
  const bytes=fs.readFileSync(path.join(path.dirname(mp),manifest.payload_file));
  if(sha(bytes)!==data.donor||bytes.length!==385*8649*8)throw Error('Different original donor payload');
  const at=manifest.s.findIndex((s,j)=>s<=data.phys.cut&&manifest.s[j+1]>data.phys.cut);
  if(at<0)throw Error('The exact inlet span is missing');
  const raw=[...manifest.s.slice(at,at+2)];
  for(const j of [at,at+1])raw.push(Array.from({length:8649},(_,k)=>bytes.readDoubleLE(8*(8649*j+k))));
  const make=C.bindings(K,P,F,data,raw,data.actual),indices=new Set([92,585,1300]);
  const out={field:data.fitted_archive,coefficient:data.fitted_coefficient,target:data.target,
    packet:sha(fb),donor:sha(bytes),source:sha(fs.readFileSync(__filename))};
  for(const [name,option] of [['original',null],['signed_mean',{meanSample}],['signed_and_rotated',module.exports]]){
    const r=C.correlatedLevel(K,make,data,8192,4096,indices,Infinity,1,option);
    out[name]=r.paid;
  }
  out.point=Q.lower(K,make,data,8192,4096,[585.5/8192],module.exports);
  for(let j=0;j<indices.size;j++){
    if(!(out.signed_and_rotated[j][1]<out.signed_mean[j][1]&&out.signed_mean[j][1]<out.original[j][1]))
      throw Error('Expected directed improvement on the three registered rows');
  }
  if(!(out.point.strict_lower>.00107602158))throw Error('Missing the same actual center witness');
  console.log(JSON.stringify(out));
}
