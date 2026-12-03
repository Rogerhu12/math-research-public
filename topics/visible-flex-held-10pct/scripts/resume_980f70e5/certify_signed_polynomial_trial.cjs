'use strict';
// R250 full-cell posterior verification. All bounds are integers on 2^-240.
// A --limit run is an explicitly incomplete prefix, never a whole-shoulder claim.
const fs=require('node:fs'),path=require('node:path'),zlib=require('node:zlib'),crypto=require('node:crypto'),readline=require('node:readline');
const p=require('./certified_signed_polynomial.cjs'),{Q}=require('./keep_macro_variable_anisotropy.cjs');
const {scaledBody}=require('./scaled_chart_body_residual.cjs');
const S=p.SCALE,Z=new Q(0n),ONE=new Q(1n),TWO=new Q(2n),PARITY=[0,1,0,1,0,1];
const q=x=>x instanceof Q?x:Array.isArray(x)?new Q(x[0],x[1]):new Q(x);
const word=x=>new Q(...p.binary64(x));
const exactHex=h=>{
 const m=/^(-?)0x([0-9a-f]+)\.([0-9a-f]*)p([+-]?\d+)$/i.exec(h);if(!m)throw Error('Not an exact hexadecimal word');
 const n=BigInt('0x'+m[2]+m[3])*BigInt(m[1]?-1:1),e=Number(m[4])-4*m[3].length;
 return e>=0?new Q(n<<BigInt(e)):new Q(n,1n<<BigInt(-e));
};
const pair=x=>[x.n.toString(),x.d.toString()];
const max=(a,b)=>a>b?a:b,min=(a,b)=>a<b?a:b;
const digest=b=>crypto.createHash('sha256').update(b).digest('hex');
function fileDigest(file){const h=crypto.createHash('sha256'),fd=fs.openSync(file,'r'),buffer=Buffer.alloc(1<<20);let n;while((n=fs.readSync(fd,buffer,0,buffer.length,null)))h.update(buffer.subarray(0,n));fs.closeSync(fd);return h.digest('hex');}
function gcd(a,b){a=p.abs(a);b=p.abs(b);while(b){[a,b]=[b,a%b];}return a;}
const lcm=(a,b)=>a/gcd(a,b)*b;
function binomial(n,k){let v=1n;for(let j=1;j<=k;j++)v=v*BigInt(n+1-j)/BigInt(j);return v;}
function factorial(n){let v=1n;for(let j=2;j<=n;j++)v*=BigInt(j);return v;}
const upQ=(a,x)=>{if(a<0n||x.n<0n)throw Error('Negative directed upper product');return p.ceil(a*x.n,x.d);};
const down=(a,b)=>{if(a<0n||b<0n)throw Error('Negative lower product');return p.floor(a*b,S);};
const fixed=x=>p.ceil(x.n*S,x.d);
const display=x=>p.decimalUp(x,25);

