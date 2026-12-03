"use strict";
/* Read an immutable whole-shoulder frame certificate and sharpen only |Xhat|.
 * The actual absolute Cartesian position error is inherited from each paid row.
 * This probe never recomputes a field, frame residual, support or curvature.
 */
const fs=require("node:fs"),path=require("node:path"),zlib=require("node:zlib"),crypto=require("node:crypto");
const p=require("./certified_signed_polynomial.cjs"),c=require("./certify_signed_polynomial_trial.cjs");
const angular=require("./certified_signed_angular_boxes.cjs"),{Q}=require("./keep_macro_variable_anisotropy.cjs");
const {Reader,interpolate}=require("./cartesian_polynomial_trial_reader.cjs");
const S=p.SCALE,max=(a,b)=>a>b?a:b,min=(a,b)=>a<b?a:b,q=x=>new Q(x[0],x[1]),pair=x=>[x.n.toString(),x.d.toString()];
const sha=bytes=>crypto.createHash("sha256").update(bytes).digest("hex");
function fileSHA(file){const h=crypto.createHash("sha256"),fd=fs.openSync(file,"r"),b=Buffer.alloc(1<<20);let n;while((n=fs.readSync(fd,b,0,b.length,null)))h.update(b.subarray(0,n));fs.closeSync(fd);return h.digest("hex");}
const PINS={
 "certified_signed_polynomial.cjs":"4461444a24cdcf6a2287c87144de30785e86302a47167714c3eec92dee38bb88",
 "certify_signed_polynomial_trial.cjs":"30c0aac1a7d0ec263975df0a7d4bcfee64347c714475058cba959d7924609410",
 "cartesian_polynomial_trial_reader.cjs":"ec3aadab7459e9b638fb122fe997c0e4524cbc5222d37ca6f43c290cce184d41",
 "certified_signed_angular_boxes.cjs":"ffdbde1acbd6c9bcb13e23e1b3e711eaf1d582bd16940d0dbb7e53ae0eb2687d",
 "joint_positive_annulus_guard.cjs":"e60cab5f5e3a8995c33c3976748f6da9b5c5e630c85d6c80294c70c2b480b48a",
 "keep_macro_variable_anisotropy.cjs":"b6f37d71a83d829f3ec43900162c9ec7e4fef87608695bc6f51f639247553c0e"};
const EXPECTED={
 field:"6955b1f150b1e90958d6662dd9a899f49f3006dd580b0ca9fc73d1acde7d59ac",
 curve:"bf5e0d8d767f1eb58a012865a5642cbbc1c88d9ca7d1906af3bbf25af4d7ecb9",
 manifest:"8a9d30b2b2524e855a9e62d5bc4c89e4ae1c5265fa77edd5a80439842cbd7deb",
 report:"6fb33fdd8aba14bac44d5c4506e9e42852e76b32b379010a5ce078a8b4433340",
 rows:"d32b53b82744e91e8f61a36de78836bdc1707955458fbaf77d6d765e69ba6772",
 trial:"79354b1f1695e20359c6386f6d3e3e82f09d0ccee8bd5b8912ad32cb49ddb92b",
 context:"d2536e6c7717ff906b25313613d853c5634a0b45663dace69ef27d314823f3a9",
 partition:"75bdfbe3d15ecba826d480bb7d23098cb178221418ea09a36e8d522bf71fc976",
 meridian:"79caf94fe8eba2a67d6298e702904b3a5fc9241f39d6ce3722d238a50dbd56b0",
 end:["7182982917234425","4503599627370496"]};
