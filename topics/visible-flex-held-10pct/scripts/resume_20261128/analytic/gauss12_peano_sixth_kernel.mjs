#!/usr/bin/env node
// Exact rational enclosure of the absolute sixth Peano kernel of ideal Gauss12.
// The full derivative measure includes every fifth-derivative jump.
// This ideal-rule calculation does not certify a floating quadrature or a field.
import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {fileURLToPath, pathToFileURL} from 'node:url';
// BEGIN_EXACT_ALGORITHM_CORE
const absBig = x => x<0n?-x:x;
function gcd(a,b){a=absBig(a);b=absBig(b);while(b){const r=a%b;a=b;b=r;}return a||1n;}
class F {
 constructor(n,d=1n){n=BigInt(n);d=BigInt(d);if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d;}const g=gcd(n,d);this.n=n/g;this.d=d/g;}
 add(v){v=ff(v);return new F(this.n*v.d+v.n*this.d,this.d*v.d);}
 sub(v){v=ff(v);return new F(this.n*v.d-v.n*this.d,this.d*v.d);}
 mul(v){v=ff(v);return new F(this.n*v.n,this.d*v.d);}
 div(v){v=ff(v);return new F(this.n*v.d,this.d*v.n);}
 neg(){return new F(-this.n,this.d);}
 abs(){return new F(absBig(this.n),this.d);}
 pow(k){if(k<0)throw Error("negative degree");return new F(this.n**BigInt(k),this.d**BigInt(k));}
 cmp(v){v=ff(v);const a=this.n*v.d-v.n*this.d;return a<0n?-1:a>0n?1:0;}
 pair(){return [String(this.n),String(this.d)];}
 dec(){return Number(this.n)/Number(this.d);}
}
function ff(v){return v instanceof F?v:new F(v);}
function fromPair(v){return new F(v[0],v[1]);}
function choose(n,k){let x=1n;for(let j=1;j<=k;j++)x=x*BigInt(n-j+1)/BigInt(j);return x;}
function minF(a,b){return a.cmp(b)<=0?a:b;}
function maxF(a,b){return a.cmp(b)>=0?a:b;}
function poly(c,x){let y=new F(0);for(let k=c.length-1;k>=0;k--)y=y.mul(x).add(c[k]);return y;}
function imul(a,b){const p=[a[0].mul(b[0]),a[0].mul(b[1]),a[1].mul(b[0]),a[1].mul(b[1])];return [p.reduce(minF),p.reduce(maxF)];}
function ipoly(c,x){let y=[new F(0),new F(0)];for(let k=c.length-1;k>=0;k--){y=imul(y,x);y=[y[0].add(c[k]),y[1].add(c[k])];}return y;}
function floorDiv(n,d){let q=n/d;if(n<0n&&n%d)q--;return q;}
function dyadicOut(a,b,bits){const D=1n<<BigInt(bits);return [new F(floorDiv(a.n*D,a.d),D),new F(-floorDiv(-b.n*D,b.d),D)];}
function rootData(){
 const n=12,S=Array.from({length:13},()=>0n);
 for(let k=0;k<=6;k++)S[n-2*k]=(k%2?-1n:1n)*choose(n,k)*choose(2*n-2*k,n);
 const deriv=S.slice(1).map((v,i)=>v*BigInt(i+1));
 const roots=[];
 let left=new F(0),fl=poly(S,left);
 for(let i=1;i<=128;i++){
  const right=new F(i,128),fr=poly(S,right);
  if(fl.n===0n||fr.n===0n)throw Error("grid unexpectedly has exact root");
  if((fl.n<0n)!==(fr.n<0n)){
   let a=left,b=right,fa=fl;
   for(let j=0;j<64;j++){const m=a.add(b).div(2),fm=poly(S,m);if(!fm.n)throw Error("rational root");if((fm.n<0n)===(fa.n<0n)){a=m;fa=fm;}else b=m;}
   const p=ipoly(deriv,[a,b]).map(v=>v.div(4096));
   if(p[0].cmp(0)<=0&&p[1].cmp(0)>=0)throw Error("derivative interval crosses zero");
   const p2=[minF(p[0].pow(2),p[1].pow(2)),maxF(p[0].pow(2),p[1].pow(2))];
   const ox=[new F(1).sub(b.pow(2)),new F(1).sub(a.pow(2))],den=imul(ox,p2);
   const w=dyadicOut(new F(1).div(den[1]),new F(1).div(den[0]),80);
   roots.push({xlo:a.pair(),xhi:b.pair(),wlo:w[0].pair(),whi:w[1].pair(),
      signlo:poly(S,a).cmp(0),signhi:poly(S,b).cmp(0)});
  }
  left=right;fl=fr;
 }
 if(roots.length!==6)throw Error("not twelve distinct real roots by parity");
 return {schema:"ideal-legendre12-exact-root-and-weight-enclosures-v1",scaled_legendre_coefficients:S.map(String),legendre_scale:4096,
 positive_roots:roots,grid_denominator:128,exact_bisections_per_positive_root:64,weight_dyadic_outward_bits:80,
 derivative_weight_formula:"transformed [0,1] weight = 1/((1-x^2)*P12'(x)^2)",canonical_ideal_rule_only:true,actual_floating_nodes_read:false};
}
function fullNodes(data){
 let positive=data.positive_roots.map(v=>({lo:fromPair(v.xlo),hi:fromPair(v.xhi),wl:fromPair(v.wlo),wh:fromPair(v.whi)}));
 let xs=[...positive.slice().reverse().map(v=>({...v,lo:v.hi.neg(),hi:v.lo.neg()})),...positive];
 return xs.map(v=>{const lo=v.lo.add(1).div(2),hi=v.hi.add(1).div(2);return {lo,hi,u:lo.add(hi).div(2),wl:v.wl,wh:v.wh,w:v.wl.add(v.wh).div(2)};});
}
function bernsteinOn(a,b,nodes){
 const h=b.sub(a),active=nodes.filter(v=>v.u.cmp(b)>=0),power=[];
 for(let k=0;k<=6;k++){
  let c=new F(choose(6,k)).mul(new F(1).sub(a).pow(6-k)).div(720);
  if(k<=5)for(const v of active)c=c.sub(v.w.mul(choose(5,k)).mul(v.u.sub(a).pow(5-k)).div(120));
  power.push(c.mul(h.neg().pow(k)));
 }
 return Array.from({length:7},(_,j)=>{
  let c=new F(0);for(let k=0;k<=j;k++)c=c.add(power[k].mul(new F(choose(j,k),choose(6,k))));return c;
 });
}
function bisectBernstein(B){
 let row=B,L=[row[0]],R=[row[row.length-1]];
 while(row.length>1){row=row.slice(0,-1).map((v,i)=>v.add(row[i+1]).div(2));L.push(row[0]);R.push(row[row.length-1]);}
 return [L,R.reverse()];
}
function kernelBound(data,depth=7){
 const nodes=fullNodes(data),cuts=[new F(0),...nodes.map(v=>v.u),new F(1)];
 let perturbation=new F(0),sumWeightLo=new F(0),sumWeightHi=new F(0);
 for(const v of nodes){perturbation=perturbation.add(v.wh.sub(v.wl).div(2*120)).add(v.w.mul(v.hi.sub(v.lo).div(2)).div(24));sumWeightLo=sumWeightLo.add(v.wl);sumWeightHi=sumWeightHi.add(v.wh);}
 let upper=new F(0),lowerHat=new F(0),leaves=0;
 const pieces=[];
 function visit(B,d){if(!d){leaves++;for(const c of B)upper=maxF(upper,c.abs());const halves=bisectBernstein(B);lowerHat=maxF(lowerHat,halves[0][6].abs());return;}for(const half of bisectBernstein(B))visit(half,d-1);}
 for(let j=0;j<cuts.length-1;j++){const B=bernsteinOn(cuts[j],cuts[j+1],nodes);visit(B,depth);pieces.push({left:cuts[j].pair(),right:cuts[j+1].pair(),bernstein:B.map(v=>v.pair())});}
 const u=upper.add(perturbation),l=maxF(new F(0),lowerHat.sub(perturbation));
 return {schema:"ideal-Gauss12-r6-complete-Peano-kernel-bound-v1",interval:[0,1],derivative_measure_order:6,
 exact_rational_upper:u.pair(),exact_rational_lower_from_evaluations:l.pair(),decimal_upper_presentation:u.dec(),
 decimal_lower_presentation:l.dec(),exact_node_weight_perturbation:perturbation.pair(),decimal_perturbation_presentation:perturbation.dec(),
 pieces:13,bisection_depth:depth,complete_Bernstein_leaves:leaves,
 ideal_total_weight_interval:[sumWeightLo.pair(),sumWeightHi.pair()],
 ideal_total_weight_one_enclosed:sumWeightLo.cmp(1)<=0&&sumWeightHi.cmp(1)>=0,
 actual_floating_rule_or_original_core_not_evaluated:true,
 all_piece_coefficients:pieces};
}