// Positive Laurent columns have one exact denominator shared by radial powers.
function column(values){let den=1n;for(const x of values)den=lcm(den,x.d);return {den,nums:values.map(x=>x.n*(den/x.d))};}
function dataBall(data){
 const words=[];
 for(let j=0;j<=data.degree;j++)for(let k=-data.order;k<=data.order;k++){
  const c=data.columns[Math.abs(k)],sign=k<0&&data.parity?-1n:1n;
  words.push([sign*c.nums[j],c.den]);
 }
 return p.fromRationals(data.degree,data.order,data.parity,words);
}
function affine(data,a,b){
 if(a.n===0n&&b.cmp(ONE)===0)return data;
 const n=data.degree,den=lcm(a.d,b.d),A=a.n*(den/a.d),B=b.n*(den/b.d),common=den**BigInt(n),matrix=[];
 for(let j=0;j<=n;j++)matrix.push(Array.from({length:n+1},(_,i)=>i<j?0n:binomial(i,j)*A**BigInt(i-j)*B**BigInt(j)*den**BigInt(n-i)));
 return {...data,columns:data.columns.map(c=>({den:c.den*common,nums:matrix.map(row=>row.reduce((v,x,i)=>v+x*c.nums[i],0n))}))};
}
function derivative(data,kind,width){
 if(kind==='radial'){
  if(data.degree===0)return {degree:0,order:0,parity:data.parity,columns:[{den:1n,nums:[0n]}]};
  return {...data,degree:data.degree-1,columns:data.columns.map(c=>({den:c.den*width.n,nums:c.nums.slice(1).map((x,j)=>BigInt(j+1)*x*width.d)}))};
 }
 return {...data,parity:1-data.parity,columns:data.columns.map((c,k)=>({den:c.den,nums:c.nums.map(x=>BigInt(data.parity?-2*k:2*k)*x)}))};
}
function lagrangeBasis(D){
 const out=[];
 for(let i=0;i<=D;i++){
  let a=[1n];
  for(let j=0;j<=D;j++)if(i!==j){const b=Array(a.length+1).fill(0n);for(let k=0;k<a.length;k++){b[k]-=BigInt(j)*a[k];b[k+1]+=BigInt(D)*a[k];}a=b;}
  const factor=BigInt((D-i)%2?-1:1)*binomial(D,i);out.push(a.map(x=>x*factor));
 }
 return out;
}
function interpolate(record,header,sub,component,basis){
 const D=header.degree,m=header.order,columns=[];
 for(let k=0;k<=m;k++){
  const values=Array.from({length:D+1},(_,i)=>p.binary64(record.readDoubleLE(8+8*(((sub*D+i)*6+component)*(m+1)+k))));
  const den=values.reduce((a,x)=>max(a,x[1]),1n),nums=Array(D+1).fill(0n);
  for(let i=0;i<=D;i++){const n=values[i][0]*(den/values[i][1]);for(let j=0;j<=D;j++)nums[j]+=n*basis[i][j];}
  columns.push({den:den*factorial(D),nums});
 }
 return {degree:D,order:m,parity:PARITY[component],columns};
}

class TrialReader {
 constructor(file){this.fd=fs.openSync(file,'r');this.position=0;this.current=-1;this.previous=null;
  if(this.line()!=='HELD10-SIGNED-TRIAL-v1')throw Error('Unknown trial format');this.header=JSON.parse(this.line());}
 read(n){const b=Buffer.alloc(n);let got=0;while(got<n){const c=fs.readSync(this.fd,b,got,n-got,this.position);if(!c)throw Error('Incomplete trial artifact');this.position+=c;got+=c;}return b;}
 line(){const bytes=[];while(true){const b=this.read(1)[0];if(b===10)return Buffer.from(bytes).toString();if(bytes.length>100000)throw Error('Oversized trial header');bytes.push(b);}}
 get(index){
  while(this.current<index){
   const length=this.read(4).readUInt32LE(0);if(length>10000000)throw Error('Invalid trial record size');
   const b=zlib.gunzipSync(this.read(length)),D=this.header.degree,sub=this.header.subcells,m=this.header.order,count=D*sub+1;
   if(b.readUInt32LE(0)!==this.current+1||b.readUInt32LE(4)!==count||b.length!==8+8*count*6*(m+1))throw Error('Trial cell shape or sequence changed');
   const first=[],last=[];for(let j=0;j<6*(m+1);j++){first.push(b.readDoubleLE(8+8*j));last.push(b.readDoubleLE(8+8*((count-1)*6*(m+1)+j)));}
   if(this.previous&&first.some((x,j)=>x!==this.previous[j]))throw Error('Actual rational trial has an unpaid intercell jump');
   if(!this.first)this.first=first;
   this.previous=last;this.current++;this.buffer=b;
  }
  if(this.current!==index)throw Error('Nonsequential field traversal');return this.buffer;
 }
}