const read=file=>JSON.parse(fs.readFileSync(file)),same=(a,b,message)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(message);};
function sqrtUp(n){if(n<0n)throw Error("Negative squared radius");if(n===0n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)/2n;if(y>=x)break;x=y;}return x*x===n?x:x+1n;}
function radiusFromFinite(poly,positionError,boxes=128){
 if(!(poly instanceof p.Poly)||poly.parity!==0||positionError<0n)throw Error("An even real squared-norm ball and a nonnegative absolute error are required");
 const oldUpper=p.range(poly)[1];if(oldUpper<0n)throw Error("A squared norm cannot have a negative whole-domain upper bound");
 const enclosure=angular.enclose(poly,{boxes,frequency:1}),range=angular.globalRange(enclosure),squared=min(oldUpper,range[1]);
 if(squared<0n)throw Error("A squared norm cannot have a negative box upper bound");
 return {old_finite_radius:sqrtUp(oldUpper*S),finite_radius:sqrtUp(squared*S),radius:sqrtUp(squared*S)+positionError,
  squared_radius_upper:squared,box_range:range,uniform_remainder:poly.error,boxes,frequency:1,whole_radial_interval:true,whole_closed_angular_circle:true};
}
function bound(x){return {integer:x.toString(),scale_bits:240,decimal_upper:p.decimalUp(x,24)};}
function pointRadiusLower(poly,positionError,t){
 if(!(poly instanceof p.Poly)||poly.parity!==0||positionError<0n||t.cmp(new Q(0n))<0||t.cmp(new Q(1n))>0)throw Error("A closed-interval finite point is required");
 const width=2*poly.order+1;let value=new Q(0n);
 for(let j=poly.degree;j>=0;j--)value=value.mul(t).add(new Q(poly.a.slice(j*width,(j+1)*width).reduce((a,b)=>a+b,0n)));
 const lower=max(0n,p.floor(value.n,value.d)-poly.error),root=sqrtUp(lower*S),floorRoot=root*root===lower*S?root:root-1n;
 return max(0n,floorRoot-positionError);
}
function boundLower(x){const ten=10n**24n,n=p.floor(x*ten,S),digits=n.toString().padStart(25,"0");return {integer:x.toString(),scale_bits:240,decimal_lower:digits.slice(0,-24)+"."+digits.slice(-24)};}

function pointCenter(poly,t,halfTurns=0){
 if(!(poly instanceof p.Poly)||![0,1].includes(halfTurns)||t.cmp(new Q(0n))<0||t.cmp(new Q(1n))>0)throw Error("A closed-cell axis point is required");
 const width=2*poly.order+1;let value=new Q(0n);
 for(let j=poly.degree;j>=0;j--){
  let sum=0n;for(let k=-poly.order;k<=poly.order;k++)sum+=poly.a[j*width+k+poly.order]*BigInt(halfTurns&&(Math.abs(k)%2)?-1:1);
  value=value.mul(t).add(new Q(sum));
 }
 return value;
}
function reflectedAxisDistance(xyz,positionError,t){
 if(!Array.isArray(xyz)||xyz.length!==3||positionError<0n)throw Error("Three finite components and the paid absolute position error are required");
 const north=xyz.map(x=>pointCenter(x,t,0)),south=xyz.map((x,j)=>{const v=pointCenter(x,t,1);return j===2?v.neg():v;});
 const delta=north.map((x,j)=>x.sub(south[j])),square=delta.map(x=>x.mul(x)).reduce((a,b)=>a.add(b),new Q(0n));
 const radial=p.floor(square.n,square.d),ceilRoot=sqrtUp(radial),floorRoot=ceilRoot*ceilRoot===radial?ceilRoot:ceilRoot-1n;
 const finiteErrors=xyz.map(x=>2n*x.error),finiteNorm=p.normUp(finiteErrors),lower=max(0n,floorRoot-finiteNorm-2n*positionError);
 return {north_center_in_240_units:north.map(pair),reflected_pi_center_in_240_units:south.map(pair),finite_component_errors_in_240_units:finiteErrors.map(String),
  finite_vector_error_in_240_units:finiteNorm.toString(),two_original_absolute_position_errors_in_240_units:(2n*positionError).toString(),
  exact_center_distance_squared_in_240_squared_units:pair(square),distance_lower:boundLower(lower),
  placement:"Original shoulder equator z=0; second point reflects the original north shoulder at xi=pi across z=0",
  central_symmetry_assumed:false};
}

