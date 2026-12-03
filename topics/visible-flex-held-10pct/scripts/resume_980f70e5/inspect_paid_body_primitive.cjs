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
function describe(f,denominator){
 const center=k.center(f),bands=[];
 for(const [lo,hi] of [[0,16],[17,48],[49,96],[97,192],[193,f.order]]){
  if(lo>f.order||hi<lo)continue;
  const a=f.a.map((x,j)=>{const mode=Math.abs((j%(2*f.order+1))-f.order);return mode>=lo&&mode<=hi?x:0n;});
  const b=new p.Poly(f.degree,f.order,f.parity,a,0n);
  bands.push({laurent_k:[lo,Math.min(hi,f.order)],physical_frequency:"2*k",bound:output(p.quotientUp(p.bound(b),denominator))});
 }
 return {degree:f.degree,order:f.order,parity:f.parity,
   whole:output(p.quotientUp(p.bound(f),denominator)),
   center:output(p.quotientUp(p.bound(center),denominator)),
   uniform_remainder:output(p.quotientUp(f.error,denominator)),bands};
}
function save(file,x){fs.writeFileSync(file,JSON.stringify(x,null,2)+"\n");}
function main(root,out,selection="12,18,19"){
 root=path.resolve(root);out=path.resolve(out);fs.mkdirSync(out,{recursive:true});
 const all=files(root),fieldFile=exactFile(all,"original-field.json",EXPECTED.field),trialFile=exactFile(all,"original.trial",EXPECTED.trial),
 partitionFile=exactFile(all,"true-partition.jsonl.gz",EXPECTED.partition),rowsFile=exactFile(all,"metric.json.rows.jsonl",EXPECTED.rows),
 metricFile=exactFile(all,"metric.json");
 const supportFile=path.join(__dirname,"parameters/keep-shared-shoulder/equator-support.json");
 if(fileSHA(supportFile)!==EXPECTED.support)throw Error("Different original support");
 const saved=JSON.parse(fs.readFileSync(fieldFile)),field=saved.field,support=JSON.parse(fs.readFileSync(supportFile));
 const reader=new TrialReader(trialFile),head=reader.header;
 const contextBytes=zlib.gunzipSync(fs.readFileSync(path.join(path.dirname(trialFile),head.context_file))),context=JSON.parse(contextBytes);
 if(sha(contextBytes)!==head.context_sha256||head.field_sha256!==EXPECTED.field||head.inputs.support!==EXPECTED.support||
    JSON.stringify(context.grid)!==JSON.stringify(field.grid)||JSON.stringify(context.fy)!==JSON.stringify(field.node_derivatives))throw Error("Original context changed");
 const metric=JSON.parse(fs.readFileSync(metricFile)),rows=fs.readFileSync(rowsFile,"utf8").trim().split("\n").map(JSON.parse);
 const lines=zlib.gunzipSync(fs.readFileSync(partitionFile)).toString("utf8").trim().split("\n").map(JSON.parse),ph=lines.shift();
 if(ph.trial_sha256!==EXPECTED.trial||ph.field_sha256!==EXPECTED.field||lines.length!==1182||rows.length!==1182)throw Error("Different true partition");
 const selected=selection.split(",").map(Number).sort((a,b)=>a-b);
 if(new Set(selected).size!==selected.length||selected.some(i=>!Number.isInteger(i)||i<0||i>=rows.length))throw Error("Invalid selected original cells");
 const meanShift=o.exactMeanShift(field,support),basis=o.lagrangeBasis(head.degree),end=exactHex(head.physical_end_hex),chartEnd=exactHex(head.chart_end_hex);
 const results=[],budgets=new Map();let cached=-1,originalMN;
 for(const i of selected){
  const cell=lines[i],paid=rows[i],left=q(cell.left),right=q(cell.right),h=right.sub(left),index=cell.original_cell,sub=cell.trial_subcell;
  if(paid.cell!==i||paid.original_cell!==index||paid.subcell!==sub||JSON.stringify(paid.left)!==JSON.stringify(cell.left)||JSON.stringify(paid.right)!==JSON.stringify(cell.right))throw Error("Original row changed");
  const storedLeft=word(field.grid[index]),storedRight=word(field.grid[index+1]),physicalEnd=index===field.grid.length-2?end:storedRight;
  const trialLeft=storedLeft.add(physicalEnd.sub(storedLeft).mul(new Q(BigInt(sub),BigInt(head.subcells)))),trialRight=storedLeft.add(physicalEnd.sub(storedLeft).mul(new Q(BigInt(sub+1),BigInt(head.subcells))));
  if(left.cmp(trialLeft)<0||right.cmp(trialRight)>0)throw Error("Selected domain changed");
  if(cached!==index){reader.get(index);originalMN=o.originalData(field,context,index,meanShift);cached=index;}
  const trial=Array.from({length:6},(_,c)=>o.interpolate(reader.buffer,head,sub,c,basis)),physicalWidth=storedRight.sub(storedLeft),trialWidth=trialRight.sub(trialLeft);
  const mn=originalMN.map(x=>o.affine(x,left.sub(storedLeft).div(physicalWidth),h.div(physicalWidth)));
  const body=trial.map(x=>o.affine(x,left.sub(trialLeft).div(trialWidth),h.div(trialWidth)));
  const values=body.map(o.dataBall),ds=body.map(x=>o.dataBall(o.derivative(x,"radial",h))),dx=body.map(x=>o.dataBall(o.derivative(x,"angle")));
  const M=o.dataBall(mn[0]),N=o.dataBall(mn[1]),Ms=o.dataBall(o.derivative(mn[0],"radial",h)),Ns=o.dataBall(o.derivative(mn[1],"radial",h)),Mx=o.dataBall(o.derivative(mn[0],"angle")),Nx=o.dataBall(o.derivative(mn[1],"angle"));
  const {J,V}=o.chartPolynomials(support,left,h,chartEnd),{Js,Jx}=chartDerivatives(support,left,h,chartEnd),jlow=p.range(J)[0],nupper=p.range(N)[1];
  if(jlow<=0n||nupper>=0n)throw Error("Original sign branch failed");
  let epsE=0n,epsV=0n,chiSup=0n,chiRight=0n,residual=0n;const branches=[];
  for(const branch of cell.branches){
   const r=o.profileBall(branch,"r"),rp=o.profileBall(branch,"rp"),rpp=o.profileBall(branch,"rpp"),rlow=p.range(r)[0];
   const denominator=down(down(jlow,down(rlow,rlow)),down(-nupper,-nupper));
   const full=scaledBody({r,rp,rpp,M,N,J,V,Ms,Mx,Ns,Nx,e:values.slice(0,3),es:ds.slice(0,3),ex:dx.slice(0,3),v:values.slice(3),vs:ds.slice(3),vx:dx.slice(3)},p.arithmetic);
   epsE=max(epsE,p.quotientUp(k.normBound(full.e),denominator));epsV=max(epsV,p.quotientUp(k.normBound(full.v),denominator));
   const r2=mul(r,r),n2=mul(N,N),r2n2=mul(r2,n2),D=mul(J,r2n2);
   const Ds=p.add(mul(Js,r2n2),mul(J,p.add(mul(mul(p.integer(2),mul(r,rp)),n2),mul(r2,mul(p.integer(2),mul(N,Ns))))));
   const Dx=p.add(mul(Jx,r2n2),mul(J,mul(r2,mul(p.integer(2),mul(N,Nx)))));
   const B=mul(mul(J,M),mul(r,n2)),C=mul(mul(mul(J,r2),p.sub(mul(M,M),mul(r,rpp))),N);
   const b=k.budget({F:full.e,J,V,D,Ds,Dx,B,C,h,denominator_lower:denominator,jacobian_lower:jlow});
   if(!b.exact_primitive_left_zero)throw Error("Primitive changed the complete initial side");
   chiSup=max(chiSup,b.primitive_sup);chiRight=max(chiRight,b.primitive_right);residual=max(residual,b.residual);
   const fields={};for(const name of ["primitive_sup","primitive_right","direct_remainder","rotation","advection","denominator_change","residual","omega","relative_denominator_derivative","A_increment","B_local_from_e","original_remainder_norm"])fields[name]=output(b[name]);
   branches.push({original_components:{e:full.e.map(f=>describe(f,denominator)),v:full.v.map(f=>describe(f,denominator))},
     correction:fields,exact_primitive_left_zero:true});
  }
  if(epsE!==BigInt(paid.eps_e)||epsV!==BigInt(paid.eps_v))throw Error("Selected polynomial numerator no longer matches the paid whole-cell norm");
  const oldA=upQ(epsE,h),oldB=upQ(epsE,h.mul(h).div(TWO)),newA=chiRight+upQ(residual,h),newB=upQ(chiSup,h)+upQ(residual,h.mul(h).div(TWO));
  const adopt=newA<=oldA&&newB<=oldB;
  const result={cell:i,original_cell:index,left:pair(left),right:pair(right),width:pair(h),chart_active:left.cmp(chartEnd)<0,
   paid_eps_e:output(epsE),paid_eps_v:output(epsV),old_A_increment:output(oldA),old_B_local_from_e:output(oldB),
   new_A_increment:output(newA),new_B_local_from_e:output(newB),A_ratio:Number(newA)/Number(oldA),B_local_ratio:Number(newB)/Number(oldB),
   old_terminal_B_from_e:output(oldB+upQ(oldA,end.sub(right))),new_terminal_B_from_e:output(newB+upQ(newA,end.sub(right))),
   adopt_if_both_costs_improve:adopt,branches};
  results.push(result);budgets.set(i,{adopt,chiSup,chiRight,residual});
  save(path.join(out,"cell-"+i+".json"),result);
  console.log(JSON.stringify({selected_cell:i,original_cell:index,old_A:result.old_A_increment.display,new_A:result.new_A_increment.display,
   A_ratio:result.A_ratio,B_local_ratio:result.B_local_ratio,old_terminal_B:result.old_terminal_B_from_e.display,new_terminal_B:result.new_terminal_B_from_e.display,
   adopt,correction:branches.map(x=>Object.fromEntries(Object.entries(x.correction).map(([key,v])=>[key,v.display])))}));
 }
 fs.closeSync(reader.fd);
 let A=BigInt(metric.initial.A),B=BigInt(metric.initial.B),previous=ZERO;
 for(let i=0;i<rows.length;i++){
  const row=rows[i],left=q(row.left),right=q(row.right),h=right.sub(left),ee=BigInt(row.eps_e),ev=BigInt(row.eps_v),b=budgets.get(i);
  if(left.cmp(previous)!==0)throw Error("Unpaid gap");previous=right;
  if(b?.adopt){B+=upQ(ev+A,h)+upQ(b.chiSup,h)+upQ(b.residual,h.mul(h).div(TWO));A+=b.chiRight+upQ(b.residual,h);}
  else{B+=upQ(ev+A,h)+upQ(ee,h.mul(h).div(TWO));A+=upQ(ee,h);}
 }
 if(previous.cmp(end))throw Error("Incomplete inherited domain");
 const result={schema:"HELD10-SELECTED-BODY-PRIMITIVE-v1",identity:{...EXPECTED,context_sha256:head.context_sha256},
  sources:Object.fromEntries(["inspect_paid_body_primitive.cjs","body_radial_primitive_budget.cjs","certify_signed_polynomial_trial.cjs","certified_signed_polynomial.cjs","scaled_chart_body_residual.cjs"].map(n=>[n,fileSHA(path.join(__dirname,n))])),
  selected_cells:selected,adopted_cells:results.filter(r=>r.adopt_if_both_costs_improve).map(r=>r.cell),
  original_endpoint:{A:output(BigInt(metric.frame_error_upper)),B:output(BigInt(metric.body_error_upper))},new_endpoint:{A:output(A),B:output(B)},
  proof_scope:"Only selected existing cells have a new signed primitive posterior bound; other eps rows are the exact inherited R296 ledger. The new B update separately pays the primitive inside each cell. No field, trial or whole-shoulder metric was recomputed.",
  derivative_scope:"P is an exact chosen finite polynomial. Ds uses the true-profile rp and exact original Ns/Js. No unknown C0 remainder is differentiated.",
  component_scope:"Local residual components are not endpoint directional errors; the original skew transport is retained only through its norm in this budget.",
  closed_surface_complete:false};
 save(path.join(out,"summary.json"),result);console.log(JSON.stringify({selected_primitive_complete:true,adopted_cells:result.adopted_cells,new_endpoint:result.new_endpoint,
  source_sha256:result.sources,summary_sha256:fileSHA(path.join(out,"summary.json"))}));
 return result;
}
module.exports={main,chartDerivatives};
if(require.main===module)main(...process.argv.slice(2));
