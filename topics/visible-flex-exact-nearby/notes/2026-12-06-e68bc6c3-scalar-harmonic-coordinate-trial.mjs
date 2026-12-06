/* Floating variational trial for the two-pole harmonic coordinate of
 * gbar=(g-dr^2)/r^2. This is a positive definite finite linear solve.
 * Both cutoff traces are constant; polar chart errors and continuous residuals
 * must be paid separately before using a frozen KW weight as a certificate. */
export function solveScalarHarmonicCoordinate(K,trial,data,opt={}){
 const degree=opt.degree??24,angles=opt.angles??161,e=degree+1,
 vec=n=>new Float64Array(n),mat=()=>Array.from({length:e},()=>vec(e)),
 R=K.mesh(data.gamma,data.c).R,N=R.length,
 C=Array.from({length:angles},(_,l)=>Float64Array.from({length:e},(_,j)=>Math.cos(3*j*(l+.5)*Math.PI/(3*angles)))),
 S=Array.from({length:angles},(_,l)=>Float64Array.from({length:e},(_,j)=>-3*j*Math.sin(3*j*(l+.5)*Math.PI/(3*angles))));
 const blocks=[],lengths=data.lengths,time=[0];let minS=1,minConductivity=1,area=0;
 for(let i=0;i<N;i++){
  const ell=lengths[i],w=R[i].w,A=mat(),B=mat(),D=mat();
  time.push(time.at(-1)+ell);
  for(let l=0;l<angles;l++){
   const f=trial.at(i,.5,(l+.5)*Math.PI/(3*angles)),s=f.W/(2*f.v),r2=2*f.v;
   if(!(s>0))throw Error('nonpositive radial projection metric');
   const rr=Math.sqrt(s),a=(1-f.va*f.va/(r2*w*w))/rr,b=f.vt*f.va/(r2*w*w*rr),d=(1-f.vt*f.vt/(r2*w*w))/rr;
   minS=Math.min(minS,s);minConductivity=Math.min(minConductivity,(a+d-Math.hypot(a-d,2*b))/2);
   area+=ell*w*w*rr/r2/angles;
   for(let j=0;j<e;j++)for(let k=0;k<e;k++){
    A[j][k]+=a*C[l][j]*C[l][k]/angles;B[j][k]+=b*C[l][j]*S[l][k]/angles;D[j][k]+=d*S[l][j]*S[l][k]/angles;
   }
  }
  const LL=mat(),LR=mat(),RR=mat();
  for(let j=0;j<e;j++)for(let k=0;k<e;k++){
   const a=A[j][k]/ell,d=ell*D[j][k]/4,b=(B[j][k]+B[k][j])/2,c=(B[k][j]-B[j][k])/2;
   LL[j][k]=a-b+d;RR[j][k]=a+b+d;LR[j][k]=-a+c+d;
  }
  blocks.push({LL,LR,RR});
 }
 function eliminate(D,Y){
  let pivot=Infinity;
  for(let j=0;j<e;j++){
   let p=j;for(let k=j+1;k<e;k++)if(Math.abs(D[k][j])>Math.abs(D[p][j]))p=k;
   if(!(Math.abs(D[p][j])>1e-14))throw Error('harmonic block singular');
   if(p!==j){[D[p],D[j]]=[D[j],D[p]];[Y[p],Y[j]]=[Y[j],Y[p]];}
   pivot=Math.min(pivot,Math.abs(D[j][j]));
   for(let k=j+1;k<e;k++){const a=D[k][j]/D[j][j];for(let h=j+1;h<e;h++)D[k][h]-=a*D[j][h];for(let h=0;h<Y[k].length;h++)Y[k][h]-=a*Y[j][h];}
  }
  for(let j=e-1;j>=0;j--){for(let k=j+1;k<e;k++)for(let h=0;h<Y[j].length;h++)Y[j][h]-=D[j][k]*Y[k][h];for(let h=0;h<Y[j].length;h++)Y[j][h]/=D[j][j];}
  return {Y,pivot};
 }
 const left=vec(e),right=vec(e);right[0]=time.at(-1);const forward=[];let minPivot=Infinity;
 for(let i=1;i<N;i++){
  const prev=blocks[i-1],next=blocks[i],D=mat(),Y=Array.from({length:e},()=>vec(e+1));
  for(let j=0;j<e;j++)for(let k=0;k<e;k++){
   D[j][k]=prev.RR[j][k]+next.LL[j][k];Y[j][k]=next.LR[j][k];
   if(i===1)Y[j][e]-=prev.LR[k][j]*left[k];
   if(i===N-1)Y[j][e]-=next.LR[j][k]*right[k];
  }
  if(i>1){const F=forward.at(-1);for(let j=0;j<e;j++)for(let k=0;k<e;k++){
   const a=prev.LR[k][j];for(let h=0;h<e;h++)D[j][h]-=a*F[k][h];Y[j][e]-=a*F[k][e];
  }}
  const got=eliminate(D,Y);minPivot=Math.min(minPivot,got.pivot);forward.push(got.Y);
 }
 const H=Array(N+1);H[0]=left;H[N]=right;
 for(let i=N-1;i>=1;i--){const F=forward[i-1],y=vec(e);for(let j=0;j<e;j++){y[j]=F[j][e];if(i<N-1)for(let k=0;k<e;k++)y[j]-=F[j][k]*H[i+1][k];}H[i]=y;}
 let flux=0;for(let k=0;k<e;k++)flux-=blocks[0].LL[0][k]*H[0][k]+blocks[0].LR[0][k]*H[1][k];
 if(!(flux>0))throw Error('incorrect harmonic orientation');
 for(const h of H)for(let j=0;j<e;j++)h[j]/=flux;
 let algebraicResidual=0;for(let i=1;i<N;i++)for(let j=0;j<e;j++){let r=0;for(let k=0;k<e;k++)r+=blocks[i-1].LR[k][j]*H[i-1][k]+(blocks[i-1].RR[j][k]+blocks[i].LL[j][k])*H[i][k]+blocks[i].LR[j][k]*H[i+1][k];algebraicResidual=Math.max(algebraicResidual,Math.abs(r));}
 let minTau=Infinity,maxTheta=0,positiveKWPrice=0;
 for(let i=0;i<N;i++)for(let l=0;l<angles;l++){let ht=0,ha=0;for(let j=0;j<e;j++){ht+=(H[i+1][j]-H[i][j])/lengths[i]*C[l][j];ha+=(H[i+1][j]+H[i][j])/2*S[l][j];}minTau=Math.min(minTau,ht);maxTheta=Math.max(maxTheta,Math.abs(ha));}
 return {schema:'finite-harmonic-coordinate-trial-v1',degree,angles,H:H.map(r=>Array.from(r)),time,flux,algebraicResidual,minPivot,minS,minConductivity,areaOverTwoPi:area,minTau,maxTheta};
}
