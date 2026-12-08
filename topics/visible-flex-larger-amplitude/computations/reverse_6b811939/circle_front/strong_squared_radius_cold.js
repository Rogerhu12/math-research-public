'use strict';
const Strong=require('./delayed_window_cold'),G=require('./alpha_metric'),
  W=require('./two_mode_meridian_word'),F=require('../mirror_full_collar/fixed_refine'),
  {make,fit}=require('./squared_radius_gauss_band');
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
function initial(Q=256,N=256) {
  const word=W.parameters(F.x,{...F.base,alpha:[1.28,...F.base.alpha.slice(1)]});
  word.circleLow=1.28/(.88**2*3.4);word.switchLeaf=[.185,.32,.48,.52,.645];
  const g=G.create(word),raw=new Map(),cut=g.at(g.summary().zeroK.tau+.00004).s;
  const baseline=Strong.run(1.28,7,18,({s,r,X,U,Vcols,Bcols,Ccols,A})=>{
    if(s<cut-1e-12||s>cut+.72)return;
    let lo=0,hi=12;
    for(let k=0;k<58;k++){let t=(lo+hi)/2;if(g.at(t).s<s)lo=t;else hi=t;}
    const {p,K}=g.at((lo+hi)/2);
    const xy=X.map((x,j)=>{
      const u=U[j],a=A[j],v=Vcols.map(z=>z[j]),b=Bcols.map(z=>z[j]),c=Ccols.map(z=>z[j]);
      return [dot(x,x)/2,dot(x,u),r*dot(x,v),dot(u,u)+dot(x,a),r*(dot(u,v)+dot(x,b)),r*r*(dot(v,v)+dot(x,c))];
    });
    raw.set(s,{s,r,p,K,xy});
  },Q,N);
  const full=[...raw.values()].sort((a,b)=>a.s-b.s),end=full.findIndex(row=>row.s>=cut+.65-1e-12);
  if(end<1)throw Error('positive cap return is outside the grid');
  return {raw:full.slice(0,end+1),baseline};
}
function design(raw,steps=10,opt={}){
  const defs=[...Array.from({length:4},(_,i)=>['A',i,0]),...Array.from({length:4},(_,i)=>Array.from({length:5},(_,j)=>['w',i,j])).flat()];
  const train=raw.filter((_,i)=>i%2===0||i===raw.length-1),E=make(train,defs,2);
  const cfg={sub:2,endWeight:30,curvWeight:.2,Ccap:3.55,mu:.007,...opt};
  const x0=defs.map(()=>0),out=fit(E,x0,steps,cfg),full=make(raw,defs,1);
  return {defs,history:out.history,initial:full(x0,{...cfg,sub:4}).summary,fine:full(out.coeff,{...cfg,sub:4}).summary};
}
module.exports={initial,design};
if(require.main===module){const z=initial(),o=process.argv[3]?JSON.parse(process.argv[3]):{};
  console.log(JSON.stringify({baseline:z.baseline,start:z.raw[0].s,end:z.raw.at(-1).s,
    result:design(z.raw,process.argv[2]===undefined?10:+process.argv[2],o)}));}
