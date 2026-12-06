/* Numerical low-derivative KW border on a frozen scalar and a finite harmonic
 * coordinate. R483 defines the actual moving harmonic coordinate and proves
 * lambda=0 for the squared pairing border. Numerical quadrature, finite H,
 * and polar balance approximation below still require a posteriori bounds.
 * The harmonic trial is smoothed by the exact compact (1-z^2)^8 kernel.
 * Its radial smoothness is C9; it is not declared C-infinity. */
export function makeScalarKWTimeJets(harmonic,normalization,opt={}){
 const e=harmonic.degree+1,time=harmonic.time,H=harmonic.H,N=time.length-1,
 sigma=opt.smoothing??.002,angles=opt.angles??161,L=time[N],pi=Math.PI;
 const slopes=Array.from({length:N},(_,i)=>Float64Array.from({length:e},(_,j)=>(H[i+1][j]-H[i][j])/(time[i+1]-time[i])));
 const jumps=Array.from({length:N+1},(_,i)=>Float64Array.from({length:e},(_,j)=>
 (i===N?(j?0:1):slopes[i][j])-(i===0?(j?0:1):slopes[i-1][j])));
 const bin=[1,8,28,56,70,56,28,8,1],normal=109395/65536;
 const coefficientCache=new Map();
 function coefficients(t){
  if(coefficientCache.has(t))return coefficientCache.get(t);
  let k=0;if(t<=0)k=-1;else if(t>=L)k=N;else{let a=0,b=N;while(b-a>1){const m=(a+b)>>1;if(t>=time[m])a=m;else b=m;}k=a;}
  const v=new Float64Array(e),d=new Float64Array(e),dd=new Float64Array(e);
  for(let j=0;j<e;j++){
   if(k<0){v[j]=H[0][j]+(j?0:t);d[j]=j?0:1;}
   else if(k===N){v[j]=H[N][j]+(j?0:t-L);d[j]=j?0:1;}
   else{v[j]=H[k][j]+(t-time[k])*slopes[k][j];d[j]=slopes[k][j];}
  }
  let a=0,b=N;while(a<b){const m=(a+b)>>1;if(time[m]<t-sigma)a=m+1;else b=m;}
  for(let i=a;i<=N&&time[i]<t+sigma;i++){
   const x=t-time[i],z=x/sigma;if(Math.abs(z)>=1)continue;
   let sum=0,zp=z;for(let q=0;q<=8;q++){sum+=(q%2?-1:1)*bin[q]*zp/(2*q+1);zp*=z*z;}
   const C=.5+normal*sum,S=x*C+sigma*normal*(1-z*z)**9/18,
    cv=S-Math.max(x,0),cd=C-(x>=0?1:0);
   for(let j=0;j<e;j++){v[j]+=jumps[i][j]*cv;d[j]+=jumps[i][j]*cd;dd[j]+=jumps[i][j]*normal*(1-z*z)**8/sigma;}
  }
  const output={v,d,dd};coefficientCache.set(t,output);return output;
 }
 function evaluate(t,theta){
  const {v,d,dd}=coefficients(t);let h=0,ht=0,htt=0,ha=0;
  for(let j=0;j<e;j++){const a=3*j*theta;h+=v[j]*Math.cos(a);ht+=d[j]*Math.cos(a);htt+=dd[j]*Math.cos(a);ha-=3*j*v[j]*Math.sin(a);}
  return {h,ht,htt,ha};
 }
 function bump(x){if(x<=0)return [0,0,0];if(x>=1)return [1,0,0];const a=Math.exp(-1/x),b=Math.exp(-1/(1-x)),c=a/(a+b),d=1/(x*x)+1/((1-x)*(1-x)),dd=-2/(x*x*x)+2/((1-x)*(1-x)*(1-x));return[c,c*(1-c)*d,c*(1-c)*((1-2*c)*d*d+dd)];}
 function cutoff(t){const a=bump((t-.25)/.25),b=bump((L-.25-t)/.25);return {chi:a[0]*b[0],der:4*(a[1]*b[0]-a[0]*b[1]),der2:16*(a[2]*b[0]-2*a[1]*b[1]+a[0]*b[2])};}
 const {center,A,reference}=normalization,fac=-2*A/reference;
 function timeJets(t,theta){const h=evaluate(t,theta),cc=cutoff(t),z=Math.tanh(h.h-center),dz=(1-z*z)*h.ht,ddz=(1-z*z)*(h.htt-2*z*h.ht*h.ht);return[fac*cc.chi*z,fac*(cc.der*z+cc.chi*dz),fac*(cc.der2*z+2*cc.der*dz+cc.chi*ddz)];}
 return {timeJets,weight:(t,theta)=>timeJets(t,theta)[0],evaluate,coefficients,cutoff,...normalization};
}
