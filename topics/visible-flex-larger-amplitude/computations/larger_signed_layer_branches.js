'use strict';
/** Follow the single m=2 branch. The remaining waist harmonics and the disk
 * boundary heights are nonlinear unknowns. Recompute the physical audit at
 * the attained endpoint. Each accepted length change designs a new radial metric.
 */
const {adjustLayer,layerResidual,layerConstraints,startLayer,physicalWord}=require('./larger_signed_layers.js');
const profiles={
  "five": {
    "waist_perimeter_radius": 0.8590125446526646,
    "signs": [
      -2.7796336976811293,
      2.7180162078933794,
      -1.065827253414318,
      0.5463729942915961,
      -1.2457067457027733
    ],
    "layers": [
      0.07745430226437748,
      0.4176797635527328,
      0.03353986267931759,
      0.3217757132276893,
      0.6942990546639674
    ]
  },
  "compact": {
    "waist_perimeter_radius": 0.8590125446526646,
    "signs": [
      2.238739059670205,
      -0.8699993512001211,
      -1.0821511547841163,
      0.9611715401566377
    ],
    "layers": [
      0.4409614623958842,
      0.808519328215657,
      0.19315298201620318,
      0.9712012809260777
    ]
  },
  "lowGain": {
    "waist_perimeter_radius": 0.8590125446526646,
    "signs": [
      -0.9410604460164904,
      2.699895922746509,
      -1.5217999573796988
    ],
    "layers": [
      0.5924034341285005,
      0.7418862213706598,
      0.13347405099875181
    ]
  }
};
function followOne(w,opt={},report=null){let smooth=adjustLayer({...w,polar_profile:[0,0,0,0],ramp:opt.ramp||.035},[2],w.layers.map((_,i)=>i)).word,dh=1e-6,J=smooth.layers.map((v,i)=>{let a=smooth.layers.slice(),b=a.slice();a[i]+=dh;b[i]-=dh;return (layerResidual({...smooth,layers:a},[2])[0]-layerResidual({...smooth,layers:b},[2])[0])/(2*dh);});let ip=opt.index??J.map(Math.abs).indexOf(Math.max(...J.map(Math.abs))),t=opt.first||.004,step=opt.step||.005,last=0,trial=startLayer(smooth,opt.j||7,opt.ord||7,[-1.5*t]),z=null,older=null,oldT=0,history=[];for(let i=0;i<(opt.it||140)&&step>3e-6;i++){try{let a=layerConstraints(trial,t,[],[ip],{iterations:10,tol:3e-9});if(a.stats.res>2e-7)throw Error('defect '+a.stats.res);older=z;oldT=last;z=a.state;last=t;history.push(a.stats);if(report)report(t,a.stats,z);if(t>=(opt.target||.6)-1e-11||a.stats.CD>(opt.maxCD||14))break;step=Math.min(opt.maximumStep||.028,step*1.41);}catch(e){if(!z)throw e;step*=.5;}t=Math.min(opt.target||.6,last+step);if(older){let h=(t-last)/(last-oldT),ex=(u,v)=>u+h*(u-v);trial={...z,p:z.p.map((u,i)=>ex(u,older.p[i])),Y:z.Y.map((r,i)=>r.map((u,k)=>ex(u,older.Y[i][k]))),word:{...z.word,layers:z.word.layers.map((u,i)=>ex(u,older.word.layers[i]))}};}else trial=z;}
 return {word:smooth,initialJac:J,index:ip,state:z,history};}
if(require.main===module){
  const args=process.argv.slice(2),o={};
  for(let i=0;i<args.length;i+=2)o[args[i].replace(/^--/,'')]=args[i+1];
  const name=o.family||'five',word=profiles[name];
  if(!word)throw Error('family must be five, compact or lowGain');
  const options={target:Number(o.gap||.037476943506250006),j:Number(o.modes||6),ord:Number(o.order||6),ramp:Number(o.ramp||(name==='compact'?.03:.035)),maxCD:Number(o.maxCD||14),first:.004,step:.005,maximumStep:Number(o.maxStep||.028)};
  const a=followOne(word,options);
  const endpoint=a.history.at(-1);
  const physical=physicalWord(a.state,Number(o.angles||49),Number(o.cells||360),Number(o.capCells||132));
  if(o.state)require('fs').writeFileSync(o.state,JSON.stringify(a.state));
  const result={family:name,reference:word,smoothed:a.word,index:a.index,target:options.target,endpoint,physical,trace:a.history};
  console.log(JSON.stringify(result,null,2));
}
module.exports={profiles,followOne};
