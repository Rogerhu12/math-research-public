/* Finite evaluation of an already certified Cartesian polynomial trial.
   No original shoulder field, Fourier mode, or physical chart is changed.
   The proof's trial-to-true bound is reported separately from floating evaluation. */
"use strict";
const FIELD="6955b1f150b1e90958d6662dd9a899f49f3006dd580b0ca9fc73d1acde7d59ac";
const CURVE="bf5e0d8d767f1eb58a012865a5642cbbc1c88d9ca7d1906af3bbf25af4d7ecb9";
function weights(degree,t){
 if(!Number.isInteger(degree)||degree<1||degree>16||!(t>=0&&t<=1))throw Error("Finite interpolation request");
 const x=degree*t,w=[];let choose=1,sum=0;
 for(let i=0;i<=degree;i++){if(x===i)return Array.from({length:degree+1},(_,j)=>j===i?1:0);if(i)choose=choose*(degree-i+1)/i;const v=(i%2?-choose:choose)/(x-i);w.push(v);sum+=v;}
 if(!Number.isFinite(sum)||sum===0)throw Error("Singular finite interpolation");
 return w.map(x=>x/sum);
}
function coefficients(record,head,subcell,t,component){
 const a=weights(head.degree,t),m=head.order,answer=[];
 if(component<0||component>=head.components||subcell<0||subcell>=head.subcells)throw Error("Finite record component");
 for(let k=0;k<=m;k++){let x=0;for(let i=0;i<=head.degree;i++)x+=a[i]*record.readDoubleLE(8+8*(((subcell*head.degree+i)*head.components+component)*(m+1)+k));if(!Number.isFinite(x))throw Error("Nonfinite trial word");answer.push(x);}
 return answer;
}
function laurent(c,parity,theta){
 if(parity!==0&&parity!==1)throw Error("Unknown Laurent parity");
 let v=parity?0:c[0];for(let k=1;k<c.length;k++)v+=2*c[k]*(parity?-Math.sin(k*theta):Math.cos(k*theta));return v;
}
function rationalHelpers(){
 const f=require("./registered_closed_family.cjs"),rat=f.rational;
 const word=x=>f.word(...x),num=x=>{let n=x[0],d=x[1],sgn=1;if(n<0n){n=-n;sgn=-1;}if(!n)return 0;const a=Math.max(0,n.toString(2).length-53),b=Math.max(0,d.toString(2).length-53);return sgn*Number(n>>BigInt(a))/Number(d>>BigInt(b))*2**(a-b);},cmp=(a,b)=>{const d=a[0]*b[1]-b[0]*a[1];return d<0n?-1:d>0n?1:0;};
 const add=(a,b)=>rat(f.word(a[0]*b[1]+b[0]*a[1],a[1]*b[1])),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>rat(f.word(a[0]*b[0],a[1]*b[1])),div=(a,b)=>rat(f.word(a[0]*b[1],a[1]*b[0]));
 function hex(s){const m=/^(-?)0x([0-9a-f]+)\.([0-9a-f]*)p([+-]?\d+)$/i.exec(s);if(!m)throw Error("Exact hexadecimal word required");let n=BigInt("0x"+m[2]+m[3])*(m[1]?-1n:1n),e=Number(m[4])-4*m[3].length;return rat(f.word(e>=0?n<<BigInt(e):n,e>=0?1n:1n<<BigInt(-e)));}
 function binary(x){if(!Number.isFinite(x))throw Error("Nonfinite physical word");if(x===0)return [0n,1n];const b=new ArrayBuffer(8),v=new DataView(b);v.setFloat64(0,x,false);const h=v.getBigUint64(0,false),n=(h>>63n?-1n:1n)*((h>>52n&2047n)?(h&((1n<<52n)-1n))+(1n<<52n):h&((1n<<52n)-1n)),e=Number(h>>52n&2047n)?Number(h>>52n&2047n)-1075:-1074;return rat(f.word(e>=0?n<<BigInt(e):n,e>=0?1n:1n<<BigInt(-e)));}
 return {rat,word,num,cmp,add,sub,mul,div,hex,binary};
}
function run(trialPath,fieldPath,supportPath,framePath,rowsPath,outPath,stride=32){
 const fs=require("node:fs"),path=require("node:path"),zlib=require("node:zlib"),crypto=require("node:crypto"),{Reader}=require("./cartesian_polynomial_trial_reader.cjs"),{rat,word,num,cmp,add,sub,mul,div,hex,binary}=rationalHelpers();
 const digest=b=>crypto.createHash("sha256").update(b).digest("hex"),read=p=>JSON.parse(fs.readFileSync(p));
 function fileSHA(p){const h=crypto.createHash("sha256"),fd=fs.openSync(p,"r"),b=Buffer.alloc(1048576);try{for(let n;(n=fs.readSync(fd,b,0,b.length,null));)h.update(b.subarray(0,n));}finally{fs.closeSync(fd);}return h.digest("hex");}
 const reader=new Reader(trialPath,12,"HELD10-CARTESIAN-TRIAL-v1"),head=reader.header,saved=read(fieldPath),support=read(supportPath),frame=read(framePath);
 const contextPath=path.join(path.dirname(trialPath),head.context_file),contextBytes=zlib.gunzipSync(fs.readFileSync(contextPath)),context=JSON.parse(contextBytes),rowsBytes=fs.readFileSync(rowsPath),rows=rowsBytes.toString().trim().split("\n").map(JSON.parse);
 const ids={field:fileSHA(fieldPath),trial:fileSHA(trialPath),context:digest(contextBytes),support:fileSHA(supportPath),frame:fileSHA(framePath),rows:digest(rowsBytes),canonical:CURVE};
 if(ids.field!==FIELD||head.field_sha256!==FIELD||head.curve!==CURVE||saved.binding.raw!==CURVE||head.inputs.support!==ids.support||head.context_sha256!==ids.context||context.field_sha256!==FIELD||JSON.stringify(context.grid)!==JSON.stringify(saved.field.grid))throw Error("Another original shoulder trial or physical input");
 if(head.components!==12||head.angular_step!==1||head.order!==256||head.degree!==8||head.subcells!==2||JSON.stringify(head.parity)!==JSON.stringify([0,1,0,0,1,0,1,0,1,0,1,0]))throw Error("Different paid Cartesian representation");
 if(!frame.whole_original_frame_certificate||!frame.complete_original_domain||frame.identity.field_sha256!==FIELD||frame.identity.curve!==CURVE||frame.identity.cartesian_trial_sha256!==ids.trial||frame.identity.cartesian_context_sha256!==ids.context||frame.rows_sha256!==ids.rows||frame.completed_cells!==rows.length)throw Error("The same whole physical frame certificate is required");
 const end=hex(head.physical_end_hex),chartEnd=hex(head.chart_end_hex),grid=saved.field.grid.map(binary);grid[grid.length-1]=end;
 if(cmp(rat(frame.physical_end.join("/")),end)||cmp(rat(frame.covered_end.join("/")),end)||head.physical_end_hex!==saved.binding.cut||head.chart_end_hex!==saved.binding.chart||head.cells!==grid.length-1)throw Error("Different exact physical cut");
 let expected=[0n,1n];
 for(let i=0;i<rows.length;i++){const r=rows[i],a=rat(r.left.join("/")),b=rat(r.right.join("/"));if(r.cell!==i||r.scale_bits!==240||cmp(a,expected)||cmp(b,a)<=0||BigInt(r.position_error)<0n)throw Error("Incomplete exact frame rows");expected=b;}
 if(cmp(expected,end))throw Error("Uncovered physical endpoint");
 if(!Number.isInteger(+stride)||+stride<1)throw Error("Positive original-node stride required");
 const chosen=grid.filter((_,j)=>j%+stride===0||j===grid.length-1);chosen.push(chartEnd);
 const labels=[...new Map(chosen.map(x=>[word(x),x])).values()].sort(cmp),rings=[];
 const frequencies=support.core_frequencies,exactCoefficients=support.core_coefficients_hex.map(hex);let sum=[0n,1n];
 for(let j=0;j<frequencies.length;j++){const m=frequencies[j];if(!Number.isInteger(m)||m!==2*j+2)throw Error("Different original support modes");let a=mul(exactCoefficients[j],[BigInt(1-m*m),1n]);if(a[0]<0n)a=[-a[0],a[1]];sum=add(sum,a);}
 const jlow=sub([1n,1n],sum);if(jlow[0]<=0n)throw Error("Global exact original chart monotonicity not paid");
 const jf=(jlow[0]*(1n<<40n))/jlow[1],jlower=Number(jf)/2**40;if(!(jlower>0))throw Error("Insufficient finite inverse lower bound");
 let cell=0;
 for(const ell of labels){
  while(cell+1<grid.length-1&&cmp(ell,grid[cell+1])>0)cell++;
  const left=grid[cell],width=sub(grid[cell+1],left),fraction=div(sub(ell,left),width),scaled=mul(fraction,[BigInt(head.subcells),1n]);let sc=Number(scaled[0]/scaled[1]);if(sc===head.subcells)sc--;const t=num(sub(scaled,[BigInt(sc),1n]));
  const record=reader.get(cell),cc=Array.from({length:3},(_,d)=>coefficients(record,head,sc,t,d));
  const covers=rows.filter(q=>cmp(rat(q.left.join("/")),ell)<=0&&cmp(ell,rat(q.right.join("/")))<=0);
  if(!covers.length)throw Error("Missing certified trial-to-true point coverage");
  const bound=covers.reduce((a,b)=>a>BigInt(b.position_error)?a:BigInt(b.position_error),0n);
  rings.push({ell_exact:word(ell),original_cell:cell,trial_subcell:sc,radial_fraction:t,coefficients:cc,
    certified_trial_to_true_position_bound:{scaled_integer:String(bound),scale_bits:240}});
 }
 // Traverse the remaining existing records only to check original joins and completeness.
 for(let i=reader.index+1;i<head.cells;i++)reader.get(i);fs.closeSync(reader.fd);
 const result={schema:"HELD10-PAID-SHOULDER-PREVIEW-v1",identity:ids,physical_end_exact:word(end),chart_end_exact:word(chartEnd),
  original_grid_nodes:grid.length,retained_angular_order:256,parity:[0,1,0],angular_rate:1,
  chart:{frequencies,coefficients:exactCoefficients.map(num),jacobian_lower_exact:word(jlow),inverse_jacobian_lower:jlower},rings,
  source_sha256:fileSHA(__filename),scope:"Finite all-mode evaluations of the paid Cartesian trial. The per-ring certified_trial_to_true_position_bound encloses the exact trial polynomial to the true shoulder only; floating interpolation, Fourier evaluation, and physical-angle inversion are not included in that bound. No new primal solve or whole closed-surface proof."};
 fs.mkdirSync(path.dirname(outPath),{recursive:true});fs.writeFileSync(outPath,JSON.stringify(result)+"\n");
 process.stdout.write(JSON.stringify({canonical:CURVE,field:FIELD,trial:ids.trial,frame:ids.frame,original_cells:head.cells,retained_order:256,rings:rings.length,sha256:fileSHA(outPath)})+"\n");return result;
}
function evaluateRing(packet,ring,physicalAngle){
 const {inverseComputationalAngle,number}=require("./registered_closed_family.cjs"),ch=packet.chart;
 if(packet.schema!=="HELD10-PAID-SHOULDER-PREVIEW-v1"||packet.retained_angular_order!==256||packet.angular_rate!==1||ring.coefficients.some(a=>a.length!==257))throw Error("Changed finite trial coefficient table");
 const inv=inverseComputationalAngle(physicalAngle,number(ring.ell_exact),ch.frequencies,ch.coefficients,number(packet.chart_end_exact),ch.inverse_jacobian_lower);
 return {xyz:ring.coefficients.map((a,k)=>laurent(a,packet.parity[k],inv.value)),physical_angle:physicalAngle,computational_angle:inv.value,
  finite_inverse_residual:inv.residual,certified_trial_to_true_position_bound:ring.certified_trial_to_true_position_bound,
  total_floating_vertex_error_bound:null};
}
module.exports={FIELD,CURVE,weights,coefficients,laurent,rationalHelpers,run,evaluateRing};
if(require.main===module)run(...process.argv.slice(2));
