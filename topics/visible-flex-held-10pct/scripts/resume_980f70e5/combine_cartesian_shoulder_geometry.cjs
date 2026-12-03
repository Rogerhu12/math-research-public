'use strict';
// Consume two complete independent certificates on the same original field.
const fs=require('node:fs'),path=require('node:path'),zlib=require('node:zlib'),crypto=require('node:crypto'),readline=require('node:readline');
const p=require('./certified_signed_polynomial.cjs'),c=require('./certify_signed_polynomial_trial.cjs');
const {Q}=require('./keep_macro_variable_anisotropy.cjs'),{Reader}=require('./cartesian_polynomial_trial_reader.cjs');
const S=p.SCALE,q=x=>new Q(x[0],x[1]),word=x=>new Q(...p.binary64(x)),pair=x=>[x.n.toString(),x.d.toString()],min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
const digest=x=>crypto.createHash('sha256').update(x).digest('hex');
function sha(file){const h=crypto.createHash('sha256'),fd=fs.openSync(file,'r'),b=Buffer.alloc(1<<20);let n;while((n=fs.readSync(fd,b,0,b.length,null)))h.update(b.subarray(0,n));fs.closeSync(fd);return h.digest('hex');}
const read=file=>JSON.parse(fs.readFileSync(file,'utf8'));
function decimal(x,up=true,digits=20){const ten=10n**BigInt(digits),z=(up?p.ceil:p.floor)(x*ten,S),a=p.abs(z).toString().padStart(digits+1,'0');return(z<0n?'-':'')+a.slice(0,-digits)+'.'+a.slice(-digits);}
function verifyFiles(base,manifest,names){for(const name of names)if(sha(path.join(base,name))!==manifest.outputs[name])throw Error('Paid file changed: '+name);}
async function run(args){
 const opt={};for(let i=0;i<args.length;i+=2){if(args[i+1]===undefined)throw Error('Unpaired option');opt[args[i].replace(/^--/,'')]=args[i+1];}
 for(const key of ['paid','frame','support','out'])if(!opt[key])throw Error('Missing '+key);
 const paid=path.resolve(opt.paid),frameDir=path.resolve(opt.frame),parent=read(path.join(paid,'certificate-manifest.json')),frameBook=read(path.join(frameDir,'frame-manifest.json'));
 if(!parent.complete_original_shoulder||!frameBook.complete_original_frame||parent.identity.field_sha256!==frameBook.identity.field_sha256||parent.identity.original_curve!==frameBook.identity.original_curve)throw Error('Complete certificates concern different original fields');
 for(const [key,value]of Object.entries(parent.identity.inputs))if(frameBook.identity.inputs[key]!==value)throw Error('Original shared input differs: '+key);
 if(sha(opt.support)!==parent.identity.inputs.support)throw Error('Original support changed');
 verifyFiles(paid,parent,['original-field.json','original.trial','true-partition.jsonl.gz','metric.json','metric.json.checkpoint.json','metric.json.rows.jsonl','geometry.json']);
 verifyFiles(frameDir,frameBook,['original-field.json','frame.json','frame.json.rows.jsonl','cartesian-partition.jsonl.gz']);
 const metric=read(path.join(paid,'metric.json')),checkpoint=read(path.join(paid,'metric.json.checkpoint.json')),frame=read(path.join(frameDir,'frame.json'));
 const body=new Reader(path.join(paid,'original.trial'),6,'HELD10-SIGNED-TRIAL-v1'),head=body.header;
 if(!metric.whole_shoulder_metric_certificate||!frame.whole_original_frame_certificate||metric.completed_cells!==frame.completed_cells||metric.completed_cells!==checkpoint.cells||head.field_sha256!==metric.identity.field_sha256||frame.identity.field_sha256!==metric.identity.field_sha256||frame.identity.curve!==head.curve||sha(path.join(paid,'original.trial'))!==metric.identity.trial_sha256)throw Error('The complete original domains differ');
 if(JSON.stringify(metric.initial.exact_mean_shift)!==JSON.stringify(frame.initial.exact_mean_shift)||JSON.stringify(metric.physical_end)!==JSON.stringify(frame.physical_end))throw Error('Original mean or physical endpoint changed');
 for(const [name,want]of Object.entries(metric.identity.source_sha256))if(sha(path.join(__dirname,name))!==want)throw Error('Paid metric source changed: '+name);
 for(const [name,want]of Object.entries(frame.identity.source_sha256))if(sha(path.join(__dirname,name))!==want)throw Error('Paid frame source changed: '+name);
 const metricRows=fs.readFileSync(path.join(paid,'metric.json.rows.jsonl'),'utf8').trim().split('\n').map(JSON.parse),frameRows=fs.readFileSync(path.join(frameDir,'frame.json.rows.jsonl'),'utf8').trim().split('\n').map(JSON.parse);
 if(metricRows.length!==metric.completed_cells||frameRows.length!==frame.completed_cells||sha(path.join(paid,'metric.json.rows.jsonl'))!==metric.rows_sha256||sha(path.join(frameDir,'frame.json.rows.jsonl'))!==frame.rows_sha256)throw Error('Complete row identities differ');
 const field=read(path.join(paid,'original-field.json')).field,end=q(metric.physical_end),basis=c.lagrangeBasis(head.degree);
 let count=0,seen=false,expected=new Q(0n),lowest=null,largest=0n,cached=-1,subCached=-1,bodyData=null;
 const rowsFile=opt.out+'.rows.jsonl',out=fs.openSync(rowsFile,'wx'),stream=readline.createInterface({input:fs.createReadStream(path.join(paid,'true-partition.jsonl.gz')).pipe(zlib.createGunzip()),crlfDelay:Infinity});
 for await(const line of stream){
  if(!seen){const h=JSON.parse(line);if(h.field_sha256!==metric.identity.field_sha256||h.trial_sha256!==metric.identity.trial_sha256||h.meridian_source_sha256!=='79caf94fe8eba2a67d6298e702904b3a5fc9241f39d6ce3722d238a50dbd56b0')throw Error('Original true meridian partition changed');seen=true;continue;}
  const cell=JSON.parse(line),left=q(cell.left),right=q(cell.right),width=right.sub(left),mr=metricRows[count],fr=frameRows[count];
  if(!mr||!fr||left.cmp(expected)||width.n<=0n)throw Error('Incomplete common original domain');
  expected=right;
  for(const row of [mr,fr])if(row.cell!==count||row.scale_bits!==240||JSON.stringify(row.left)!==JSON.stringify(cell.left)||JSON.stringify(row.right)!==JSON.stringify(cell.right)||row.original_cell!==cell.original_cell||row.subcell!==cell.trial_subcell)throw Error('Independent certificate cells do not agree');
  const i=cell.original_cell,sub=cell.trial_subcell,sl=word(field.grid[i]),sr=word(field.grid[i+1]),rightEnd=i===field.grid.length-2?end:sr,tw=rightEnd.sub(sl).div(new Q(BigInt(head.subcells))),tl=sl.add(tw.mul(new Q(BigInt(sub))));
  if(left.cmp(tl)<0||right.cmp(tl.add(tw))>0)throw Error('Original finite body cell changed');
  if(i!==cached){body.get(i);cached=i;subCached=-1;}
  if(sub!==subCached){bodyData=[1,2].map(j=>c.interpolate(body.buffer,head,sub,j+3,basis));subCached=sub;}
  const [Qhat,Shat]=bodyData.map(x=>c.dataBall(c.affine(x,left.sub(tl).div(tw),width.div(tw)))),B=BigInt(mr.B),smax=p.bound(Shat)+B,radius=BigInt(fr.radius_upper);
  let support=null;
  for(const branch of cell.branches){const r=c.profileBall(branch,'r'),W=p.range(p.add(r,Qhat))[0]-B;if(W<=0n)throw Error('True surface normal has unpaid orientation');
   const eta=2n*p.quotientUp(smax,W),bound=BigInt(fr.frame_support_lower)-p.productUp(radius,eta);support=support===null?bound:min(support,bound);}
  if(support===null)throw Error('Missing true meridian branch');
  lowest=lowest===null?support:min(lowest,support);largest=max(largest,radius);
  fs.writeSync(out,JSON.stringify({cell:count,left:cell.left,right:cell.right,radius_upper:radius.toString(),support_lower:support.toString(),scale_bits:240})+'\n');count++;
 }
 fs.fsyncSync(out);fs.closeSync(out);fs.closeSync(body.fd);
 if(count!==metric.completed_cells||expected.cmp(end))throw Error('The original whole shoulder is incomplete');
 const identity={field_sha256:metric.identity.field_sha256,curve:frame.identity.curve,metric_manifest_sha256:sha(path.join(paid,'certificate-manifest.json')),frame_manifest_sha256:sha(path.join(frameDir,'frame-manifest.json')),source_sha256:sha(__filename)};
 const answer={identity,completed_cells:count,physical_end:pair(end),whole_original_shoulder_spatial_certificate:true,positive_support_paid:lowest>0n,maximum_radius_upper:largest.toString(),maximum_radius_decimal_upper:decimal(largest),minimum_support_lower:lowest.toString(),minimum_support_decimal_lower:decimal(lowest,false),initial:frame.initial,axis_gap_decimal_lower:frame.axis_gap_decimal_lower,vertical_alignment_applied:false,closed_surface_complete:false,rows_sha256:sha(rowsFile),scale_bits:240};
 fs.writeFileSync(opt.out,JSON.stringify(answer,null,2)+'\n');process.stdout.write(JSON.stringify(answer)+'\n');return answer;
}
if(require.main===module)run(process.argv.slice(2)).catch(e=>{process.stderr.write(e.stack+'\n');process.exitCode=1;});
module.exports={run};
