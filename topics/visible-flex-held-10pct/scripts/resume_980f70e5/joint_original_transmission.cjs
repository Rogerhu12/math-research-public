"use strict";
const fs=require("node:fs"),rawKernel=require("./raw100_inward_height.cjs");
const {install,canonical}=require("./joint_cap_extended_dirichlet.cjs");
const {produce,words,hash}=require("./joint_positive_height.cjs");
const {dirichlet}=require("./keep_positive_cap_dirichlet.cjs");
const common=require("./joint_common_positive_annulus.cjs");
function windowJumps(v,raw,geo,lib){
 const {hex,radial,lattice}=lib,R=hex(raw.R_hex),W=hex(raw.W_hex),co=geo.coefficients_hex.map(hex),M=v.jets[0][0].length-1,N=2048,lat=lattice(N);
 const wins=[[50,250],[100,280],[100,280],[18,100],[150,285],[200,285],[30,160],[65,220],[45,120],[120,200],[200,250],[30,70],[240,285]];
 const uu=x=>(15*W/(8*R))*x*(1-2*(x/R)**2/3+(x/R)**4/5);
 const jumps=[];
 for(const mm of new Set(wins.flat())){const x=mm/1000,i=v.rat.findIndex(p=>p[0]/p[1]===x);if(i<=0||i===v.rat.length-1)continue;
  const [E]=radial(x,R,W,co),w=Math.sqrt(E-1),p2=x*w*wins.reduce((s,[a,b],j)=>s+((mm===a||mm===b)?co[j]*(j===1?-uu(x):1)*384/((b-a)/1000)**3:0),0);
  const [z,s]=v.jets[i];
  const ts=new Float64Array(N),im=new Float64Array(N);for(let k=0;k<N;k++){
   let zr=0,zt=0,tt=0,phi=2*Math.PI*k/N;for(let j=0;j<=M;j++){const c=Math.cos(j*phi),sn=Math.sin(j*phi),n=2*j;zr+=s[j]*c;zt-=n*z[j]*sn;tt-=n*n*z[j]*c;}
   ts[k]=p2*(x*zr*tt+x*x-zt*zt)/(x*x*(E*tt+x*zr));
  }
  const full=Array.from(ts);lat.fft(ts,im,false);const coeff=Array.from(ts.slice(0,M+1),(v,k)=>v*(k?2:1)/N);
  jumps.push({i,center:x,coeff,samples:Array.from({length:256},(_,j)=>full[j*N/256])});
 }
 return jumps;
}
function corrections(r,counts,jumps){
 function weights(nodes,x,n){const span=nodes.at(-1)-nodes[0];return nodes.map((p,i)=>{let a=[1];for(let j=0;j<nodes.length;j++)if(i!==j){const next=Array(a.length+1).fill(0);a.forEach((v,k)=>{next[k]+=v*(x-nodes[j])/(p-nodes[j]);next[k+1]+=v*span/(p-nodes[j]);});a=next;}return a[n]*(n===2?2:1)/span**n;});}
 const out=[];for(let i=0;i<r.length;i++){
  const start=Math.max(0,Math.min(i-(counts>>1),r.length-counts)),nodes=r.slice(start,start+counts),terms=[];
  for(const c of jumps)if(nodes[0]<c.center&&nodes.at(-1)>c.center){
   const basis=t=>Math.max(0,t-c.center),x=basis(r[i]),d=[x**3/6,x*x/2];for(let k=0;k<2;k++){
     const w=weights(nodes,r[i],k+1);for(let j=0;j<nodes.length;j++)d[k]-=w[j]*basis(nodes[j])**4/24;
   }
   terms.push([c,d]);
  }out.push(terms);
 }return out;
}
function corrected(v,raw,geo,changed,port,right,roots,spectral){
 const {lattice}=roots.raw,r=v.rat.map(([p,q])=>p/q),jumps=windowJumps(v,raw,geo,roots.raw),N=256,M=96;
 const row=corrections(r,5,jumps),five=[new Float64Array(N*r.length),new Float64Array(N*r.length)];
 for(let i=0;i<r.length;i++)for(const [c,d] of row[i])for(let k=0;k<2;k++)for(let j=0;j<N;j++)five[k][N*i+j]+=d[k]*c.samples[j];
 const p=roots.dirichlet(changed,geo,port,right,{radii:r,nr:r.length-1,nt:N,maxOuter:192,field:true,radialCorrection:five,seed:v.field,angularSpectral:spectral});
 const T=p.material,field=T.relative_height,jets=roots.produce({nt:N,r,field,base:T.base},port,right,lattice,M);
 const seven=corrections(r,7,jumps);for(let i=0;i<r.length;i++)for(const [c,d] of seven[i])for(let k=0;k<2;k++)for(let j=0;j<=M;j++)jets[i][k+1][j]+=d[k]*c.coeff[j];
 delete p.material;return {right,port,field,jets,physical:p,rat:v.rat,base:T.base,jumps:jumps.map(o=>[o.center,o.coeff[0]])};
}
function apply(w,raw,geo,ctrl,signed){
 const id=common.ids,changed=install(raw,ctrl,signed);
 if(hash(JSON.stringify(canonical(changed))+"\n")!==id.canonical||w.canonical!==id.canonical||w.control!==id.ctrl||w.raw!==id.raw||w.geometry!==id.geo)throw Error("Original common-32 material");
 if(hash(words(w.inner.flat()))!==id.inner||hash(words([...w.outer.height,...w.outer.radial]))!==id.outer)throw Error("Original two physical ports");
 const factor=(w.radial.length-1)/313;
 if(JSON.stringify(w.radial)!==JSON.stringify(common.nested(factor))||w.jets[0][0].length!==97||w.field.length!==256*w.radial.length)throw Error("Original complete grid");
 const root={raw:rawKernel,dirichlet,produce},v={rat:w.radial,jets:w.jets,field:w.field,right:w.outer,port:w.inner,base:w.base};
 const first=corrected(v,raw,geo,changed,w.inner,w.outer,root,false);
 const second=corrected(first,raw,geo,changed,w.inner,w.outer,root,true);
 return {...w,field:second.field,jets:second.jets,physical:second.physical,base:second.base,
   transmission:{input_field:hash(words(w.field)),input_jets:hash(words(w.jets.flat(2))),
    first_original_residual:first.physical.original_residual,first_field:hash(words(first.field)),
    first_jets:hash(words(first.jets.flat(2))),second_original_residual:second.physical.original_residual,
    angular_half_period_nodes:256,maximum_angular_frequency:192}};
}
module.exports={apply,windowJumps,corrections};
if(require.main===module){
 const [base,geometry,control,signed,witness,out]=process.argv.slice(2);
 const read=(p,id)=>{const b=fs.readFileSync(p);if(id&&hash(b)!==id)throw Error("Input SHA "+p);return JSON.parse(b);};
 const ids=common.ids,z=apply(read(witness),read(base,ids.raw),read(geometry,ids.geo),read(control,ids.ctrl),read(signed,ids.signed));
 fs.writeFileSync(out,JSON.stringify(z)+"\n");
}
