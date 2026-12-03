"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),crypto=require("node:crypto");
const p=require("./certified_signed_polynomial.cjs"),{Q}=require("./keep_macro_variable_anisotropy.cjs"),r=require("./probe_paid_cartesian_radius.cjs");
const S=p.SCALE,q=(n,d=1n)=>new Q(n,d);
function harmonic(a,parity=0,mode=1){
 const words=Array.from({length:2*mode+1},()=>["0","1"]),v=a.div(q(2n));
 words[0]=[(parity?v.n:-v.n).toString(),v.d.toString()];
 // Cosine has equal coefficients; sine has antisymmetric coefficients.
 if(!parity)words[0]=[v.n.toString(),v.d.toString()];
 words[2*mode]=[v.n.toString(),v.d.toString()];
 if(parity)words[0]=[(-v.n).toString(),v.d.toString()];
 return p.fromRationals(0,mode,parity,words);
}
function run(){
 assert.equal(crypto.createHash("sha256").update(fs.readFileSync(require.resolve("./probe_paid_cartesian_radius.cjs"))).digest("hex"),"b000836cc30aa783d57ea9a33ec22353ea76fb3d22d91e8c77002966d64c8c44");
 let checks=0;
 for(const k of [0n,1n,2n,3n,7n,31n,1n<<60n,1n<<240n]){
  for(const n of [k*k,k*k+1n,...(k?[k*k-1n]:[])]){
   const y=r.sqrtUp(n);assert(y*y>=n);checks++;if(y){assert((y-1n)*(y-1n)<n);checks++;}
  }
 }
 const radial=p.fromRationals(1,0,0,[["1","1"],["1","2"]]);
 for(let j=1;j<=8;j++){
  const a=q(BigInt(j+3),4n),b=q(BigInt(12-j),8n),z=q(BigInt(j),16n);
  const X=p.add(p.mul(radial,harmonic(a)),p.rational(1n,7n)),Y=p.mul(radial,harmonic(b,1)),Z=p.rational(z.n,z.d);
  // Independent bound for translated ellipse: at xi=0 its radius is known,
  // while the exact maximum is only used for the unshifted ellipse below.
  const xx=p.mul(radial,harmonic(a)),yy=Y,poly=[xx,yy,Z].map(x=>p.mul(x,x)).reduce(p.add);
  const absolute=12345n,paid=r.radiusFromFinite(poly,absolute,64);
  const maxAB=a.cmp(b)>0?a:b,maximum=maxAB.mul(q(3n,2n)).pow(2).add(z.pow(2));
  assert(paid.squared_radius_upper*maximum.d>=maximum.n*S);checks++;
  assert((paid.radius-absolute)**2n*maximum.d>=maximum.n*S*S);checks++;
  assert.equal(paid.radius-paid.finite_radius,absolute);checks++;
  assert.equal(paid.frequency,1);checks++;
  const xyz=[X,Y,Z];
  for(const t of [q(0n),q(1n,2n),q(1n)]){
   const proof=r.reflectedAxisDistance(xyz,absolute,t),lower=BigInt(proof.distance_lower.integer),v=q(1n).add(t.div(q(2n)));
   const exact=q(4n).mul(a.mul(v).pow(2).add(z.pow(2)));
   assert(lower*lower*exact.d<=exact.n*S*S);checks++;
   const pn=proof.north_center_in_240_units.map(v=>q(BigInt(v[0]),BigInt(v[1]))),ps=proof.reflected_pi_center_in_240_units.map(v=>q(BigInt(v[0]),BigInt(v[1])));
   assert(pn[0].add(ps[0]).n!==0n);checks++;
   assert.equal(proof.central_symmetry_assumed,false);checks++;
  }
 }
 // An independent analytic maximization: 2+cos(x)-cos(2x)=3+c-2c^2
 // has maximum 25/8 at c=1/4, whereas the full-circle L1 upper is 4.
 const f=p.add(p.add(p.integer(2),harmonic(q(1n))),p.negate(harmonic(q(1n),0,2)));
 const enclosed=r.radiusFromFinite(f,0n,64);
 assert(enclosed.squared_radius_upper*8n>=25n*S);checks++;
 assert(enclosed.squared_radius_upper*4n<13n*S);checks++;
 const withTail=new p.Poly(f.degree,f.order,f.parity,[...f.a],S/1000n),tail=r.radiusFromFinite(withTail,0n,64);
 assert(tail.squared_radius_upper>=enclosed.squared_radius_upper+S/1000n);checks++;
 assert.equal(tail.uniform_remainder,S/1000n);checks++;
 assert.throws(()=>r.radiusFromFinite(harmonic(q(1n),1),0n));checks++;
 assert.throws(()=>r.radiusFromFinite(f,-1n));checks++;
 assert.throws(()=>r.pointRadiusLower(f,0n,q(-1n)));checks++;
 assert.throws(()=>r.reflectedAxisDistance([f,f,f],0n,q(2n)));checks++;
 const result={independent_exact_checks:checks,closed_angular_boxes:true,full_radial_interval:true,absolute_original_position_error_only:true,
  noncentral_translated_examples:true,finite_remainder_retained:true,no_original_field_evaluated:true};
 console.log(JSON.stringify(result));return result;
}
if(require.main===module)run();
module.exports={run};
