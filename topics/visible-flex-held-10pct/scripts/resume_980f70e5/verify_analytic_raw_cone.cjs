"use strict";
// Independent value/central-difference checks against the unmodified original
// cone and Cauchy initializer. Output is an Actions artifact, never source data.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),vm=require('node:vm');
const {ports,hex,makeProfile}=require('./shared_raw_shoulder.cjs');
const {rightPortDirection,cauchyInitial}=require('./analytic_raw_cone_derivatives.cjs');
const sha=x=>crypto.createHash('sha256').update(x).digest('hex');
const read=p=>JSON.parse(fs.readFileSync(p));
const canonical=raw=>[raw.R_hex,raw.W_hex,raw.z_mean_hex,raw.odd,raw.even,raw.x_odd_cos_hex,raw.y_odd_sin_hex,raw.z_even_cos_hex];
function binary64Word(x){
 const b=Buffer.alloc(8);b.writeDoubleBE(x);const u=b.readBigUInt64BE(),e=Number((u>>52n)&2047n),f=(u&((1n<<52n)-1n)).toString(16).padStart(13,'0');
 if(e===2047)throw Error('Nonfinite trial coefficient');
 return (u>>63n?'-':'')+'0x'+(e?'1':'0')+'.'+f+'p'+(e?e-1023:-1022);
}
function perturb(raw,[type,m],eps){
 const r=JSON.parse(JSON.stringify(raw));
 if(type==='z'){const i=r.even.indexOf(m);r.z_even_cos_hex[i]=binary64Word(hex(r.z_even_cos_hex[i])+eps);}
 else for(const [k,s]of [[m-1,-1],[m+1,1]]){const i=r.odd.indexOf(k);r.x_odd_cos_hex[i]=binary64Word(hex(r.x_odd_cos_hex[i])+eps/2);r.y_odd_sin_hex[i]=binary64Word(hex(r.y_odd_sin_hex[i])+s*eps/2);}
 return r;
}
const maxdiff=(a,b)=>a.reduce((v,x,i)=>Math.max(v,Math.abs(x-b[i])),0),norm=a=>a.reduce((v,x)=>Math.max(v,Math.abs(x)),0);
function main(argv){
 const [jointName,out]=argv;if(!out)throw Error('Usage: joint.json artifact.json');
 const joint=read(jointName),params=path.join(__dirname,'parameters');
 const files={raw:'keep-shared-cap/raw-100.json',support:'keep-shared-shoulder/equator-support.json',fixed:'keep-shoulder/fixed-target.json',physical:'keep-shoulder/physical.json'};
 const input={};
 for(const [key,f]of Object.entries(files)){const b=fs.readFileSync(path.join(params,f));if(sha(b)!==joint.inputs[key])throw Error('Changed input '+key);input[key]=JSON.parse(b);}
 const raw=input.raw;
 for(const [side,words]of Object.entries(joint.words))for(const [m,w]of Object.entries(words)){const idx=(side==='z_even_cos_hex'?raw.even:raw.odd).indexOf(Number(m));if(idx<0)throw Error('Missing original mode');raw[side][idx]=w;}
 const rawSHA=sha(JSON.stringify(canonical(raw))+'\n');if(rawSHA!==joint.canonical_sha256)throw Error('Different complete raw curve');
 const K=32,N=1024,r=makeProfile(input.fixed).at(1.5949426040405668)[0],eq=input.support;
 const old=ports(eq,raw,K,r,N).right(Array(K).fill(0)),originalVector=v=>[...v.M,...v.N];
 const baseline=rightPortDirection(raw,K,r,null,N),bvec=originalVector(baseline.base),ovec=originalVector(old);
 // Instrument only the exact original entry boundary to return its initial data.
 // No original expression or arithmetic operation is replaced.
 const cauchySource=fs.readFileSync(path.join(__dirname,'raw100_inward_height.cjs'),'utf8'),marker='  const rhs=(r,z)=>{';
 if(cauchySource.split(marker).length!==2)throw Error('Original Cauchy entry changed');
 const scope={module:{exports:{}},require,console};
 vm.runInNewContext(cauchySource.replace(marker,'  return {y,c,mu,speed,rr,theta};\n'+marker),scope);
 const cap=scope.module.exports.solve(raw,{coefficients_hex:[]},{nodes:N,modes:144});
 const ca=cauchyInitial(raw,N,144,null);
 const result={raw:rawSHA,order:K,nodes:N,radius:r,base:{port:maxdiff(bvec,ovec),mu_word_equal:baseline.base.mu===old.mu,spatial:maxdiff(baseline.base.values.flat(2),old.values.flat(2)),cauchy_state:maxdiff(ca.y,cap.y),cauchy_mu_word_equal:ca.mu===cap.mu,cauchy_theta:maxdiff(ca.theta,cap.theta)},columns:[]};
 for(const [type,m,unit]of [['z',24,1e-9],['p',24,1e-11],['p',68,1e-14]]){
  const col=[type,m],exact=rightPortDirection(raw,K,r,col,N).derivative,ev=originalVector(exact),h=type==='p'?1e-10/(1+(m/18)**4):1e-9/(1+(m/10)**4),diffs=[];
  for(const factor of [2,1,.5,.25,.125]){
   const delta=h*factor,p=ports(eq,perturb(raw,col,delta),K,r,N).right(Array(K).fill(0)),q=ports(eq,perturb(raw,col,-delta),K,r,N).right(Array(K).fill(0));
   const pv=originalVector(p),qv=originalVector(q),fv=pv.map((v,i)=>(v-qv[i])/(2*delta));diffs.push(fv);
  }
  const errors=diffs.map(v=>maxdiff(v,ev)),rich=diffs.slice(1).map((v,j)=>v.map((x,i)=>(4*x-diffs[j][i])/3));
  const capex=cauchyInitial(raw,N,144,col),capErrors=[];
  for(const factor of [1,.5]){
   const delta=h*factor,p=scope.module.exports.solve(perturb(raw,col,delta),{coefficients_hex:[]},{nodes:N,modes:144}),q=scope.module.exports.solve(perturb(raw,col,-delta),{coefficients_hex:[]},{nodes:N,modes:144});
   capErrors.push({step:delta,state_unit_error:unit*maxdiff(Array.from(p.y,(v,i)=>(v-q.y[i])/(2*delta)),capex.dy),theta_unit_error:unit*maxdiff(Array.from(p.theta,(v,i)=>(v-q.theta[i])/(2*delta)),capex.dtheta)});
  }
  result.columns.push({column:type+m,unit,nominal_step:h,exact_derivative_norm:norm(ev),central_unit_error:errors.map(v=>v*unit),central_relative_error:errors.map(v=>v/norm(ev)),doubling_ratio:errors[0]/errors[1],richardson_unit_error:rich.map(v=>maxdiff(v,ev)*unit),richardson_relative_error:rich.map(v=>maxdiff(v,ev)/norm(ev)),cauchy:capErrors});
 }
 result.sources=Object.fromEntries(['shared_raw_shoulder.cjs','raw100_inward_height.cjs','analytic_raw_cone_derivatives.cjs',path.basename(__filename)].map(f=>[f,sha(fs.readFileSync(path.join(__dirname,f)))]));
 fs.writeFileSync(out,JSON.stringify(result,null,2)+'\n');console.log(JSON.stringify(result));
}
if(require.main===module)main(process.argv.slice(2));
module.exports={main,perturb};
