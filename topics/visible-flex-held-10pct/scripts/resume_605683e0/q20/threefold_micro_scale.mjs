// Change physical geometry before constructing any nonlinear equation or quadrature.
export function scaledMicroTail(template,h,gamma,source) {
  if (!(h>0 && gamma>0 && template.parameters.orientation===1)) throw Error('Invalid scaled microtail');
  const slopeScale=gamma*h, muScale=gamma*h**8, logShift=Math.log(slopeScale);
  const cells=template.cells.map((cell,n)=>{
    const profiles=cell.profiles.map(old=>{
      const profile=x=>{
        const original=old(x);
        return {...original,r:h*original.r,drdx:h*original.drdx,logw:original.logw+logShift,
          ...(original.oldR===undefined?{}:{oldR:h*original.oldR,oldDrdx:h*original.oldDrdx})};
      };
      profile.integrationBreakpoints=[...(old.integrationBreakpoints??[])];
      return profile;
    });
    const actual={...cell,mu:cell.mu*muScale,profiles};
    if(n<48 && !(actual.mu>0))throw Error('Underflow in a required physical cell');
    return actual;
  });
  const parameters={...template.parameters,constructor:'threefold_microtail_scaled_physical_v1',
    sourceMetric:source,horizontalScale:h,verticalOverHorizontalSquared:gamma};
  for(const key of ['rCut','width','rCuff','oldCut'])if(typeof parameters[key]==='number')parameters[key]*=h;
  if(typeof parameters.wCut==='number')parameters.wCut*=slopeScale;
  // Exact algebra: in (Q,pi) coordinates both dr/r and dr*mu/(r^8*w),
  // dr*r^6*w/mu are invariant under these scales. Ideal and finite linear graphs are identical.
  // Physical w² in the complete nonlinear solve is the scaled slope squared.
  let probe=0;
  for(const n of [0,3,7,47]){
    const j=2,old=template.cells[n],fresh=cells[n],g=old.profiles[j](.375),v=fresh.profiles[j](.375);
    const ratioA=(v.drdx/g.drdx)*(fresh.mu/old.mu)*(g.r/v.r)**8*Math.exp(g.logw-v.logw);
    const ratioB=(v.drdx/g.drdx)*(old.mu/fresh.mu)*(v.r/g.r)**6*Math.exp(v.logw-g.logw);
    probe=Math.max(probe,Math.abs(ratioA-1),Math.abs(ratioB-1));
  }
  if(probe>1e-12)throw Error('Transformed stable-column coefficients mismatch: '+probe);
  return {...template,cells,parameters,sourceDefinition:'Fixed nonlinear scaled physical template',linearScaleProbe:probe};
}
