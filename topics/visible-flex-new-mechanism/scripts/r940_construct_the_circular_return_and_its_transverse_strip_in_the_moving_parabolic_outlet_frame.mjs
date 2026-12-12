// Geometry of the rigid return and the joined spoke in the moving outlet frame.
export function outletAssembly() {
  const dot=(x,y)=>x.reduce((s,a,i)=>s+a*y[i],0);
  const plus=(x,y)=>x.map((a,i)=>a+y[i]);
  const minus=(x,y)=>x.map((a,i)=>a-y[i]);
  const scale=(x,s)=>x.map(a=>a*s);
  const cross=(x,y)=>x.map((_,i)=>x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3]);
  const size=x=>Math.sqrt(dot(x,x)), unit=x=>scale(x,1/size(x));
  const origin=[0,0,0],N0=[0,0,1],O=[-.175,-.288,-.090],A=unit([45,-968,248]),a=7/4;
  const m=unit([A[0],A[1],0]),u=[-m[1],m[0],0],d=dot(A,O)/Math.hypot(A[0],A[1]);
  const Q=plus(scale(m,d),scale(u,dot(O,u)+Math.sqrt(a*a-O[2]*O[2]-(d-dot(m,O))**2)));
  const D=unit(Q),ell=size(Q),e=scale(minus(Q,O),1/a),t0=cross(A,e);
  let Nf=unit(cross(D,t0)); if(Nf[2]<0)Nf=scale(Nf,-1);
  const beta=Math.atan2(dot(A,Nf),dot(e,Nf)),angle=Math.atan2(size(cross(N0,Nf)),dot(N0,Nf));
  function smooth(t) {
    if(t<=0)return 0;
    if(t>=1)return 1;
    if(t>.9)return 1-smooth(1-t);
    if(t<.1){const y=10*t;return (y**3-y**4/2)/9;}
    return (t-.05)/.9;
  }
  function spoke(t) {
    const s=smooth((t-.02)/.96);
    return {X:scale(Q,t),N:unit(plus(scale(N0,1-s),scale(Nf,s)))};
  }
  function circle(gamma) {
    const eg=plus(scale(e,Math.cos(gamma)),scale(t0,Math.sin(gamma))),t=cross(A,eg);
    return {X:plus(O,scale(eg,a)),T:t,N:plus(scale(eg,Math.cos(beta+gamma)),scale(A,Math.sin(beta+gamma)))};
  }
  return {O,A,a,Q,D,e,t0,Nf,N0,ell,angle,beta,origin,spoke,circle,absBend:2*Math.tan(angle/2)/(.96*.9*ell)};
}