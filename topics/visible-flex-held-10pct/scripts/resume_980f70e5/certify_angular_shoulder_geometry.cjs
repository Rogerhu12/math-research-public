'use strict';
// Consume already paid R250 cell residuals; do not recompute their six numerators.
const fs=require('node:fs'),path=require('node:path'),zlib=require('node:zlib'),crypto=require('node:crypto'),readline=require('node:readline');
const p=require('./certified_signed_polynomial.cjs'),c=require('./certify_signed_polynomial_trial.cjs'),{Q}=require('./keep_macro_variable_anisotropy.cjs');
const {transportAngularUpper}=require('./posterior_signed_geometry.cjs'),g=require('./certified_angular_shoulder_curvature.cjs');
const ZERO=new Q(0n),ONE=new Q(1n),PARITY=[0,1,0,1,0,1];
const q=x=>x instanceof Q?x:new Q(x[0],x[1]),w=x=>new Q(...p.binary64(x)),pair=x=>[x.n.toString(),x.d.toString()];
const max=(a,b)=>a>b?a:b,min=(a,b)=>a<b?a:b,digest=b=>crypto.createHash('sha256').update(b).digest('hex');
function shaFile(file){const h=crypto.createHash('sha256'),fd=fs.openSync(file,'r'),b=Buffer.alloc(1<<20);let n;while((n=fs.readSync(fd,b,0,b.length,null)))h.update(b.subarray(0,n));fs.closeSync(fd);return h.digest('hex');}
function hex(s){const m=/^(-?)0x([0-9a-f]+)\.([0-9a-f]*)p([+-]?\d+)$/i.exec(s);if(!m)throw Error('Hex word required');const n=BigInt('0x'+m[2]+m[3])*BigInt(m[1]?-1:1),e=Number(m[4])-4*m[3].length;return e>=0?new Q(n<<BigInt(e)):new Q(n,1n<<BigInt(-e));}
function atomic(file,value){const tmp=file+'.next';fs.writeFileSync(tmp,JSON.stringify(value)+'\n');fs.renameSync(tmp,file);}
function stringify(value){return JSON.stringify(value,(_,x)=>typeof x==='bigint'?x.toString():x);}
function angularPolynomialDerivative(a){
 // Every angular remainder here is itself a trigonometric polynomial of
 // degree <=2*order; only its radial dependence is left as a uniform error.
 const width=2*a.order+1,coeff=a.a.map((x,i)=>2n*BigInt((a.parity?-1:1)*(i%width-a.order))*x);
 return new p.Poly(a.degree,a.order,1-a.parity,coeff,2n*BigInt(a.order)*a.error);
}
class Reader{
 constructor(file){this.fd=fs.openSync(file,'r');this.pos=0;this.index=-1;this.previous=null;if(this.line()!=='HELD10-SIGNED-TRIAL-v1')throw Error('Unknown trial');this.header=JSON.parse(this.line());}
 read(n){const b=Buffer.alloc(n);let at=0;while(at<n){const k=fs.readSync(this.fd,b,at,n-at,this.pos);if(!k)throw Error('Short trial');at+=k;this.pos+=k;}return b;}
 line(){const b=[];while(true){const x=this.read(1)[0];if(x===10)return Buffer.from(b).toString();if(b.length>100000)throw Error('Long header');b.push(x);}}
 get(index){while(this.index<index){const size=this.read(4).readUInt32LE(0);if(size>10000000)throw Error('Oversized record');const b=zlib.gunzipSync(this.read(size)),h=this.header,count=h.degree*h.subcells+1,stride=6*(h.order+1);
  if(b.readUInt32LE(0)!==this.index+1||b.readUInt32LE(4)!==count||b.length!==8+8*count*stride)throw Error('Trial record differs');
  const first=Array.from({length:stride},(_,j)=>b.readDoubleLE(8+8*j)),last=Array.from({length:stride},(_,j)=>b.readDoubleLE(8+8*((count-1)*stride+j)));
  if(this.previous&&first.some((x,j)=>x!==this.previous[j]))throw Error('Unpaid trial jump');if(!this.first)this.first=first;this.previous=last;this.index++;this.buffer=b;}
  if(this.index!==index)throw Error('Reverse trial traversal');return this.buffer;}
}
async function run(args){
 const opt={};for(let i=0;i<args.length;i+=2){if(args[i+1]===undefined)throw Error('Unpaired option');opt[args[i].replace(/^--/,'')]=args[i+1];}
 for(const key of ['trial','field','partition','support','metric-prefix','out'])if(!opt[key])throw Error('Missing '+key);
 const metric=JSON.parse(fs.readFileSync(opt['metric-prefix']+'.checkpoint.json','utf8')),metricLines=fs.readFileSync(opt['metric-prefix']+'.rows.jsonl','utf8').split('\n');
 if(metricLines.length<metric.cells)throw Error('Missing paid metric rows');const rows=metricLines.slice(0,metric.cells).map(x=>JSON.parse(x));
 for(let i=0;i<rows.length;i++)if(rows[i].cell!==i||rows[i].scale_bits!==240)throw Error('Paid metric row sequence differs');
 const reader=new Reader(opt.trial),head=reader.header,fieldBytes=fs.readFileSync(opt.field),saved=JSON.parse(fieldBytes),field=saved.field,supportBytes=fs.readFileSync(opt.support),support=JSON.parse(supportBytes);
 const contextBytes=zlib.gunzipSync(fs.readFileSync(path.join(path.dirname(opt.trial),head.context_file))),context=JSON.parse(contextBytes);
 if(digest(fieldBytes)!==head.field_sha256||shaFile(opt.trial)!==metric.identity.trial_sha256||shaFile(opt.partition)!==metric.identity.partition_sha256||head.field_sha256!==metric.identity.field_sha256||digest(supportBytes)!==head.inputs.support||digest(contextBytes)!==head.context_sha256)throw Error('Original metric/trial/field identity differs');
 if(saved.binding.raw!==head.curve||saved.binding.equator!=='free'||field.z.some(x=>x!==0)||head.order<field.K||JSON.stringify(context.grid)!==JSON.stringify(field.grid)||field.node_derivatives&&JSON.stringify(context.fy)!==JSON.stringify(field.node_derivatives))throw Error('Original problem or derivative words changed');
 for(const [name,sha] of Object.entries(metric.identity.source_sha256))if(shaFile(path.join(__dirname,name))!==sha)throw Error('Paid residual source differs: '+name);
 const angularBoxes=Number(opt['angular-boxes']||64);if(!Number.isInteger(Math.log2(angularBoxes))||angularBoxes<4||angularBoxes>4096)throw Error('Invalid complete angular partition');
 if(metric.identity.source_sha256['certify_signed_polynomial_trial.cjs']!=='30c0aac1a7d0ec263975df0a7d4bcfee64347c714475058cba959d7924609410')throw Error('This consumer requires the original globally normalized numerator residuals');
 const sourceNames=['certify_angular_shoulder_geometry.cjs','posterior_signed_geometry.cjs','certified_angular_shoulder_curvature.cjs','certified_signed_angular_boxes.cjs','joint_positive_annulus_guard.cjs'];
 const identity={metric:metric.identity,angular_boxes:angularBoxes,sources:Object.fromEntries(sourceNames.map(n=>[n,shaFile(path.join(__dirname,n))]))};
 const end=hex(head.physical_end_hex),chartEnd=hex(head.chart_end_hex),mean=c.exactMeanShift(field,support),basis=c.lagrangeBasis(head.degree),frequency=6*field.K+support.core_frequencies.at(-1)+2*head.order;
 const checkpoint=opt.out+'.checkpoint.json',rowPath=opt.out+'.rows.jsonl',resume=opt.resume==='yes',limit=Math.min(metric.cells,opt.limit?Number(opt.limit):Infinity);
 reader.get(0);const initials=[];
 for(let component=0;component<6;component++){const cols=[];
  for(let k=0;k<=head.order;k++){let x=w(reader.first[component*(head.order+1)+k]);if(component===1&&k&&k<=field.K)x=x.add(w(field.y[0][k-1]).div(new Q(2n)));cols.push(c.column([x]));}
  initials.push({degree:0,order:head.order,parity:PARITY[component],columns:cols});}
 const initialJ=p.range(c.chartPolynomials(support,ZERO,ZERO,chartEnd).J)[0];if(initialJ<=0n)throw Error('Initial physical angle chart not paid');
 const initNorm=a=>p.normUp(a.map(x=>p.bound(c.dataBall(x))));
 let state={A:initNorm(initials.slice(0,3)),B:initNorm(initials.slice(3)),Au:p.quotientUp(initNorm(initials.slice(0,3).map(x=>c.derivative(x,'angle'))),initialJ),Bu:p.quotientUp(initNorm(initials.slice(3).map(x=>c.derivative(x,'angle'))),initialJ)};
 if(state.A.toString()!==metric.initial.A||state.B.toString()!==metric.initial.B||JSON.stringify(pair(mean))!==JSON.stringify(metric.initial.exact_mean_shift))throw Error('Original initial error changed');
 let paid=0,largest=0n,minH=null,last=ZERO;
 if(resume){const old=JSON.parse(fs.readFileSync(checkpoint,'utf8'));if(JSON.stringify(old.identity)!==JSON.stringify(identity))throw Error('Geometry resume identity differs');
  paid=old.cells;if(paid>limit||digest(metricLines.slice(0,paid).join('\n')+(paid?'\n':''))!==old.paid_metric_rows_sha256)throw Error('Already paid metric prefix changed');
  state=Object.fromEntries(Object.entries(old.state).map(([k,v])=>[k,BigInt(v)]));largest=BigInt(old.largest);minH=BigInt(old.minH);last=q(old.right);
  if(fs.readFileSync(rowPath,'utf8').trim().split('\n').length!==paid)throw Error('Geometry checkpoint/rows differ');
 }else if(fs.existsSync(checkpoint)||fs.existsSync(rowPath))throw Error('Use --resume yes or new output');
 const out=fs.openSync(rowPath,resume?'a':'wx'),stream=readline.createInterface({input:fs.createReadStream(opt.partition).pipe(zlib.createGunzip()),crlfDelay:Infinity});
 let headerSeen=false,count=0,done=paid,expected=ZERO,cachedIndex=-1,cachedSub=-1,original=null,trial=null;
 for await(const line of stream){
  if(!headerSeen){const h=JSON.parse(line);if(h.trial_sha256!==metric.identity.trial_sha256||h.field_sha256!==head.field_sha256||h.coordinate!=='arc'||h.meridian_source_sha256!=='79caf94fe8eba2a67d6298e702904b3a5fc9241f39d6ce3722d238a50dbd56b0')throw Error('True meridian partition differs');headerSeen=true;continue;}
  const cell=JSON.parse(line),left=q(cell.left),right=q(cell.right),width=right.sub(left);if(left.cmp(expected)||width.n<=0n)throw Error('Partition gap');expected=right;
  const ordinal=count++;if(ordinal<paid)continue;if(ordinal>=limit){stream.close();break;}
  const row=rows[ordinal];if(JSON.stringify(row.left)!==JSON.stringify(cell.left)||JSON.stringify(row.right)!==JSON.stringify(cell.right)||row.original_cell!==cell.original_cell||row.subcell!==cell.trial_subcell)throw Error('Paid metric and true physical cells differ');
  const i=cell.original_cell,sub=cell.trial_subcell,sl=w(field.grid[i]),sr=w(field.grid[i+1]),physicalEnd=i===field.grid.length-2?end:sr,tw=physicalEnd.sub(sl).div(new Q(BigInt(head.subcells))),tl=sl.add(tw.mul(new Q(BigInt(sub))));
  if(left.cmp(tl)<0||right.cmp(tl.add(tw))>0)throw Error('Trial interval differs');
  if(i!==cachedIndex){original=c.originalData(field,context,i,mean);reader.get(i);cachedIndex=i;cachedSub=-1;}
  if(sub!==cachedSub){trial=Array.from({length:6},(_,j)=>c.interpolate(reader.buffer,head,sub,j,basis));cachedSub=sub;}
  const mn=original.map(x=>c.affine(x,left.sub(sl).div(sr.sub(sl)),width.div(sr.sub(sl)))),body=trial.map(x=>c.affine(x,left.sub(tl).div(tw),width.div(tw)));
  const [M,N]=mn.map(c.dataBall),[Mx,Nx]=mn.map(x=>c.dataBall(c.derivative(x,'angle'))),values=body.map(c.dataBall),vx=body.slice(3).map(x=>c.dataBall(c.derivative(x,'angle')));
  const {J}=c.chartPolynomials(support,left,width,chartEnd),Jx=angularPolynomialDerivative(J),ee=BigInt(row.eps_e),ev=BigInt(row.eps_v),branches=[];let T=0n,eeu=0n,evu=0n;
  for(const branch of cell.branches){const r=c.profileBall(branch,'r'),rp=c.profileBall(branch,'rp'),rpp=c.profileBall(branch,'rpp'),constants=g.originalConstants({r,rpp,M,N,Mx,Nx,J,Jx,ee,ev,frequency,angular_boxes:angularBoxes});
   T=max(T,constants.T);eeu=max(eeu,constants.eeu);evu=max(evu,constants.evu);branches.push({r,rp,constants});}
  state=transportAngularUpper({...state,T,ee,ev,eeu,evu,h:pair(width)});
  if(state.A.toString()!==row.A||state.B.toString()!==row.B)throw Error('Paid zeroth-order propagation changed');
  let K=0n,hmin=null;for(const branch of branches){const ans=g.curvatureUpper({...branch,M,N,e:values.slice(0,3),v:values.slice(3),vx,A:state.A,B:state.B,Bu:state.Bu});K=max(K,ans.principal_curvature_upper);hmin=hmin===null?ans.hmin:min(hmin,ans.hmin);}
  largest=max(largest,K);minH=minH===null?hmin:min(minH,hmin);last=right;done=ordinal+1;
  const record={cell:ordinal,left:cell.left,right:cell.right,state,T,eeu,evu,curvature_upper:K,hmin,scale_bits:240};fs.writeSync(out,stringify(record)+'\n');fs.fsyncSync(out);
  atomic(checkpoint,{identity,cells:done,state:Object.fromEntries(Object.entries(state).map(([k,v])=>[k,v.toString()])),largest:largest.toString(),minH:minH.toString(),right:pair(last),paid_metric_rows_sha256:digest(metricLines.slice(0,done).join('\n')+'\n')});
  process.stdout.write(JSON.stringify({cell:done,curvature:p.decimalUp(K,18),Au:p.decimalUp(state.Au,24),Bu:p.decimalUp(state.Bu,24)})+'\n');
 }
 fs.closeSync(out);fs.closeSync(reader.fd);
 const complete=last.cmp(end)===0&&done===metric.cells&&JSON.stringify(metric.right)===JSON.stringify(pair(end));
 const answer={identity,completed_cells:done,paid_metric_cells:metric.cells,complete_original_domain:complete,principal_curvature_upper:largest.toString(),principal_curvature_decimal_upper:p.decimalUp(largest,20),minimum_actual_transverse_tangent:minH?.toString(),state:Object.fromEntries(Object.entries(state).map(([k,v])=>[k,v.toString()])),covered_end:pair(last),physical_end:pair(end),scale_bits:240,actual_shoulder_curvature_certificate:complete,closed_surface_complete:false,rows_sha256:shaFile(rowPath)};
 atomic(opt.out,answer);process.stdout.write(JSON.stringify(answer)+'\n');return answer;
}
if(require.main===module)run(process.argv.slice(2)).catch(e=>{process.stderr.write(e.stack+'\n');process.exitCode=1;});
module.exports={run,angularPolynomialDerivative};
