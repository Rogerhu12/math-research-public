/* Independent finite material-interpolation oracle; no actual seam is certified. */
"use strict";
function run(){
 const {materialInterpolator}=require("./registered_shoulder_cone_preview.cjs");
 function dft(re,im,back=false){const n=re.length,a=Array.from(re),b=Array.from(im);
  for(let k=0;k<n;k++){let x=0,y=0;for(let j=0;j<n;j++){const u=(back?2:-2)*Math.PI*j*k/n,c=Math.cos(u),s=Math.sin(u);x+=a[j]*c-b[j]*s;y+=a[j]*s+b[j]*c;}re[k]=x/(back?n:1);im[k]=y/(back?n:1);}}
 const exact=u=>[[Math.cos(u),Math.sin(u),.3*Math.cos(2*u)],[.2*Math.cos(u),.2*Math.sin(u),1],[-Math.sin(u),Math.cos(u),-.6*Math.sin(2*u)],[0,0,0],[-.2*Math.sin(u),.2*Math.cos(u),0],[-Math.cos(u),-Math.sin(u),-1.2*Math.cos(2*u)]];
 const N=128,u=Array.from({length:N},(_,j)=>{const t=2*Math.PI*j/N;return t+.02*Math.sin(2*t);}),edge={u,final:u.map(exact)},model=materialInterpolator(edge,dft);
 let peak=0,assertions=0;for(let j=0;j<257;j++){const v=-Math.PI+4*Math.PI*j/256+.00031,observed=model.at(v),target=exact(v);for(let a=0;a<6;a++)for(let b=0;b<3;b++){const e=Math.abs(observed[a][b]-target[a][b]);peak=Math.max(peak,e);if(e>5e-12)throw Error("Independent physical-coordinate oracle differs");assertions++;}}
 return {assertions,maximum_error:peak,maximum_inverse_residual:model.maximumResidual(),oracle:"Analytic surface X(s,u)=((1+.2s)cos u,(1+.2s)sin u,s+.3cos 2u), sampled in nonuniform u=theta+.02sin(2theta), all six independent s/u jets; a separate direct DFT is used.",scope:"Finite interpolation check only. No bf5e field, actual width, or continuous bridge certificate is evaluated."};
}
module.exports={run};if(require.main===module){const fs=require("node:fs"),p=process.argv[2],r=run();if(p)fs.writeFileSync(p,JSON.stringify(r)+"\n");console.log(JSON.stringify(r));}
