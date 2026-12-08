'use strict';
const dot=(x,y)=>x[0]*y[0]+x[1]*y[1]+x[2]*y[2],tau=2*Math.PI;
// All raw jets and station coordinates belong to the old word, U=X_t,
// V=X_q/r_old, C=X_qq/r_old^2, t its old proper material coordinate.
function compress(rows,o=[0,0,0]){
  return rows.map(({s,r,p,points})=>{
    const W=points.reduce((u,a)=>u+(a.weight??1),0);
    let cap=0;
    const data=points.map(({X,U,V,C,weight=1})=>{
      const Y=X.map((v,i)=>v-o[i]),z=Math.hypot(...Y),v=r*dot(Y,V)/z,k=weight*tau/W;
      cap+=k*r*(Y[0]*V[1]-Y[1]*V[0])/(z*(z+Y[2]));
      return [z,dot(Y,U)/z,v,(r*r*(dot(V,V)+dot(Y,C))-v*v)/z,k];
    });
    return {t:s,r,p,data,northArea:cap};
  });
}
function sums(a,b,f,r,A){
  let I=0,J0=0,area=0,min=Infinity;
  for(let i=0;i<a.data.length;i++){
    const x=a.data[i],y=b.data[i],z=x[0]+f*(y[0]-x[0]),u=x[1]+f*(y[1]-x[1]),
      v=x[2]+f*(y[2]-x[2]),q=x[3]+f*(y[3]-x[3]),w=x[4]+f*(y[4]-x[4]);
    const d=1-(u/A)**2-(v/r)**2;
    if(!(r>0&&A>0&&d>0))throw Error('lost gamma positivity at t='+(a.t+f*(b.t-a.t))+' r='+r+' qindex='+i+' d='+d);
    const h=Math.sqrt(d);min=Math.min(min,d);
    I+=w/(A*h);J0+=w*r*u*(q/(r*r-v*v)-1/z)/(A*h);area+=w*A*r*h/(z*z);
  }
  return {I,J0,area,min};
}
// Old r and its proper slope p at both ports. For original regular caps, the
// geodesic-turn and solid-angle terminal tests agree. To use measured whole
// lower area, explicitly pass S0. A northArea read needs the actual direction
// contour oriented about +z and avoiding −ez; it supplies area modulo 4pi.
function transfer(P,beta=[0,0],sub=4,S0=null) {
  const first=P[0],last=P.at(-1),L=last.t-first.t;
  if(P.length<2||L===0||!Number.isInteger(sub)||sub<1)throw Error('invalid range');
  const initial=sums(first,first,0,first.r,1),goal=sums(last,last,0,last.r,1);
  const Sturn0=-initial.I*first.p-initial.J0,Sturn1=-goal.I*last.p-goal.J0;
  let Y=[first.r,S0??Sturn0],min=Infinity;
  for(let i=0;i<P.length-1;i++){
    const a=P[i],b=P[i+1],dt=(b.t-a.t)/sub;
    if(a.data.length!==b.data.length||dt/L<=0)throw Error('incompatible coordinate rows');
    function rhs(f,y){
      const x=(a.t+f*(b.t-a.t)-first.t)/L,w=64*(x*(1-x))**3;
      const A=Math.exp(w*(beta[0]+(2*x-1)*beta[1]));
      const g=sums(a,b,f,y[0],A);min=Math.min(min,g.min);
      return [(-y[1]-g.J0)/g.I,g.area];
    }
    const plus=(a,b,h)=>a.map((x,k)=>x+h*b[k]);
    for(let j=0;j<sub;j++){
      const f=j/sub,d=.5/sub,A=rhs(f,Y),B=rhs(f+d,plus(Y,A,dt/2)),
        C=rhs(f+d,plus(Y,B,dt/2)),D=rhs(f+2*d,plus(Y,C,dt));
      Y=Y.map((x,k)=>x+dt*(A[k]+2*B[k]+2*C[k]+D[k])/6);
    }
  }
  const end=sums(last,last,0,Y[0],1);
  return {minD:Math.min(min,end.min),r:Y[0],S:Y[1],p:(-Y[1]-end.J0)/end.I,
    differences:[Y[0]-last.r,Y[1]-Sturn1],turnTargets:[Sturn0,Sturn1],
    solidAngleTargets:[tau-first.northArea,tau-last.northArea]};
}
function tangent(P,b=[0,0],eps=1e-5,sub=4){
  const columns=[0,1].map(k=>{
    const a=b.slice(),z=b.slice();a[k]-=eps;z[k]+=eps;
    const x=transfer(P,a,sub).differences,y=transfer(P,z,sub).differences;
    return y.map((v,i)=>(v-x[i])/(2*eps));
  });
  return {columns,det:columns[0][0]*columns[1][1]-columns[0][1]*columns[1][0]};
}
module.exports={compress,transfer,tangent};