function exactMeanShift(field,support){
 const K=field.K;
 if(support.core_frequencies.some((m,k)=>m!==2*k+2))throw Error('Unexpected support mode order');
 let shift=ONE.neg().sub(word(field.y[0][K]));
 for(let k=1;k<=K;k++)if(k<=support.core_coefficients_hex.length)
  shift=shift.sub(word(field.y[0][K+k]).mul(exactHex(support.core_coefficients_hex[k-1])).mul(new Q(1n-4n*BigInt(k*k))).div(TWO));
 return shift;
}
function originalData(field,context,index,meanShift){
 const K=field.K,h=word(field.grid[index+1]).sub(word(field.grid[index])),degree=field.dense?5:3;
 const scalar=component=>{
  const a=word(field.y[index][component]),b=word(field.y[index+1][component]);
  const u=word(context.fy[index][component]).mul(h),v=word(context.fy[index+1][component]).mul(h);
  const c=[a,u,a.mul(new Q(-3n)).sub(u.mul(TWO)).add(b.mul(new Q(3n))).sub(v),a.mul(TWO).add(u).sub(b.mul(TWO)).add(v)];
  if(field.dense){const A=word(field.dense[index][0][component]),B=word(field.dense[index][1][component]);
   c[2]=c[2].add(A);c[3]=c[3].add(B).sub(A.mul(TWO));c.push(A.sub(B.mul(TWO)),B);}
  return c;
 };
 const mc=[column(Array(degree+1).fill(Z))],nc=[];
 const mean=scalar(K);mean[0]=mean[0].add(meanShift);nc.push(column(mean));
 for(let k=1;k<=K;k++){mc.push(column(scalar(k-1).map(x=>x.div(new Q(-2n)))));nc.push(column(scalar(K+k).map(x=>x.div(TWO))));}
 return [{degree,order:K,parity:1,columns:mc},{degree,order:K,parity:0,columns:nc}];
}
function profileBall(branch,name){
 const words=[],errors=[];
 for(const x of branch.coefficients[name]){const lo=BigInt(x.lo),hi=BigInt(x.hi),den=BigInt(x.den);if(lo>hi||den<=0n)throw Error('Invalid true profile coefficient');words.push([lo+hi,2n*den]);errors.push(p.ceil((hi-lo)*S,2n*den));}
 const error=q(branch.remainders[name]);if(error.n<0n)throw Error('Negative true profile remainder');
 return p.fromRationals(words.length-1,0,0,words,errors,fixed(error));
}
function chartPolynomials(support,left,width,chartEnd){
 const order=support.core_frequencies.at(-1)/2,coeff=Array.from({length:order+1},()=>column([Z]));
 for(let k=0;k<support.core_frequencies.length;k++){
  const m=support.core_frequencies[k],value=exactHex(support.core_coefficients_hex[k]).mul(new Q(BigInt(1-m*m))).div(new Q(BigInt(-2*m)));
  coeff[m/2]=column([value]);
 }
 const qdata={degree:0,order,parity:1,columns:coeff},Qp=dataBall(derivative(qdata,'angle'));
 if(left.cmp(chartEnd)>=0)return {J:p.integer(1),V:p.zero(1)};
 if(left.add(width).cmp(chartEnd)>0)throw Error('A true verification cell crosses the fixed chart exit');
 const x=p.fromRationals(1,0,0,[pair(left.div(chartEnd)).map(BigInt),pair(width.div(chartEnd)).map(BigInt)]),one=p.integer(1);
 const x2=p.mul(x,x),x3=p.mul(x2,x),x4=p.mul(x3,x),x5=p.mul(x4,x);
 const eta=p.sub(p.add(p.sub(one,p.mul(p.integer(10),x3)),p.mul(p.integer(15),x4)),p.mul(p.integer(6),x5));
 const prime=p.mul(p.rational(-30n*chartEnd.d,chartEnd.n),p.mul(x2,p.mul(p.sub(one,x),p.sub(one,x))));
 return {J:p.add(one,p.mul(eta,Qp)),V:p.mul(prime,dataBall(qdata))};
}

