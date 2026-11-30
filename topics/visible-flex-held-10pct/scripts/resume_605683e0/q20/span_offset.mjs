// Attach one new physical span to an accepted nonlinear truncated BVP, with a removable additive residual.
export function attachSpan(t,target,prior,budget,report,save){
  const active=prior.length-1,depth=active+1,shift=Array.from(prior[active]);
  let states=[...prior.map(v=>Array.from(v)),Array(2*target.length).fill(0)],lambda=0,step=.125;
  // At lambda=0 the outermost residual of the new zero span is -prior[active].
  // The zero field has exactly zero nonmean flow and satisfies the new far Robin condition.
  let result;
  while(lambda<1){
    const test=Math.min(1,lambda+step),offset=test===1?null:shift.map(x=>(1-test)*x);
    let sol,error;
    try{
      sol=t.atPhysicalTruncation(depth,()=>t.withTemporaryOffset(active,offset,
        ()=>t.solve(target,{initial:states,maxIterations:budget,tolerance:1e-9,
          progress:(r,field)=>{if(field&&r.iteration%4===0)save({active,depth,lambda:test,previous:lambda,iteration:r,states:field});}})));
      if(!sol.converged)error='Original stopping tolerance exceeded at this temporary forcing';
    }catch(e){error=String(e);}
    report({event:error?'rejected_spatial_offset':'accepted_spatial_offset',source_depth:active,depth,lambda:test,previous:lambda,
      complete_unforced_new_domain:test===1&&!error,residual:sol?.normalizedResidual,minA:sol?.minA,
      minD:sol?.minD,original_error:error,iterations:sol?.history.length});
    if(error){
      step=(test-lambda)/2;
      if(step<2**(-15))return {last:lambda,error};
    }else{
      states=sol.states;lambda=test;result=sol;
      save({scope:"accepted temporary interface continuation",active,depth,lambda:test,states,
        residual:sol.normalizedResidual,minA:sol.minA,minD:sol.minD,history:sol.history},`accepted-offset-${active}-${test}.json.gz`);
      step=Math.min(1-lambda,2*step);
    }
  }
  return {last:1,solution:result};
}
