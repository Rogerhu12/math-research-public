'use strict';
const C=require('./3f95_strong_waist_moving_equator_physical_cauchy.cjs');
const H=require('./3f95_strong_waist_equator_bearing_physical.cjs');
const S=require('./3f95_strong_waist_paired_base_samples.cjs');
const P=require('./3f95_strong_waist_paired_wing_live.cjs');
const eig=require('./3f95_strong_waist_paired_rayleigh_fixture.cjs').values;
function evaluate(model,base,cfg,times,cache){
 const gen=(m,t,sign,o)=>{const key=[o.end,o.N,o.M,o.degree,o.cells,o.sub,o.b4,t,sign].join('/');
 if(!cache.has(key))cache.set(key,H.produce(m,t,sign,o));return cache.get(key);};
 const data=S.samples(model,0,{}, {...cfg,generator:gen});
 const l=(y,i)=>y.slice(i*3,i*3+3),dk=(y)=>P.shape(y).kv.map(q=>q.val);
 const tag=s=>Math.hypot(...[0,1,2].map(k=>s.label.reduce((a,j,i)=>a+(i%2?-1:1)*s.output[j].y[k]/4,0)));
 let peak=0,K=0,rad=0,area=100,pk,ks,material=0;
 for(const t of times){const d=t===0?data:S.samples(model,t,{}, {...cfg,generator:gen});
 for(let i=0;i<d.output.length;i++){const p=d.output[i],s=p.y,g=data.output[i].y;
 const val=Math.max(...eig(l(s,1),l(s,2),l(g,1),l(g,2)).map(x=>Math.abs(x.lambda)));
 const sh=P.shape(s),cur=Math.max(...sh.kv.map(x=>Math.abs(x.val)));
 if(val>peak){peak=val;pk=[p.j,p.x,p.u,t];}if(cur>K){K=cur;ks=[p.j,p.x,p.u,t];}
 if(t===0)rad=Math.max(rad,Math.hypot(...s.slice(0,3)));area=Math.min(area,sh.area);}
 if(t===1)material=Math.abs(tag(d)-tag(data));}
 return {cfg:{...base,end:cfg.end,alpha:cfg.alpha,arcWidth:cfg.arcWidth},times,peak,K,rad,area,material,pk,ks};
}
function scout(opts={}){
 const model=C.shooting(),base={N:64,M:21,degree:27,cells:25,sub:6,b4:.015,rad:7,ang:17,rs:.337,us:.191,...opts.base},all=[];
 for(const end of opts.ends||[.64,.76,.84,.90,.95,.975]){
  const cache=new Map();
  for(const alpha of opts.alphas||[1,2,3.5])for(const arcWidth of opts.widths||[.45,.85,1.25]){
   const cfg={...base,end,alpha,arcWidth};all.push(evaluate(model,base,cfg,opts.times||[0,.5,1],cache));}
 }return all;
}
module.exports={scout,evaluate};
