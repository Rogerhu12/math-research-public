/* Sixth-order two-point integration of the quintic Hermite acceleration q.
 * Both acceleration moments are retained. The Jacobian uses the full analytic
 * principal powers J,J^2,J^3 as a preconditioner; time/Hessian lower terms are
 * not claimed exact. Convergence and the continuous residual are checked
 * independently. No finite solve is an existence certificate. */
/* Optional boundaryParameter supplies a numerical metric-column preconditioner.
 * It can use the exact polar scale identity 2P-2DP[v]; its supplied DP may be
 * a paid preconditioner rather than the exact graph derivative.
 * Floating scalar BVP in a real Mobius angular basis. Both physical mean
 * rows and the axial center gauge are retained. The default polar rows and
 * localized lambda forcing are diagnostic approximations, not a global zero.
 * Supply options.boundary for a numerical evaluation of the R484 full chart.
 * Supply options.kwWeight(row,physicalTheta) for a frozen KW-compatible weight;
 * its actual compatibility and the whole infinite-dimensional solve remain
 * separate proof obligations. This executable is not an existence proof. */
export function makeScalarBVP(K,cfg,mode=3,degree=12,angles=4*degree+17,options={}) {
 const e=degree+1,d=2*e,vec=n=>new Float64Array(n),mat=(r,c)=>Array.from({length:r},()=>vec(c));
 const warp=options.warp===undefined?.43:options.warp,AA=(1+warp*warp)/(1-warp*warp),BB=2*warp/(1-warp*warp);
 const weights0=Float64Array.from({length:e},(_,j)=>(-warp)**j),C=[],CT=[],CTT=[],theta=[];
 function mean(Y){let x=0;for(let j=0;j<e;j++)x+=weights0[j]*Y[j];return x;}
 for(let l=0;l<angles;l++){
  const y=(l+.5)*Math.PI/angles,J=mode*(AA+BB*Math.cos(y)),JT=-mode*BB*Math.sin(y)*J;
  theta.push(Math.atan2((1-warp*warp)*Math.sin(y),(1+warp*warp)*Math.cos(y)+2*warp)/mode);
  C.push(Float64Array.from({length:e},(_,j)=>Math.cos(j*y)));
  CT.push(Float64Array.from({length:e},(_,j)=>-j*Math.sin(j*y)*J));
  CTT.push(Float64Array.from({length:e},(_,j)=>-j*j*Math.cos(j*y)*J*J-j*Math.sin(j*y)*JT));
 }
 const JC=Array.from({length:angles},(_,l)=>Float64Array.from({length:2*degree+1},(_,j)=>Math.cos(j*(l+.5)*Math.PI/angles)));
 const JS=Array.from({length:angles},(_,l)=>Float64Array.from({length:2*degree+1},(_,j)=>Math.sin(j*(l+.5)*Math.PI/angles)));
 const DY=Float64Array.from({length:angles},(_,l)=>mode*(AA+BB*Math.cos((l+.5)*Math.PI/angles)));
 const DDY=Float64Array.from({length:angles},(_,l)=>-mode*BB*Math.sin((l+.5)*Math.PI/angles)*DY[l]);
 function force(row){return row.k<0?row.w**2*row.u*Math.exp(-.03/(row.k*row.k)):0;}
 function fields(row,Y,jac=false,lambda=0){
  const {u,w,k}=row,w2=w*w,out=vec(d),J=jac?mat(d,d):null,
   coeff=jac?Array.from({length:5},()=>vec(2*degree+1)):null;
  for(let j=0;j<e;j++){out[j]=Y[e+j];if(jac)J[j][e+j]=1;}
  let minW=Infinity,maxD=-Infinity;
  for(let l=0;l<angles;l++){
   let v=0,p=0,va=0,vaa=0,pa=0;
   for(let j=0;j<e;j++){v+=Y[j]*C[l][j];p+=Y[e+j]*C[l][j];va+=Y[j]*CT[l][j];vaa+=Y[j]*CTT[l][j];pa+=Y[e+j]*CT[l][j];}
   const D=vaa+u*p-w2,A=pa-u*va,T=2*w2*v-p*p-va*va,eta=options.kwWeight?options.kwWeight(row,theta[l]):0,R=A*A+k*T-lambda*eta*T*T/(4*v*v);
   minW=Math.min(minW,T/w2);maxD=Math.max(maxD,D/w2);
   if(!(D<0&&T>0))throw Error('scalar type/center left admissible component');
   const q=u*p+w2+R/D;
   for(let j=0;j<e;j++)out[e+j]+=C[l][j]*(j?2:1)/angles*q;
   if(jac){
    const av=(2*k*w2-lambda*eta*(T*w2/(v*v)-T*T/(2*v*v*v)))/D,
     avx=(-2*A*u-2*k*va+lambda*eta*T*va/(v*v))/D,
     avxx=-R/(D*D),bp=u+(-2*k*p+lambda*eta*T*p/(v*v))/D-R*u/(D*D),
     bpx=2*A/D,f=[av,avx*DY[l]+avxx*DDY[l],avxx*DY[l]*DY[l],bp,bpx*DY[l]];
    for(let j=0;j<=2*degree;j++)for(let r=0;r<5;r++)coeff[r][j]+=f[r]*(r===1||r===4?JS[l][j]:JC[l][j])*(j?2:1)/angles;
   }
  }
  if(jac){
   function even(f,i,j){if(!j)return f[i];if(!i)return f[j]/2;return f[i+j]/2+(i===j?f[0]:f[Math.abs(i-j)]/2);}
   function oddDerivative(f,i,j){if(!j)return 0;if(!i)return -j*f[j]/2;return -j*(f[i+j]+(j>i?f[j-i]:i>j?-f[i-j]:0))/2;}
   for(let i=0;i<e;i++)for(let j=0;j<e;j++){J[e+i][j]=even(coeff[0],i,j)+oddDerivative(coeff[1],i,j)-j*j*even(coeff[2],i,j);J[e+i][e+j]=even(coeff[3],i,j)+oddDerivative(coeff[4],i,j);}
  }
  if(!options.kwWeight)out[e]+=lambda*force(row);
  return {out,J,minW,maxD};
 }
 function elim(B,Y){const n=B.length,m=Y[0].length;let pivot=Infinity;
  for(let i=0;i<n;i++){let p=i;for(let k=i+1;k<n;k++)if(Math.abs(B[k][i])>Math.abs(B[p][i]))p=k;
   const v=Math.abs(B[p][i]);pivot=Math.min(pivot,v);if(!(v>1e-15))throw Error('scalar block rank '+i+' '+v);
   if(i!==p){[B[i],B[p]]=[B[p],B[i]];[Y[i],Y[p]]=[Y[p],Y[i]];}
   for(let k=i+1;k<n;k++){const q=B[k][i]/B[i][i];if(q===0)continue;for(let j=i+1;j<n;j++)B[k][j]-=q*B[i][j];for(let j=0;j<m;j++)Y[k][j]-=q*Y[i][j];}
  }
  for(let i=n-1;i>=0;i--){for(let k=i+1;k<n;k++)for(let j=0;j<m;j++)Y[i][j]-=B[i][k]*Y[k][j];for(let j=0;j<m;j++)Y[i][j]/=B[i][i];}
  return {X:Y,pivot};
 }
 const DT=mat(e,e);
 for(let j=1;j<e;j++){DT[j][j]=mode*AA*j;DT[j-1][j]+=mode*BB*j/2;if(j+1<e)DT[j+1][j]+=mode*BB*j/2;}
 for(let j=0;j<e;j++){let q=0;for(let i=0;i<e;i++)q+=weights0[i]*DT[i][j];DT[0][j]-=q;}
 function boundary(row,Y,sign,jac=false){
  if(options.boundary)return options.boundary(row,Y,sign,jac);
  const w=row.w,rho=Math.sqrt(1-row.u**2),bar=mean(Y),h=Math.sqrt(2*bar-w*w);
  if(!(h>0))throw Error('polar center');
  const values=vec(e),J=DT.map(r=>r.map(v=>sign*v)),f=sign*(Math.abs(row.u)*w*w-w*rho*h),fp=-sign*w*rho/h;
  for(let j=0;j<e;j++){for(let l=0;l<e;l++)values[j]+=J[j][l]*Y[l];J[0][j]+=fp*weights0[j];}values[0]+=f;
  return {values,J};
 }
 const timeJetCache=new WeakMap();
 function scalarTimeJets(row,Y,lambda=0,provided=null){
  let cache=timeJetCache.get(Y);if(!cache){cache=new Map();timeJetCache.set(Y,cache);}
  const key=(row.eta??0)+"|"+row.tau+"|"+lambda;let old=cache.get(key);if(old)return old;
  if(!options.metricTimeJets)throw Error("sixth-order scalar rows need analytic metric time jets");
  const mj=options.metricTimeJets(row),f=provided??fields(row,Y,false,lambda),q=f.out.slice(e),
   q1=vec(e),q2=vec(e),samples=[],w2=row.w*row.w,u=row.u,k=row.k,up=-k,upp=-mj.kp,
   wp=2*u*w2,wpp=(4*u*u-2*k)*w2;
  for(let l=0;l<angles;l++){
   let v=0,p=0,va=0,vaa=0,pa=0,paa=0,Q=0,Qa=0,Qaa=0;
   for(let j=0;j<e;j++){v+=Y[j]*C[l][j];p+=Y[e+j]*C[l][j];va+=Y[j]*CT[l][j];vaa+=Y[j]*CTT[l][j];pa+=Y[e+j]*CT[l][j];paa+=Y[e+j]*CTT[l][j];Q+=q[j]*C[l][j];Qa+=q[j]*CT[l][j];Qaa+=q[j]*CTT[l][j];}
   const ej=options.kwWeightJets?options.kwWeightJets(row,theta[l]):[options.kwWeight?options.kwWeight(row,theta[l]):0,0,0],
    D=vaa+u*p-w2,D1=paa+up*p+u*Q-wp,A=pa-u*va,A1=Qa-up*va-u*pa,
    T=2*w2*v-p*p-va*va,T1=2*(wp*v+w2*p)-2*p*Q-2*va*pa,
    s=T/(2*v),s1=(T1-2*s*p)/(2*v),R=A*A+k*T-lambda*ej[0]*s*s,
    R1=2*A*A1+mj.kp*T+k*T1-lambda*(ej[1]*s*s+2*ej[0]*s*s1),
    b=R/D,b1=(R1-b*D1)/D,der=up*p+u*Q+wp+b1;
   for(let j=0;j<e;j++)q1[j]+=der*C[l][j]*(j?2:1)/angles;
   samples.push({v,p,va,pa,Q,Qa,Qaa,ej,D,D1,A,A1,T,s,s1,b,b1});
  }
  for(let l=0;l<angles;l++){
   const a=samples[l];let Q1=0,Q1a=0;for(let j=0;j<e;j++){Q1+=q1[j]*C[l][j];Q1a+=q1[j]*CT[l][j];}
   const D2=a.Qaa+upp*a.p+2*up*a.Q+u*Q1-wpp,A2=Q1a-upp*a.va-2*up*a.pa-u*a.Qa,
    T2=2*(wpp*a.v+2*wp*a.p+w2*a.Q)-2*(a.Q*a.Q+a.p*Q1)-2*(a.pa*a.pa+a.va*a.Qa),
    s2=(T2-2*a.s*a.Q-4*a.s1*a.p)/(2*a.v),
    R2=2*(a.A1*a.A1+a.A*A2)+mj.kpp*a.T+2*mj.kp*(2*(wp*a.v+w2*a.p)-2*a.p*a.Q-2*a.va*a.pa)+k*T2
     -lambda*(a.ej[2]*a.s*a.s+4*a.ej[1]*a.s*a.s1+2*a.ej[0]*(a.s1*a.s1+a.s*s2)),
    b2=(R2-a.b*D2-2*a.b1*a.D1)/a.D,der=upp*a.p+2*up*a.Q+u*Q1+wpp+b2;
   for(let j=0;j<e;j++)q2[j]+=der*C[l][j]*(j?2:1)/angles;
  }
  const result={q,q1,q2};cache.set(key,result);return result;
 }
 function lowerPowers(J){
  const A=J.slice(e).map(r=>r.slice(0,e)),B=J.slice(e).map(r=>r.slice(e)),
   mult=(a,b)=>{const c=mat(e,e);for(let i=0;i<e;i++)for(let k=0;k<e;k++){const v=a[i][k];for(let j=0;j<e;j++)c[i][j]+=v*b[k][j];}return c;},
   B2=mult(B,B),BA=mult(B,A),A2=mult(A,A),AB=mult(A,B),B2A=mult(B2,A),B3=mult(B2,B),
   J2=mat(e,d),J3=mat(e,d);
  for(let i=0;i<e;i++)for(let j=0;j<e;j++){J2[i][j]=BA[i][j];J2[i][e+j]=A[i][j]+B2[i][j];J3[i][j]=A2[i][j]+B2A[i][j];J3[i][e+j]=AB[i][j]+BA[i][j]+B3[i][j];}
  return {J2,J3};
 }
 function rowCalc(R,Z,i,jac=false,lambda=0){
  const row=R[i],h=row.dt,L=row.at(0),H=row.at(1),fl=fields(L,Z[i],jac,lambda),fr=fields(H,Z[i+1],jac,lambda),
   l=scalarTimeJets(L,Z[i],lambda,fl),r=scalarTimeJets(H,Z[i+1],lambda,fr),res=vec(d),
   mid=Z[i].map((x,j)=>(x+Z[i+1][j])/2+h*(fl.out[j]-fr.out[j])/8),fm=fields(row,mid,false,lambda);
  for(let j=0;j<e;j++){
   res[j]=Z[i+1][j]-Z[i][j]-h*(Z[i][e+j]+Z[i+1][e+j])/2+3*h*h*(r.q[j]-l.q[j])/28-h**3*(l.q1[j]+r.q1[j])/84+h**4*(r.q2[j]-l.q2[j])/1680;
   res[e+j]=Z[i+1][e+j]-Z[i][e+j]-h*(l.q[j]+r.q[j])/2+h*h*(r.q1[j]-l.q1[j])/10-h**3*(l.q2[j]+r.q2[j])/120;
  }
  let jl=null,jr=null;
  if(jac){
   if(!l.powers)l.powers=lowerPowers(fl.J);if(!r.powers)r.powers=lowerPowers(fr.J);
   jl=mat(d,d);jr=mat(d,d);
   for(let a=0;a<e;a++)for(let b=0;b<d;b++){
    jl[a][b]=-(a===b?1:0)-(e+a===b?h/2:0)-3*h*h*fl.J[e+a][b]/28-h**3*l.powers.J2[a][b]/84-h**4*l.powers.J3[a][b]/1680;
    jr[a][b]=(a===b?1:0)-(e+a===b?h/2:0)+3*h*h*fr.J[e+a][b]/28-h**3*r.powers.J2[a][b]/84+h**4*r.powers.J3[a][b]/1680;
    jl[e+a][b]=-(e+a===b?1:0)-h*fl.J[e+a][b]/2-h*h*l.powers.J2[a][b]/10-h**3*l.powers.J3[a][b]/120;
    jr[e+a][b]=(e+a===b?1:0)-h*fr.J[e+a][b]/2+h*h*r.powers.J2[a][b]/10-h**3*r.powers.J3[a][b]/120;
   }
  }
  return {res,jl,jr,mid,minW:Math.min(fl.minW,fr.minW,fm.minW),maxD:Math.max(fl.maxD,fr.maxD,fm.maxD)};
 }
 function inspect(Z,g,anchor,target,lambda=0){const {R}=K.mesh(g,cfg),m=R.length;let error=0,minW=Infinity,maxD=-Infinity;
  for(let i=0;i<m;i++){const q=rowCalc(R,Z,i,false,lambda);error=Math.max(error,...q.res.map(Math.abs));minW=Math.min(minW,q.minW);maxD=Math.max(maxD,q.maxD);}
  const lo=boundary(R[0].at(0),Z[0],1),hi=boundary(R.at(-1).at(1),Z[m],-1);
  for(let j=0;j<e;j++)error=Math.max(error,Math.abs(Z[0][e+j]-lo.values[j]),Math.abs(Z[m][e+j]-hi.values[j]));
  error=Math.max(error,Math.abs(mean(Z[0])-mean(Z[m])),Math.abs(Z[anchor][1]-target));
  return {error,minW,maxD,lambda,northMeanResidual:Z[m][e]-hi.values[0],gauge:mean(Z[0])-mean(Z[m]),amplitude:Z[anchor][1]};
 }
 function correction(Z,g,anchor,target,lambda=0){
  const {R}=K.mesh(g,cfg),N=R.length,dh=2e-6,Rm=K.mesh(g-dh,cfg).R,Rp=K.mesh(g+dh,cfg).R;
  const lo=boundary(R[0].at(0),Z[0],1,true),lm=options.boundaryParameter?null:boundary(Rm[0].at(0),Z[0],1),lp=options.boundaryParameter?null:boundary(Rp[0].at(0),Z[0],1),lg=options.boundaryParameter?options.boundaryParameter(R[0].at(0),Z[0],1,lo):lp.values.map((x,j)=>(x-lm.values[j])/(2*dh));
  let Srel=mat(e,e+3),gaugeRow=vec(e),gaugeConst=0,gaugeGamma=0,pivot=Infinity;gaugeRow[0]=1;
  for(let j=0;j<e;j++){for(let h=0;h<e;h++)Srel[j][h]=lo.J[j][h];Srel[j][e]=lo.values[j]-Z[0][e+j];Srel[j][e+1]=lg[j];}
  const saved=[];
  for(let i=0;i<N;i++){
   const f=rowCalc(R,Z,i,true,lambda),fm=rowCalc(Rm,Z,i,false,lambda).res,fp=rowCalc(Rp,Z,i,false,lambda).res,flm=rowCalc(R,Z,i,false,lambda-dh).res,flp=rowCalc(R,Z,i,false,lambda+dh).res,B=mat(d,d),Y=mat(d,e+3);
   for(let a=0;a<d;a++){for(let j=0;j<e;j++){B[a][j]=f.jl[a][j];B[a][e+j]=f.jr[a][e+j];Y[a][j]=-f.jr[a][j];}
    Y[a][e]=-f.res[a];Y[a][e+1]=(fm[a]-fp[a])/(2*dh);Y[a][e+2]=(flm[a]-flp[a])/(2*dh);
    for(let j=0;j<e;j++){const q=f.jl[a][e+j];for(let h=0;h<e;h++)B[a][h]+=q*Srel[j][h];Y[a][e]-=q*Srel[j][e];Y[a][e+1]-=q*Srel[j][e+1];Y[a][e+2]-=q*Srel[j][e+2];}
   }
   const step=elim(B,Y),A=step.X.slice(0,e);pivot=Math.min(pivot,step.pivot);saved.push({A,S:Srel});Srel=step.X.slice(e);
   const gn=vec(e);for(let j=0;j<e;j++){gaugeConst+=gaugeRow[j]*A[j][e];gaugeGamma+=gaugeRow[j]*A[j][e+1];for(let h=0;h<e;h++)gn[h]+=gaugeRow[j]*A[j][h];}gaugeRow=gn;
  }
  const hi=boundary(R.at(-1).at(1),Z[N],-1,true),hm=options.boundaryParameter?null:boundary(Rm.at(-1).at(1),Z[N],-1),hp=options.boundaryParameter?null:boundary(Rp.at(-1).at(1),Z[N],-1),hg=options.boundaryParameter?options.boundaryParameter(R.at(-1).at(1),Z[N],-1,hi):hp.values.map((x,j)=>(x-hm.values[j])/(2*dh)),B=mat(e,e),Y=mat(e,3);
  for(let j=0;j<e;j++){for(let h=0;h<e;h++)B[j][h]=Srel[j][h]-hi.J[j][h];Y[j][0]=hi.values[j]-Z[N][e+j]-Srel[j][e];Y[j][1]=hg[j]-Srel[j][e+1];Y[j][2]=-Srel[j][e+2];}
  let E=elim(B,Y).X;const responses=[Array(N+1),Array(N+1),Array(N+1)];
  for(let i=N;i>=0;i--){const b=i===N?Srel:saved[i].S;
   for(let t=0;t<3;t++){const a=vec(d);for(let j=0;j<e;j++){a[j]=E[j][t];a[e+j]=b[j][e+t];for(let h=0;h<e;h++)a[e+j]+=b[j][h]*E[h][t];}responses[t][i]=a;}
   if(i){const A=saved[i-1].A,F=mat(e,3);for(let j=0;j<e;j++)for(let t=0;t<3;t++){F[j][t]=A[j][e+t];for(let h=0;h<e;h++)F[j][t]+=A[j][h]*E[h][t];}E=F;}
  }
  const [zz,dd,ll]=responses,A=dd[anchor][1],B0=ll[anchor][1],C=mean(dd[0])-mean(dd[N]),D=mean(ll[0])-mean(ll[N]);
  const rhs=target-Z[anchor][1]-zz[anchor][1],rg=mean(Z[N])-mean(Z[0])-mean(zz[0])+mean(zz[N]),det=A*D-B0*C;
  const dg=(rhs*D-B0*rg)/det,dl=(A*rg-rhs*C)/det;
  return {dg,dl,pivot,borderDet:det,dZ:zz.map((a,i)=>a.map((x,j)=>x+dg*dd[i][j]+dl*ll[i][j]))};
 }
 return {fields,boundary,rowCalc,inspect,correction,mean,timeJets:scalarTimeJets,degree,e,dim:d};
}
