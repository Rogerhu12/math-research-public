// Deterministic second solver for the same finite positive momentum root.
// All default native returns and the original physical admissibility/tolerance are retained.
export function pathEngine(base,diagnostic) {
  const {size,M}=base;
  function root(state,profile,x,guess){
    try{return base.root(state,profile,x,guess);}
    catch(original){
      if(guess)throw original;
      let level=0,step=.5,previous=new Float64Array(M+1);
      let last=null,attempts=0,failure=null;
      while(level<1&&attempts++<96){
        const next=Math.min(1,level+step);
        const y=next===1?state:state.map(v=>v*next);
        try {
          const result=base.root(y,profile,x,previous);
          level=next;previous=result.L;last=result;
          if(level===1)break;
          step=Math.min(1-level,2*step);
        }catch(error){
          failure=String(error);step=(next-level)/2;
          if(step<2**(-18))break;
        }
      }
      if(level!==1){
        const row={event:'unrecovered_inner_root',r:base.geometry(profile,x).r,x,level,attempts,
          original:String(original),last_error:failure,lastA:last?.e.minA,lastD:last?.e.minD};
        diagnostic(row);const error=Error('Positive momentum path reached '+level+'; original '+String(original));
        error.rootPath=row;throw error;
      }
      diagnostic({event:'recovered_inner_root',r:last.g.r,x,attempts,minA:last.e.minA,
        minD:last.e.minD,minS:last.e.minS,relative:last.err/last.scale});
      return last;
    }
  }
  function rhs(s,p,x,detail=false,rt=null){return base.rhs(s,p,x,detail,rt??root(s,p,x));}
  function single(state,p,x,h){
    const a=rhs(state,p,x),t=new Float64Array(size);
    for(let j=0;j<size;j++)t[j]=state[j]+h*a[j]/2;
    const b=rhs(t,p,x+h/2);for(let j=0;j<size;j++)t[j]=state[j]+h*b[j]/2;
    const c=rhs(t,p,x+h/2);for(let j=0;j<size;j++)t[j]=state[j]+h*c[j];
    const d=rhs(t,p,x+h);return Float64Array.from(state,(v,j)=>v+h*(a[j]+2*b[j]+2*c[j]+d[j])/6);
  }
  function rk4(s,p,x,h){
    const lo=Math.min(x,x+h),hi=Math.max(x,x+h);
    const cuts=(p.integrationBreakpoints??[]).filter(v=>v>lo&&v<hi).sort((a,b)=>h>0?a-b:b-a);
    if(!cuts.length)return single(s,p,x,h);
    const g=[x,...cuts,x+h];let y=s;
    for(let i=1;i<g.length;i++)y=single(y,p,g[i-1],g[i]-g[i-1]);return y;
  }
  return {...base,root,rhs,rk4};
}
