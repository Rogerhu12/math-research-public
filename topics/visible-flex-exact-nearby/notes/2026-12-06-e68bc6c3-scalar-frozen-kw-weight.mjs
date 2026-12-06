/* Numerical low-derivative KW border on a frozen scalar and a finite harmonic
 * coordinate. R483 defines the actual moving harmonic coordinate and proves
 * lambda=0 for the squared pairing border. Numerical quadrature, finite H,
 * and polar balance approximation below still require a posteriori bounds.
 * The harmonic trial is smoothed by the exact compact (1-z^2)^8 kernel.
 * Its radial smoothness is C9; it is not declared C-infinity. */
export function makeScalarKWWeight(K,trial,data,harmonic,opt={}){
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
  const v=new Float64Array(e),d=new Float64Array(e);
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
   for(let j=0;j<e;j++){v[j]+=jumps[i][j]*cv;d[j]+=jumps[i][j]*cd;}
  }
  const output={v,d};coefficientCache.set(t,output);return output;
 }
 function evaluate(t,theta){
  const {v,d}=coefficients(t);let h=0,ht=0,ha=0;
  for(let j=0;j<e;j++){const a=3*j*theta;h+=v[j]*Math.cos(a);ht+=d[j]*Math.cos(a);ha-=3*j*v[j]*Math.sin(a);}
  return {h,ht,ha};
 }
 function bump(x){if(x<=0)return [0,0];if(x>=1)return [1,0];const a=Math.exp(-1/x),b=Math.exp(-1/(1-x)),c=a/(a+b);return [c,c*(1-c)*(1/(x*x)+1/((1-x)*(1-x)))];}
 function cutoff(t){const a=bump((t-.25)/.25),b=bump((L-.25-t)/.25);return {chi:a[0]*b[0],der:4*(a[1]*b[0]-a[0]*b[1])};}
 const R=K.mesh(data.gamma,data.c).R,cells=[];let area=0,minHt=Infinity,maxHa=0;
 for(let i=0;i<N;i++){
  const t=(time[i]+time[i+1])/2,ell=time[i+1]-time[i],row=R[i];
  for(let l=0;l<angles;l++){
   const theta=(l+.5)*pi/(3*angles),f=trial.at(i,.5,theta),h=evaluate(t,theta),s=f.W/(2*f.v),rr=Math.sqrt(s),w2=row.w*row.w,ss=w2*rr/(2*f.v),
    a=(1-f.va*f.va/(2*f.v*w2))/rr,b=f.vt*f.va/(2*f.v*w2*rr),c=(1-f.vt*f.vt/(2*f.v*w2))/rr,
    E=a*h.ht*h.ht+2*b*h.ht*h.ha+c*h.ha*h.ha,xt=(a*h.ht+b*h.ha)/E;
   cells.push({t,h:h.h,xt,weight:ss*ell/angles});area+=ss*ell/angles;
   minHt=Math.min(minHt,h.ht);maxHa=Math.max(maxHa,Math.abs(h.ha));
  }
 }
 function polarArea(north){
  const i=north?N-1:0,t=north?1:0,r=R[i].at(t);let avg=0;
  for(let l=0;l<angles;l++){
   const f=trial.at(i,t,(l+.5)*pi/(3*angles)),R0=2*f.v,D0=R0*r.w*r.w-f.va*f.va,T0=D0-f.vt*f.vt;
   avg+=r.w*Math.sqrt(R0)*(f.vt*(r.w*r.w-f.vaa)/D0-r.u)/Math.sqrt(T0)/angles;
  }
  return north?1-avg:1+avg;
 }
 const caps=[polarArea(false),polarArea(true)];let lo=0,hi=L;
 for(let k=0;k<60;k++){const mid=(lo+hi)/2;let f=caps[1]-caps[0];for(const x of cells)f+=Math.tanh(x.h-mid)*x.weight;if(f>0)lo=mid;else hi=mid;}
 const center=(lo+hi)/2;let A=0,annularBalance=0;
 for(const x of cells){const cc=cutoff(x.t),z=Math.tanh(x.h-center);A+=2*(z*cc.der*x.xt+cc.chi*(1-z*z))*x.weight;annularBalance+=z*x.weight;}
 A*=2*pi;const reference=16*pi/3;
 function weight(t,theta){const h=evaluate(t,theta).h,chi=cutoff(t).chi;return -2*(A/reference)*chi*Math.tanh(h-center);}
 return {weight,evaluate,coefficients,cutoff,center,A,reference,minHt,maxHa,annularBalance,capsOverTwoPi:caps,
 areaOverTwoPi:area+caps[0]+caps[1],degree:harmonic.degree,smoothing:sigma,
 status:'finite H, midpoint annular quadrature, cap tanh balance replaced by polar limits'};
}
