/* Finite Mobius/physical cosine conversion and numerical evaluation of R484.
 * Conversion uses Taylor coefficients of disk automorphisms, not an angle DFT.
 * The cap solver evaluates all retained physical coefficients. Its high-column
 * Jacobian preconditioner is explicitly approximate, with R484's paid norm bound.
 * No finite projection here is declared to solve the full infinite problem. */
export function mobiusCosineMatrix(sourceDegree,targetDegree,a){
 const rows=Array.from({length:targetDegree+1},()=>new Float64Array(sourceDegree+1));
 let f=new Float64Array(targetDegree+1);f[0]=1;rows[0][0]=1;
 for(let j=1;j<=sourceDegree;j++){
  const g=new Float64Array(targetDegree+1);g[0]=-a*f[0];
  for(let n=1;n<=targetDegree;n++)g[n]=a*g[n-1]+f[n-1]-a*f[n];
  for(let n=0;n<=targetDegree;n++)rows[n][j]=g[n];f=g;
 }
 return rows;
}
export function projectPhysicalScalarNodes(nodes,degree=30,warp=.43){
 const U=mobiusCosineMatrix(nodes[0].length-1,degree,-warp),e=degree+1;
 return nodes.map(node=>Array.from({length:2*e},(_,j)=>{
  const q=j<e?0:1,k=j%e;let v=0;for(let n=0;n<node.length;n++)v+=U[k][n]*node[n][q];return v;
 }));
}
export function makeMobiusScalarBoundary(scalarPolarPort,opts={}){
 const degree=opts.degree??30,warp=opts.warp??.43,physicalDegree=opts.physicalDegree??128,pad=opts.pad??5,
 e=degree+1,p=physicalDegree+1,P=mobiusCosineMatrix(degree,physicalDegree,warp),
 U=mobiusCosineMatrix(physicalDegree+pad,degree,-warp);
 let identityDefect=0;for(let i=0;i<e;i++)for(let j=0;j<e;j++){let v=0;for(let n=0;n<p;n++)v+=U[i][n]*P[n][j];identityDefect=Math.max(identityDefect,Math.abs(v-(i===j?1:0)));}
 const records=[];
 function boundary(row,Y,sign,jac=false){
  const input=Array.from({length:p},(_,n)=>{let v=0;for(let j=0;j<e;j++)v+=P[n][j]*Y[j];return v;});
  const o={w:row.w,north:sign<0,pad,volterraSteps:opts.volterraSteps??120};
  if(jac){o.jacobianLowBlock=opts.jacobianLowBlock??8;o.lowPad=opts.lowPad??5;}
  const z=scalarPolarPort(input,o),values=new Float64Array(e),J=jac?Array.from({length:e},()=>new Float64Array(e)):null;
  for(let i=0;i<e;i++)for(let n=0;n<z.pFull.length;n++)values[i]+=U[i][n]*z.pFull[n];
  if(jac){
   const JP=Array.from({length:p},()=>new Float64Array(e));
   for(let n=0;n<p;n++)for(let k=0;k<p;k++){const a=z.J[n][k];if(!a)continue;for(let j=0;j<e;j++)JP[n][j]+=a*P[k][j];}
   for(let i=0;i<e;i++)for(let n=0;n<p;n++)for(let j=0;j<e;j++)J[i][j]+=U[i][n]*JP[n][j];
  }
  if(records.length<100)records.push({north:sign<0,jac,d0:z.d0,normalizedDefect:z.normalizedDefect,volterraChange:z.volterraChange,maxRelativeTangentResidual:z.maxRelativeTangentResidual});
  return {values,J,cap:z};
 }
 return {boundary,identityDefect,P,U,records};
}
