export function spectralBufferColumns(apply,source,upper,inverseUpper,steps){
 if(!(upper>0&&inverseUpper>0&&upper*inverseUpper>1&&Number.isSafeInteger(steps)&&steps>0))throw Error('spectral enclosure');
 const m=source.length,n=source[0].length,blank=()=>Array.from({length:m},()=>Array(n).fill(0)),copy=A=>A.map(r=>r.slice()),a=1/inverseUpper,c=(upper**2+a*a)/2,d=(upper**2-a*a)/2,t=c/d;
 let prev=blank(),X=apply(copy(source)).map(row=>row.map(x=>x/c)),ratio=1/t;
 for(let j=1;j<steps;j++){
  const dx=apply(X),res=source.map((r,i)=>r.map((v,k)=>v-dx[i][k])),dr=apply(res);
  const nextRatio=1/(2*t-ratio),beta=nextRatio*ratio,alpha=2*nextRatio/d;
  const next=X.map((r,i)=>r.map((v,k)=>(1+beta)*v-beta*prev[i][k]+alpha*dr[i][k]));
  prev=X;X=next;ratio=nextRatio;
 }
 return X;
}
export function evaluateColumnResidual(ports,X){
 // The supplied action is on the complete buffer, including the retained part of any exterior Schur return.
 const DX=ports.apply(X),R=ports.B.map((r,i)=>r.map((x,j)=>x-DX[i][j])),h=ports.A.length;
 const head=Array.from({length:h},(_,i)=>Array.from({length:h},(_,j)=>{
  let v=ports.A[i][j];for(let p=0;p<X.length;p++)v-=ports.B[p][i]*X[p][j]+X[p][i]*R[p][j];return v;
 }));return {R,head};
}
export function numericColumnBudget({xBound,residualUpper,highInverse,headTrialInverse,errorA=0,errorB=0,errorD=0}){
 const rho=residualUpper+errorB+xBound*errorD,eta=errorA+2*xBound*errorB+xBound*xBound*errorD+highInverse*rho*rho;
 const product=eta*headTrialInverse;
 return{rho,headPerturbation:eta,product,accepted:product<1,headInverse:product<1?headTrialInverse/(1-product):null};
}
export function polynomialStepCount({upper=1,inverseUpper,sourceUpper=1,target}){
 if(!(target>0&&sourceUpper>0&&upper*inverseUpper>1))throw Error('spectral bounds');
 return Math.max(1,Math.ceil(Math.log(2*sourceUpper/target)/Math.log((upper*inverseUpper+1)/(upper*inverseUpper-1))));
}
