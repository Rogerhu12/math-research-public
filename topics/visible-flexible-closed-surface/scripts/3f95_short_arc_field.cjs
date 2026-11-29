/* Actual C2 periodic finite donor. Its Gamma baseline is the closed curve
 * with the two exact R317 moments. Stored binary harmonics describe only
 * the displacement, radial velocity and radial acceleration relative to
 * Gamma+s ez. Every off-grid jet below is differentiated from that field.
 */
"use strict";
const hermite=[
 [1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],
 [0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]
];
const keys=[[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]];
function smooth(x,lo,hi){
 if(x<=lo)return [1,0,0];if(x>=hi)return [0,0,0];
 const d=hi-lo,t=(x-lo)/d;
 return [1-t**3*(10+t*(-15+6*t)),-30*t*t*(1-t)**2/d,-60*t*(1-t)*(1-2*t)/d**2]
}
function weights(t,d,n){
 const ret=[];
 for(let a=0;a<6;a++){let y=0;
   for(let j=5;j>=d;j--){let p=hermite[a][j];for(let k=0;k<d;k++)p*=j-k;y=y*t+p}
   ret.push(y*n**(a%3-d))
 }
 return ret
}
function geom(lib,src,n,offset){
 const data=new Float64Array(10*n),U=lib.U;
 for(let i=0;i<n;i++){
   let u=2*U*(i+offset)/n;if(u>U)u-=2*U;const a=Math.abs(u),dir=u<0?-1:1,
     cuts=[0,src.u0,src.u0+src.aw].filter(x=>x<a);
   cuts.push(a);
   const X=lib.A-lib.gridMoment(v=>Math.sin(src.alpha(v)),cuts)[0],
    Y=dir*lib.gridMoment(v=>Math.cos(src.alpha(v)),cuts)[0],
    theta=dir*src.alpha(a),c=Math.cos(u),si=Math.sin(u),mask=smooth(a,.877,.883);
   data.set([X*c+Y*si,-X*si+Y*c,Math.cos(theta-u),Math.sin(theta-u),
     src.kappa(a),mask[0],dir*mask[1],mask[2],u,theta],10*i)
 }
 return data
}
function saveHarmonics(z,n,M){
 const h=new Float64Array(9*(M+1));
 if(z.s===0)return h;
 for(let a=0;a<3;a++)for(let j=0;j<3;j++){
  let [x,y]=z.coeff[a][j];
  for(let k=0;k<=M;k++){
    const trig=j===1?(k?-y[k]:0):x[k],factor=k?2/n:1/n;
    h[(a*3+j)*(M+1)+k]=trig*factor
  }
 }
 return h
}
function fourierRows(lib,h,n,M,offset){
 const rows=Array.from({length:9},()=>new Float64Array(3*n));
 for(let a=0;a<3;a++){
  const vals=Array.from({length:3},()=>Array.from({length:3},()=>null));
  for(let j=0;j<3;j++)for(let b=0;b<3;b++){
    let x=new Float64Array(n),y=new Float64Array(n);
    for(let k=0;k<=M;k++){
      const c=h[(3*a+j)*(M+1)+k],m=3*k,phase=2*Math.PI*k*offset/n+(b-(j===1?1:0))*Math.PI/2;
      const fac=c*(b?m**b:1)*n/(k?2:1);
      x[k]=fac*Math.cos(phase);y[k]=fac*Math.sin(phase);
      if(k){x[n-k]=x[k];y[n-k]=-y[k]}
    }
    lib.fft(x,y,true);vals[j][b]=x
  }
  for(let i=0;i<n;i++){
    const v=vals,b=3*i,f0=rows[a*3],f1=rows[a*3+1],f2=rows[a*3+2];
    f0[b]=v[0][0][i];f0[b+1]=v[1][0][i];f0[b+2]=v[2][0][i];
    f1[b]=v[0][1][i]-v[1][0][i];f1[b+1]=v[1][1][i]+v[0][0][i];f1[b+2]=v[2][1][i];
    f2[b]=v[0][2][i]-2*v[1][1][i]-v[0][0][i];
    f2[b+1]=v[1][2][i]+2*v[0][1][i]-v[1][0][i];f2[b+2]=v[2][2][i]
  }
 }
 return rows
}
function radialCircle(lib,src,s){
 const [f,ap,m2]=src.profile(s),p=f*ap,pp=f*m2,k=lib.k;
 function speed(t){const q=src.profile(t);return Math.sqrt(1-(q[0]*q[1]/k)**2)}
 const cuts=[0,.4,.4+src.h].filter(x=>x<s);cuts.push(s);
 const Z=lib.gridMoment(speed,cuts)[0],zp=speed(s),zpp=-p*pp/(k*k*zp);
 return [f,p,pp,Z,zp,zpp]
}
function diagnostic(lib,src,dom,left,right,s0,s1,fractions,receipt){
 const n=dom.length/10,k=lib.k,L=s1-s0,jets=new Float64Array(18),circle=jets.slice(),raw=jets.slice();
 for(let frac of fractions){
   const s=s0+frac*L,g=src.profile(s),f=g[0],f2=f*f,R=radialCircle(lib,src,s),
     cutoff=smooth(s,.4,.406),w=[0,1,2].map(a=>weights(frac,a,L));
   for(let i=0;i<n;i++){
    const q=10*i,itr=3*i,X=dom[q],Y=dom[q+1],c=dom[q+2],si=dom[q+3],kk=dom[q+4];
    const mu=dom[q+5],mup=dom[q+6],mupp=dom[q+7];
    for(let j=0;j<6;j++){
     const [a,b]=keys[j],rad=w[a],idx=3*j;
     for(let d=0;d<3;d++){
       const Q=itr+d; let v=0;for(let r=0;r<3;r++)v+=rad[r]*left[3*r+b][Q]+rad[3+r]*right[3*r+b][Q];
       jets[idx+d]=v
     }
    }
    jets[0]+=X;jets[1]+=Y;jets[2]+=s;jets[5]+=1;
    jets[6]-=si;jets[7]+=c;jets[15]-=kk*c;jets[16]-=kk*si;
    if(mu&&cutoff[0]){
      circle.set([X+(f-1)*c/k,Y+(f-1)*si/k,R[3], R[1]*c/k,R[1]*si/k,R[4],
        -f*si,f*c,0, R[2]*c/k,R[2]*si/k,R[5],-R[1]*si,R[1]*c,0,-k*f*c,-k*f*si,0]);
      for(let j=0;j<18;j++)raw[j]=circle[j]-jets[j];
      const C=mu*cutoff[0],Cs=mu*cutoff[1],Cu=mup*cutoff[0],
       Css=mu*cutoff[2],Csu=mup*cutoff[1],Cuu=mupp*cutoff[0];
      for(let d=0;d<3;d++){
       jets[d]+=C*raw[d];jets[3+d]+=C*raw[3+d]+Cs*raw[d];jets[6+d]+=C*raw[6+d]+Cu*raw[d];
       jets[9+d]+=C*raw[9+d]+2*Cs*raw[3+d]+Css*raw[d];
       jets[12+d]+=C*raw[12+d]+Cs*raw[6+d]+Cu*raw[3+d]+Csu*raw[d];
       jets[15+d]+=C*raw[15+d]+2*Cu*raw[6+d]+Cuu*raw[d]
      }
    }
    const J=jets,vs=J[3],vt=J[4],vz=J[5],us=J[6],ut=J[7],uz=J[8],
       E=vs*vs+vt*vt+vz*vz,F=vs*us+vt*ut+vz*uz,G=us*us+ut*ut+uz*uz,
       errE=E-1,errG=G/f2-1,op=Math.abs(errE+errG)/2+Math.hypot((errE-errG)/2,F/f),
       nx=uz*vt-ut*vz,ny=us*vz-uz*vs,nz=ut*vs-us*vt,
       ar=Math.hypot(nx,ny,nz),den=ar*ar;
    const l=(nx*J[9]+ny*J[10]+nz*J[11])/ar,m=(nx*J[12]+ny*J[13]+nz*J[14])/ar,
       nn=(nx*J[15]+ny*J[16]+nz*J[17])/ar,mean=(G*l-2*F*m+E*nn)/(2*den),
       K=Math.abs(mean)+Math.sqrt(Math.max(0,mean**2-(l*nn-m*m)/den));
    const zz=J[2],tz=Math.max(Math.abs(zz)-.78,0),zzW=Math.sign(zz)*(Math.min(tz,.02)**2/.04+Math.max(tz-.02,0)),
     W=-(J[0]*nx+J[1]*ny+zzW*nz)/ar,pnorm=Math.hypot(J[0],J[1],zz),mixed=Math.hypot(2.194+Math.hypot(J[0],J[1]),.233+Math.abs(zz));
    if(op>receipt.gram){receipt.gram=op;receipt.peak=[s,dom[q+8],frac]}
    receipt.E=Math.max(receipt.E,Math.abs(errE));receipt.F=Math.max(receipt.F,Math.abs(F/f));
    receipt.G=Math.max(receipt.G,Math.abs(errG));receipt.kappa=Math.max(receipt.kappa,K);
    receipt.W=Math.min(receipt.W,W);receipt.area=Math.min(receipt.area,ar);
    receipt.norm=Math.max(receipt.norm,pnorm);receipt.mixed=Math.max(receipt.mixed,mixed);
    if(!Number.isFinite(op+K+W))throw Error("nonfinite geometry");
   }
 }
}
function solve(lib,N,M,per,offset=.417,save){
 const n=N/3,src=lib.source("arc"),domain=geom(lib,src,n,offset),
  obs={gram:0,E:0,F:0,G:0,kappa:0,W:Infinity,area:Infinity,norm:0,mixed:0};
 let last=null,s0=0,nodes=0;
 if(M>=n/2)throw Error("Keep strictly below angular Nyquist");
 const nodal=lib.run("arc",N,M,per,z=>{
   const h=saveHarmonics(z,n,M);if(save)save(z.s,h);
   const current=fourierRows(lib,h,n,M,offset);
   if(last)diagnostic(lib,src,domain,last,current,s0,z.s,[.019,.239,.501,.817,1],obs);
   last=current;s0=z.s;nodes++
 });
 return {N,M,per,offset,nodes,observed:obs,nodal_unmasked_gram:nodal.gram,
   physical_start:src.u0,ramp:src.aw,amplitude:src.ap,axis:lib.A,
   fixed_shape:"gamma+s ez plus clamped radial quintic jet interpolation of D3 cylindrical P,V,A; exact local circular gate [.877,.883] x [.4,.406]",
   source:"R317 two moments at displayed seed and complete rigid opening; sampled full-domain diagnostic"}
}