// END_EXACT_ALGORITHM_CORE
export {rootData, kernelBound};
function main(){
 const args=process.argv.slice(2);
 if(args.includes('--help')){process.stdout.write('Usage: node gauss12_peano_sixth_kernel.mjs --out /outside/repository/report.json [--depth 7]\n');return;}
 function option(name, fallback){const i=args.indexOf(name);if(i<0)return fallback;if(args.lastIndexOf(name)!==i||i+1===args.length)throw Error('One value required for '+name);return args[i+1];}
 const out=path.resolve(option('--out',''));
 if(!args.includes('--out'))throw Error('An explicit outside-repository report path is required');
 const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'../../../../..');
 const rel=path.relative(root,out);
 if(!rel||(!rel.startsWith('..'+path.sep)&&!path.isAbsolute(rel)))throw Error('Scientific certificate arrays must remain outside the repository');
 const depth=Number(option('--depth','7'));
 if(!Number.isInteger(depth)||depth<0||depth>12)throw Error('Choose a finite Bernstein subdivision depth 0..12');
 const started=Date.now(),data=rootData(),result=kernelBound(data,depth);
 const report={source:fileURLToPath(import.meta.url),source_sha256:createHash('sha256').update(fs.readFileSync(fileURLToPath(import.meta.url))).digest('hex'),
   recorded_utc:new Date().toISOString(),runtime:'Node BigInt exact rational arithmetic',
   root_enclosures:data,result,elapsed_wall_ms:Date.now()-started,actual_floating_rule_or_core_evaluated:false};
 fs.writeFileSync(out,JSON.stringify(report,null,2)+'\n',{flag:'wx'});
 process.stdout.write(JSON.stringify({out,absolute_kernel_upper:result.exact_rational_upper,
   decimal_upper_presentation:result.decimal_upper_presentation,complete_leaves:result.complete_Bernstein_leaves})+'\n');
}
if(process.argv[1]&&import.meta.url===pathToFileURL(path.resolve(process.argv[1])).href)main();

