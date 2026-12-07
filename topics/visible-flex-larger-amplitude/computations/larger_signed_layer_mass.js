'use strict';
/** Positive curvature-mass coordinate C=r mean_q(1/R), R=-1/n.
 * The mean is always in material arclength q relative to dphi. At the planar
 * waist C=1. Recovery of R0 is scalar and strictly monotone while R>0.
 */
const {reciprocalV8,changeToReciprocal}=require('./larger_signed_layer_reciprocal.js');
const {initialState,refine}=require('./larger_signed_layer_refine.js');
const {physicalWord}=require('./larger_signed_layers.js');
const {primitiveReconstruct}=require('./larger_signed_layer_primitive.js');
function curvatureMassV8(word,j,ord){
 const c=reciprocalV8(word,j,ord),n=2*j+1,N=c.Z.length;
 function recover(x,y,p){
  const g=c.g.val(x),r=g[0],w=c.waist(p),v=new Float64Array(N),m=new Float64Array(N),I=y[0]/r;
  if(!(I>0))throw Error('nonpositive curvature mass');
  let lo=Infinity,hi=-Infinity;
  for(let i=0;i<N;i++){for(let k=0;k<j;k++){v[i]+=c.Z[i][k]*y[k+1];m[i]+=c.S[i][k]*y[j+k+1];}lo=Math.min(lo,v[i]);hi=Math.max(hi,v[i]);}
  let a=Math.max(-lo,1/I-hi),b=1/I-lo,x0=(a+b)/2;
  for(let k=0;k<36;k++){let f=-I,A=0;for(let i=0;i<N;i++){let t=v[i]+x0,z=w.rho[i]/(N*c.g.rs*t);f+=z;A+=z/t;}
   if(Math.abs(f)<4e-15*Math.max(1,I))break;if(f>0)a=x0;else b=x0;let z=x0+f/A;x0=z>a&&z<b?z:(a+b)/2;}
  return {g,w,R0:x0,R:v.map(a=>a+x0),V:m};}
 function field(t,y,p,jac=false){const a=recover(t,y,p),r=a.g[0],pr=a.g[1],K=a.g[2],z=Float64Array.from(y);z[0]=a.R0;
  let f=jac?c.fieldJac(t,z,p):c.field(t,z,p),G=0,Ac=new Float64Array(j+1),d=new Float64Array(n);
  for(let i=0;i<N;i++){const R=a.R[i],V=a.V[i],w=a.w.rho[i]/(N*c.g.rs),v=-c.g.E*pr*w;
   if(!jac){G+=v*(K*R+V*V/R);continue;}const inv=w/(R*R),kR=v*(K-V*V/(R*R)),kV=v*2*V/R;
   Ac[0]+=inv;d[0]+=kR;for(let h=0;h<j;h++){Ac[h+1]+=inv*c.Z[i][h];d[h+1]+=kR*c.Z[i][h];d[j+h+1]+=kV*c.S[i][h];}}
  if(!jac){f[0]=G;return f;}f[0]=d;for(let k=0;k<n;k++){const d0=f[k][0],s=d0/Ac[0];f[k][0]=-s/r;for(let h=1;h<=j;h++)f[k][h]-=s*Ac[h];}return f;}
 const paramJac=(t,y,p)=>{let a=Array.from({length:n},()=>new Float64Array(p.length));for(let i=0;i<p.length;i++){if(i>=j-1&&i<2*j-1)continue;
 let e=1e-6,h=Float64Array.from(p),l=Float64Array.from(p);h[i]+=e;l[i]-=e;let u=field(t,y,h),v=field(t,y,l);for(let k=0;k<n;k++)a[k][i]=(u[k]-v[k])/(2*e);}return a;};
 function boundary(p){let a=c.boundary(p),cap=c.capAt(p),w=c.waist(p);a[0]=0;
 for(let i=0;i<N;i++)a[0]+=c.g.tip.R*w.rho[i]*cap.trace(1,w.qs[i])[2]/(N*c.g.rs);return a;}
 return {...c,recover,field,fieldJac:(t,y,p)=>field(t,y,p,true),paramJac,boundary,
 left:(y,p)=>{let a=c.left(y,p);a[0]=y[0]-1;return a;},
 right:(y,p)=>{let a=boundary(p);return y.slice(1).map((v,i)=>v-a[i+1]);}};
}
function toCurvatureMass(z){
 const c=reciprocalV8(z.word,z.j,z.order),w=c.waist(z.p),N=c.Z.length;
 const Y=z.Y.map((row,t)=>{let y=Array.from(row),s=0;for(let i=0;i<N;i++){let R=y[0];for(let k=0;k<z.j;k++)R+=c.Z[i][k]*y[k+1];s+=w.rho[i]/(N*c.g.rs*R);}y[0]=c.g.val(z.x[t])[0]*s;return y;});return {...z,Y};}

function run(o={},report=console.log){
 const initial=initialState(),useExact=o.radial!=='legacy';
 if(useExact)initial.word={...initial.word,radial_solver:'gauss16'};
 let z=toCurvatureMass(changeToReciprocal(initial));
 for(const spec of (o.levels||'9:8,12:9,16:10').split(',')){
  const [j,order]=spec.split(':').map(Number);
  let f=refine(z,j,order,{model:curvatureMassV8,nodes:Number(o.nodes||111),step:.7,tol:6e-9,its:9});
  z=f.state;
  const c=curvatureMassV8(z.word,j,order),physical=physicalWord(z,Number(o.angles||57),
   Number(o.cells||380),Number(o.capCells||135),curvatureMassV8,primitiveReconstruct);
  const Ccap=c.boundary(z.p)[0],Cshoulder=z.Y.at(-1)[0];
  report({word:z.word,j,order,history:f.history,Ccap,Cshoulder,
   physicalHoopMeanResidual:-(Cshoulder-Ccap)/c.g.tip.R,physical});
  if(o.state)require('fs').writeFileSync(o.state+'-'+j+'.json',JSON.stringify(z));
 }
 return z;
}
if(require.main===module){
 const argv=process.argv.slice(2),o={};for(let i=0;i<argv.length;i+=2)o[argv[i].replace(/^--/,'')]=argv[i+1];
 run(o,v=>console.log(JSON.stringify(v)));
}
module.exports={curvatureMassV8,toCurvatureMass,run};
