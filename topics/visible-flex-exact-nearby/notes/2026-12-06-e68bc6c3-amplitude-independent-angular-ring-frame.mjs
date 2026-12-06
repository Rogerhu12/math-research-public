/* Independent angular construction on each D_m circle.  All numerical values
 * use radians and the conformal time on the same metric as the boundary code.
 * The caller provides the actual HS row functions, and the angular mean solver. */
export function makeRingObserver(kernel, MODE=2) {
 const {meanOnly,vec,basis,rowCalc,hermiteSample,mesh}=kernel;

function angularRing(c,M,r,y,eps,count){let mean=meanOnly(M,r,y,eps),n=c.n,L=Math.PI/MODE,h=L/count,rho=Math.sqrt(1-r.u*r.u);let state=Float64Array.from([0,0,0,1,0,0,0,1,0,0,0,1]),F=[state];
 const dy=(t,Y)=>{let si=Math.sin(MODE*t),co=Math.cos(MODE*t),st=si,ct=co,a=mean,b=0;for(let j=0;j<n;j++){a+=y[j]*ct;b+=y[n+j]*st;let v=st*co+ct*si;ct=ct*co-st*si;st=v;}let q=rho*(1+eps*a),p=rho*eps*b,Z=vec(12);for(let k=0;k<3;k++){let U=Y[k+3],V=Y[k+6],N=Y[k+9];Z[k]=r.w*V;Z[k+3]=r.u*V+p*N;Z[k+6]=-r.u*U+q*N;Z[k+9]=-p*U-q*V;}return Z;};
 for(let j=0;j<count;j++){let t=j*h,Y=state,a=dy(t,Y),b=dy(t+h/2,Y.map((v,k)=>v+h*a[k]/2)),d=dy(t+h/2,Y.map((v,k)=>v+h*b[k]/2)),e=dy(t+h,Y.map((v,k)=>v+h*d[k]));state=Y.map((v,k)=>v+h*(a[k]+2*b[k]+2*d[k]+e[k])/6);F.push(state);}
 let E=F.at(-1),ss=Math.hypot(E[6],E[8]),cb=-E[6]/ss,sb=E[8]/ss,dx=cb*E[0]-sb*E[2],rad0=E[1]*Math.cos(L)/Math.sin(L)-dx;
 for(let row of F){for(let j=0;j<12;j+=3){let x=row[j],z=row[j+2];row[j]=cb*x-sb*z;row[j+2]=sb*x+cb*z;}row[0]+=rad0;}return {F,sb,period:E[7]-Math.cos(L),rad0};}

 return function ringObserver(c,z,nAng=96,radSub=2){
  const M=basis(c.n,c.ma),{R,group}=mesh(z.gamma,c),cache=new Map(),axis=[0];
  function fields(i,t){
   if(!cache.has(i)) cache.set(i,rowCalc(M,R,z.Z,i,z.eps,false));
   const trace=cache.get(i),r=R[i].at(t);
   const y=hermiteSample(z.Z[i],z.Z[i+1],trace.fl,trace.fr,t).y;
   const ring=angularRing(c,M,r,y,z.eps,nAng);
   return {r,y,ring,speed:r.w*r.dt*ring.sb};
  }
  function partial(i,lo,hi){
   if(hi===lo)return 0;
   let s=0;
   for(let j=0;j<radSub;j++){
    const a=lo+(hi-lo)*j/radSub,b=lo+(hi-lo)*(j+1)/radSub;
    s+=(b-a)*(fields(i,a).speed+4*fields(i,(a+b)/2).speed+fields(i,b).speed)/6;
   }
   return s;
  }
  function at(i,t){
   while(axis.length<=i){const j=axis.length-1;axis.push(axis[j]+partial(j,0,1));}
   const {r,y,ring}=fields(i,t),height=axis[i]+partial(i,0,t);
   const rows=ring.F.map(v=>{const a=Array.from(v);a[2]+=height;return a;});
   return {r:{w:r.w,k:r.k,u:r.u,dt:r.dt},modes:Array.from(y),height,period:ring.period,
           sb:ring.sb,rad0:ring.rad0,rows};
  }
  return {at,fields,group,panels:R.length,nAng};
 };
}

