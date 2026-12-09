'use strict';
const fs=require('fs');
function run(api,opts={}) {
 const {profile,radial,angle,jets,cross,dot,root,n2,div,vp,vm,ex}=api;
 const p=profile(),words=[{my:[1,1],A:[21,10],v:[[36,1000],[36,1000],[25,1000]]},
     {my:api.my,A:[21,10],v:[[3,100],[42,1000],[25,1000]]}];
 const counts=words.map(()=>({visited:0,leaves:0,unknown:0,support:Infinity,actualRaw:Infinity,deepest:0}));let cache=new Map();
 function go(i,b,y0,y1,q0,q1,hem,g,d){
  const o=counts[i];o.visited++;o.deepest=Math.max(o.deepest,d);let key=y0+'/'+y1;
  if(!cache.has(key))cache.set(key,radial(b,p.top,y0,y1));const J=jets(cache.get(key),angle(q0,q1,g),hem,words[i]);let h=Infinity,raw=Infinity;
  for(const t of [-1,1]){
   const [F,U,V]=J.slice(0,3).map(([x,y])=>vp(x,vm(y,ex(t))));const n=cross(V,U),a=root(n2(n)),v=dot(F,n);
   raw=Math.min(raw,v[0]);h=Math.min(h,a[0]>0?div(v,a)[0]:-Infinity);
  }
  if(h>1/64){o.leaves++;o.support=Math.min(o.support,h);o.actualRaw=Math.min(o.actualRaw,raw);return;}
  if(d>=14){o.unknown++;return;}
  if((y1-y0)*4/Math.max(.03,Math.sqrt(y1*(2-y1)))>2*(q1-q0)){let m=(y0+y1)/2;go(i,b,y0,m,q0,q1,hem,g,d+1);go(i,b,m,y1,q0,q1,hem,g,d+1);}
  else{let m=(q0+q1)/2;go(i,b,y0,y1,q0,m,hem,g,d+1);go(i,b,y0,y1,m,q1,hem,g,d+1);}
 }
 for(const b of p.cells){cache.clear();for(let i=0;i<words.length;i++)for(const hem of [-1,1])for(let k=0;k<4;k++)for(let a=0;a<8;a++)go(i,b,b.l,b.u,a/8,(a+1)/8,hem,k,0);}
 return {radialCells:p.cells.length,initialAnglePerQuadrant:8,hemispheres:2,signs:2,allowedDepth:14,counts};
}
module.exports={run};
if(require.main===module){
 const file=require.resolve('./r1470_total_mean_curvature_bracket_tube.js'),m={exports:{}};
 new Function('require','module','exports',fs.readFileSync(file,'utf8')+'\nmodule.exports={profile,radial,angle,jets,cross,dot,root,n2,div,vp,vm,ex,my};')(require,m,m.exports);
 console.log(JSON.stringify(run(m.exports)));
}
