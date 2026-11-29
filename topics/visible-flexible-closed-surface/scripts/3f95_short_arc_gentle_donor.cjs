"use strict";

// Preserve the R351 arc, original transport, periodic primitive and gate.
// Rebind just the meridian profile of the pinned pure legacy kernel.
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const geometry=require("./3f95_short_arc_field.cjs");
const KERNEL="1a25d129fd7ae6acbcb629d00f1ffb06c1ac5991";
const cases={
 gentle08:{fpp:.64,fppExact:"16/25",end:.968},
 gentle07:{fpp:.49,fppExact:"49/100",end:1.046}
};
function sha(bytes){return crypto.createHash("sha256").update(bytes).digest("hex")}
function library(spec){
 const file=require.resolve("./3f95_short_arc_donor.cjs"),bytes=fs.readFileSync(file);
 const git=crypto.createHash("sha1").update("blob "+bytes.length+"\0").update(bytes).digest("hex");
 if(git!==KERNEL)throw Error("Original measured material kernel changed");
 function profile(original){
  const a=.4,h=original.h,eps=original.eps,c=spec.fpp,
   f0=1+eps*a**4,p0=4*eps*a**3,s0=12*eps*a*a,j=(c-s0)/h,
   f1=f0+p0*h+s0*h*h/2+j*h**3/6,p1=p0+s0*h+j*h*h/2,mu=Math.sqrt(c/f1);
  function fn(s){
   if(s<=a){let f=1+eps*s**4;return [f,4*eps*s**3/f,12*eps*s*s/f]}
   let t=s-a;if(t<=h){let f=f0+p0*t+s0*t*t/2+j*t**3/6;
       return [f,(p0+s0*t+j*t*t/2)/f,(s0+j*t)/f]}
   t=mu*(t-h);let f=f1*Math.cosh(t)+p1*Math.sinh(t)/mu;
   return [f,(f1*mu*Math.sinh(t)+p1*Math.cosh(t))/f,mu*mu]
  }
  return {...original,end:spec.end,profile:fn}
 }
 // The source function is lexical in run(). The frozen blob contains only
 // repository-controlled pure functions. Its module and CLI guards are off.
 const footer="\nconst initialSource=source; source=name=>customize(initialSource(name));"+
              "\nreturn {source,run,gridMoment,fft,k,U,A};";
 return Function("customize","require","module",bytes.toString("utf8")+footer)(profile,undefined,undefined)
}
function run(name,N,M,per,out){
 const spec=cases[name];if(!spec)throw Error("Use gentle07 or gentle08");
 fs.mkdirSync(out,{recursive:true});
 if(require("node:os").endianness()!=="LE")throw Error("Need a little-endian host");
 const file=path.join(out,"cartesian-harmonics.f64"),manifest=path.join(out,"manifest.json"),
  fd=fs.openSync(file,"wx"),hash=crypto.createHash("sha256"),mesh=[];
 const lib=library(spec),src=lib.source("arc"),frame=geometry.geom(lib,src,2,0);
 let bytes=0,axes;
 const report=geometry.solve(lib,N,M,per,.417,(s,p)=>{
  const row=Buffer.from(p.buffer,p.byteOffset,p.byteLength);
  fs.writeFileSync(fd,row);hash.update(row);bytes+=row.length;mesh.push(s);
  if(s!==spec.end)return;
  axes=[];
  for(let i=0;i<2;i++){
   let xyz=[[frame[10*i],frame[10*i+1],s],[0,0,1],[0,0,0]];
   for(let a=0;a<3;a++)for(let k=0;k<=M;k++)for(let b=0;b<3;b++)
    xyz[a][b]+=p[(3*a+b)*(M+1)+k]*(b===1?0:i&&k%2?-1:1);
   axes.push(xyz)
  }
 });
 fs.closeSync(fd);
 const saved={version:"arc-material-R351-gentle-finite-donor-v1",case:name,
   exact_ramp_fpp:spec.fppExact,physical_end:spec.end,
   input_blob:KERNEL,producer_sha:sha(fs.readFileSync(__filename)),
   observer_sha:sha(fs.readFileSync(require.resolve("./3f95_short_arc_field.cjs"))),
   shape:[mesh.length,3,3,M+1],payload_file:path.basename(file),bytes,s:mesh,
   payload_sha256:hash.digest("hex"),mask:{angular:[.877,.883],radial:[.4,.406]},axes,...report};
 fs.writeFileSync(manifest,JSON.stringify(saved)+"\n",{flag:"wx"});
 return {case:name,manifest_sha:sha(fs.readFileSync(manifest)),payload_sha:saved.payload_sha256,
  bytes,knots:mesh.length,end:spec.end,profile:src.profile(spec.end),axes,observed:report.observed,
  nodal:report.nodal_unmasked_gram}
}
if(require.main===module){
 const [name,n,m,p,out]=process.argv.slice(2);
 if(!out)throw Error("Usage: CASE full_angle_nodes modes per_piece output_dir");
 console.log(JSON.stringify(run(name,Number(n),Number(m),Number(p),out)))
}
module.exports={library,cases,run};
