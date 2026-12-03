"use strict";
/* Read exact terminal words and already-paid posterior states. No ODE is solved. */
const fs=require("node:fs"),path=require("node:path"),zlib=require("node:zlib"),crypto=require("node:crypto");
const p=require("./certified_signed_polynomial.cjs"),c=require("./certify_signed_polynomial_trial.cjs");
const {Reader,sampleData}=require("./cartesian_polynomial_trial_reader.cjs");
const {Q}=require("./keep_macro_variable_anisotropy.cjs"),{sd,q}=require("./common_finite_collar_frenet.cjs");
const {canonical}=require("./joint_cap_extended_dirichlet.cjs");
const EXPECTED={field:"6955b1f150b1e90958d6662dd9a899f49f3006dd580b0ca9fc73d1acde7d59ac",curve:"bf5e0d8d767f1eb58a012865a5642cbbc1c88d9ca7d1906af3bbf25af4d7ecb9",joint:"d9c88bfcef4adaab04587444c735d307d2731e09f6ddf5343cbaba1340982d28",meridian:"79caf94fe8eba2a67d6298e702904b3a5fc9241f39d6ce3722d238a50dbd56b0"};
const hash=b=>crypto.createHash("sha256").update(b).digest("hex"),read=f=>JSON.parse(fs.readFileSync(f)),pair=x=>[x.n.toString(),x.d.toString()];
const parse=x=>x instanceof Q?x:new Q(...x),word=x=>new Q(...p.binary64(x)),equal=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
function sha(file){const h=crypto.createHash("sha256"),fd=fs.openSync(file,"r"),buffer=Buffer.alloc(1<<20);let n;while((n=fs.readSync(fd,buffer,0,buffer.length,null)))h.update(buffer.subarray(0,n));fs.closeSync(fd);return h.digest("hex");}
function traceFromData(data,step=1){
 if(data.degree!==0||![0,1].includes(data.parity)||![1,2].includes(step))throw Error("Expected exact finite terminal Laurent coefficients");
 const modes=[],coefficients=[],sine=!!data.parity;
 for(let k=0;k<=data.order;k++){
  if(data.columns[k].nums.length!==1)throw Error("Unevaluated radial coefficient");
  let value=new Q(data.columns[k].nums[0],data.columns[k].den);
  if(sine&&k===0){if(value.n)throw Error("Nonzero imaginary constant");continue;}
  if(k)value=value.mul(q(sine?-2:2));
  modes.push(step*k);coefficients.push(value.toString());
 }
 return {modes,coefficients,sine};
}
function endpointOriginal(data,t){
 const out=c.affine(data,t,q(0));
 for(const col of out.columns)if(col.nums.slice(1).some(x=>x!==0n))throw Error("A radial trace was not evaluated exactly");
 return {...out,degree:0,columns:out.columns.map(col=>({den:col.den,nums:[col.nums[0]]}))};
}
function profileEndpoint(branch,name){
 let lo=q(0),hi=q(0);for(const v of branch.coefficients[name]){lo=lo.add(new Q(v.lo,v.den));hi=hi.add(new Q(v.hi,v.den));}
 const e=parse(branch.remainders[name]);if(e.n<0n||lo.cmp(hi)>0)throw Error("Invalid original profile interval");
 return [lo.sub(e),hi.add(e)];
}
function unionProfile(cell,name){
 let out=null;for(const b of cell.branches){const v=profileEndpoint(b,name);out=out?[out[0].cmp(v[0])<0?out[0]:v[0],out[1].cmp(v[1])>0?out[1]:v[1]]:v;}if(!out)throw Error("No true profile branch");return out;
}
function checkPartition(filename,expected,fieldSHA,trialSHA){
 const lines=zlib.gunzipSync(fs.readFileSync(filename)).toString("utf8").trim().split("\n"),header=JSON.parse(lines.shift());
 if(header.field_sha256!==fieldSHA||header.trial_sha256!==trialSHA||header.coordinate!=="arc"||header.meridian_source_sha256!==EXPECTED.meridian)throw Error("Different true physical partition");
 let right=["0","1"],last=null;
 for(const line of lines){const cell=JSON.parse(line);if(!equal(cell.left,right)||parse(cell.right).cmp(parse(cell.left))<=0)throw Error("A gap in the paid partition");right=cell.right;last=cell;}
 if(lines.length!==expected||!equal(right,header.physical_end))throw Error("Incomplete paid physical partition");
 return {header,last,count:lines.length};
}
function requireFiles(directory,parent,names){
 const records={};for(const name of names){const file=path.join(directory,name),got=sha(file);if(parent.outputs[name]!==got)throw Error("Paid file changed: "+name);records[name]=got;}return records;
}
function immutableWrite(filename,value){
 const bytes=JSON.stringify(value)+"\n";if(fs.existsSync(filename)){if(fs.readFileSync(filename,"utf8")!==bytes)throw Error("Refusing to replace a different paid packet");return;}
 fs.mkdirSync(path.dirname(filename),{recursive:true});fs.writeFileSync(filename+".next",bytes);fs.renameSync(filename+".next",filename);
}
function extract(metricDir,frameDir,scripts,outfile){
 const mp=read(path.join(metricDir,"certificate-manifest.json")),fp=read(path.join(frameDir,"frame-manifest.json"));
 if(mp.complete_original_shoulder!==true||fp.complete_original_frame!==true||mp.identity.field_sha256!==EXPECTED.field||fp.identity.field_sha256!==EXPECTED.field||mp.identity.original_curve!==EXPECTED.curve||fp.identity.original_curve!==EXPECTED.curve||!equal(mp.identity.inputs,fp.identity.inputs)||mp.identity.inputs.joint!==EXPECTED.joint)throw Error("Different or incomplete original candidates");
 const mi=requireFiles(metricDir,mp,["original-field.json","original.trial","original.trial.context.json.gz","true-partition.jsonl.gz","metric.json","metric.json.rows.jsonl","geometry.json","geometry.json.rows.jsonl"]);
 const fi=requireFiles(frameDir,fp,["original-field.json","cartesian.trial","cartesian.trial.context.json.gz","cartesian-partition.jsonl.gz","frame.json","frame.json.rows.jsonl"]);
 const metric=read(path.join(metricDir,"metric.json")),geometry=read(path.join(metricDir,"geometry.json")),frame=read(path.join(frameDir,"frame.json"));
 if(mi["original-field.json"]!==EXPECTED.field||fi["original-field.json"]!==EXPECTED.field||metric.identity.field_sha256!==EXPECTED.field||frame.identity.field_sha256!==EXPECTED.field||metric.identity.trial_sha256!==mi["original.trial"]||frame.identity.cartesian_trial_sha256!==fi["cartesian.trial"]||metric.identity.partition_sha256!==mi["true-partition.jsonl.gz"]||frame.identity.partition_sha256!==fi["cartesian-partition.jsonl.gz"])throw Error("Actual paid input identities differ");
 const saved=read(path.join(metricDir,"original-field.json")),field=saved.field;
 if(!equal(geometry.identity.metric,metric.identity)||geometry.state.A!==metric.frame_error_upper||geometry.state.B!==metric.body_error_upper||metric.scale_bits!==240||geometry.scale_bits!==240||frame.scale_bits!==240)throw Error("Posterior metric identities changed");
 const total=mp.partition.cells;
 if(total!==1182||fp.partition.cells!==total||[metric,geometry,frame].some(x=>x.complete_original_domain!==true||x.completed_cells!==total||!equal(x.physical_end,x.covered_end))||!equal(metric.physical_end,frame.physical_end))throw Error("Not the complete same original interval");
 if(metric.whole_shoulder_metric_certificate!==true||geometry.actual_shoulder_curvature_certificate!==true||frame.whole_original_frame_certificate!==true)throw Error("Missing original continuous certificate");
 if(metric.rows_sha256!==mi["metric.json.rows.jsonl"]||geometry.rows_sha256!==mi["geometry.json.rows.jsonl"]||frame.rows_sha256!==fi["frame.json.rows.jsonl"])throw Error("Paid row digest changed");
 const metricRows=fs.readFileSync(path.join(metricDir,"metric.json.rows.jsonl"),"utf8").trim().split("\n").map(JSON.parse),frameRows=fs.readFileSync(path.join(frameDir,"frame.json.rows.jsonl"),"utf8").trim().split("\n").map(JSON.parse);
 if(metricRows.length!==total||frameRows.length!==total)throw Error("Incomplete actual rows");
 for(let k=0;k<total;k++)if(metricRows[k].cell!==k||frameRows[k].cell!==k||metricRows[k].original_cell!==frameRows[k].original_cell||metricRows[k].subcell!==frameRows[k].subcell||!equal(metricRows[k].left,frameRows[k].left)||!equal(metricRows[k].right,frameRows[k].right))throw Error("Metric and Cartesian cells differ");
 if(frameRows.at(-1).frame_error!==frame.final_frame_error||frameRows.at(-1).position_error!==frame.final_position_error)throw Error("Frame posterior final state changed");
 const bodyReader=new Reader(path.join(metricDir,"original.trial"),6,"HELD10-SIGNED-TRIAL-v1"),cartReader=new Reader(path.join(frameDir,"cartesian.trial"),12,"HELD10-CARTESIAN-TRIAL-v1");
 const bh=bodyReader.header,ch=cartReader.header;
 const baseInputs=Object.fromEntries(["support","raw","fixed","physical"].map(k=>[k,mp.identity.inputs[k]]));
 if(ch.angular_step!==1||ch.components!==12||!equal(bh.parity,[0,1,0,1,0,1])||!equal(ch.parity,[0,1,0,0,1,0,1,0,1,0,1,0])||bh.coefficients!=="positive Laurent coefficients of exp(2*i*xi); odd rows multiplied by i")throw Error("Unrecognized Fourier conventions");
 for(const h of [bh,ch])if(h.field_sha256!==EXPECTED.field||h.curve!==EXPECTED.curve||!equal(h.inputs,baseInputs)||h.physical_end_hex!==saved.binding.cut||h.chart_end_hex!==saved.binding.chart||h.cells!==field.grid.length-1)throw Error("Trial header changed");
 const physicalEnd=sd(saved.binding.cut),chartEnd=sd(saved.binding.chart);
 if(physicalEnd.cmp(chartEnd)<=0||!equal(pair(physicalEnd),metric.physical_end)||saved.binding.equator!=="free"||field.z.some(x=>x!==0))throw Error("Different physical chart or equator");
 const a=checkPartition(path.join(metricDir,"true-partition.jsonl.gz"),total,EXPECTED.field,mi["original.trial"]),b=checkPartition(path.join(frameDir,"cartesian-partition.jsonl.gz"),total,EXPECTED.field,fi["cartesian.trial"]);
 if(!equal(a.last.branches,b.last.branches)||a.last.original_cell!==field.grid.length-2||b.last.original_cell!==a.last.original_cell)throw Error("True terminal meridian branches differ");
 for(const branch of a.last.branches)if(branch.piece!==6||parse(branch.remainders.rpp).n!==0n||branch.coefficients.rpp.some(v=>BigInt(v.lo)!==0n||BigInt(v.hi)!==0n))throw Error("Terminal point is not on the original exact constant-slope branch");
 const rr=unionProfile(a.last,"r"),rp=unionProfile(a.last,"rp");
 const supportPath=path.join(scripts,"parameters/keep-shared-shoulder/equator-support.json"),rawPath=path.join(scripts,"parameters/keep-shared-cap/raw-100.json"),fixedPath=path.join(scripts,"parameters/keep-shoulder/fixed-target.json"),jointPath=path.join(scripts,"parameters/common-lobatto48-raw128-r64-full/keep-shared-shoulder/joint-full72-axis-return.json");
 for(const [key,f]of Object.entries({support:supportPath,raw:rawPath,fixed:fixedPath,joint:jointPath}))if(sha(f)!==mp.identity.inputs[key])throw Error("Original input bytes changed: "+key);
 const support=read(supportPath),raw=read(rawPath),fixed=read(fixedPath),joint=read(jointPath);
 if(sd(raw.R_hex).cmp(word(fixed.physical_cut.radius))||sd(raw.W_hex).cmp(word(fixed.physical_cut.backgroundSlope)))throw Error("Raw R/W differ from true original meridian");
 for(const [name,words]of Object.entries(joint.words)){
  if(!["x_odd_cos_hex","y_odd_sin_hex","z_even_cos_hex"].includes(name))throw Error("Unexpected common coordinate");
  const modes=name==="z_even_cos_hex"?raw.even:raw.odd;
  for(const [mode,value]of Object.entries(words)){const index=modes.indexOf(Number(mode));if(index<0)throw Error("Absent common mode");raw[name][index]=value;}
 }
 if(hash(JSON.stringify(canonical(raw))+"\n")!==EXPECTED.curve||rr[0].cmp(sd(raw.R_hex))<=0||rr[1].cmp(q(6190173221336064n,10n**16n))>=0)throw Error("Original raw or genuine constant-slope domain differs");
 const contextBytes=zlib.gunzipSync(fs.readFileSync(path.join(metricDir,bh.context_file))),context=JSON.parse(contextBytes);
 if(hash(contextBytes)!==bh.context_sha256||!equal(context.grid,field.grid)||field.node_derivatives&&!equal(context.fy,field.node_derivatives))throw Error("Original exact dense context differs");
 const mean=c.exactMeanShift(field,support);
 if(!equal(pair(mean),metric.initial.exact_mean_shift)||!equal(pair(mean),frame.initial.exact_mean_shift))throw Error("Actual mean normalizations differ");
 const original=c.originalData(field,context,field.grid.length-2,mean),left=word(field.grid.at(-2)),right=word(field.grid.at(-1)),t=physicalEnd.sub(left).div(right.sub(left));
 const MN=original.map(x=>traceFromData(endpointOriginal(x,t),2));
 bodyReader.get(bh.cells-1);cartReader.get(ch.cells-1);
 const body=Array.from({length:6},(_,j)=>traceFromData(sampleData(bodyReader.previous,bh,j),2)),cartesian=Array.from({length:12},(_,j)=>traceFromData(sampleData(cartReader.previous,ch,j),1));
 fs.closeSync(bodyReader.fd);fs.closeSync(cartReader.fd);
 const sourceNames=["extract_paid_shoulder_terminal_packet.cjs","certify_signed_polynomial_trial.cjs","certified_signed_polynomial.cjs","cartesian_polynomial_trial_reader.cjs","keep_macro_variable_anisotropy.cjs","joint_cap_extended_dirichlet.cjs"];
 for(const name of sourceNames.slice(1,5))if(!fp.identity.sources[name]||sha(path.join(scripts,name))!==fp.identity.sources[name])throw Error("Extractor dependency differs from paid frame: "+name);
 for(const name of ["certify_signed_polynomial_trial.cjs","certified_signed_polynomial.cjs"])if(!metric.identity.source_sha256[name]||sha(path.join(scripts,name))!==metric.identity.source_sha256[name])throw Error("Extractor dependency differs from paid metric: "+name);
 const packet={version:"HELD10-PAID-TERMINAL-PACKET-v1",identity:{...EXPECTED,metric_manifest_sha256:sha(path.join(metricDir,"certificate-manifest.json")),frame_manifest_sha256:sha(path.join(frameDir,"frame-manifest.json")),metric_files:mi,frame_files:fi,sources:Object.fromEntries(sourceNames.map(n=>[n,sha(path.join(scripts,n))]))},
 physical_end:pair(physicalEnd),stored_last_node:pair(right),exact_original_polynomial_argument:pair(t),exact_mean_shift:pair(mean),chart_inactive:true,rpp_exact_zero:true,
 radius_center:rr[0].add(rr[1]).div(q(2)).toString(),radius_error:rr[1].sub(rr[0]).div(q(2)).toString(),radial_slope_center:rp[0].add(rp[1]).div(q(2)).toString(),radial_slope_error:rp[1].sub(rp[0]).div(q(2)).toString(),
 posterior:{frame:q(BigInt(frame.final_frame_error),p.SCALE).toString(),position:q(BigInt(frame.final_position_error),p.SCALE).toString(),...Object.fromEntries(Object.entries(geometry.state).map(([k,v])=>[k,q(BigInt(v),p.SCALE).toString()]))},
 M:MN[0],N:MN[1],body,cartesian,raw,vertical_translation:"-658234538667/144115188075855872",axis:frame.initial,closed_surface_complete:false};
 immutableWrite(outfile,packet);
 console.log(JSON.stringify({packet_sha256:sha(outfile),field:EXPECTED.field,curve:EXPECTED.curve,cells:total,radius_center:parse(packet.radius_center.split("/")).num(),radius_error:parse(packet.radius_error.split("/")).num(),posterior:Object.fromEntries(Object.entries(packet.posterior).map(([k,v])=>[k,parse(v.split("/")).num()])),original_endpoint_argument:packet.exact_original_polynomial_argument,scope:"paid terminal inputs, not a seam certificate"}));
 return packet;
}
if(require.main===module)extract(...process.argv.slice(2));
module.exports={extract,traceFromData,endpointOriginal,profileEndpoint,unionProfile,EXPECTED};
