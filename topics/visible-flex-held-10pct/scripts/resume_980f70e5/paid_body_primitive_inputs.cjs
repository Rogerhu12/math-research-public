"use strict";
// Inspect only selected already-paid cells, preserving every old field and
// profile word. This constructs no replacement field or whole-shoulder metric.
const fs=require("node:fs"),path=require("node:path"),zlib=require("node:zlib"),crypto=require("node:crypto"),Module=require("node:module");
const sha=b=>crypto.createHash("sha256").update(b).digest("hex");
const fileSHA=f=>sha(fs.readFileSync(f));
const EXPECTED={
 field:"6955b1f150b1e90958d6662dd9a899f49f3006dd580b0ca9fc73d1acde7d59ac",
 trial:"ba43bff7cbd1e045c37ac3af378145d0f8845931ec5292e6b212957b420afc43",
 partition:"c8e780c83e9cb1a6565513068dafbac56257f446acb841e512fd2d9fd80d1409",
 rows:"c139ec04b8f0d1b484383f17d6ba7b676f8c699b2ef249a7dcbc6fa7ed32f3ab",
 validator:"30c0aac1a7d0ec263975df0a7d4bcfee64347c714475058cba959d7924609410",
 polynomial:"4461444a24cdcf6a2287c87144de30785e86302a47167714c3eec92dee38bb88",
 scaled:"e29a497dbe6a452eb83d29b4a643901d3fb7883751f137342e79c9a0d0570202",
 support:"a0551daba6345e4594edaac454987025e4817c9e89a8f469fb6708daed6ab626"
};
function files(root,out=[]){for(const e of fs.readdirSync(root,{withFileTypes:true})){const f=path.join(root,e.name);if(e.isDirectory())files(f,out);else if(e.isFile())out.push(f);}return out;}
function exactFile(all,name,want){const a=all.filter(f=>path.basename(f)===name&&(!want||fileSHA(f)===want));if(a.length!==1)throw Error("Expected one exact "+name);return a[0];}
const sourcePath=path.join(__dirname,"certify_signed_polynomial_trial.cjs"),source=fs.readFileSync(sourcePath,"utf8");
if(sha(source)!==EXPECTED.validator)throw Error("Changed original validator");
const original=new Module(sourcePath,module);original.filename=sourcePath;original.paths=Module._nodeModulePaths(__dirname);
// Only make existing local definitions readable; the paid source is unchanged.
original._compile(source+"\nmodule.exports.inspectionOnly={TrialReader,exactHex,word,pair,q,down,upQ};\n",sourcePath);
const o=original.exports,{TrialReader,exactHex,word,pair,q,down,upQ}=o.inspectionOnly;
const p=require("./certified_signed_polynomial.cjs"),k=require("./body_radial_primitive_budget.cjs"),{Q}=require("./keep_macro_variable_anisotropy.cjs"),{scaledBody}=require("./scaled_chart_body_residual.cjs");
if(fileSHA(path.join(__dirname,"certified_signed_polynomial.cjs"))!==EXPECTED.polynomial||fileSHA(path.join(__dirname,"scaled_chart_body_residual.cjs"))!==EXPECTED.scaled)throw Error("Changed original polynomial or numerator arithmetic");
const ZERO=new Q(0n),ONE=new Q(1n),TWO=new Q(2n),S=p.SCALE;
const max=(a,b)=>a>b?a:b,plus=xs=>xs.reduce(p.add),mul=p.mul;
function output(x){return {ticks:x.toString(),decimal_upper:p.decimalUp(x,30),display:Number(x)/Number(S)};}
function chartDerivatives(support,left,width,chartEnd){
 if(left.cmp(chartEnd)>=0)return {Js:p.zero(),Jx:p.zero(1)};
 if(left.add(width).cmp(chartEnd)>0)throw Error("Cell crosses the chart exit");
 const order=support.core_frequencies.at(-1)/2,coeff=Array.from({length:order+1},()=>o.column([ZERO]));
 for(let i=0;i<support.core_frequencies.length;i++){
  const m=support.core_frequencies[i],v=exactHex(support.core_coefficients_hex[i]).mul(new Q(BigInt(1-m*m))).div(new Q(BigInt(-2*m)));
  coeff[m/2]=o.column([v]);
 }
 const qdata={degree:0,order,parity:1,columns:coeff};
 const q1=o.derivative(qdata,"angle"),Qp=o.dataBall(q1),Qpp=o.dataBall(o.derivative(q1,"angle"));
 const x=p.fromRationals(1,0,0,[pair(left.div(chartEnd)),pair(width.div(chartEnd))]),one=p.integer(1);
 const x2=mul(x,x),x3=mul(x2,x),x4=mul(x3,x),x5=mul(x4,x);
 const eta=p.sub(p.add(p.sub(one,mul(p.integer(10),x3)),mul(p.integer(15),x4)),mul(p.integer(6),x5));
 const prime=mul(p.rational(-30n*chartEnd.d,chartEnd.n),mul(x2,mul(p.sub(one,x),p.sub(one,x))));
 return {Js:mul(prime,Qp),Jx:mul(eta,Qpp)};
}

