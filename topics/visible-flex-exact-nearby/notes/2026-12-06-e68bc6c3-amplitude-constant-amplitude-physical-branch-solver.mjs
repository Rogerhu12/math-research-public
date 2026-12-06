import {createFocusedPolarComputation} from './2026-12-06-e68bc6c3-amplitude-frozen-conformal-threefold-solver.mjs';
import {createFrozenMetric} from './2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric.mjs';
export function widePhysicalColumn(southJoin){
 return t=>{const d=.717374442700289,x=(t+southJoin-5.482363676240343)/d;if(Math.abs(x)>=1)return [0,0,0];const y=1/(1-x*x),h=Math.exp(1-y),a=-2*x*y*y,b=-2*y*y-8*x*x*y*y*y;return [h,h*a/d,h*(a*a+b)/(d*d)];};
}
/** Numerical fixed-epsilon continuation. Both metric columns are genuine R487 controls. */
export function createConstantAmplitudeSolver(data,lambda){
 const ref=createFrozenMetric(data),logBump=widePhysicalColumn(ref.southJoin);
 const K=createFocusedPolarComputation({frozenMetric:createFrozenMetric(data,{lambda,logBump})});
 const {basis,mesh,capAdjustment,rowCalc}=K,vec=n=>new Float64Array(n),mx=(n,m)=>Array.from({length:n},()=>vec(m)),norm=q=>q.reduce((v,x)=>Math.max(v,Math.abs(x)),0);
 const poleHead=()=>[0,0,0],firstMode=(v,n)=>{let s=0;for(let j=1;j<=n;j++)s+=j*(-.43)**(j-1)*(1-.43**2)*v[j-1];return s;};
function elim(B,Y) {
  const n=B.length,c=Y[0].length;
  for(let i=0;i<n;i++){
    let p=i;
    for(let k=i+1;k<n;k++)if(Math.abs(B[k][i])>Math.abs(B[p][i]))p=k;
    if(Math.abs(B[p][i])<1e-14)throw Error("block rank loss");
    if(i!==p){[B[i],B[p]]=[B[p],B[i]];[Y[i],Y[p]]=[Y[p],Y[i]];}
    const bi=B[i],yi=Y[i];
    for(let k=i+1;k<n;k++){
      const bk=B[k],yk=Y[k],z=bk[i]/bi[i];if(z===0)continue;
      for(let l=i+1;l<n;l++)bk[l]-=z*bi[l];
      for(let l=0;l<c;l++)yk[l]-=z*yi[l];
    }
  }
  for(let i=n-1;i>=0;i--){
    const bi=B[i],yi=Y[i];
    for(let k=i+1;k<n;k++){
      const z=bi[k];if(z===0)continue;
      for(let l=0;l<c;l++)yi[l]-=z*Y[k][l];
    }
    for(let l=0;l<c;l++)yi[l]/=bi[i];
  }
  return Y;
}


function etaRows(rows,eta){
 if(eta===0)return rows;
 return rows.map(row=>{const cache=new Map(),at=t=>{if(!cache.has(t)){const a=row.at(t),d=a.dEta;cache.set(t,{...a,w:a.w*Math.exp(eta*d[0]),u:a.u+eta*d[1],k:a.k+eta*d[2]});}return cache.get(t);};return {...at(.5),at};});
}
function etaObs(cfg,Z,eps,eta){const g=cfg.fixedGamma;const base=mesh(g,cfg),seam=base.seam,R=etaRows(base.R,eta),mat=basis(cfg.n,cfg.ma);let er=0,sh=0,mr=1,ms=0;for(let i=0;i<R.length;i++){const v=rowCalc(mat,R,Z,i,eps,false);er=Math.max(er,norm(v.res));sh=Math.max(sh,v.peak);mr=Math.min(mr,v.minQ);ms=Math.max(ms,Math.abs(v.a0));}let sAdj=capAdjustment(cfg,Z[0],eps,false).adjust,nAdj=capAdjustment(cfg,Z.at(-1),eps,true).adjust;let n=cfg.n,m=R.length,south=poleHead(R[0].at(0),Z[0],eps,cfg)[0],north=poleHead(R.at(-1).at(1),Z[m],eps,cfg)[0];for(let j=0;j<n;j++)er=Math.max(er,Math.abs(Z[0][j]-Z[0][n+j]+(j?0:south)+sAdj[j]),Math.abs(Z[m][j]+Z[m][n+j]+(j?0:north)+nAdj[j]));return {er:Math.max(er,Math.abs(firstMode(Z[seam],cfg.n)-1)),sh,mr,ms};}
function etaCorrection(cfg,Z,eps,eta){const g=cfg.fixedGamma;
 const n=cfg.n,e=2*n,mat=basis(n,cfg.ma),base=mesh(g,cfg),R=etaRows(base.R,eta),seam=base.seam,t0=.000001,rm=etaRows(base.R,eta-t0),rp=etaRows(base.R,eta+t0);
 let S=mx(n,n+2),saved=[];for(let j=0;j<n;j++){S[j][j]=1;S[j][n]=Z[0][j]-Z[0][n+j];}
 const sAdj=capAdjustment(cfg,Z[0],eps,false).adjust,nAdj=capAdjustment(cfg,Z.at(-1),eps,true).adjust;for(let j=0;j<n;j++)S[j][n]+=sAdj[j];const cl=poleHead(R[0].at(0),Z[0],eps,cfg),cr=poleHead(R.at(-1).at(1),Z.at(-1),eps,cfg);S[0][0]+=cl[1];S[0][1]+=cl[2];S[0][n]+=cl[0];
 for(let i=0;i<R.length;i++){const row=R[i],f=rowCalc(mat,R,Z,i,eps,true),varies=[0,.5,1].some(t=>{const d=base.R[i].at(t).dEta;return d[1]!==0||d[2]!==0;}),fm=varies?rowCalc(mat,rm,Z,i,eps,false).res:f.res,fp=varies?rowCalc(mat,rp,Z,i,eps,false).res:f.res;const B=mx(e,e),Y=mx(e,n+2);
 for(let k=0;k<e;k++){for(let j=0;j<n;j++){let la=f.jl[k][j],lb=f.jl[k][n+j];B[k][j]+=la;for(let p=0;p<n;p++)B[k][p]+=lb*S[j][p];B[k][n+j]=f.jr[k][n+j];Y[k][j]=-f.jr[k][j];Y[k][n]-=lb*S[j][n];Y[k][n+1]-=lb*S[j][n+1];}Y[k][n]-=f.res[k];Y[k][n+1]+=(fm[k]-fp[k])/(2*t0);}
 const X=elim(B,Y);saved.push({A:X.slice(0,n),S});S=X.slice(n);}
 const X=mx(n,n),Y=mx(n,2),m=R.length;for(let j=0;j<n;j++){for(let p=0;p<n;p++)X[j][p]=S[j][p]+(j===p?1:0);Y[j][0]=-Z[m][j]-Z[m][n+j]-S[j][n];Y[j][1]=-S[j][n+1];}
 for(let j=0;j<n;j++)Y[j][0]-=nAdj[j];X[0][0]+=cr[1];X[0][1]+=cr[2];Y[0][0]-=cr[0];
 let E=elim(X,Y),zz=Array(m+1),dd=Array(m+1);for(let i=m;i>=0;i--){let b=i===m?S:saved[i].S;let va=vec(e),vt=vec(e);for(let j=0;j<n;j++){va[j]=E[j][0];vt[j]=E[j][1];va[n+j]=b[j][n];vt[n+j]=b[j][n+1];for(let p=0;p<n;p++){va[n+j]+=b[j][p]*E[p][0];vt[n+j]+=b[j][p]*E[p][1];}}
 zz[i]=va;dd[i]=vt;if(i){let C=saved[i-1].A,F=mx(n,2);for(let j=0;j<n;j++){F[j][0]=C[j][n];F[j][1]=C[j][n+1];for(let p=0;p<n;p++){F[j][0]+=C[j][p]*E[p][0];F[j][1]+=C[j][p]*E[p][1];}}E=F;}}
 let dg=(1-firstMode(Z[seam],n)-firstMode(zz[seam],n))/firstMode(dd[seam],n);return {dg,dZ:zz.map((v,i)=>Float64Array.from(v,(x,j)=>x+dg*dd[i][j]))};}
function refitEta(c,previous,eta=0,itmax=2){let Z=previous.Z,eps=previous.eps,r=etaObs(c,Z,eps,eta),H=[];
 for(let i=0;i<itmax&&r.er>2e-10;i++){const d=etaCorrection(c,Z,eps,eta);let ok=false;for(let step=1;step>=1/256;step/=2){const y=Z.map((a,j)=>Float64Array.from(a,(v,k)=>v+step*d.dZ[j][k])),ee=eta+step*d.dg;try{const next=etaObs(c,y,eps,ee);if(next.er<r.er){Z=y;eta=ee;r=next;H.push({eta,step,er:r.er,fullDelta:d.dg});ok=true;break;}}catch{}}if(!ok)break;}
 return {Z:Z.map(v=>Array.from(v)),gamma:c.fixedGamma,eps,eta,r,H};}
return {refitEta,etaObs,etaCorrection};
}
