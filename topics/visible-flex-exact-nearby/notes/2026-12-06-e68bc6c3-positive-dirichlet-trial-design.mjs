/* Floating design for the h=-1e-5 cos20 trial. Its dyadic interpolation coefficients are independently verified by the residual observer. */
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
const source=readFileSync(new URL("./2026-12-06-e68bc6c3-amplitude-fourmode-physical-port-full-response.mjs",import.meta.url),"utf8");
const gitDigest=createHash("sha1").update("blob "+Buffer.byteLength(source)+"\0").update(source).digest("hex");
if(gitDigest!=="2916c0ff24b5e64d5ec704c6071892751f79a2ca") throw Error("positive-port generator digest");
const part=source.slice(source.indexOf("function refCore("),source.indexOf("function carry("))
 .replace("return {d:Array.from(d),dl:Array.from(dl),err,it}","return {d:Array.from(d),nr,n,dx,H:H.map(x=>Array.from(x)),Y,err,it}");
const {refCore,fact}=new Function(part+"return {refCore,fact};")();
function radJet(seed,r,j){
 const n=seed.nr,dx=seed.dx,pos=Math.log(r)/dx+n-1,k=8,off=Math.max(0,Math.min(n-k,Math.floor(pos)-3)),t=pos-off;
 let y=Array.from({length:k},(_,i)=>seed.H[off+i][j]),a=[y[0]],fac=1;
 for(let d=1;d<k;d++){for(let i=0;i<k-d;i++)y[i]=y[i+1]-y[i];fac*=d;a.push(y[0]/fac)}
 let v=0,vp=0,vpp=0;
 for(let i=k-1;i>=0;i--){vpp=vpp*(t-i)+2*vp;vp=vp*(t-i)+v;v=v*(t-i)+a[i]}
 return [v,vp/(dx*r),(vpp/(dx*dx)-vp/dx)/(r*r)];
}
function makeNodes(coarse,fine,N){
 const start=N/4,end=N,m=fine.n+1,vals=[],c0=(4*radJet(fine,.25,0)[0]-radJet(coarse,.25,0)[0])/3;
 for(let i=start;i<=end;i++){
  const r=i/N,x=Math.max(0,Math.min(1,(r-.25)/.125)),q=x*x*x*(10-15*x+6*x*x),qp=30*x*x*(1-x)*(1-x)/.125,qpp=60*x*(1-x)*(1-2*x)/(.125*.125),row=[];
  for(let j=0;j<m;j++){let a=radJet(fine,r,j),b=radJet(coarse,r,j),[v,d,dd]=a.map((u,k)=>(4*u-b[k])/3),base=j?0:c0;
   let z=[base+q*(v-base),qp*(v-base)+q*d,qpp*(v-base)+2*qp*d+q*dd];
   if(i===end)z[0]=j===5?-1e-5:0;
   row.push(z);
  }vals.push(row)
 }
 return {N,start,m,c0,vals};
}
function pack(nodes){const {N,start,m,vals}=nodes,pol=[],h=1/N;
 for(let i=0;i+1<vals.length;i++){let row=[];
  for(let j=0;j<m;j++){let [u,d,q]=vals[i][j],[v,f,s]=vals[i+1][j],b=[u,u+h*d/5,u+2*h*d/5+h*h*q/20,v-2*h*f/5+h*h*s/20,v-h*f/5,v],bs=[b];
  for(let k=5;k>0;k--){b=b.slice(1).map((z,p)=>(z-b[p])*k/h);bs.push(b)}row.push(bs)}pol.push(row)
 }return pol;
}
function val(b,t){b=b.slice();for(let i=b.length-1;i>0;i--)for(let j=0;j<i;j++)b[j]=b[j]*(1-t)+b[j+1]*t;return b[0]}
function fastCore(r,seed){const x=Math.log(r),i=Math.min(seed.nr-2,Math.max(0,Math.floor(x/seed.dx+seed.nr-1))),x0=(i-seed.nr+1)*seed.dx,dt=x-x0,y=seed.Y[i],a=refCore(x0,y),b=refCore(x0+dt/2,y.map((v,k)=>v+dt*a[k]/2)),c=refCore(x0+dt/2,y.map((v,k)=>v+dt*b[k]/2)),d=refCore(x0+dt,y.map((v,k)=>v+dt*c[k]));return y.map((v,k)=>v+dt*(a[k]+2*b[k]+2*c[k]+d[k])/6)}
function core(r,y){
 const [p,v,H,E]=y,x=Math.log(r),dy=refCore(x,y),f=r**4*p,zr=r*H,br=f*(4+v)/r,gam=dy[3]/(2*r*E),K=gam/(r*E),g=Math.sqrt(E),l0=(H+dy[2]-gam*zr)/E,l1=(f/r**2*((3+v)*(4+v)+dy[1])-gam*br)/E,c0=zr/(r*E),c1=br/(r*E)-16*f/r**2,m1=-4*(br-f/r)/(r*g),u0=zr/g,u1=br/g,t1=-4*f/r;return {l0,l1,c0,c1,m1,u0,u1,t1,E,g,gam,K};
}
function fastModes(r,fs,b){
 const {l0,l1,c0,c1,m1,u0,u1,t1,E,g,gam,K}=b,m=fs.length,I=Array(2*m+1).fill(0),L=[],T=[],M=[],U=[],V=[];
 for(let j=0;j<m;j++){let [v,d,e]=fs[j],k=4*j;L.push((e-gam*d)/E);T.push(d/(r*E)-k*k*v/(r*r));M.push(-k*(d-v/r)/(r*g));U.push(d/g);V.push(-k*v/r)}
 for(let j=0;j<m;j++){
  I[j]+=c0*L[j]+l0*T[j]+2*K*u0*U[j];
  let c=(c1*L[j]+l1*T[j]+2*K*u1*U[j])/2,s=(-2*m1*M[j]+2*K*t1*V[j])/2;
  I[Math.abs(j-1)]+=c+s;I[j+1]+=c-s;
  for(let k=0;k<m;k++){
   c=(L[j]*T[k]+K*U[j]*U[k])/2;s=(-M[j]*M[k]+K*V[j]*V[k])/2;
   I[Math.abs(j-k)]+=c+s;I[j+k]+=c-s;
  }
 }return I;
}
function diagnostic(coarse,fine,N){let n=makeNodes(coarse,fine,N),p=pack(n),res=0,worst=0,dist=0,sl=[];
 for(let i=0;i<p.length;i++){let mx=0,minc=1e4;for(let t of [0,.25,.5,.75,1]){const r=(i+n.start+t)/N,z=core(r,fastCore(r,fine)),f=p[i].map(x=>x.slice(0,3).map(bs=>val(bs,t))),row=fastModes(r,f,z),nr=row.reduce((s,w)=>s+Math.abs(w),0);mx=Math.max(mx,nr);minc=Math.min(minc,z.c0-Math.abs(z.c1));if(nr>res){res=nr;worst=r}}
  let r=(i+n.start+.5)/N;dist+=mx/minc/N*Math.sqrt(fastCore(r,fine)[3]);if(!(i%8)||i===p.length-1)sl.push([r,mx,minc]);
 }return {res,worst,dist,sl,rim:n.vals.at(-1).map(a=>a[1])};
}
export function designedNodes(){const n=15, b=Array(n+1).fill(0);b[5]=-1e-5;return makeNodes(fact(n,751)(b),fact(n,1501)(b),128)}
