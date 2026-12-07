'use strict';
/** Fixed intrinsic word, nonlinear Darboux disk and signed Gauss–Codazzi shoulder.
 * The initial continuation frees the first optical length. All stages following
 * initialState() restore the literal length below and freeze the whole metric.
 * The reported collocation defects and reconstructed Cartesian metric are sampled.
 */
const {nativeV8,physicalWord}=require('./larger_signed_layers.js');
const {followOne}=require('./larger_signed_layer_branches.js');
const {solveBvp}=require('./larger_block_lobatto.js');
const word={"waist_perimeter_radius":0.8590125446526646,"signs":[-1.4902658845794048,2.739145821936463,2.7844059749835544,-1.8912586296426508],"layers":[0.4247769677384407,0.23993915860099055,0.3152426782388129,0.03494115725860948],"polar_profile":[0,0,0,0],"ramp":0.044};
const startingGap=.4093382921718692;

function initialState(report=null) {
  const options={target:startingGap,j:9,ord:8,ramp:.044,index:0,first:.004,
    step:.008,maximumStep:.032,maxCD:25};
  const ans=followOne(word,options,report);
  if(Math.abs(ans.history.at(-1).gap-startingGap)>1e-8 ||
     Math.abs(ans.state.p.at(-1)-startingGap)>1e-8) throw Error('cold target missed');
  return {...ans.state,word};
}
function interval(knots,t){
  let lo=0,hi=knots.length-1;
  while(hi-lo>1){const m=(lo+hi)>>1;if(knots[m]>t)hi=m;else lo=m;}
  return lo;
}
function refine(z,j,order,options={}){
  const model=options.model||nativeV8;
  const m=model(z.word,j,order),old=model(z.word,z.j,z.order);
  const rate=z.x.map((v,i)=>Array.from(old.field(v,z.Y[i],z.p)));
  const regular=options.nodes||125;
  const nodes=[0,1,...Array.from({length:regular},(_,i)=>i/(regular-1)),
    ...z.x.filter((v,i)=>i%3===0),...m.g.kn];
  for(let i=0;i+1<m.g.kn.length;i++){
    const a=m.g.kn[i],b=m.g.kn[i+1],n=b-a<.09?Math.max(4,Math.ceil((b-a)*210)):1;
    for(let k=1;k<n;k++)nodes.push(a+(b-a)*k/n);
  }
  const x=Array.from(new Set(nodes)).sort((a,b)=>a-b).filter((v,i,a)=>!i||v-a[i-1]>1e-10);
  const oldJ=z.j,common=Math.min(j,oldJ);
  function lift(row){
    const out=Array(2*j+1).fill(0);
    for(let k=0;k<=common;k++)out[k]=row[k];
    for(let k=1;k<=common;k++)out[j+k]=row[oldJ+k];
    return out;
  }
  function predictor(t,derivative=false){
    const a=interval(z.x,t),b=a+1,h=z.x[b]-z.x[a],u=(t-z.x[a])/h,v=u*u*(3-2*u);
    if(derivative)return lift(z.Y[a].map((y,k)=>6*u*(1-u)*(z.Y[b][k]-y)/h+
      (1-4*u+3*u*u)*rate[a][k]+(-2*u+3*u*u)*rate[b][k]));
    return lift(z.Y[a].map((y,k)=>(1-v)*y+v*z.Y[b][k]+h*u*(1-u)*((1-u)*rate[a][k]-u*rate[b][k])));
  }
  let y=x.map(t=>predictor(t)),p=Array(2*j).fill(0);
  for(let k=2;k<=common;k++)p[k-2]=z.p[k-2];
  for(let k=1;k<=common;k++)p[j+k-2]=z.p[oldJ+k-2];
  p[2*j-1]=z.p.at(-1);
  const p0=p.slice(),left=m.left(y[0],p),right=m.right(y.at(-1),p),cache=new Map();
  function offset(t){
    if(!cache.has(t)){
      const dy=predictor(t,true);
      cache.set(t,m.field(t,predictor(t),p0).map((v,k)=>v-dy[k]));
    }
    return cache.get(t);
  }
  let fraction=0,step=options.step||1;const history=[];
  for(let i=0;i<32&&fraction<1&&step>.005;i++){
    const trial=Math.min(1,fraction+step),b=1-trial;
    const cfg=b?{field:(t,r,p)=>{const d=offset(t);return m.field(t,r,p).map((v,k)=>v-b*d[k]);},
      fieldJac:m.fieldJac,paramJac:m.paramJac,left:(r,p)=>m.left(r,p).map((v,k)=>v-b*left[k]),
      right:(r,p)=>m.right(r,p).map((v,k)=>v-b*right[k])}:m;
    try{
      const s=solveBvp(cfg,x,y,p,{iterations:options.its||8,tolerance:options.tol||3e-9});
      if(s.score.max>4e-7)throw Error('excess collocation defect');
      p=Array.from(s.p);y=s.Y.map(row=>Array.from(row));
      history.push([trial,s.score.max,p.at(-1)]);fraction=trial;step=Math.min(1,step*1.55);
    }catch(err){step*=.5;}
  }
  if(fraction<1)throw Error('incomplete fixed-word solve at '+fraction);
  return {state:{word:z.word,x,Y:y,p,j,order},history};
}
function run(options={},report=console.log){
  let z=initialState();
  const levels=(options.levels||'9:8,12:9,16:10').split(',');
  for(const s of levels){
    const [j,ord]=s.split(':').map(Number);
    const t=refine(z,j,ord,{nodes:Number(options.nodes||160),step:Number(options.step||.48),
      its:10,tol:2e-9});
    z=t.state;
    const physical=physicalWord(z,Number(options.angles||49),Number(options.cells||380),Number(options.capCells||122));
    report({word:z.word,j,order:ord,nodes:z.x.length,history:t.history,physical});
    if(options.state)require('fs').writeFileSync(options.state+'-'+j+'.json',JSON.stringify(z));
  }
  return z;
}
if(require.main===module){
  const args=process.argv.slice(2),options={};
  for(let i=0;i<args.length;i+=2)options[args[i].replace(/^--/,'')]=args[i+1];
  run(options,a=>console.log(JSON.stringify(a)));
}
module.exports={word,initialState,refine,run};
