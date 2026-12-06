/* Floating full scalar Darboux BVP observer. It solves only a finite
 * Galerkin/collocation problem. Polar Robin rows below are approximate and
 * never certify a closed surface. The unused north mean row is reported. */
export function makeScalarBVP(K,cfg,mode=3,degree=12,angles=4*degree+17,options={}) {
 const e=degree+1,d=2*e,vec=n=>new Float64Array(n),mat=(r,c)=>Array.from({length:r},()=>vec(c));
 const C=[],S=[];
 for(let l=0;l<angles;l++){const a=(l+.5)*Math.PI/angles;C.push(Float64Array.from({length:e},(_,j)=>Math.cos(j*a)));S.push(Float64Array.from({length:e},(_,j)=>Math.sin(j*a)));}
 function force(row){return row.k<0?row.w**2*row.u*Math.exp(-.03/(row.k*row.k)):0;}
 function fields(row,Y,jac=false,lambda=0){
  const {u,w,k}=row,w2=w*w,out=vec(d),J=jac?mat(d,d):null;
  for(let j=0;j<e;j++){out[j]=Y[e+j];if(jac)J[j][e+j]=1;}
  let minW=Infinity,maxD=-Infinity,maxF=0;
  for(let l=0;l<angles;l++){
   let v=0,p=0,va=0,vaa=0,pa=0;
   for(let j=0;j<e;j++){const co=C[l][j],si=S[l][j],n=mode*j;v+=Y[j]*co;p+=Y[e+j]*co;va-=n*Y[j]*si;vaa-=n*n*Y[j]*co;pa-=n*Y[e+j]*si;}
   const D=vaa+u*p-w2,A=pa-u*va,T=2*w2*v-p*p-va*va,R=A*A+k*T;
   minW=Math.min(minW,T/w2);maxD=Math.max(maxD,D/w2);
   if(!(D<0&&T>0))throw Error('scalar type/center left admissible component');
   const q=u*p+w2+R/D,der=jac?vec(d):null;
   if(jac)for(let j=0;j<e;j++){const co=C[l][j],si=S[l][j],n=mode*j;
    der[j]=(2*A*u*n*si+k*(2*w2*co+2*va*n*si))/D+R*n*n*co/(D*D);
    der[e+j]=u*co+(-2*A*n*si-2*k*p*co)/D-R*u*co/(D*D);
   }
   for(let j=0;j<e;j++){const weight=C[l][j]*(j?2:1)/angles;out[e+j]+=weight*q;if(jac)for(let h=0;h<d;h++)J[e+j][h]+=weight*der[h];}
  }
  out[e]+=lambda*force(row);return {out,J,minW,maxD};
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
 function boundary(row,Y,sign){const w=row.w,rho=Math.sqrt(1-row.u**2),h=Math.sqrt(2*Y[0]-w*w);
  if(!(h>0))throw Error('polar center');const values=vec(e),der=vec(e);
  values[0]=sign*(Math.abs(row.u)*w*w-w*rho*h);der[0]=-sign*w*rho/h;
  for(let j=1;j<e;j++){der[j]=sign*mode*j;values[j]=der[j]*Y[j];}
  return {values,der};
 }
 function rowCalc(R,Z,i,jac=false,lambda=0){const row=R[i],L=R[i].at(0),H=R[i].at(1),fl=fields(L,Z[i],jac,lambda),fr=fields(H,Z[i+1],jac,lambda);
  const yl=fl.out.map(x=>L.dt*x),yr=fr.out.map(x=>H.dt*x),mid=Z[i].map((x,j)=>(x+Z[i+1][j])/2+(yl[j]-yr[j])/8),fm=fields(row,mid,jac,lambda),res=Z[i].map((x,j)=>Z[i+1][j]-x-(yl[j]+4*row.dt*fm.out[j]+yr[j])/6);
  let jl=null,jr=null;
  if(jac){jl=mat(d,d);jr=mat(d,d);for(let a=0;a<d;a++)for(let b=0;b<d;b++){let vl=0,vr=0;for(let q=0;q<d;q++){vl+=fm.J[a][q]*fl.J[q][b];vr+=fm.J[a][q]*fr.J[q][b];}
   jl[a][b]=-(a===b?1:0)-(L.dt*fl.J[a][b]+2*row.dt*fm.J[a][b]+row.dt*L.dt*vl/2)/6;
   jr[a][b]=(a===b?1:0)-(H.dt*fr.J[a][b]+2*row.dt*fm.J[a][b]-row.dt*H.dt*vr/2)/6;
  }}
  return {res,jl,jr,mid,minW:Math.min(fl.minW,fr.minW,fm.minW),maxD:Math.max(fl.maxD,fr.maxD,fm.maxD)};
 }
 function inspect(Z,g,anchor,target,lambda=0){const {R}=K.mesh(g,cfg),m=R.length;let error=0,minW=Infinity,maxD=-Infinity;
  for(let i=0;i<m;i++){const q=rowCalc(R,Z,i,false,lambda);error=Math.max(error,...q.res.map(Math.abs));minW=Math.min(minW,q.minW);maxD=Math.max(maxD,q.maxD);}
  const lo=boundary(R[0].at(0),Z[0],1),hi=boundary(R.at(-1).at(1),Z[m],-1);
  for(let j=0;j<e;j++)error=Math.max(error,Math.abs(Z[0][e+j]-lo.values[j]),Math.abs(Z[m][e+j]-hi.values[j]));
  error=Math.max(error,Math.abs(Z[0][0]-Z[m][0]),Math.abs(Z[anchor][1]-target));
  return {error,minW,maxD,lambda,northMeanResidual:Z[m][e]-hi.values[0],gauge:Z[0][0]-Z[m][0],amplitude:Z[anchor][1]};
 }
 function correction(Z,g,anchor,target,lambda=0){
  const {R}=K.mesh(g,cfg),N=R.length,dh=2e-6,Rm=K.mesh(g-dh,cfg).R,Rp=K.mesh(g+dh,cfg).R;
  const lo=boundary(R[0].at(0),Z[0],1),lm=boundary(Rm[0].at(0),Z[0],1),lp=boundary(Rp[0].at(0),Z[0],1);
  let Srel=mat(e,e+3),gaugeRow=vec(e),gaugeConst=0,gaugeGamma=0,pivot=Infinity;gaugeRow[0]=1;
  for(let j=0;j<e;j++){Srel[j][j]=lo.der[j];Srel[j][e]=lo.values[j]-Z[0][e+j];Srel[j][e+1]=(lp.values[j]-lm.values[j])/(2*dh);}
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
  const hi=boundary(R.at(-1).at(1),Z[N],-1),hm=boundary(Rm.at(-1).at(1),Z[N],-1),hp=boundary(Rp.at(-1).at(1),Z[N],-1),B=mat(e,e),Y=mat(e,3);
  for(let j=0;j<e;j++){for(let h=0;h<e;h++)B[j][h]=Srel[j][h]-(j===h?hi.der[j]:0);Y[j][0]=hi.values[j]-Z[N][e+j]-Srel[j][e];Y[j][1]=(hp.values[j]-hm.values[j])/(2*dh)-Srel[j][e+1];Y[j][2]=-Srel[j][e+2];}
  let E=elim(B,Y).X;const responses=[Array(N+1),Array(N+1),Array(N+1)];
  for(let i=N;i>=0;i--){const b=i===N?Srel:saved[i].S;
   for(let t=0;t<3;t++){const a=vec(d);for(let j=0;j<e;j++){a[j]=E[j][t];a[e+j]=b[j][e+t];for(let h=0;h<e;h++)a[e+j]+=b[j][h]*E[h][t];}responses[t][i]=a;}
   if(i){const A=saved[i-1].A,F=mat(e,3);for(let j=0;j<e;j++)for(let t=0;t<3;t++){F[j][t]=A[j][e+t];for(let h=0;h<e;h++)F[j][t]+=A[j][h]*E[h][t];}E=F;}
  }
  const [zz,dd,ll]=responses,A=dd[anchor][1],B0=ll[anchor][1],C=dd[0][0]-dd[N][0],D=ll[0][0]-ll[N][0];
  const rhs=target-Z[anchor][1]-zz[anchor][1],rg=Z[N][0]-Z[0][0]-zz[0][0]+zz[N][0],det=A*D-B0*C;
  const dg=(rhs*D-B0*rg)/det,dl=(A*rg-rhs*C)/det;
  return {dg,dl,pivot,borderDet:det,dZ:zz.map((a,i)=>a.map((x,j)=>x+dg*dd[i][j]+dl*ll[i][j]))};
 }
 return {fields,boundary,rowCalc,inspect,correction,degree,e,dim:d};
}
