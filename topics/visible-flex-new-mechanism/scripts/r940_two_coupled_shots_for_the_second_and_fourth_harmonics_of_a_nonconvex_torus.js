// Nonconvex rotational torus. Node 18+; no dependencies. Numerical, no interval arithmetic.
function integrate({R,a,h,c,d,e,g,l,V,W,sign,n,N=200,T0=0,record=null}){
 let k=n*n,m=2*n,kk=m*m,step=Math.PI/2/N;
 let init=[0,1,-k*(k+2)/(4*R*(kk-1)),T0,0,1];
 function rhs(t,Z) {
 let [A,Y,P,T,H,I]=Z,x=Math.sin(t),x2=x*x,w=Math.cos(t),r=R+x2*(V+W*x2)+sign*x*(a+x2*(-c+x2*(d+(e+(g+l*x2)*x2)*x2))),p=2*x*(V+2*W*x2)+sign*(a+x2*(-3*c+x2*(5*d+(7*e+(9*g+11*l*x2)*x2)*x2))),u=p*w,v=-h*x;
 if(record && Z && record.take) {record.take=false;let q=2*V+12*W*x2+sign*x*(-6*c+x2*(20*d+(42*e+(72*g+110*l*x2)*x2)*x2)),cur=(-u*h*w+(q*w*w-x*p)*h*x)/Math.pow(u*u+v*v,1.5);record.push([r,h*w,u,v,cur,...Z])}
 let y=((1-k)*u*A-k*v*Y)/r,z=x?-u*y/v:k*u/r;
 let c1=n-1/n,M=c1*c1*A*A+k*Y*Y,G=(1-1/k)*y*y+z*z,L=c1*A*y+n*Y*z;
 let J=(c1*c1*A*y+k*Y*z)/2-u*M/(2*r)-m*L/2;
 let Pp=(J-(kk-1)*u*P-kk*v*T)/r,Tp=x?(-G/4-u*Pp)/v:kk*u*T/r;
 let Hp=((1-kk)*u*H-kk*v*I)/r,Ip=x?-u*Hp/v:kk*u/r;
 return [y,z,Pp,Tp,Hp,Ip];
 }
 let Z=init;for(let i=0;i<N;i++){let t=i*step,s=step/2,add=(a,b)=>Z.map((v,j)=>v+a*b[j]);
 if(record) record.take=true;
 let k1=rhs(t,Z);
 if(i===0){
   let u=sign*a, b=k*u/R, b2=2*k*V/R+k*(k-1)*u*u/(2*R*R);
   let j1=-k*(b*b+b2)/2-k*(V/R-u*u/(2*R*R))-k*k*u*u/(R*R);
   let p2=(j1-(kk-1)*2*V*Z[2]-kk*u*k1[2]+kk*h*T0)/R;
   k1[3]=(b*b2/2+2*V*k1[2]+u*p2)/h;
 }
 let k2=rhs(t+s,add(s,k1)),k3=rhs(t+s,add(s,k2)),k4=rhs(t+step,add(step,k3));
 Z=Z.map((v,j)=>v+step*(k1[j]+2*k2[j]+2*k3[j]+k4[j])/6);
 }
 if(record){record.take=true;rhs(Math.PI/2,Z)}
 return [...Z,T0-Z[3]/Z[5]]
}
const base={R:3.249,h:4.373,a:2.3,V:.146,W:.203,n:2};
function opts(q,sign,N) {
 return sign===1
 ? {...base,N,sign,c:q[0],d:.096,e:-.440,g:.387,l:-1.897}
 : {...base,N,sign,c:q[1],d:q[2],e:.761,g:.035,l:.206};
}
function mismatch(q,N) {
 const p=integrate(opts(q,1,N)), m=integrate(opts(q,-1,N));
 return [p[1],m[1],p[6]-m[6]];
}
function solve(N,seed) {
 const x=seed.slice();
 for(let iter=0;iter<7;iter++){
  const y=mismatch(x,N);
  if(Math.max(...y.map(Math.abs))<1e-12) break;
  const col=x.map((_,i)=>{
   const d=x.slice(),e=x.slice(); d[i]+=1e-6;e[i]-=1e-6;
   const a=mismatch(d,N),b=mismatch(e,N);
   return a.map((v,i)=>(v-b[i])/2e-6);
  });
  const A=col[0],B=col[1],C=col[2],u=-y[0]/A[0];
  const w=(-y[2]-A[2]*u+B[2]*y[1]/B[1])/(C[2]-B[2]*C[1]/B[1]);
  const v=(-y[1]-C[1]*w)/B[1]; x[0]+=u;x[1]+=v;x[2]+=w;
 }
 return x;
}
function geometry(N,q){
 const body=[],T0=integrate(opts(q,1,N))[6], tips=[];
 for(let sign of [1,-1]){
  let record=[],sol=integrate({...opts(q,sign,N),record,T0});
  tips.push(sol.slice(0,4));
  body.push(...record);
 }
 let D=0,k=0,rmin=Infinity,ball=Infinity;
 for(let [r,z,u,v,cur] of body) {
  D=Math.max(D,2*Math.hypot(r,z));
  k=Math.max(k,Math.abs(cur));rmin=Math.min(rmin,r);
  for(let [R,Z] of body) for(let s of [1,-1]){
   let x=R-r,y=s*Z-z,den=2*Math.abs(u*y-v*x);
   if(den>1e-17)ball=Math.min(ball,(x*x+y*y)*Math.sqrt(u*u+v*v)/den);
  }
 }
 return {T0,tips,D,rmin,k,ball,ratio:Math.min(ball,rmin,1/k)/D};
}
function main(){
 let x=[-.05,.22,-1.387];
 for(let N of [128,256,512,1024,2048,4096]){
  x=solve(N,x);
  const t=integrate(opts(x,1,N))[6];
  console.log(JSON.stringify({N,x,t,refined:mismatch(x,2*N)}));
 }
 console.log(JSON.stringify(geometry(1024,x)));
}
main();
