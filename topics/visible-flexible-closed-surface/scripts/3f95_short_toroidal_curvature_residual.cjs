'use strict';
// Each second fundamental entry is unchanged after any literal tangent
// combination is subtracted from the physical second derivative.
function sylvester(K,J,kappa=8.65){
 const {pt,sub,add,mul,scale,div,sq}=K,zero=pt(0);
 const dot=(a,b)=>a.reduce((s,x,i)=>add(s,mul(x,b[i])),zero);
 const cross=(a,b)=>a.map((_,i)=>sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3])));
 const mid=q=>q[0]/2+q[1]/2,mdot=(x,y)=>x.reduce((s,z,j)=>s+z*y[j],0);
 const cut=(a,b)=>{const v=[Math.max(a[0],b[0]),Math.min(a[1],b[1])];if(v[0]>v[1])throw Error('inconsistent equal normal forms');return v};
 const [,v,u,a,b,d]=J,N=cross(u,v),ar2=dot(N,N);
 if(ar2[0]<=0)return -Infinity;
 const ar=K.ball(Math.sqrt(ar2[0])-2e-13,Math.sqrt(ar2[1])+2e-13);
 if(ar[0]<=0||sq(pt(ar[0]))[1]>ar2[0]||sq(pt(ar[1]))[0]<ar2[1])return -Infinity;
 const n=N.map(x=>div(x,ar)),V=v.map(mid),U=u.map(mid),E=mdot(V,V),F=mdot(U,V),G=mdot(U,U),det=E*G-F*F;
 if(!(det>0))return -Infinity;
 function normal(q){
   const Q=q.map(mid),p=mdot(Q,V),s=mdot(Q,U),alpha=(G*p-F*s)/det,beta=(E*s-F*p)/det;
   const residual=q.map((x,j)=>sub(sub(x,scale(alpha,v[j])),scale(beta,u[j])));
   return cut(cut(dot(n,q),dot(n,residual)),div(dot(N,residual),ar));
 }
 const l=normal(a),m=normal(b),h=normal(d),ee=dot(v,v),ff=dot(v,u),gg=dot(u,u),K0=K.dec(kappa);
 let margin=Infinity;for(const sig of [-1,1]){
  const xx=add(mul(K0,ee),scale(sig,l)),xy=add(mul(K0,ff),scale(sig,m)),yy=add(mul(K0,gg),scale(sig,h));
  margin=Math.min(margin,xx[0],sub(mul(xx,yy),sq(xy))[0]);
 }
 return margin;
}
module.exports={sylvester};
