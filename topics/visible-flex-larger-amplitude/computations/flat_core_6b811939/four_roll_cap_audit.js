'use strict';
// Independent differentiation of the actual Cartesian polar development
// through the overhang. Material x is the original conformal disk radius.
// No division by dr/ds or by an angular normal curvature.
const P=require('./four_roll_positive_port');
function audit(cap,Q=96,N=1000){
 const tables=Array.from({length:2*N+1},(_,i)=>{let x=i/(2*N);return [cap.metric(x),cap.coeff(x)];});
 let max=0,C=0,worst=[],frame=0;const h=1/N;
 for(let a=0;a<=Q;a++){
  const q=Math.PI*a/(2*Q),cs=tables[0][1].map((_,j)=>Math.cos(2*j*q)),ss=cs.map((_,j)=>Math.sin(2*j*q));
  const y=new Float64Array(36),v=new Float64Array(36),k1=new Float64Array(36),k2=new Float64Array(36),k3=new Float64Array(36),k4=new Float64Array(36),c=Math.cos(q),s=Math.sin(q);
  y.set([0,c,-s,0,0,-s,-c,0,0,-c,s,0],0);y.set([0,s,c,0,0,c,-s,0,0,-s,-c,0],12);y[27]=1;
  function data(i){const [L,t]=tables[i],f=[L,0,0,0,0,0,0];for(let j=0;j<t.length;j++){
   const m=2*j,l=t[j][0]*cs[j],b=t[j][1]*ss[j];f[1]+=l;f[2]+=b;f[3]-=m*t[j][0]*ss[j];f[4]+=m*t[j][1]*cs[j];f[5]-=m*m*l;f[6]-=m*m*b;}return f;}
  function d(x,f,k){const [L,l,m,u,v,uu,vv]=f;
   for(let j=0;j<36;j+=12){for(let b=0;b<=8;b+=4){let i=j+b;k[i]=L*x[i+1];k[i+1]=L*l*x[i+3];k[i+2]=L*m*x[i+3];k[i+3]=-L*(l*x[i+1]+m*x[i+2]);}
    k[j+5]+=L*u*x[j+3];k[j+6]+=L*v*x[j+3];k[j+7]-=L*(u*x[j+1]+v*x[j+2]);
    k[j+9]+=L*(2*u*x[j+7]+uu*x[j+3]);k[j+10]+=L*(2*v*x[j+7]+vv*x[j+3]);k[j+11]-=L*(2*u*x[j+5]+2*v*x[j+6]+uu*x[j+1]+vv*x[j+2]);}}
  let f=data(0);
  for(let i=0;i<N;i++){let m=data(2*i+1),g=data(2*i+2);d(y,f,k1);for(let j=0;j<36;j++)v[j]=y[j]+h*.5*k1[j];d(v,m,k2);
   for(let j=0;j<36;j++)v[j]=y[j]+h*.5*k2[j];d(v,m,k3);for(let j=0;j<36;j++)v[j]=y[j]+h*k3[j];d(v,g,k4);
   for(let j=0;j<36;j++)y[j]+=h*(k1[j]+2*k2[j]+2*k3[j]+k4[j])/6;f=g;
   const r=(i+1)*h*g[0],column=(k,d=1)=>[y[k]*d,y[12+k]*d,y[24+k]*d],T=column(1),V=column(4,1/r),dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],
    nu=[T[1]*V[2]-T[2]*V[1],T[2]*V[0]-T[0]*V[2],T[0]*V[1]-T[1]*V[0]],e=dot(T,T),p=dot(T,V),z=dot(V,V),det=dot(nu,nu),iv=1/Math.sqrt(det),l=g[1]*dot(nu,column(3))*iv,b=dot(nu,column(5,1/r))*iv,n=dot(nu,column(8,1/(r*r)))*iv,H=(l*z+n*e-2*b*p)/(2*det),K=(l*n-b*b)/det,
    G=Math.abs((e+z)/2-1)+Math.hypot((e-z)/2,p);
   if(G>max){max=G;worst=[(i+1)*h,q,e-1,p,z-1];}C=Math.max(C,Math.abs(H)+Math.sqrt(Math.max(0,H*H-K)));
   for(let j=0;j<3;j++)frame=Math.max(frame,Math.abs(V[j]-y[12*j+2]));
  }
 }return {Q,N,wholeGram:max,curvature:C,angularFrame:frame,worst};
}
module.exports={audit};
if(require.main===module){let [chart='ordinary',J='7',nr='16',Q='96',N='1000']=process.argv.slice(2);if(chart==='near')chart=0;
 const cap=P.positiveCap('n',+J,+nr,chart).cap;console.log(JSON.stringify({chart,J:+J,nr:+nr,collocation:cap.defect,...audit(cap,+Q,+N)}));}
