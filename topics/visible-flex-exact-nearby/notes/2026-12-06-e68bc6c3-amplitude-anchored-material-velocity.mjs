/** Finite real Fourier design in the right-anchored power basis x=(s-hi)/(hi-lo).
 * All proposed velocity coefficients are rounded to explicit dyadics. The
 * independent polynomial residual and continuity proof never differentiates an FFT.
 */
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {ONE,as}=pairedFieldPrimitives(),den=Number(ONE),mid=x=>Number(x[0]+x[1])/(2*den);
const tables=new Map();
function fftPlan(n){if(tables.has(n))return tables.get(n);const rev=new Int32Array(n),co=new Float64Array(n),si=new Float64Array(n);
 for(let i=0;i<n;i++){co[i]=Math.cos(2*Math.PI*i/n);si[i]=Math.sin(2*Math.PI*i/n);if(i)rev[i]=(rev[i>>1]>>1)+(i%2)*n/2;}
 function fft(r,a,inv){for(let i=0;i<n;i++)if(rev[i]>i){const j=rev[i];[r[i],r[j]]=[r[j],r[i]];[a[i],a[j]]=[a[j],a[i]];}
  for(let m=2;m<=n;m*=2){const h=m>>1,step=n/m;for(let base=0;base<n;base+=m)for(let j=0;j<h;j++){
   const i=base+j,k=i+h,c=co[j*step],s=(inv?1:-1)*si[j*step],u=c*r[k]-s*a[k],v=s*r[k]+c*a[k];r[k]=r[i]-u;a[k]=a[i]-v;r[i]+=u;a[i]+=v;}}}
 const obj={values(c,d){const r=new Float64Array(n),a=new Float64Array(n);r[0]=d?0:c[0];
  for(let j=1;j<c.length/2;j++){const u=d?-j*c[2*j+1]:c[2*j],v=d?j*c[2*j]:c[2*j+1];r[j]=r[n-j]=u;a[j]=v;a[n-j]=-v;}fft(r,a,true);return r;},
 coefficients(f,K){const a=new Float64Array(n);fft(f,a,false);const c=new Float64Array(2*(K+1));for(let j=0;j<=K;j++){c[2*j]=f[j]/n;c[2*j+1]=j?a[j]/n:0;}return c;}};
 tables.set(n,obj);return obj;}
function choose(n,k){let b=1;for(let j=1;j<=k;j++)b=b*(n-j+1)/j;return b;}
export function anchoredVelocityDesign(T,incoming,width,B,{modes=192,degree=9,source=null}={}){
 const K=modes,kb=B.K,n=2**Math.ceil(Math.log2(2*Math.max(K+kb,source?.K??0)+2)),fft=fftPlan(n),h=Number(width)/den,
  u=[],f=[];
 function expand(P){const db=P.re.length-1,kb=P.K,b=[];
  for(let k=0;k<=Math.min(db,degree);k++){const z=new Float64Array(2*(kb+1));for(let j=0;j<=kb;j++)for(let r=k;r<=db;r++){
   const m=2**k*choose(r,k);z[2*j]+=m*Number(P.re[r][kb+j])/den;if(j)z[2*j+1]+=m*Number(P.im[r][kb+j])/den;}
   b[k]=fft.values(z,0);}return b;}
 const b=expand(B),g=source?expand(source):b;
 u[0]=fft.values(Float64Array.from(incoming,mid),1);
 for(let k=0;k<=degree;k++){const y=new Float64Array(n);if(g[k])for(let i=0;i<n;i++)y[i]=-g[k][i];
  for(let l=0;l<=Math.min(k,b.length-1);l++){const d=u[k-l],g=b[l];for(let i=0;i<n;i++)y[i]-=g[i]*d[i];}
  f[k]=fft.coefficients(y,K);if(k<degree)u[k+1]=fft.values(Float64Array.from(f[k],v=>v*h/(k+1)),1);}
 const R=[],H=[];for(let j=0;j<=degree;j++){const r=Array(2*K+1).fill(0n),a=r.slice();for(let m=0;m<=K;m++){
   let re=0,im=0;for(let k=j;k<=degree;k++){const w=choose(k,j)*2**(-k)*((k-j)%2?-1:1);re+=w*f[k][2*m];if(m)im+=w*f[k][2*m+1];}
   const x=as(re),y=as(im);r[K-m]=r[K+m]=(x[0]+x[1])>>1n;a[K+m]=(y[0]+y[1])>>1n;a[K-m]=-a[K+m];}
  R.push(r);H.push(a);}
 return T.model(R,H);
}
