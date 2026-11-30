// Try the native positive root first. A nearby solved physical root is a second initial guess.
function trialMargins(engine,state,p,x) {
  const g=engine.geometry(p,x),M=engine.M,N=engine.N;
  const pcoef=[],target=[];
  for(let j=0;j<M;j++){
    const m=2*(j+1);
    pcoef.push(-m*g.r**3*state[j]/(Math.SQRT2*g.w));
    target.push(engine.orientation*Math.sqrt(12)*engine.mu*state[M+j]/(Math.SQRT2*g.r**4*g.w2));
  }
  let A=Infinity,D=Infinity,S=Infinity;
  for(let n=0;n<N;n++){
    const th=2*Math.PI*n/N;let P=0,Pt=0,L=0;
    for(let j=0;j<M;j++){
      const m=2*(j+1),c=Math.SQRT2*Math.cos(m*th),s=Math.SQRT2*Math.sin(m*th);
      P+=pcoef[j]*s;Pt+=m*pcoef[j]*c;L+=target[j]*c;
    }
    const K=L-Pt,T=2*K+K*K+g.E*P*P;
    A=Math.min(A,1+L+g.w2*Pt);D=Math.min(D,1-g.w2*T);S=Math.min(S,1-g.w2*P*P);
  }
  return {A,D,S};
}
export function guardedEngine(engine,report) {
  let previous=null;
  function root(state,p,x) {
    let rt;
    try {rt=engine.root(state,p,x);}
    catch(error){
      if(!previous)throw error;
      try{rt=engine.root(state,p,x,previous);}
      catch(retry){
        if(!report.firstUnrecovered)report.firstUnrecovered={x,default:String(error),seeded:String(retry),
            default_guess:trialMargins(engine,state,p,x),r:engine.geometry(p,x).r};
        throw retry;
      }
      report.recovered++;
      report.maxRecoveredRelative=Math.max(report.maxRecoveredRelative,rt.err/rt.scale);
      if(!report.firstRecovered)report.firstRecovered={x,r:rt.g.r,default:String(error),
        default_guess:trialMargins(engine,state,p,x),trueMinA:rt.e.minA,trueMinD:rt.e.minD,
        trueMinS:rt.e.minS,rootRelativeResidual:rt.err/rt.scale,iterations:rt.iterations};
    }
    previous=rt.L;return rt;
  }
  function rhs(y,p,x){return engine.rhs(y,p,x,false,root(y,p,x));}
  function step(state,p,x,h){
    const a=rhs(state,p,x),t=new Float64Array(engine.size);
    for(let j=0;j<t.length;j++)t[j]=state[j]+h*a[j]/2;
    const b=rhs(t,p,x+h/2);for(let j=0;j<t.length;j++)t[j]=state[j]+h*b[j]/2;
    const c=rhs(t,p,x+h/2);for(let j=0;j<t.length;j++)t[j]=state[j]+h*c[j];
    const d=rhs(t,p,x+h);
    return Float64Array.from(state,(v,j)=>v+h*(a[j]+2*b[j]+2*c[j]+d[j])/6);
  }
  function rk4(state,p,x,h){
    const lo=Math.min(x,x+h),hi=Math.max(x,x+h);
    const cuts=(p.integrationBreakpoints??[]).filter(v=>v>lo&&v<hi).sort((a,b)=>h>0?a-b:b-a);
    if(!cuts.length)return step(state,p,x,h);
    const grid=[x,...cuts,x+h];let y=state;
    for(let i=1;i<grid.length;i++)y=step(y,p,grid[i-1],grid[i]-grid[i-1]);
    return y;
  }
  return {...engine,root,rk4};
}
