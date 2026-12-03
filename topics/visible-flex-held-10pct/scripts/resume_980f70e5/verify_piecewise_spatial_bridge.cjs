"use strict";
/* Independent exact rational identities, all three closed polynomial pieces,
 * and a flat-base bridge comparison. This never certifies a candidate field. */
const G=require("./joint_positive_annulus_guard.cjs");
const B=require("./common_piecewise_spatial_bridge.cjs");
const Old=require("./common_5d3a_interface_bridge.cjs");
const {q,SCALE}=G;
const abs=n=>n<0n?-n:n;
function gcd(a,b){a=abs(a);b=abs(b);while(b){const c=a%b;a=b;b=c;}return a;}
class R{
 constructor(n,d=1n){n=BigInt(n);d=BigInt(d);if(!d)throw Error("Zero exact denominator");if(d<0n){n=-n;d=-d;}const g=gcd(n,d);this.n=n/g;this.d=d/g;}
 add(b){return new R(this.n*b.d+b.n*this.d,this.d*b.d);}
 sub(b){return this.add(new R(-b.n,b.d));}
 mul(b){return new R(this.n*b.n,this.d*b.d);}
 div(b){return new R(this.n*b.d,this.d*b.n);}
 pow(n){if(n<0)return new R(this.d,this.n).pow(-n);let a=this,v=r(1);while(n){if(n&1)v=v.mul(a);a=a.mul(a);n>>=1;}return v;}
}
const r=(n,d=1)=>new R(n,d),eq=(a,b)=>a.n*b.d===b.n*a.d;
const assert=(ok,msg)=>{if(!ok)throw Error(msg);};
const contains=(x,v)=>{assert(x.l*v.d<=v.n*SCALE&&v.n*SCALE<=x.h*v.d,"Exact rational escaped a directed interval");};
function evalQ(c,x){return c.reduceRight((s,a)=>s.mul(x).add(a),q(0));}
function derivative(c){return c.slice(1).map((x,i)=>x.mul(q(i+1)));}
function evalPiece(p,u,d){
 let c=p.power,w=p.right.sub(p.left);
 for(let k=0;k<d;k++)c=derivative(c);
 return evalQ(c,q(u.n,u.d)).div(w.pow(d));
}
function coefficientsEqual(a,b,msg){assert(a.length===b.length&&a.every((v,i)=>eq(v,b[i])),msg);}
const multiply=(a,b)=>{const c=Array.from({length:a.length+b.length-1},()=>r(0));a.forEach((x,i)=>b.forEach((y,j)=>{c[i+j]=c[i+j].add(x.mul(y));}));return c;};
function run(){
 // 1-S3(u)=(1-u)^2(1+2u) and 3/2-S3'(u)=6(u-1/2)^2.
 // These identities prove the complete interval bounds without sampling.
 coefficientsEqual(multiply([r(1),r(-2),r(1)],[r(1),r(2)]),[r(1),r(0),r(-3),r(2)],"Density upper bound");
 coefficientsEqual(multiply([r(-1,2),r(1)],[r(-1,2),r(1)]).map(x=>x.mul(r(6))),[r(3,2),r(-6),r(6)],"Density derivative peak");
 let contained=0,joins=0;
 for(const [an,ad]of [[1,4],[1,16],[1,64],[3,128]]){
  const a=r(an,ad),m=r(1).sub(a),k=B.zeroKernel([an,ad]);
  const exactBounds=[r(1),r(1).div(m),r(3).div(r(2).mul(a).mul(m))];
  exactBounds.forEach((v,d)=>contains(k.bounds[d],v));
  // Unit integral of the two half-density endpoint pieces and the plateau.
  assert(eq(a.div(r(2)).mul(r(2)).add(r(1).sub(a.mul(r(2)))).div(m),r(1)),"Density normalization");
  for(let j=0;j<3;j++)for(let n=0;n<=256;n++){
   const u=r(n,256),v=r(1).sub(u),D=m,zero=r(0),one=r(1);
   let expected;
   if(j===0)expected=[
    one.sub(a.mul(u.pow(3).sub(u.pow(4).div(r(2)))).div(D)),
    u.pow(2).mul(r(3).sub(u.mul(r(2)))).div(D).mul(r(-1)),
    u.mul(v).mul(r(-6)).div(a.mul(D))
   ];
   else if(j===1)expected=[
    one.sub(a.div(r(2)).add(one.sub(a.mul(r(2))).mul(u)).div(D)),
    r(-1).div(D),zero
   ];
   else expected=[
    a.mul(v.pow(3).sub(v.pow(4).div(r(2)))).div(D),
    v.pow(2).mul(r(3).sub(v.mul(r(2)))).div(D).mul(r(-1)),
    u.mul(v).mul(r(6)).div(a.mul(D))
   ];
   for(let d=0;d<3;d++){contains(evalPiece(k.pieces[j],u,d),expected[d]);contained++;}
   assert(expected[0].n>=0n&&expected[0].n<=expected[0].d,"Cutoff leaves [0,1]");
   assert(abs(expected[1].n)*exactBounds[1].d<=exactBounds[1].n*expected[1].d,"Slope bound");
   assert(abs(expected[2].n)*exactBounds[2].d<=exactBounds[2].n*expected[2].d,"Second derivative bound");
  }
  const jets=[[r(1),r(0),r(0)],[r(0),r(0),r(0)]];
  for(let d=0;d<3;d++){
   contains(evalPiece(k.pieces[0],r(0),d),jets[0][d]);contains(evalPiece(k.pieces[2],r(1),d),jets[1][d]);joins+=2;
   for(let j=0;j<2;j++){
    const common=d===0?(j===0?r(1).sub(a.div(r(2).mul(m))):a.div(r(2).mul(m))):d===1?r(-1).div(m):r(0);
    contains(evalPiece(k.pieces[j],r(1),d),common);
    contains(evalPiece(k.pieces[j+1],r(0),d),common);joins+=2;
   }
  }
 }
 const binding={canonical:"audit-flat-plane",stored_jet:"audit-flat-trace"};
 const contact={canonical:binding.canonical,inside:binding.stored_jet,outer_R:"1283/5000",
 frame_normal_theta:0,frame_normal_theta_theta:0,
 records:[0,1,2].map(j=>({radial_derivative:j,normal:0,normal_theta:0,normal_theta_theta:0,tangent:j===0?1e-12:0,tangent_theta:0,tangent_theta_theta:0}))};
 const base={K:q(0),eta:q(0),spectral:q(0),nz:q(1),support:q(1),radius:q(2),det:q(1,4),E:q(1)};
 const old=Old.bridge(contact,base,binding),fresh=B.bridge(contact,base,binding);
 assert(BigInt(fresh.exact.metric_spectral.hi)*100n<BigInt(old.exact.metric_spectral.hi)*55n,"New zero-order radial slope does not reduce the flat model");
 const expected=q(2).mul(q(64,63)).mul(G.fl(1e-12)).div(q(7,250));
 assert(BigInt(fresh.exact.metric_spectral.hi)>=expected.l,"Metric charge omitted the first variation");
 assert(fresh.widths.find(v=>v.d===0&&v.type==="tangent").width.join("/")==="7/250","Wrong full allowed tangent support");
 let rejected=0;
 for(const f of [
  ()=>B.zeroKernel([0,64]),()=>B.zeroKernel([1,2]),()=>B.zeroKernel([-1,64]),
  ()=>B.bridge(contact,base,{canonical:"other",stored_jet:binding.stored_jet}),
  ()=>B.bridge({...contact,records:contact.records.slice(0,2)},base,binding),
  ()=>B.refine(contact,{...old,stored_jet:"other"},binding)
 ]){try{f();}catch{rejected++;}}
 assert(rejected===6,"Unbound or incomplete input accepted");
 const result={exact_density_identities:2,exact_normalizations:4,exact_piece_jet_enclosures:contained,closed_join_checks:joins,rejected_unbound_or_invalid:rejected,
 flat_model:{meaning:"Independent exact planar comparison, not a candidate certificate",old_metric:old.metric_spectral,new_metric:fresh.metric_spectral,
 old_hessian:old.hessian,new_hessian:fresh.hessian},pass:true};
 console.log(JSON.stringify(result));return result;
}
module.exports={run};
if(require.main===module)run();
