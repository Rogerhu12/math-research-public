'use strict';

/* Core for a meridian metric alpha(t)^2 dt^2 + f(t)^2 du^2.
   A row of the callback is [alpha, f, f_t]. Controls are the values of
   l_k at the supplied knots. Each l_k is linear in this chart coordinate. */
const nodes=[-.9602898564975363,-.7966664774136267,-.525532409916329,-.1834346424956498,
              .1834346424956498,.525532409916329,.7966664774136267,.9602898564975363];
const weights=[.1012285362903763,.2223810344533745,.3137066458778873,.362683783378362,
               .362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
function integral(a,b,fn) {
  const half=(b-a)/2, mid=a+half;
  let value=0;
  for(let j=0;j<8;j++) value+=weights[j]*fn(mid+half*nodes[j]);
  return value*half;
}
function panels(metric,knots) {
  const f=knots.map(x=>metric(x)[1]), cells=[];
  function density(x){const [alpha,y]=metric(x);return alpha/(y*y);}
  for(let i=0;i+1<knots.length;i++){
    const a=knots[i],b=knots[i+1],w=integral(a,b,density);
    const A=[0,0],B=[0,0],C=[0,0];
    for(let j=0;j<8;j++){
      const t=(1+nodes[j])/2,x=a+(b-a)*t,dx=(b-a)*weights[j]/2;
      const [alpha,y,yt]=metric(x);
      const tail=integral(x,b,density);
      for(let end=0;end<2;end++){
        const s=dx*(end?t:1-t);
        A[end]+=s*alpha*y;B[end]+=s*yt;C[end]+=s*alpha*y*tail;
      }
    }
    cells.push({w,A,B,C});
  }
  return {f,cells};
}
function apply(table,k,l,m0,n0){
  const {f,cells}=table;
  const m=[m0],n=[n0];let p=f[0]**2*m0,h=f[0]*n0;
  for(let i=0;i<cells.length;i++){
    const {w,A,B,C}=cells[i];
    h+=k*w*p+(B[0]-k*k*C[0])*l[i]+(B[1]-k*k*C[1])*l[i+1];
    p-=k*(A[0]*l[i]+A[1]*l[i+1]);
    m.push(p/f[i+1]**2);n.push(h/f[i+1]);
  }
  return {m,n};
}
function transpose(table,k,gm,gn){
  const {f,cells}=table;
  const l=f.map(()=>0);let p=gm.at(-1)/f.at(-1)**2,h=gn.at(-1)/f.at(-1);
  for(let i=cells.length-1;i>=0;i--){
    const {w,A,B,C}=cells[i];
    for(let end=0;end<2;end++)l[i+end]+=-k*A[end]*p+(B[end]-k*k*C[end])*h;
    p+=k*w*h+gm[i]/f[i]**2;h+=gn[i]/f[i];
  }
  return {l,m0:p*f[0]**2,n0:h*f[0]};
}

function inner(t){
  const v=1-t,d=.045,x=v/d,w=Math.sqrt(2-v*v),y=-v*w;
  const y1=-2*(1-v*v)/w,y2=4*v/w-2*v*(1-v*v)/w**3;
  const r=1+.75*y+.2*y**6,ry=.75+1.2*y**5;
  const rv=ry*y1,rvv=ry*y2+6*y**4*y1**2;
  const Fv=x>=1?2*v-d:2*d*x**4*(2.5-3*x+x*x);
  const Fvv=x>=1?2:2*x**3*(10-15*x+6*x*x);
  const rt=-rv,rtt=rvv,zt=-1.25*Fv,ztt=1.25*Fvv;
  const alpha=Math.hypot(rt,zt);
  return {metric:[alpha,r,rt],l:(rt*ztt-zt*rtt)/alpha**3,n:zt/(r*alpha)};
}
function fixture(){
  const errors=[], phaseFields=[];let exactInner=0;
  for(const steps of [24,48,96,192,384]){
    const x=Array.from({length:steps+1},(_,j)=>j/steps).concat([1-.045]).sort((a,b)=>a-b);
    const tab=panels(t=>inner(t).metric,x),l=x.map(t=>inner(t).l);
    const r=apply(tab,0,l,0,inner(0).n);
    errors.push(Math.max(...x.map((t,i)=>Math.abs(r.n[i]-inner(t).n))));
    let h=inner(0).metric[1]*inner(0).n;
    let trueError=0;
    for(let i=1;i<x.length;i++){
      h+=integral(x[i-1],x[i],t=>inner(t).metric[2]*inner(t).l);
      trueError=Math.max(trueError,Math.abs(h/tab.f[i]-inner(x[i]).n));
    }
    if(steps===384)exactInner=trueError;
  }
  const q=Array.from({length:65},(_,j)=>2.1-1.9*j/64);
  const a=.84,R=2.4;
  const f=t=>R+a*Math.cos(t/a);
  const tab=panels(t=>[1,f(t),-Math.sin(t/a)],q);
  const l=q.map(()=>1/a),n=q.map(t=>Math.cos(t/a)/f(t));
  const tor=apply(tab,0,l,0,n[0]);
  const torError=Math.max(...n.map((z,i)=>Math.abs(z-tor.n[i])));
  const linear=t=>.17-.36*t;
  function integrate(k){
    let p=.12*f(q[0])**2,h=-.21*f(q[0]),worst=0;
    const r=apply(tab,k,q.map(linear),.12,-.21);
    function rhs(t,p){const y=f(t);return [-k*y*linear(t),k*p/(y*y)-Math.sin(t/a)*linear(t)];}
    for(let i=1;i<q.length;i++){
      const dt=(q[i]-q[i-1])/8;
      for(let j=0;j<8;j++){
        const t=q[i-1]+j*dt;
        const A=rhs(t,p),B=rhs(t+dt/2,p+dt*A[0]/2);
        const C=rhs(t+dt/2,p+dt*B[0]/2),D=rhs(t+dt,p+dt*C[0]);
        p+=dt*(A[0]+2*B[0]+2*C[0]+D[0])/6;
        h+=dt*(A[1]+2*B[1]+2*C[1]+D[1])/6;
      }
      worst=Math.max(worst,Math.abs(p/f(q[i])**2-r.m[i]),Math.abs(h/f(q[i])-r.n[i]));
    }
    const gm=q.map(t=>Math.cos(3*t)),gn=q.map(t=>Math.sin(1.3*t));
    const dot=(a,b)=>a.reduce((s,z,i)=>s+z*b[i],0);
    const g=transpose(tab,k,gm,gn);
    const lhs=dot(r.m,gm)+dot(r.n,gn),other=dot(q.map(linear),g.l)+.12*g.m0-.21*g.n0;
    return {k,rk4:worst,adjoint:Math.abs(lhs-other)/Math.max(1,Math.abs(lhs),Math.abs(other))};
  }
  for(const k of [3,12,21])phaseFields.push(integrate(k));
  const out={R395_inner_nodal_errors:errors,R395_true_inner_control_error:exactInner,torus_k0_crossing:[Math.min(...n),Math.max(...n)],torus_error:torError,phaseFields};
  if(exactInner>2e-13||torError>2e-13||errors[4]>=errors[1]/40||phaseFields.some(v=>v.rk4>3e-8||v.adjoint>3e-13))throw new Error(JSON.stringify(out));
  return out;
}
module.exports={panels,apply,transpose,fixture,inner};
if(require.main===module)console.log(JSON.stringify(fixture()));
