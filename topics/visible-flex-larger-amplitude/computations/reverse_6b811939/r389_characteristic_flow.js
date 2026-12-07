'use strict';
const fs=require('node:fs');
const base=require('./r389_fixed_metric_inverse');
const TAU=2*Math.PI;
function hermite(y,dy,q){
 const n=y.length,h=TAU/n,x=((q%TAU)+TAU)%TAU/h,i=Math.floor(x)%n,t=x-Math.floor(x),j=(i+1)%n;
 const a=2*y[i]-2*y[j]+h*(dy[i]+dy[j]),b=-3*y[i]+3*y[j]-h*(2*dy[i]+dy[j]),c=h*dy[i];
 return [((a*t+b)*t+c)*t+y[i],(3*a*t*t+2*b*t+c)/h];
}
function flowStep(state,fields,d){
 for(let i=0;i<state.q.length;i++){
  const q=state.q[i],a=hermite(fields[0].v,fields[0].dq,q);
  const b=hermite(fields[1].v,fields[1].dq,q+d*a[0]/2);
  const c=hermite(fields[2].v,fields[2].dq,q+d*b[0]/2);
  const e=hermite(fields[3].v,fields[3].dq,q+d*c[0]);
  state.q[i]+=d*(a[0]+2*b[0]+2*c[0]+e[0])/6;
  state.logJ[i]+=d*(a[1]+2*b[1]+2*c[1]+e[1])/6;
 }
}
function liftMap(state){
 const n=state.q.length,h=TAU/n,u=Array.from(state.q,(q,i)=>q-i*h),du=Array.from(state.logJ,z=>Math.exp(z)-1);
 let minDerivative=Infinity,maxDerivative=-Infinity;
 for(let i=0;i<n;i++){
  const j=(i+1)%n,a=2*u[i]-2*u[j]+h*(du[i]+du[j]),b=-3*u[i]+3*u[j]-h*(2*du[i]+du[j]),c=h*du[i];
  const tt=[0,1];if(a){const t=-b/(3*a);if(t>0&&t<1)tt.push(t);}
  for(const t of tt){const d=1+(3*a*t*t+2*b*t+c)/h;minDerivative=Math.min(minDerivative,d);maxDerivative=Math.max(maxDerivative,d);}
 }
 if(!(minDerivative>0))throw Error('interpolated foot map lost orientation');
 const at=q=>{const z=hermite(u,du,q);return [q+z[0],1+z[1]];};
 function inverse(y){
  const k=Math.floor((y-state.q[0])/TAU),target=y-k*TAU;
  let a=0,b=TAU;
  for(let it=0;it<52;it++){const m=(a+b)/2;if(at(m)[0]<target)a=m;else b=m;}
  return (a+b)/2+k*TAU;
 }
 return {at,inverse,minDerivative,maxDerivative};
}
function stats(state){
 const map=liftMap(state);
 return {minJacobian:Math.min(...state.logJ.map(z=>Math.exp(z))),maxJacobian:Math.max(...state.logJ.map(z=>Math.exp(z))),interpolatedMinDerivative:map.minDerivative,interpolatedMaxDerivative:map.maxDerivative};
}
class CharacteristicObserver extends base.ReverseObserver{
 constructor(mapN=256){super(false,true);this.mapN=mapN;this.started=false;this.flowSteps=0;this.skipped=0;}
 init(o){super.init(o);this.flowFT=new base.API.FFT(o.n);}
 velocity(Y,r,K,sign){
  if(K>1e-12)throw Error('positive curvature entered real characteristic flow');
  const a=Math.sqrt(Math.max(0,-K)),v=Y[0].map((R,i)=>-(Y[1][i]+sign*a*R)/r);
  return {v,dq:this.flowFT.op(v,1)};
 }
 step(o){
  if(!this.started){
   if(!(o.K[0]<=1e-12&&o.K[3]<0)){this.skipped++;return;}
   this.started=true;this.turningS=o.s;this.turningK=o.K[0];
   const state=()=>({q:Float64Array.from({length:this.mapN},(_,i)=>TAU*i/this.mapN),logJ:new Float64Array(this.mapN)});
   this.plus=state();this.minus=state();
  }
  for(const [sign,state] of [[1,this.plus],[-1,this.minus]]){
   const fields=o.stages.map((Y,k)=>this.velocity(Y,o.r[k],o.K[k],sign));
   flowStep(state,fields,o.d);
  }
  this.flowSteps++;this.endS=o.s+o.d;
 }
 finish(o){
  if(!this.started)throw Error('no genuine turning node found');
  const plus=liftMap(this.plus),minus=liftMap(this.minus),P=q=>minus.inverse(plus.at(q)[0]),Pi=q=>plus.inverse(minus.at(q)[0]);
  const points=[],derivatives=[],displacements=[];let inverseError=0,reversalError=0;
  const angle=x=>x-TAU*Math.round(x/TAU);
  for(let i=0;i<this.mapN;i++){
   const q=TAU*i/this.mapN,p=P(q),pd=plus.at(q)[1]/minus.at(p)[1];
   points.push(p);derivatives.push(pd);displacements.push(p-q);
   inverseError=Math.max(inverseError,Math.abs(angle(Pi(p)-q)));
   reversalError=Math.max(reversalError,Math.abs(angle(-P(-q)-Pi(q))));
  }
  const rotations=[],orbitCount=4096;
  for(let j=0;j<8;j++){const q=TAU*j/8;let t=q;for(let k=0;k<orbitCount;k++)t=P(t);rotations.push((t-q)/(TAU*orbitCount));}
  return {...super.finish(o),characteristic:{
   definition:'Phi_plus and Phi_minus map turning-circle q to waist q; P=inverse(Phi_minus) o Phi_plus',
   turningS:this.turningS,turningK:this.turningK,endS:this.endS,flowSteps:this.flowSteps,positiveStepsSkipped:this.skipped,mapN:this.mapN,
   plus:stats(this.plus),minus:stats(this.minus),returnDerivative:[Math.min(...derivatives),Math.max(...derivatives)],
   returnDisplacement:[Math.min(...displacements),Math.max(...displacements)],inverseError,reversalError,
   finiteOrbit:{iterations:orbitCount,starts:8,turnsPerIter:rotations},
   plusLift:Array.from(this.plus.q),plusJacobian:Array.from(this.plus.logJ,z=>Math.exp(z)),
   minusLift:Array.from(this.minus.q),minusJacobian:Array.from(this.minus.logJ,z=>Math.exp(z)),
   returnLift:points,returnJacobian:derivatives
  }};
 }
}
function check(){
 const rows=[];
 for(const n of [64,128,256]){
  const h=TAU/n,initial=Array.from({length:n},(_,i)=>(i+.17)*h);
  let constant={q:Float64Array.from(initial),logJ:new Float64Array(n)},v=Float64Array.from({length:n},()=>.37),dq=new Float64Array(n);
  for(let k=0;k<37;k++)flowStep(constant,Array(4).fill({v,dq}),-.8/37);
  const constantError=Math.max(...initial.map((q,i)=>Math.abs(constant.q[i]-q+.296)),...constant.logJ.map(Math.abs));
  const alpha=.73,T=-.8,E=Math.exp(alpha*T),steps=3*n;
  v=Float64Array.from({length:n},(_,i)=>alpha*Math.sin(i*h));dq=Float64Array.from({length:n},(_,i)=>alpha*Math.cos(i*h));
  const sinusoid={q:Float64Array.from(initial),logJ:new Float64Array(n)};
  for(let k=0;k<steps;k++)flowStep(sinusoid,Array(4).fill({v,dq}),T/steps);
  let angleError=0,jacobianError=0;
  for(let i=0;i<n;i++){
   const q=initial[i],exact=2*Math.atan2(E*Math.sin(q/2),Math.cos(q/2)),jj=E/(Math.cos(q/2)**2+E*E*Math.sin(q/2)**2);
   angleError=Math.max(angleError,Math.abs(sinusoid.q[i]-exact));
   jacobianError=Math.max(jacobianError,Math.abs(Math.exp(sinusoid.logJ[i])-jj));
  }
  rows.push({n,steps,constantError,angleError,jacobianError});
 }
 if(rows[2].constantError>1e-11||rows[2].angleError>2e-8||rows[2].jacobianError>1e-6||rows[2].angleError>rows[1].angleError/8)throw Error('exact-flow comparison failed');
 return {kind:'independent_exact_characteristic_flow_checks',rows};
}
function main(){
 const o={j:17,n:512,nr:25,steps:800,mapN:256,start:'',out:'',check:false};
 for(let i=2;i<process.argv.length;i++){const a=process.argv[i].replace(/^--/,'');if(!Object.hasOwn(o,a))throw Error('unknown '+a);if(a==='check')o.check=true;else o[a]=typeof o[a]==='number'?Number(process.argv[++i]):process.argv[++i];}
 if(o.check){console.log(JSON.stringify(check()));return;}
 let mixed=base.INITIAL;
 if(o.start){const input=JSON.parse(fs.readFileSync(o.start,'utf8'));if(input.metricSHA256!==base.metricSHA256||JSON.stringify(input.metricWord)!==JSON.stringify(base.WORD))throw Error('entire metric differs');mixed=input.mixed;}
 if(o.j<mixed.length)throw Error('cannot truncate angular word');
 mixed=Array.from({length:o.j},(_,j)=>mixed[j]||0);
 const observer=new CharacteristicObserver(o.mapN),cfg={j:o.j,n:o.n,nr:o.nr,steps:o.steps,kctrl:base.WORD.kctrl,kedge:base.WORD.kedge,tail:base.WORD.tail,capctrl:base.WORD.cap,alignTurning:true,observer};
 const v=base.model.capToWaist(base.API,[base.WORD.W,...mixed.slice(1)],mixed[0],cfg);
 const result=base.packet(v,mixed,cfg,{kind:'frozen_turning_to_waist_characteristics',characteristic:v.diagnostics.characteristic});
 if(o.out)fs.writeFileSync(o.out,JSON.stringify(result)+'\n');
 const {plusLift,minusLift,plusJacobian,minusJacobian,returnLift,returnJacobian,...summary}=result.characteristic;
 console.log(JSON.stringify({...result,characteristic:summary}));
}
if(require.main===module)main();
module.exports={hermite,flowStep,liftMap,CharacteristicObserver,check};
