// The column arithmetic matches 950f-tail-subdivision.linearColumn operation by operation.
export function advanceColumns(profiles, mu, modes, steps, Y, splitIntegrationInterval) {
  const k = modes.map(m => m*m-4);
  const nu = modes.map(m => m*m*(m*m-1)/12);
  const logMu = Math.log(mu), root12 = Math.sqrt(12);
  function geometry(g) {
    const lr = Math.log(g.r);
    return [root12*g.drdx*Math.exp(logMu-8*lr-g.logw), g.drdx,
      Math.exp(6*lr+g.logw-logMu), g.r];
  }
  for (const p of profiles) for (let step=0; step<steps; step++) {
    const xs = splitIntegrationInterval(step/steps,(step+1)/steps,p.integrationBreakpoints??[]);
    for (let i=0; i<xs.length-1; i++) {
      const x=xs[i], h=xs[i+1]-x;
      const a=geometry(p(x)), b=geometry(p(x+h/2)), d=geometry(p(x+h));
      for (let j=0; j<modes.length; j++) {
        const [y,z]=Y[j], v=nu[j], nv=k[j];
        const a11=nv*a[1]/a[3], b11=nv*b[1]/b[3], d11=nv*d[1]/d[3];
        const a21=-v*root12*a[1]*a[2], b21=-v*root12*b[1]*b[2], d21=-v*root12*d[1]*d[2];
        const a0=a11*y+a[0]*z, a1=a21*y-a11*z;
        const y2=y+h*a0/2, z2=z+h*a1/2, b0=b11*y2+b[0]*z2, b1=b21*y2-b11*z2;
        const y3=y+h*b0/2, z3=z+h*b1/2, c0=b11*y3+b[0]*z3, c1=b21*y3-b11*z3;
        const y4=y+h*c0, z4=z+h*c1, d0=d11*y4+d[0]*z4, d1=d21*y4-d11*z4;
        Y[j][0]=y+h*(a0+2*b0+2*c0+d0)/6;
        Y[j][1]=z+h*(a1+2*b1+2*c1+d1)/6;
      }
    }
  }
  if (Y.some(v=>!v.every(Number.isFinite))) throw Error('Nonfinite physical linear column');
}

export function stableGraphs({physical, stages, config, idealModeGraph, splitIntegrationInterval,
  release=()=>{}, checkpoint=()=>{}, resume=null}) {
  const {linearFar,linearSteps,spacing,modes:M}=config;
  const ms=Array.from({length:M},(_,j)=>spacing*(j+1)), rho=2**physical.parameters.a;
  if (!(linearFar>stages.rawDepth)) throw Error('Far boundary inside finite tail');
  const graphs=Array.from({length:stages.cells.length+1},()=>new Float64Array(M));
  const gains=Array.from({length:stages.cells.length},()=>new Float64Array(M));
  let Y=ms.map(m=>[1,idealModeGraph(m,physical.parameters.R,physical.parameters.a)]);
  let lastMu=physical.cells[linearFar-1].mu,farNext=linearFar-1,stageNext=stages.cells.length-1;
  if (resume) {
    farNext=resume.farNext;lastMu=resume.lastMu;Y=resume.Y;
    if (resume.partial) {
      stageNext=resume.stageNext;
      if(resume.graphs.length!==graphs.length-stageNext-1 || resume.gains.length!==gains.length-stageNext-1)
        throw Error('Incomplete graph checkpoint');
      for(let j=0;j<resume.graphs.length;j++)graphs[stageNext+1+j].set(resume.graphs[j]);
      for(let j=0;j<resume.gains.length;j++)gains[stageNext+1+j].set(resume.gains[j]);
    }
  }
  for(let n=farNext;n>=stages.rawDepth;n--){
    const c=physical.cells[n];for(const y of Y)y[1]*=lastMu/c.mu;lastMu=c.mu;
    advanceColumns(c.profiles,c.mu,ms,linearSteps,Y,splitIntegrationInterval);
    Y=Y.map(y=>{const norm=Math.hypot(...y);return y.map(v=>v/norm);});
    release();if(n%4===0)checkpoint({farNext:n-1,lastMu,Y});
  }
  if(!resume?.partial)for(let j=0;j<M;j++)graphs.at(-1)[j]=Y[j][1]/(rho*Y[j][0]);
  for(let n=stageNext;n>=0;n--){
    const c=stages.cells[n];Y=Array.from(graphs[n+1],g=>[1,g]);
    advanceColumns(c.profiles,c.mu,ms,Math.max(8,Math.ceil(linearSteps/stages.parts)),Y,splitIntegrationInterval);
    for(let j=0;j<M;j++){
      gains[n][j]=Y[j][0];graphs[n][j]=Y[j][1]/(c.portRatio*Y[j][0]);
      if(!(Math.abs(gains[n][j])>1e-250 && Number.isFinite(gains[n][j]) && Number.isFinite(graphs[n][j])))
        throw Error('Vertical Dirichlet chart at '+n+', mode '+ms[j]);
    }
    if(n%24===0){
      release();
      if(n%96===0||n<144)checkpoint({partial:true,stageNext:n-1,farNext:stages.rawDepth-1,lastMu,Y,
        graphs:graphs.slice(n).map(v=>Array.from(v)),gains:gains.slice(n).map(v=>Array.from(v))});
    }
  }
  return {graphs,gains};
}