class PaidInputs {
 constructor(root,importedRoot=null){
  this.root=path.resolve(root);const all=files(this.root);
  this.fieldFile=exactFile(all,"original-field.json",EXPECTED.field);
  this.trialFile=exactFile(all,"original.trial",EXPECTED.trial);
  this.partitionFile=exactFile(all,"true-partition.jsonl.gz",EXPECTED.partition);
  this.rowsFile=exactFile(all,"metric.json.rows.jsonl",EXPECTED.rows);
  this.metricFile=exactFile(all,"metric.json");
  const manifest=exactFile(all,"certificate-manifest.json","170d754670c131ba1b9456ee396d29ed3068dca22cce389355ebd5e1f444f4ea");
  this.metric=JSON.parse(fs.readFileSync(this.metricFile));this.saved=JSON.parse(fs.readFileSync(this.fieldFile));this.field=this.saved.field;
  this.supportFile=path.join(__dirname,"parameters/keep-shared-shoulder/equator-support.json");
  if(fileSHA(this.supportFile)!==EXPECTED.support)throw Error("Different original support");
  this.support=JSON.parse(fs.readFileSync(this.supportFile));
  this.reader=new TrialReader(this.trialFile);this.head=this.reader.header;
  const bytes=zlib.gunzipSync(fs.readFileSync(path.join(path.dirname(this.trialFile),this.head.context_file)));
  this.context=JSON.parse(bytes);
  if(sha(bytes)!==this.head.context_sha256||this.head.field_sha256!==EXPECTED.field||this.head.inputs.support!==EXPECTED.support||
     JSON.stringify(this.context.grid)!==JSON.stringify(this.field.grid)||JSON.stringify(this.context.fy)!==JSON.stringify(this.field.node_derivatives))throw Error("Different original Lobatto context");
  this.rows=fs.readFileSync(this.rowsFile,"utf8").trim().split("\n").map(JSON.parse);
  const pp=zlib.gunzipSync(fs.readFileSync(this.partitionFile)).toString("utf8").trim().split("\n").map(JSON.parse);this.partitionHeader=pp.shift();this.partition=pp;
  if(this.partitionHeader.trial_sha256!==EXPECTED.trial||this.partitionHeader.field_sha256!==EXPECTED.field||pp.length!==1182||this.rows.length!==1182)throw Error("Different paid domain");
  this.end=exactHex(this.head.physical_end_hex);this.chartEnd=exactHex(this.head.chart_end_hex);this.meanShift=o.exactMeanShift(this.field,this.support);
  if(this.end.cmp(new Q(7182982917234425n,4503599627370496n))||JSON.stringify(pair(this.meanShift))!==JSON.stringify(this.metric.initial.exact_mean_shift))throw Error("Changed exact end or original free-equator mean");
  if(!this.metric.complete_original_domain||this.metric.completed_cells!==1182||this.metric.scale_bits!==240||this.metric.rows_sha256!==EXPECTED.rows||
    this.metric.identity.field_sha256!==EXPECTED.field||this.metric.identity.trial_sha256!==EXPECTED.trial||this.metric.identity.partition_sha256!==EXPECTED.partition)throw Error("Incomplete or different paid metric ledger");
  if(this.saved.binding.equator!=="free"||this.saved.binding.raw!==this.head.curve||this.field.z.some(x=>x!==0))throw Error("Different original problem");
  let left=ZERO;
  for(let i=0;i<pp.length;i++){
   const row=this.rows[i],cell=pp[i];
   if(row.cell!==i||JSON.stringify(row.left)!==JSON.stringify(cell.left)||JSON.stringify(row.right)!==JSON.stringify(cell.right)||row.original_cell!==cell.original_cell||row.subcell!==cell.trial_subcell||q(row.left).cmp(left))throw Error("Original row coverage changed");
   left=q(row.right);
  }
  if(left.cmp(this.end))throw Error("Missing exact terminal cell");
  this.basis=o.lagrangeBasis(this.head.degree);this.cached=-1;
  this.imported=new Map();this.importedIdentity=null;
  if(importedRoot){
   const list=files(path.resolve(importedRoot)),sum=exactFile(list,"summary.json","b0612220422e4dc2c9deabdfe5fad0f758b5fe7ed736d76512c6187624a2b3ce");
   const old=JSON.parse(fs.readFileSync(sum));
   if(old.identity.field!==EXPECTED.field||old.identity.trial!==EXPECTED.trial||old.identity.partition!==EXPECTED.partition||old.selected_cells.join(",")!=="16,17,18,19")throw Error("Different already-paid primitive packet bundle");
   for(const i of old.selected_cells)this.imported.set(i,exactFile(list,"cell-"+i+"-data.json.gz"));
   this.importedIdentity={run:47077774434,artifact:15703973445,summary_sha256:fileSHA(sum),zip_sha256:"51d14d3b33563d9c1dd9ea42b725629400964d1a9f755efc717fb0f5a9f74b2b"};
  }
  this.identity={field_sha256:EXPECTED.field,trial_sha256:EXPECTED.trial,partition_sha256:EXPECTED.partition,
   paid_rows_sha256:EXPECTED.rows,paid_metric_sha256:fileSHA(this.metricFile),certificate_manifest_sha256:fileSHA(manifest),
   context_sha256:this.head.context_sha256,support_sha256:EXPECTED.support,initial:this.metric.initial,physical_end:pair(this.end),original_curve:this.head.curve};
 }
 get(i){
  const row=this.rows[i],cell=this.partition[i],left=q(cell.left),right=q(cell.right),h=right.sub(left);
  if(cell.kind!=="ordinary"||cell.branches.length!==1)return {kind:"inherited_original_row",reason:"Original knot band or multiple valid profile branches retained without a new correction",row,h};
  if(this.imported.has(i)){
   const file=this.imported.get(i),bytes=fs.readFileSync(file),z=JSON.parse(zlib.gunzipSync(bytes)),decode=f=>new p.Poly(f.degree,f.order,f.parity,f.a.map(BigInt),BigInt(f.error));
   if(z.schema!=="HELD10-EXACT-SELECTED-PRIMITIVE-DATA-v1"||z.cell!==i||z.scale_bits!==240||JSON.stringify(z.width)!==JSON.stringify(pair(h))||
      z.paid_eps_e!==row.eps_e||z.paid_eps_v!==row.eps_v)throw Error("Different actual imported cell");
   const data={};for(const n of ["J","V","D","Ds","Dx","B","C"])data[n]=decode(z[n]);
   data.F=z.F.map(decode);data.h=h;data.denominator_lower=BigInt(z.denominator_lower);data.jacobian_lower=BigInt(z.jacobian_lower);
   if(p.quotientUp(k.normBound(data.F),data.denominator_lower)!==BigInt(row.eps_e))throw Error("Imported full original e numerator does not match its paid row");
   return {kind:"primitive",row,h,data,provenance:{kind:"already_paid_exact_packet",sha256:sha(bytes),...this.importedIdentity}};
  }
  const field=this.field,support=this.support,head=this.head,index=cell.original_cell,sub=cell.trial_subcell;
  const storedLeft=word(field.grid[index]),storedRight=word(field.grid[index+1]),end=index===field.grid.length-2?this.end:storedRight;
  const trialLeft=storedLeft.add(end.sub(storedLeft).mul(new Q(BigInt(sub),BigInt(head.subcells)))),trialRight=storedLeft.add(end.sub(storedLeft).mul(new Q(BigInt(sub+1),BigInt(head.subcells))));
  if(q(cell.stored_left).cmp(storedLeft)||q(cell.stored_right).cmp(storedRight)||q(cell.trial_left).cmp(trialLeft)||q(cell.trial_right).cmp(trialRight)||left.cmp(trialLeft)<0||right.cmp(trialRight)>0)throw Error("Original polynomial domain changed");
  if(this.cached!==index){this.reader.get(index);this.originalMN=o.originalData(field,this.context,index,this.meanShift);this.cached=index;}
  const physicalWidth=storedRight.sub(storedLeft),trialWidth=trialRight.sub(trialLeft);
  const mn=this.originalMN.map(x=>o.affine(x,left.sub(storedLeft).div(physicalWidth),h.div(physicalWidth)));
  const trial=Array.from({length:6},(_,c)=>o.interpolate(this.reader.buffer,head,sub,c,this.basis));
  const body=trial.map(x=>o.affine(x,left.sub(trialLeft).div(trialWidth),h.div(trialWidth)));
  const values=body.map(o.dataBall),ds=body.map(x=>o.dataBall(o.derivative(x,"radial",h))),dx=body.map(x=>o.dataBall(o.derivative(x,"angle")));
  const M=o.dataBall(mn[0]),N=o.dataBall(mn[1]),Ms=o.dataBall(o.derivative(mn[0],"radial",h)),Ns=o.dataBall(o.derivative(mn[1],"radial",h)),Mx=o.dataBall(o.derivative(mn[0],"angle")),Nx=o.dataBall(o.derivative(mn[1],"angle"));
  const {J,V}=o.chartPolynomials(support,left,h,this.chartEnd),{Js,Jx}=chartDerivatives(support,left,h,this.chartEnd),jlow=p.range(J)[0],nupper=p.range(N)[1];
  if(jlow<=0n||nupper>=0n)throw Error("Original sign branch changed");
  const branch=cell.branches[0],r=o.profileBall(branch,"r"),rp=o.profileBall(branch,"rp"),rpp=o.profileBall(branch,"rpp"),rlow=p.range(r)[0];
  const denominator=down(down(jlow,down(rlow,rlow)),down(-nupper,-nupper));
  if(rlow<=0n||denominator<=0n)throw Error("Lost positive original denominator");
  const full=scaledBody({r,rp,rpp,M,N,J,V,Ms,Mx,Ns,Nx,e:values.slice(0,3),es:ds.slice(0,3),ex:dx.slice(0,3),v:values.slice(3),vs:ds.slice(3),vx:dx.slice(3)},p.arithmetic);
  if(p.quotientUp(k.normBound(full.e),denominator)!==BigInt(row.eps_e)||p.quotientUp(k.normBound(full.v),denominator)!==BigInt(row.eps_v))throw Error("Reorganized numerator no longer matches the paid exact row "+i);
  const r2=mul(r,r),n2=mul(N,N),r2n2=mul(r2,n2),D=mul(J,r2n2);
  const Ds=p.add(mul(Js,r2n2),mul(J,p.add(mul(mul(p.integer(2),mul(r,rp)),n2),mul(r2,mul(p.integer(2),mul(N,Ns))))));
  const Dx=p.add(mul(Jx,r2n2),mul(J,mul(r2,mul(p.integer(2),mul(N,Nx)))));
  const B=mul(mul(J,M),mul(r,n2)),C=mul(mul(mul(J,r2),p.sub(mul(M,M),mul(r,rpp))),N);
  return {kind:"primitive",row,h,data:{F:full.e,J,V,D,Ds,Dx,B,C,h,denominator_lower:denominator,jacobian_lower:jlow},
   provenance:{kind:"same_paid_field_trial_and_profile_exact_numerator",original_norms_reproduced:true}};
 }
 close(){fs.closeSync(this.reader.fd);}
}
module.exports={PaidInputs,EXPECTED,p,k,Q,sha,fileSHA,files,exactFile,q,pair,upQ,output,ZERO,TWO};
