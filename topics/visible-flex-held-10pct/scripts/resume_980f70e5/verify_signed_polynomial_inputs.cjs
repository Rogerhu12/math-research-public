'use strict';
// Independent exact checks of the actual trial's interpolation and field data.
// Direct cardinal products and Hermite basis values do not call the coefficient
// construction being checked. No sampled equality is used as a continuum proof.
const fs=require('node:fs'),path=require('node:path'),zlib=require('node:zlib'),crypto=require('node:crypto');
const {Q}=require('./keep_macro_variable_anisotropy.cjs');
const p=require('./certified_signed_polynomial.cjs');
const c=require('./certify_signed_polynomial_trial.cjs');
const q=x=>new Q(BigInt(x)),Z=q(0),O=q(1),T=q(2);
const w=x=>new Q(...p.binary64(x));
const digest=b=>crypto.createHash('sha256').update(b).digest('hex');
let checks=0;
function equal(a,b,label){if(a.cmp(b))throw Error(label+' differs');checks++;}
function evaluate(data,k,t){const col=data.columns[k];let v=Z;for(let j=data.degree;j>=0;j--)v=v.mul(t).add(new Q(col.nums[j],col.den));return v;}
function direct(values,t,derivative=false){
 const D=values.length-1;let total=Z;
 for(let i=0;i<=D;i++){
  let term=Z;
  if(!derivative){term=O;for(let j=0;j<=D;j++)if(j!==i)term=term.mul(t.sub(new Q(BigInt(j),BigInt(D)))).div(new Q(BigInt(i-j),BigInt(D)));}
  else for(let j=0;j<=D;j++)if(j!==i){let part=new Q(BigInt(D),BigInt(i-j));for(let k=0;k<=D;k++)if(k!==i&&k!==j)part=part.mul(t.sub(new Q(BigInt(k),BigInt(D)))).div(new Q(BigInt(i-k),BigInt(D)));term=term.add(part);}
  total=total.add(term.mul(values[i]));
 }
 return total;
}
function firstRecord(file){
 const fd=fs.openSync(file,'r');let offset=0;
 function read(n){const b=Buffer.alloc(n);let at=0;while(at<n){const got=fs.readSync(fd,b,at,n-at,offset);if(!got)throw Error('Short trial');at+=got;offset+=got;}return b;}
 function line(){const bytes=[];while(true){const b=read(1)[0];if(b===10)return Buffer.from(bytes).toString();bytes.push(b);}}
 if(line()!=='HELD10-SIGNED-TRIAL-v1')throw Error('Trial format differs');
 const header=JSON.parse(line()),record=zlib.gunzipSync(read(read(4).readUInt32LE(0)));fs.closeSync(fd);return {header,record};
}
function basisValue(field,context,index,component,t,derivative){
 const a=w(field.y[index][component]),b=w(field.y[index+1][component]),h=w(field.grid[index+1]).sub(w(field.grid[index]));
 const fa=w(context.fy[index][component]),fb=w(context.fy[index+1][component]),t2=t.mul(t),t3=t2.mul(t),oneMinus=O.sub(t);
 let value;
 if(!derivative)value=T.mul(t3).sub(q(3).mul(t2)).add(O).mul(a)
  .add(t3.sub(T.mul(t2)).add(t).mul(h).mul(fa))
  .add(q(3).mul(t2).sub(T.mul(t3)).mul(b)).add(t3.sub(t2).mul(h).mul(fb));
 else value=q(6).mul(t2.sub(t)).mul(a).add(q(3).mul(t2).sub(q(4).mul(t)).add(O).mul(h).mul(fa))
  .add(q(6).mul(t.sub(t2)).mul(b)).add(q(3).mul(t2).sub(T.mul(t)).mul(h).mul(fb));
 if(field.dense){const A=w(field.dense[index][0][component]),B=w(field.dense[index][1][component]),bubble=t2.mul(oneMinus.mul(oneMinus));
  value=value.add(derivative?T.mul(t).mul(oneMinus).mul(O.sub(T.mul(t))).mul(A.add(B.mul(t))).add(bubble.mul(B)):bubble.mul(A.add(B.mul(t))));}
 return derivative?value.div(h):value;
}
function run(args){
 const opt={};for(let i=0;i<args.length;i+=2)opt[args[i].replace(/^--/,'')]=args[i+1];
 for(const key of ['trial','field','support','out'])if(!opt[key])throw Error('Missing '+key);
 const {header,record}=firstRecord(opt.trial),bytes=fs.readFileSync(opt.field),saved=JSON.parse(bytes),field=saved.field;
 const contextBytes=zlib.gunzipSync(fs.readFileSync(path.join(path.dirname(opt.trial),header.context_file))),context=JSON.parse(contextBytes),support=JSON.parse(fs.readFileSync(opt.support));
 if(digest(bytes)!==header.field_sha256||digest(contextBytes)!==header.context_sha256)throw Error('Original input identity differs');
 if(record.readUInt32LE(0)!==0)throw Error('First cell differs');
 const modes=[...new Set([0,1,Math.min(32,header.order),Math.min(64,header.order),header.order])];
 const width=w(field.grid[1]).sub(w(field.grid[0])).div(q(header.subcells)),basis=c.lagrangeBasis(header.degree);
 const a=new Q(1n,9n),b=new Q(2n,3n),points=Array.from({length:header.degree+1},(_,j)=>new Q(BigInt(j),BigInt(header.degree))).concat([new Q(2n,7n)]);
 for(let sub=0;sub<header.subcells;sub++)for(let component=0;component<6;component++){
  const data=c.interpolate(record,header,sub,component,basis),der=c.derivative(data,'radial',width),mapped=c.affine(data,a,b),mappedDer=c.derivative(mapped,'radial',width.mul(b));
  for(const k of modes){const values=Array.from({length:header.degree+1},(_,j)=>w(record.readDoubleLE(8+8*(((sub*header.degree+j)*6+component)*(header.order+1)+k))));
   for(const t of points){equal(evaluate(data,k,t),direct(values,t),'direct cardinal value');equal(evaluate(der,k,t),direct(values,t,true).div(width),'direct physical derivative');}
   const t=new Q(2n,7n),x=a.add(b.mul(t));equal(evaluate(mapped,k,t),direct(values,x),'affine value');equal(evaluate(mappedDer,k,t),direct(values,x,true).div(width),'affine physical derivative');
  }
 }
 const mean=c.exactMeanShift(field,support);
 for(const index of [0,1,field.grid.length-2]){
  const pair=c.originalData(field,context,index,mean),h=w(field.grid[index+1]).sub(w(field.grid[index]));
  for(const type of [0,1])for(const k of [0,1,field.K])for(const derivative of [false,true]){
   const component=type===0?k-1:field.K+k,t=new Q(2n,7n),data=derivative?c.derivative(pair[type],'radial',h):pair[type];
   let expected=type===0&&k===0?Z:basisValue(field,context,index,component,t,derivative);
   if(k)expected=expected.div(q(type===0?-2:2));else if(type===1&&!derivative)expected=expected.add(mean);
   equal(evaluate(data,k,t),expected,'original Hermite plus dense basis');
  }
 }
 const report={kind:'independent exact rational input reconstruction checks',field_sha256:header.field_sha256,context_sha256:header.context_sha256,checks,all_equal:true,whole_shoulder_certificate:false,
  source_sha256:Object.fromEntries(['verify_signed_polynomial_inputs.cjs','certify_signed_polynomial_trial.cjs','certified_signed_polynomial.cjs'].map(n=>[n,digest(fs.readFileSync(path.join(__dirname,n)))]))};
 fs.writeFileSync(opt.out,JSON.stringify(report,null,2)+'\n');process.stdout.write(JSON.stringify(report)+'\n');return report;
}
if(require.main===module)try{run(process.argv.slice(2));}catch(e){process.stderr.write(e.stack+'\n');process.exitCode=1;}
module.exports={direct,basisValue};