function loadPaid(root){
 root=path.resolve(root);
 const files={"frame-manifest.json":EXPECTED.manifest,"frame.json":EXPECTED.report,"frame.json.rows.jsonl":EXPECTED.rows,
  "original-field.json":EXPECTED.field,"cartesian.trial":EXPECTED.trial,"cartesian-partition.jsonl.gz":EXPECTED.partition};
 for(const [n,h]of Object.entries(files))if(fileSHA(path.join(root,n))!==h)throw Error("Different paid original "+n);
 for(const [n,h]of Object.entries(PINS))if(fileSHA(path.join(__dirname,n))!==h)throw Error("Different frozen source "+n);
 const manifest=read(path.join(root,"frame-manifest.json")),report=read(path.join(root,"frame.json")),saved=read(path.join(root,"original-field.json"));
 const rows=fs.readFileSync(path.join(root,"frame.json.rows.jsonl"),"utf8").trim().split("\n").map(JSON.parse);
 const partition=zlib.gunzipSync(fs.readFileSync(path.join(root,"cartesian-partition.jsonl.gz"))).toString("utf8").trim().split("\n").map(JSON.parse),header=partition.shift();
 if(manifest.complete_original_frame!==true||report.whole_original_frame_certificate!==true||report.complete_original_domain!==true||report.completed_cells!==1182||rows.length!==1182||partition.length!==1182)throw Error("Incomplete original shoulder");
 if(report.identity.field_sha256!==EXPECTED.field||report.identity.curve!==EXPECTED.curve||report.identity.cartesian_trial_sha256!==EXPECTED.trial||report.identity.cartesian_context_sha256!==EXPECTED.context||header.trial_sha256!==EXPECTED.trial||header.field_sha256!==EXPECTED.field||header.coordinate!=="arc"||header.meridian_source_sha256!==EXPECTED.meridian)throw Error("Different original chart, field or meridian");
 same(report.physical_end,EXPECTED.end,"Different original cut");
 const reader=new Reader(path.join(root,"cartesian.trial"),12,"HELD10-CARTESIAN-TRIAL-v1"),h=reader.header;
 if(h.components!==12||h.angular_step!==1||h.order!==256||h.field_sha256!==EXPECTED.field||h.curve!==EXPECTED.curve||h.context_sha256!==EXPECTED.context||saved.binding.cut!==h.physical_end_hex||saved.binding.equator!=="free")throw Error("Different original finite Cartesian representation");
 const contextBytes=zlib.gunzipSync(fs.readFileSync(path.join(root,h.context_file)));
 if(sha(contextBytes)!==EXPECTED.context)throw Error("Different original Cartesian context");
 const context=JSON.parse(contextBytes);same(context.grid,saved.field.grid,"Different original grid");same(context.fy,saved.field.node_derivatives,"Different original finite derivatives");
 let last=new Q(0n),largest=0n;
 for(let i=0;i<rows.length;i++){
  const r=rows[i],cell=partition[i],left=q(r.left),right=q(r.right);
  if(r.cell!==i||r.scale_bits!==240||left.cmp(last)||right.cmp(left)<=0||r.original_cell!==cell.original_cell||r.subcell!==cell.trial_subcell)throw Error("Different original closed cell");
  same(r.left,cell.left,"Changed left end");same(r.right,cell.right,"Changed right end");
  if(BigInt(r.position_error)<0n||BigInt(r.trial_radius_upper)+BigInt(r.position_error)!==BigInt(r.radius_upper))throw Error("Different original absolute radius accounting");
  largest=max(largest,BigInt(r.radius_upper));last=right;
 }
 same(pair(last),EXPECTED.end,"The original union does not reach the true cut");
 if(largest!==BigInt(report.maximum_radius_upper))throw Error("Different original maximum radius");
 return {root,manifest,report,saved,rows,partition,reader,head:h,basis:c.lagrangeBasis(h.degree),end:q(EXPECTED.end),lastOriginal:-1,lastSub:-1,trial:null};
}
function buildRadiusData(input,index){
 const cell=input.partition[index],row=input.rows[index],field=input.saved.field,h=input.head;
 const left=q(cell.left),right=q(cell.right),width=right.sub(left),i=cell.original_cell,sub=cell.trial_subcell;
 const sl=new Q(...p.binary64(field.grid[i])),sr=new Q(...p.binary64(field.grid[i+1])),end=i===field.grid.length-2?input.end:sr,tw=end.sub(sl).div(new Q(BigInt(h.subcells))),tl=sl.add(tw.mul(new Q(BigInt(sub))));
 if(left.cmp(tl)<0||right.cmp(tl.add(tw))>0)throw Error("Paid cell leaves the original finite polynomial interval");
 if(i!==input.lastOriginal){input.reader.get(i);input.lastOriginal=i;input.lastSub=-1;}
 if(sub!==input.lastSub){input.trial=[0,1,2].map(j=>interpolate(input.reader.buffer,h,sub,j,input.basis));input.lastSub=sub;}
 const xyz=input.trial.map(x=>c.dataBall(c.affine(x,left.sub(tl).div(tw),width.div(tw)))),poly=xyz.map(x=>p.mul(x,x)).reduce(p.add);
 const prior=sqrtUp(max(0n,p.range(poly)[1])*S);
 if(prior!==BigInt(row.trial_radius_upper))throw Error("The original finite radius polynomial does not reproduce its paid row");
 return {poly,xyz};
}
function buildRadiusSquare(input,index){return buildRadiusData(input,index).poly;}
function write(file,value){if(fs.existsSync(file))throw Error("Preserve existing diagnostic "+file);fs.writeFileSync(file,JSON.stringify(value,null,2)+"\n");return fileSHA(file);}
function run(root,out,boxesArg="128"){
 const boxes=Number(boxesArg),input=loadPaid(root);out=path.resolve(out);fs.mkdirSync(out,{recursive:true});
 if(!Number.isInteger(Math.log2(boxes))||boxes<8||boxes>4096)throw Error("Invalid complete angular boxes");
 const peak=input.rows.reduce((best,r)=>BigInt(r.radius_upper)>BigInt(input.rows[best].radius_upper)?r.cell:best,0);
 const selected=[...new Set([Math.max(0,peak-16),peak,Math.min(1181,peak+16)])].sort((a,b)=>a-b);
 const threshold=new Q(685587000001n,500000000000n),above=input.rows.filter(r=>new Q(BigInt(r.radius_upper),S).cmp(threshold)>0).map(r=>r.cell),records=[];
 const sources={...PINS,"probe_paid_cartesian_radius.cjs":fileSHA(__filename)},identity={...EXPECTED,sources};
 for(const index of selected){
  const row=input.rows[index],{poly,xyz}=buildRadiusData(input,index),b=radiusFromFinite(poly,BigInt(row.position_error),boxes);
  const packet={kind:"HELD10-SAME-TRIAL-RADIUS-SQUARED-POLYNOMIAL-v1",identity,cell:index,original_cell:row.original_cell,subcell:row.subcell,left:row.left,right:row.right,
   old_row:row,poly:{degree:poly.degree,order:poly.order,parity:poly.parity,a:poly.a.map(String),error:poly.error.toString()},cartesian:xyz.map(x=>({degree:x.degree,order:x.order,parity:x.parity,a:x.a.map(String),error:x.error.toString()})),scale_bits:240};
  const packetSHA=write(path.join(out,"radius-polynomial-"+index+".json"),packet);
  const result={cell:index,left:row.left,right:row.right,old_radius_upper:bound(BigInt(row.radius_upper)),new_radius_upper:bound(min(BigInt(row.radius_upper),b.radius)),
   old_finite_radius_upper:bound(b.old_finite_radius),new_finite_radius_upper:bound(b.finite_radius),absolute_position_error_retained:bound(BigInt(row.position_error)),
   squared_radius_upper:bound(b.squared_radius_upper),uniform_remainder:bound(b.uniform_remainder),boxes,frequency:1,whole_radial_interval:true,whole_closed_angular_circle:true,
   exact_old_radius_reproduced:true,polynomial_packet_sha256:packetSHA,polynomial_packet:"radius-polynomial-"+index+".json"};
  result.axis_point_lower=[new Q(0n),new Q(1n,2n),new Q(1n)].map(t=>({local_radial_t:pair(t),physical_arc:pair(q(row.left).add(q(row.right).sub(q(row.left)).mul(t))),material_angle_xi_turns:["0","1"],radius_lower:boundLower(pointRadiusLower(poly,BigInt(row.position_error),t)),reflected_distance:reflectedAxisDistance(xyz,BigInt(row.position_error),t)}));
  records.push(result);console.log(JSON.stringify({stage:"paid_radius_probe_cell",...result}));
 }
 fs.closeSync(input.reader.fd);
 const result={kind:"HELD10-PAID-CARTESIAN-RADIUS-BOX-PROBE-v1",identity,whole_original_frame_parent:true,original_cells:1182,
  old_maximum_radius:bound(BigInt(input.report.maximum_radius_upper)),old_maximum_cell:peak,selected_cells:selected,remaining_candidate_cells:above.length,
  candidate_threshold:threshold.toString(),candidate_indices:above,results:records,
  proof:"On each original closed physical cell and the complete angular circle, |X|<=sqrt(upper sum_i Xhat_i^2)+the already-paid absolute position error of that row.",
  new_field:false,new_frame_residual:false,new_position_residual:false,new_support:false,new_curvature:false,new_physical_refinement:false,
  terminal_centered_position_error_used:false,whole_domain_radius_sharpening_completed:false};
 const reportSHA=write(path.join(out,"radius-probe.json"),result);
 console.log(JSON.stringify({stage:"paid_radius_probe_complete",receipt_sha256:reportSHA,old_maximum_cell:peak,selected_cells:selected,remaining_candidate_cells:above.length,results:records,whole_domain_radius_sharpening_completed:false}));
 return result;
}
module.exports={loadPaid,buildRadiusData,buildRadiusSquare,radiusFromFinite,pointRadiusLower,pointCenter,reflectedAxisDistance,sqrtUp,bound,run,EXPECTED,PINS};
if(require.main===module)run(...process.argv.slice(2));
