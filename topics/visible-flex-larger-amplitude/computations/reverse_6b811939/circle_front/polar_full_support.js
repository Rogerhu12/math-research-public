'use strict';
const dot=(a,b)=>a.reduce((v,x,i)=>v+x*b[i],0);
function supportTrace(pre){
 const {V,n,m}=pre.field,{r,p,K}=pre.tip,Q=n.length;
 if(!(K>0&&Math.abs(p)<1&&Q>=4&&V.length===12*Q))throw Error('positive disk rim requires K>0, |p|<1 and a full spatial frame');
 const rows=[],summary={},bounds=(name,value)=>{const b=summary[name]||(summary[name]=[Infinity,-Infinity]); b[0]=Math.min(b[0],value);b[1]=Math.max(b[1],value);};
 let area=0,turn=0;
 for(let j=0;j<Q;j++){
  const parts=k=>Array.from(V.slice(12*j+3*k,12*j+3*k+3)),X=parts(0),U=parts(1),T=parts(2),N=parts(3).map(x=>-x),z=n[j]*n[j]+m[j]*m[j],l=Math.sqrt(z);
  if(!(n[j]>0))throw Error('circumferential curvature lost the positive branch');
  const t=U.map((u,i)=>(m[j]*u+n[j]*T[i])/l),b=U.map((u,i)=>(n[j]*u-m[j]*T[i])/l),dq=r*l,dp=dq*(N[0]*t[1]-N[1]*t[0])/(N[0]**2+N[1]**2);
  const h=dot(X,N),ht=dot(X,t),hb=dot(X,b),Btt=n[j]/z,Btb=-m[j]/z,Bbb=(1/K+Btb*Btb)/Btt;
  const high=(Btt+Bbb)/2+Math.hypot((Btt-Bbb)/2,Btb),low=(1/K)/high;
  const row={q:2*Math.PI*j/Q,X,N,t,b,h,ht,hb,Btt,Btb,Bbb};rows.push(row);
  for(const [key,val] of Object.entries({normalZ:N[2],normalPhiQ:dp,normalSpeed:dq,n:n[j],h,ht,hb,Btt,Btb,Bbb,rhoMin:low,rhoMax:high}))bounds(key,val);
  area+=(1-N[2])*dp*2*Math.PI/Q;turn+=dp*2*Math.PI/Q;
 }
 return {rows,report:{Q,r,p,K,area,gaussBonnet:2*Math.PI*(1+p),turn,summary}};
}
module.exports={supportTrace};