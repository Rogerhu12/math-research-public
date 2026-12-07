'use strict';
/** Design variables for the previously unprescribed physical hoop mean.
 * For each value of the homotopy parameter, solve every retained reciprocal
 * nonconstant rim coefficient, the material curvature mass and the given waist
 * span. The first length and one other input are free. Every trial controls a
 * new metric; only a later fixed-word run tests convergence.
 */
const {solveBvp}=require('./larger_block_lobatto.js');
const {initialState,refine}=require('./larger_signed_layer_refine.js');
const {changeToReciprocal}=require('./larger_signed_layer_reciprocal.js');
const {curvatureMassV8,toCurvatureMass}=require('./larger_signed_layer_mass.js');
const {physicalWord}=require('./larger_signed_layers.js');
const {primitiveReconstruct}=require('./larger_signed_layer_primitive.js');

function mismatch(z){
 const c=curvatureMassV8(z.word,z.j,z.order),cap=c.boundary(z.p)[0];
 return {Cshoulder:z.Y.at(-1)[0],Ccap:cap,
  materialHoopMean:-(z.Y.at(-1)[0]-cap)/c.g.tip.R};
}
function design(z,opt={},report=()=>{}){
 const n=z.p.length,j=z.j,G=opt.gap??z.p.at(-1),cache=new Map();
 const control=opt.control||'first-curvature';
 const baseline=mismatch(z),f0=baseline.Cshoulder-baseline.Ccap;
 function get(p){
  const a=p[n],b=p[n+1],key=a+'|'+b;
  if(cache.has(key))return cache.get(key);
  const layers=z.word.layers.slice(),signs=z.word.signs.slice(),h=z.word.polar_profile.slice();
  layers[0]+=.04*a;
  if(control==='first-curvature')signs[0]+=.3*b;
  else if(control==='second-length')layers[1]+=.05*b;
  else if(control==='cap-center')h[0]+=.025*b;
  else if(control==='cap-ring')h[1]+=.08*b;
  else throw Error('unknown control '+control);
  if(Math.min(...layers)<.015||Math.max(...h.map(Math.abs))>.35)throw Error('invalid trial profile');
  const word={...z.word,layers,signs,polar_profile:h},m=curvatureMassV8(word,j,z.order);
  for(let t=0;t<=40;t++)if(m.g.port.metric(t/40)[3]<=.012)throw Error('cap ellipticity check');
  if(cache.size>6)cache.clear();const v={m,word};cache.set(key,v);return v;
 }
 const ff=(t,y,p)=>get(p).m.field(t,y,p.slice(0,n));
 function pj(t,y,p){
  const a=get(p).m.paramJac(t,y,p.slice(0,n)).map(v=>{const r=new Float64Array(n+2);r.set(v);return r;});
  for(let i=0;i<2;i++){
   if(i===1&&control.startsWith('cap'))continue;
   const eps=3e-5,h=Float64Array.from(p),l=Float64Array.from(p);h[n+i]+=eps;l[n+i]-=eps;
   const u=ff(t,y,h),v=ff(t,y,l);
   for(let k=0;k<a.length;k++)a[k][n+i]=(u[k]-v[k])/(2*eps);
  }
  return a;
 }
 let y=z.Y,p=[...z.p,0,0],fraction=0,step=opt.step||.2,history=[];
 for(let i=0;i<(opt.attempts||52)&&fraction<1&&step>.0008;i++){
  const to=Math.min(1,fraction+step),cfg={field:ff,fieldJac:(t,y,p)=>get(p).m.fieldJac(t,y,p.slice(0,n)),paramJac:pj,
   left:(y,p)=>get(p).m.left(y,p.slice(0,n)),right:(y,p)=>{
    const target=get(p).m.boundary(p.slice(0,n));
    return [...y.slice(1).map((v,k)=>v-target[k+1]),p[n-1]-G,300*(y[0]-target[0]-(1-to)*f0)];
   }};
  try{
   const s=solveBvp(cfg,z.x,y,p,{iterations:opt.iterations||12,tolerance:opt.tolerance||4e-8});
   if(s.score.max>2e-7)throw Error('defect '+s.score.max);
   y=s.Y.map(r=>Array.from(r));p=Array.from(s.p);fraction=to;step=Math.min(.4,step*1.4);
   const entry={fraction,defect:s.score.max,controls:p.slice(n),gap:p[n-1]};history.push(entry);report(entry);
  }catch(e){report({trial:to,error:String(e)});step*=.5;}
 }
 const state={...z,word:get(p).word,Y:y,p:p.slice(0,n)};
 return {state,history,fraction,baseline,final:mismatch(state)};
}
function initial(opt={}){
 const a=initialState();a.word={...a.word,radial_solver:'gauss16'};
 let z=toCurvatureMass(changeToReciprocal(a));
 return refine(z,Number(opt.j||9),Number(opt.order||8),{model:curvatureMassV8,
  nodes:Number(opt.nodes||80),step:.7,tol:8e-9,its:9}).state;
}
function run(opt={},report=console.log){
 const fs=require('fs'),z=opt.input?JSON.parse(fs.readFileSync(opt.input,'utf8')):initial(opt);
 if(opt.initial)fs.writeFileSync(opt.initial,JSON.stringify(z));
 const a=design(z,opt,report);
 const physical=physicalWord(a.state,Number(opt.angles||57),Number(opt.cells||365),
  Number(opt.capCells||125),curvatureMassV8,primitiveReconstruct);
 report({word:a.state.word,j:a.state.j,order:a.state.order,fraction:a.fraction,
  baseline:a.baseline,final:a.final,physical});
 if(opt.state)fs.writeFileSync(opt.state,JSON.stringify(a.state));
 return a;
}
if(require.main===module){const argv=process.argv.slice(2),o={};for(let i=0;i<argv.length;i+=2)o[argv[i].replace(/^--/,'')]=argv[i+1];run(o,v=>console.log(JSON.stringify(v)));}
module.exports={design,initial,mismatch,run};