function metricUpper(r,v,error){
 const rr=p.range(r),rmin=rr[0],rmax=rr[1];if(rmin<=0n)throw Error('Nonpositive true radius');
 const vb=v.map(p.bound),vn=p.normUp(vb),r2=down(rmin,rmin);
 const signed=p.add(p.mul(p.mul(p.integer(2),r),v[1]),v.map(x=>p.mul(x,x)).reduce(p.add));
 const perturb=2n*p.productUp(rmax,error)+2n*p.productUp(vn,error)+p.productUp(error,error);
 const angular=p.quotientUp(p.bound(signed)+perturb,r2),off=p.quotientUp(vb[0]+error,rmin),half=p.ceil(angular,2n);
 return half+p.normUp([half,off]);
}

async function run(args){
 const opt={};for(let i=0;i<args.length;i+=2){if(args[i+1]===undefined)throw Error('Unpaired argument');opt[args[i].replace(/^--/,'')]=args[i+1];}
 for(const key of ['trial','field','partition','support','out'])if(!opt[key])throw Error('Missing --'+key);
 const limit=opt.limit?Number(opt.limit):Infinity,reader=new TrialReader(opt.trial),head=reader.header;
 const fieldBytes=fs.readFileSync(opt.field),saved=JSON.parse(fieldBytes),field=saved.field,supportBytes=fs.readFileSync(opt.support),support=JSON.parse(supportBytes);
 if(digest(fieldBytes)!==head.field_sha256||digest(supportBytes)!==head.inputs.support||saved.binding.raw!==head.curve||saved.binding.equator!=='free'||field.z.some(x=>x!==0))throw Error('Trial and original problem identities differ');
 const contextBytes=zlib.gunzipSync(fs.readFileSync(path.join(path.dirname(opt.trial),head.context_file))),context=JSON.parse(contextBytes);
 if(digest(contextBytes)!==head.context_sha256||context.field_sha256!==head.field_sha256||JSON.stringify(context.grid)!==JSON.stringify(field.grid))throw Error('Original derivative context differs');
 if(field.node_derivatives&&JSON.stringify(context.fy)!==JSON.stringify(field.node_derivatives))throw Error('Saved Lobatto derivatives were replaced');
 const trialSHA=fileDigest(opt.trial),partitionSHA=fileDigest(opt.partition),chartEnd=exactHex(head.chart_end_hex),physicalEnd=exactHex(head.physical_end_hex);
 const sources=Object.fromEntries(['certify_signed_polynomial_trial.cjs','certified_signed_polynomial.cjs','scaled_chart_body_residual.cjs'].map(n=>[n,fileDigest(path.join(__dirname,n))]));
 const identity={field_sha256:head.field_sha256,trial_sha256:trialSHA,partition_sha256:partitionSHA,source_sha256:sources};
 const checkpoint=opt.out+'.checkpoint.json',rowsPath=opt.out+'.rows.jsonl',resume=opt.resume==='yes';
 let paid=0,A=0n,B=0n,largest=0n,minJ=null,minN=null,minR=null,last=Z,cellCount=0;
 const meanShift=exactMeanShift(field,support),basis=lagrangeBasis(head.degree);
 reader.get(0);
 // Exact free-equator initial body: (0,M(0),0;0,0,0), R241/R247.
 const first=reader.first,init=[];
 for(let c=0;c<6;c++){
  const cols=[];for(let k=0;k<=head.order;k++){
   let x=word(first[c*(head.order+1)+k]);
   if(c===1&&k&&k<=field.K)x=x.add(word(field.y[0][k-1]).div(TWO));
   cols.push(column([x]));
  }
  init.push(p.bound(dataBall({degree:0,order:head.order,parity:PARITY[c],columns:cols})));
 }
 A=p.normUp(init.slice(0,3));B=p.normUp(init.slice(3));
 const initial={A:A.toString(),B:B.toString(),exact_mean_shift:pair(meanShift)};
 if(resume){const old=JSON.parse(fs.readFileSync(checkpoint));if(JSON.stringify(old.identity)!==JSON.stringify(identity))throw Error('Resume source or field identity differs');
  paid=old.cells;A=BigInt(old.A);B=BigInt(old.B);largest=BigInt(old.largest);minJ=BigInt(old.minJ);minN=BigInt(old.minN);minR=BigInt(old.minR);last=q(old.right);
  const lines=fs.readFileSync(rowsPath,'utf8').trim().split('\n');if(lines.length!==paid)throw Error('Checkpoint and completed rows differ');
 }else if(fs.existsSync(checkpoint)||fs.existsSync(rowsPath))throw Error('Use --resume yes or a new output prefix');
 const out=fs.openSync(rowsPath,resume?'a':'wx');
 let profileHeader=null,cachedOriginal=-1,cachedSub=-1,original=null,trial=null,expectedLeft=Z;
 const stream=readline.createInterface({input:fs.createReadStream(opt.partition).pipe(zlib.createGunzip()),crlfDelay:Infinity});
 for await(const line of stream){
  if(!profileHeader){
   profileHeader=JSON.parse(line);
   if(profileHeader.trial_sha256!==trialSHA||profileHeader.field_sha256!==head.field_sha256||profileHeader.coordinate!=='arc'||profileHeader.degree!==head.degree||profileHeader.order!==head.order||profileHeader.subcells!==head.subcells||profileHeader.meridian_source_sha256!=='79caf94fe8eba2a67d6298e702904b3a5fc9241f39d6ce3722d238a50dbd56b0')throw Error('True meridian partition identity differs');
   continue;
  }
  const cell=JSON.parse(line),left=q(cell.left),right=q(cell.right),width=right.sub(left);
  if(left.cmp(expectedLeft)!==0||width.n<=0n)throw Error('Gap or reversed interval in the actual domain');expectedLeft=right;
  if(cellCount++<paid)continue;
  if(cellCount>limit){stream.close();break;}
  const index=cell.original_cell,sub=cell.trial_subcell,storedLeft=word(field.grid[index]),storedRight=word(field.grid[index+1]),end=index===field.grid.length-2?physicalEnd:storedRight;
  const trialLeft=storedLeft.add(end.sub(storedLeft).mul(new Q(BigInt(sub),BigInt(head.subcells)))),trialRight=storedLeft.add(end.sub(storedLeft).mul(new Q(BigInt(sub+1),BigInt(head.subcells))));
  if(q(cell.stored_left).cmp(storedLeft)||q(cell.stored_right).cmp(storedRight)||q(cell.trial_left).cmp(trialLeft)||q(cell.trial_right).cmp(trialRight)||left.cmp(trialLeft)<0||right.cmp(trialRight)>0)throw Error('Original field/trial interval changed');
  if(index!==cachedOriginal){original=originalData(field,context,index,meanShift);reader.get(index);cachedOriginal=index;cachedSub=-1;}
  if(sub!==cachedSub){trial=Array.from({length:6},(_,c)=>interpolate(reader.buffer,head,sub,c,basis));cachedSub=sub;}
  const physicalWidth=storedRight.sub(storedLeft),trialWidth=trialRight.sub(trialLeft);
  const mn=original.map(x=>affine(x,left.sub(storedLeft).div(physicalWidth),width.div(physicalWidth))),body=trial.map(x=>affine(x,left.sub(trialLeft).div(trialWidth),width.div(trialWidth)));
  const values=body.map(dataBall),ds=body.map(x=>dataBall(derivative(x,'radial',width))),dx=body.map(x=>dataBall(derivative(x,'angle')));
  const M=dataBall(mn[0]),N=dataBall(mn[1]),Ms=dataBall(derivative(mn[0],'radial',width)),Ns=dataBall(derivative(mn[1],'radial',width)),Mx=dataBall(derivative(mn[0],'angle')),Nx=dataBall(derivative(mn[1],'angle'));
  const {J,V}=chartPolynomials(support,left,width,chartEnd),jlow=p.range(J)[0],nupper=p.range(N)[1];
  if(jlow<=0n||nupper>=0n)throw Error('Whole-angle chart/N lower bound failed on cell '+(cellCount-1));
  let epsE=0n,epsV=0n,radiusLow=null,branchData=[];
  for(const branch of cell.branches){
   const r=profileBall(branch,'r'),rp=profileBall(branch,'rp'),rpp=profileBall(branch,'rpp'),rlow=p.range(r)[0];
   if(rlow<=0n)throw Error('True profile loses positive radius');
   const denominator=down(down(jlow,down(rlow,rlow)),down(-nupper,-nupper));
   if(denominator<=0n)throw Error('Scaled denominator has no positive lower bound');
   const full=scaledBody({r,rp,rpp,M,N,J,V,Ms,Mx,Ns,Nx,e:values.slice(0,3),es:ds.slice(0,3),ex:dx.slice(0,3),v:values.slice(3),vs:ds.slice(3),vx:dx.slice(3)},p.arithmetic);
   const e=p.quotientUp(p.normUp(full.e.map(p.bound)),denominator),v=p.quotientUp(p.normUp(full.v.map(p.bound)),denominator);
   epsE=max(epsE,e);epsV=max(epsV,v);radiusLow=radiusLow===null?rlow:min(radiusLow,rlow);branchData.push({r});
  }
  const nextA=A+upQ(epsE,width),nextB=B+upQ(epsV+A,width)+upQ(epsE,width.mul(width).div(TWO));
  const gram=branchData.reduce((v,b)=>max(v,metricUpper(b.r,values.slice(3),nextB)),0n);
  largest=max(largest,gram);A=nextA;B=nextB;last=right;minJ=minJ===null?jlow:min(minJ,jlow);minN=minN===null?-nupper:min(minN,-nupper);minR=minR===null?radiusLow:min(minR,radiusLow);
  const row={cell:cellCount-1,original_cell:index,subcell:sub,kind:cell.kind,left:pair(left),right:pair(right),eps_e:epsE.toString(),eps_v:epsV.toString(),A:A.toString(),B:B.toString(),gram:gram.toString(),scale_bits:240,
    display:{eps_e:display(epsE),eps_v:display(epsV),A:display(A),B:display(B),gram:display(gram)}};
  fs.writeSync(out,JSON.stringify(row)+'\n');fs.fsyncSync(out);
  fs.writeFileSync(checkpoint,JSON.stringify({identity,cells:cellCount,A:A.toString(),B:B.toString(),largest:largest.toString(),minJ:minJ.toString(),minN:minN.toString(),minR:minR.toString(),right:pair(right),initial})+'\n');
  process.stdout.write(JSON.stringify({cell:cellCount,original:index,kind:cell.kind,...row.display})+'\n');
 }
 fs.closeSync(out);fs.closeSync(reader.fd);
 const complete=last.cmp(physicalEnd)===0;
 const answer={identity,initial,completed_cells:Math.min(cellCount,limit),complete_original_domain:complete,physical_end:pair(physicalEnd),covered_end:pair(last),scale_bits:240,
  metric_upper:largest.toString(),metric_decimal_upper:display(largest),frame_error_upper:A.toString(),body_error_upper:B.toString(),
  minimum_J_lower:minJ?.toString(),minimum_negative_N_lower:minN?.toString(),minimum_radius_lower:minR?.toString(),
  whole_shoulder_metric_certificate:complete,closed_surface_complete:false,rows_sha256:fileDigest(rowsPath)};
 fs.writeFileSync(opt.out,JSON.stringify(answer,null,2)+'\n');process.stdout.write(JSON.stringify(answer)+'\n');return answer;
}
if(require.main===module)run(process.argv.slice(2)).catch(e=>{process.stderr.write(e.stack+'\n');process.exitCode=1;});
module.exports={run,affine,derivative,column,dataBall,interpolate,lagrangeBasis,exactMeanShift,originalData,profileBall,chartPolynomials};
