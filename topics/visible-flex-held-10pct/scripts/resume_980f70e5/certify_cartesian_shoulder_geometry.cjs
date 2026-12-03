'use strict';
// Whole original shoulder position/support certificate from full Cartesian residuals.
// This never substitutes a different surface for the R250 Cartesian development.
const fs=require('node:fs'),path=require('node:path'),zlib=require('node:zlib'),crypto=require('node:crypto'),readline=require('node:readline');
const p=require('./certified_signed_polynomial.cjs'),c=require('./certify_signed_polynomial_trial.cjs'),eq=require('./certified_free_equator_cartesian.cjs');
const {Q}=require('./keep_macro_variable_anisotropy.cjs'),{Reader,interpolate,angularDerivative,sampleData}=require('./cartesian_polynomial_trial_reader.cjs');
const {cartesianResiduals}=require('./scaled_cartesian_frame_residual.cjs');
const S=p.SCALE,ZERO=new Q(0n),max=(a,b)=>a>b?a:b,min=(a,b)=>a<b?a:b,pair=x=>[x.n.toString(),x.d.toString()];
const q=x=>x instanceof Q?x:new Q(x[0],x[1]),word=x=>new Q(...p.binary64(x));
const digest=x=>crypto.createHash('sha256').update(x).digest('hex');
function sha(file){const h=crypto.createHash('sha256'),fd=fs.openSync(file,'r'),b=Buffer.alloc(1<<20);let n;while((n=fs.readSync(fd,b,0,b.length,null)))h.update(b.subarray(0,n));fs.closeSync(fd);return h.digest('hex');}
function hex(s){const m=/^(-?)0x([0-9a-f]+)\.([0-9a-f]*)p([+-]?\d+)$/i.exec(s);if(!m)throw Error('Hexadecimal input word required');const n=BigInt('0x'+m[2]+m[3])*BigInt(m[1]?-1:1),e=Number(m[4])-4*m[3].length;return e>=0?new Q(n<<BigInt(e)):new Q(n,1n<<BigInt(-e));}
function atomic(file,value){const temp=file+'.next';fs.writeFileSync(temp,JSON.stringify(value,(_,x)=>typeof x==='bigint'?x.toString():x)+'\n');fs.renameSync(temp,file);}
function decimal(x,up=true,digits=20){const ten=10n**BigInt(digits),z=(up?p.ceil:p.floor)(x*ten,S),a=p.abs(z).toString().padStart(digits+1,'0');return (z<0n?'-':'')+a.slice(0,-digits)+'.'+a.slice(-digits);}
function sqrtUp(n){if(n<0n)throw Error('Negative squared bound');if(n===0n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));while(true){const y=(x+n/x)/2n;if(y>=x)break;x=y;}return x*x===n?x:x+1n;}
const down=(a,b)=>{if(a<0n||b<0n)throw Error('Positive denominator factors required');return p.floor(a*b,S);};
const norm=x=>p.normUp(x.map(p.bound)),upq=(a,h)=>p.ceil(a*h.n,h.d);
async function run(args){
 const opt={};for(let i=0;i<args.length;i+=2){if(args[i+1]===undefined)throw Error('Unpaired argument');opt[args[i].replace(/^--/,'')]=args[i+1];}
 for(const key of ['trial','body-trial','field','partition','support','metric-prefix','out'])if(!opt[key])throw Error('Missing '+key);
 const metric=JSON.parse(fs.readFileSync(opt['metric-prefix']+'.checkpoint.json','utf8')),rowText=fs.readFileSync(opt['metric-prefix']+'.rows.jsonl','utf8').split('\n');
 const rows=rowText.slice(0,metric.cells).map(x=>JSON.parse(x));for(let i=0;i<rows.length;i++)if(rows[i].cell!==i||rows[i].scale_bits!==240)throw Error('Paid metric sequence differs');
 const cart=new Reader(opt.trial,12,'HELD10-CARTESIAN-TRIAL-v1'),body=new Reader(opt['body-trial'],6,'HELD10-SIGNED-TRIAL-v1'),head=cart.header,bh=body.header;
 const bytes=fs.readFileSync(opt.field),saved=JSON.parse(bytes),field=saved.field,supportBytes=fs.readFileSync(opt.support),support=JSON.parse(supportBytes);
 const contextBytes=zlib.gunzipSync(fs.readFileSync(path.join(path.dirname(opt.trial),head.context_file))),context=JSON.parse(contextBytes);
 if(digest(bytes)!==head.field_sha256||head.field_sha256!==bh.field_sha256||head.field_sha256!==metric.identity.field_sha256||sha(opt['body-trial'])!==metric.identity.trial_sha256||sha(opt.partition)!==metric.identity.partition_sha256||digest(contextBytes)!==head.context_sha256||digest(supportBytes)!==head.inputs.support||head.inputs.support!==bh.inputs.support)throw Error('Original field/trial/context/metric identity differs');
 if(head.angular_step!==1||head.components!==12||head.subcells!==bh.subcells||head.physical_end_hex!==bh.physical_end_hex||head.chart_end_hex!==bh.chart_end_hex||saved.binding.raw!==head.curve||saved.binding.equator!=='free'||field.z.some(x=>x!==0)||JSON.stringify(context.grid)!==JSON.stringify(field.grid)||field.node_derivatives&&JSON.stringify(context.fy)!==JSON.stringify(field.node_derivatives))throw Error('The original finite problem or Cartesian coordinates changed');
 for(const [name,want]of Object.entries(metric.identity.source_sha256))if(sha(path.join(__dirname,name))!==want)throw Error('Paid metric source changed: '+name);
 const names=['certify_cartesian_shoulder_geometry.cjs','certified_free_equator_cartesian.cjs','cartesian_polynomial_trial_reader.cjs','scaled_cartesian_frame_residual.cjs'];
 const identity={metric:metric.identity,cartesian_trial_sha256:sha(opt.trial),cartesian_context_sha256:head.context_sha256,source_sha256:Object.fromEntries(names.map(n=>[n,sha(path.join(__dirname,n))]))};
 const physicalEnd=hex(head.physical_end_hex),chartEnd=hex(head.chart_end_hex),mean=c.exactMeanShift(field,support);
 if(JSON.stringify(pair(mean))!==JSON.stringify(metric.initial.exact_mean_shift))throw Error('Original equatorial mean differs');
 const initial=eq.build(field,support,Math.max(256,head.order),24);cart.get(0);body.get(0);
 const initials=Array.from({length:12},(_,j)=>c.dataBall(sampleData(cart.first,head,j))),target=[...initial.X,...initial.A,...initial.T,...initial.normal];
 let E=norm(initials.slice(3).map((x,j)=>p.sub(x,target[j+3]))),X=norm(initials.slice(0,3).map((x,j)=>p.sub(x,target[j])));
 const start={frame_error:E,position_error:X,axis_gap:initial.axis_gap,axis_x:initial.axis_x,axis_y:initial.axis_y};
 const cp=opt.out+'.checkpoint.json',rp=opt.out+'.rows.jsonl',resume=opt.resume==='yes',limit=Math.min(metric.cells,opt.limit?Number(opt.limit):Infinity);
 let paid=0,largestRadius=0n,lowestSupport=null,last=ZERO;
 if(resume){const old=JSON.parse(fs.readFileSync(cp,'utf8'));if(JSON.stringify(old.identity)!==JSON.stringify(identity))throw Error('Cartesian geometry resume identity differs');paid=old.cells;
  if(paid>limit||digest(rowText.slice(0,paid).join('\n')+(paid?'\n':''))!==old.paid_metric_rows_sha256)throw Error('Already-paid metric prefix changed');
  E=BigInt(old.E);X=BigInt(old.X);largestRadius=BigInt(old.largestRadius);lowestSupport=BigInt(old.lowestSupport);last=q(old.right);
  if(fs.readFileSync(rp,'utf8').trim().split('\n').length!==paid)throw Error('Cartesian checkpoint/rows differ');
 }else if(fs.existsSync(cp)||fs.existsSync(rp))throw Error('Resume or use a new output prefix');
 const out=fs.openSync(rp,resume?'a':'wx'),stream=readline.createInterface({input:fs.createReadStream(opt.partition).pipe(zlib.createGunzip()),crlfDelay:Infinity});
 const basis=c.lagrangeBasis(head.degree),bodyBasis=c.lagrangeBasis(bh.degree);
 let seen=false,count=0,done=paid,expected=ZERO,cacheIndex=-1,cacheSub=-1,original=null,trial=null,bodyData=null;
 for await(const line of stream){
  if(!seen){const h=JSON.parse(line);if(h.trial_sha256!==metric.identity.trial_sha256||h.field_sha256!==head.field_sha256||h.coordinate!=='arc'||h.meridian_source_sha256!=='79caf94fe8eba2a67d6298e702904b3a5fc9241f39d6ce3722d238a50dbd56b0')throw Error('Original true profile differs');seen=true;continue;}
  const cell=JSON.parse(line),left=q(cell.left),right=q(cell.right),width=right.sub(left);if(left.cmp(expected)||width.n<=0n)throw Error('Gap in original physical partition');expected=right;
  const ordinal=count++;if(ordinal<paid)continue;if(ordinal>=limit){stream.close();break;}
  const row=rows[ordinal];if(JSON.stringify(row.left)!==JSON.stringify(cell.left)||JSON.stringify(row.right)!==JSON.stringify(cell.right)||row.original_cell!==cell.original_cell||row.subcell!==cell.trial_subcell)throw Error('Paid metric cell differs');
  const i=cell.original_cell,sub=cell.trial_subcell,sl=word(field.grid[i]),sr=word(field.grid[i+1]),end=i===field.grid.length-2?physicalEnd:sr,tw=end.sub(sl).div(new Q(BigInt(head.subcells))),tl=sl.add(tw.mul(new Q(BigInt(sub))));
  if(left.cmp(tl)<0||right.cmp(tl.add(tw))>0)throw Error('Finite Cartesian trial cell differs');
  if(i!==cacheIndex){original=c.originalData(field,context,i,mean);cart.get(i);body.get(i);cacheIndex=i;cacheSub=-1;}
  if(sub!==cacheSub){trial=Array.from({length:12},(_,j)=>interpolate(cart.buffer,head,sub,j,basis));bodyData=Array.from({length:3},(_,j)=>c.interpolate(body.buffer,bh,sub,j+3,bodyBasis));cacheSub=sub;}
  const mn=original.map(x=>c.affine(x,left.sub(sl).div(sr.sub(sl)),width.div(sr.sub(sl)))),data=trial.map(x=>c.affine(x,left.sub(tl).div(tw),width.div(tw)));
  const values=data.map(c.dataBall),ds=data.map(x=>c.dataBall(c.derivative(x,'radial',width))),dx=data.map(x=>c.dataBall(angularDerivative(x)));
  const bodyV=bodyData.map(x=>c.dataBall(c.affine(x,left.sub(tl).div(tw),width.div(tw))));
  const [M,N]=mn.map(x=>eq.liftEven(c.dataBall(x))),chart=c.chartPolynomials(support,left,width,chartEnd),J=eq.liftEven(chart.J),V=eq.liftEven(chart.V),jmin=p.range(J)[0],nmin=-p.range(N)[1];
  if(jmin<=0n||nmin<=0n)throw Error('Original frame denominator not positive');
  const parts={M,N,J,V,X:values.slice(0,3),A:values.slice(3,6),T:values.slice(6,9),normal:values.slice(9,12),Xs:ds.slice(0,3),As:ds.slice(3,6),Ts:ds.slice(6,9),ns:ds.slice(9,12),Xx:dx.slice(0,3),Ax:dx.slice(3,6),Tx:dx.slice(6,9),nx:dx.slice(9,12)};
  let epsF=0n,epsX=0n;const branches=[];
  for(const branch of cell.branches){
   const r=c.profileBall(branch,'r'),rpp=c.profileBall(branch,'rpp'),rmin=p.range(r)[0];if(rmin<=0n)throw Error('True original radius not positive');
   const R=cartesianResiduals({...parts,r,rpp},p.arithmetic),denA=down(jmin,nmin),denT=down(jmin,rmin),denN=down(denA,rmin);
   if(denA<=0n||denT<=0n||denN<=0n)throw Error('Frame scaled denominator not positive');
   const bounds=[...R.A.map(x=>p.quotientUp(p.bound(x),denA)),...R.T.map(x=>p.quotientUp(p.bound(x),denT)),...R.normal.map(x=>p.quotientUp(p.bound(x),denN))];
   epsF=max(epsF,p.normUp(bounds));epsX=max(epsX,p.quotientUp(norm(R.X),jmin));branches.push(r);
  }
  const nextE=E+upq(epsF,width),nextX=X+upq(E+epsX,width)+upq(epsF,width.mul(width).div(new Q(2n)));
  const radiusSquared=values.slice(0,3).map(x=>p.mul(x,x)).reduce(p.add),radiusHat=sqrtUp(max(0n,p.range(radiusSquared)[1])*S);
  const nominalSupport=values.slice(0,3).map((x,j)=>p.mul(x,values[j+9])).reduce(p.add),supportHat=p.range(nominalSupport)[0],B=BigInt(row.B),smax=p.bound(bodyV[2])+B;
  let support=null;
  for(const r of branches){const vmin=p.range(p.add(r,bodyV[1]))[0]-B;if(vmin<=0n)throw Error('True transverse orientation not positive');
   const gap=2n*p.quotientUp(smax,vmin),bound=supportHat-nextX-p.productUp(radiusHat,nextE)-p.productUp(radiusHat+nextX,gap);
   support=support===null?bound:min(support,bound);}
  const radius=radiusHat+nextX;largestRadius=max(largestRadius,radius);lowestSupport=lowestSupport===null?support:min(lowestSupport,support);E=nextE;X=nextX;last=right;done=ordinal+1;
  const record={cell:ordinal,left:cell.left,right:cell.right,frame_error:E,position_error:X,frame_residual:epsF,position_residual:epsX,radius_upper:radius,support_lower:support,scale_bits:240};
  fs.writeSync(out,JSON.stringify(record,(_,x)=>typeof x==='bigint'?x.toString():x)+'\n');fs.fsyncSync(out);
  atomic(cp,{identity,cells:done,E,X,largestRadius,lowestSupport,right:pair(last),paid_metric_rows_sha256:digest(rowText.slice(0,done).join('\n')+'\n')});
  process.stdout.write(JSON.stringify({cell:done,radius:decimal(radius),support:decimal(support,false),frame_error:decimal(E),position_error:decimal(X)})+'\n');
 }
 fs.closeSync(out);fs.closeSync(cart.fd);fs.closeSync(body.fd);
 const complete=last.cmp(physicalEnd)===0&&done===metric.cells&&JSON.stringify(metric.right)===JSON.stringify(pair(physicalEnd));
 const answer={identity,initial:start,completed_cells:done,paid_metric_cells:metric.cells,complete_original_domain:complete,maximum_radius_upper:largestRadius,maximum_radius_decimal_upper:decimal(largestRadius),minimum_support_lower:lowestSupport,minimum_support_decimal_lower:lowestSupport===null?null:decimal(lowestSupport,false),final_frame_error:E,final_position_error:X,axis_gap_decimal_lower:decimal(initial.axis_gap[0],false),physical_end:pair(physicalEnd),covered_end:pair(last),scale_bits:240,whole_original_shoulder_spatial_certificate:complete,positive_support_paid:complete&&lowestSupport>0n,closed_surface_complete:false,rows_sha256:sha(rp)};
 atomic(opt.out,answer);process.stdout.write(JSON.stringify(answer,(_,x)=>typeof x==='bigint'?x.toString():x)+'\n');return answer;
}
if(require.main===module)run(process.argv.slice(2)).catch(e=>{process.stderr.write(e.stack+'\n');process.exitCode=1;});
module.exports={run};
