'use strict';

// Finite necessary tests for a prospective CLOSED surface with reach >= D/10.
// Normals must have one consistent orientation on each connected retained
// piece. Both possible global orientations are tested. No floating result is
// labelled as a directed certificate.
function screen(rows,k){
 let diameter=0,lower=k,lowAt=null,upperPlus=Infinity,upPlusAt=null,upperMinus=Infinity,upMinusAt=null;
 for(let i=0;i<rows.length;i++)for(let j=0;j<i;j++){
  const p=rows[i],q=rows[j],d=p.p.map((x,a)=>x-q.p[a]),nm=p.n.map((x,a)=>x-q.n[a]),np=p.n.map((x,a)=>x+q.n[a]);
  const A=d.reduce((s,x)=>s+x*x,0);if(A<1e-24)continue;
  const B=d.reduce((s,x,a)=>s+x*nm[a],0),C=nm.reduce((s,x)=>s+x*x,0),S=Math.abs(d.reduce((s,x,a)=>s+x*np[a],0));
  diameter=Math.max(diameter,Math.sqrt(A));
  const lo=(S+Math.sqrt(S*S+A*C))/A;
  if(lo>lower){lower=lo;lowAt=[i,j];}
  const rad=Math.sqrt(B*B+A*(64-C)),up=(B+rad)/A,um=(-B+rad)/A;
  if(up<upperPlus){upperPlus=up;upPlusAt=[i,j];}
  if(um<upperMinus){upperMinus=um;upMinusAt=[i,j];}
 }
 upperPlus=Math.min(upperPlus,10/diameter);upperMinus=Math.min(upperMinus,10/diameter);
 const at=ids=>ids?.map(i=>rows[i]);
 return {count:rows.length,kWitness:k,diameterLowerObservation:diameter,lambdaLower:lower,plusLambdaUpper:upperPlus,minusLambdaUpper:upperMinus,plusWindow:upperPlus>=lower,minusWindow:upperMinus>=lower,positiveOrientationDiameterWindow:[10/upperPlus,10/lower],lowerAt:at(lowAt),plusUpperAt:at(upPlusAt),minusUpperAt:at(upMinusAt),finite_only:true};
}

function pairGate(P,Q,n,m,k) {
  const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
  const clip=x=>Math.max(-1,Math.min(1,x));
  const v=P.map((x,i)=>k*(x-Q[i]));
  const nn=dot(n,n),mm=dot(m,m),nm=dot(n,m);
  if(Math.abs(nn-1)>1e-9||Math.abs(mm-1)>1e-9||!(k>=0))throw Error('unit normals and nonnegative curvature witness required');
  const vn=dot(v,n),vm=dot(v,m),det=nn*mm-nm*nm,candidates=[];
  const add=(a,b)=>{
    if(a< -1||a>1||b< -1||b>1)return;
    const residual=v.map((x,i)=>x-a*n[i]-b*m[i]);
    candidates.push({a,b,residual,squared:dot(residual,residual)});
  };
  if(det>1e-13)add((vn*mm-vm*nm)/det,(vm*nn-vn*nm)/det);
  for(const a of [-1,1])add(a,clip((vm-a*nm)/mm));
  for(const b of [-1,1])add(clip((vn-b*nm)/nn),b);
  candidates.sort((a,b)=>a.squared-b.squared);
  const z=candidates[0],distance=Math.sqrt(z.squared);
  const direction=distance>1e-13?z.residual.map(x=>x/distance):null;
  const support=direction?dot(direction,v)-Math.abs(dot(direction,n))-Math.abs(dot(direction,m)):0;
  // The displayed obstruction uses the original scalar support inequality,
  // even when a nearly parallel box makes its numerical projection uncertain.
  return {necessaryProduct:2+Math.max(0,support),projectionDistance:distance,
    boxCoordinates:[z.a,z.b],supportDirection:direction,finite_only:true};
}

module.exports={screen,pairGate};