if(typeof module!=="undefined")module.exports={solve,diagnostic,saveHarmonics,fourierRows,geom,radialCircle};
if(typeof require!=="undefined"&&require.main===module){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),lib=require("./3f95_short_arc_donor.cjs");
 const [n="3072",m="500",per="96",out]=process.argv.slice(2);
 const N=Number(n),M=Number(m),P=Number(per),times=[];
 let fd,hash,bufpath,manifestPath,count=0;
 if(out){
   fs.mkdirSync(out,{recursive:true});
   bufpath=path.join(out,"cartesian-harmonics.f64");manifestPath=path.join(out,"manifest.json");
   if(fs.existsSync(manifestPath))throw Error("Choose a fresh output directory");
   if(require("node:os").endianness()!=="LE")throw Error("Use a little-endian host for raw float64");
   fd=fs.openSync(bufpath,"wx");hash=crypto.createHash("sha256")
 }
 const report=solve(lib,N,M,P,.417,(s,a)=>{
   times.push(s);
   if(fd!==undefined){const row=Buffer.from(a.buffer,a.byteOffset,a.byteLength);
    fs.writeFileSync(fd,row);hash.update(row);count+=row.length}
 });
 function filehash(p){return crypto.createHash("sha256").update(fs.readFileSync(p)).digest("hex")}
 if(fd!==undefined){
   fs.closeSync(fd);const digest=hash.digest("hex");
   const config={version:"arc-material-R317-finite-donor-v1",source_file_sha:filehash(require.resolve("./3f95_short_arc_donor.cjs")),
    observer_file_sha:filehash(__filename),mathematical_axis:"R317 exact central moment; numerical midpoint in A",
    Fourier:"binary64 physical radial displacement, velocity, acceleration; rotating cylindrical cos/sin/cos modes 3j",
    order:"radial knot, radial jet [0,1,2], cylindrical axis [r,t,z], nonnegative angular frequency index",
    payload_file:path.basename(bufpath),payload_sha256:digest,bytes:count,shape:[times.length,3,3,M+1],
    s:times,mask:{angular:[.877,.883],radial:[.4,.406]},...report};
   fs.writeFileSync(manifestPath,JSON.stringify(config)+"\n",{flag:"wx"});
   report.saved={manifest_sha256:filehash(manifestPath),payload_sha256:digest,bytes:count,manifest:manifestPath}
 }
 console.log(JSON.stringify(report))
}
