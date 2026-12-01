'use strict';
function dot(a,b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
function cross(a,b){return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];}
const add=(a,b,s)=>[a[0]+s*b[0],a[1]+s*b[1],a[2]+s*b[2]],sm=(a,s)=>a.map(z=>z*s);
function surface(y){const x=[y[0],y[1],y[2]],v=[y[3],y[4],y[5]],u=[y[6],y[7],y[8]],c=cross(v,u),area=Math.hypot(...c);
 return {x,v,u,n:c.map(z=>z/area),area};}
function evaluate(p,q){
 const d=add(q.x,p.x,-1),l=dot(d,d),h=dot(p.n,d),mu=2*Math.abs(h)/l,sign=Math.sign(h);
 const tangent=add(d,p.n,-h),fac=2*sign/(l*p.area);
 const point=sm(add(sm(p.n,sign),d,-mu),2/l);
 return {mu,raw:h,length:Math.sqrt(l),dp:[sm(point,-1),sm(cross(p.u,tangent),fac),sm(cross(tangent,p.v),fac)],dq:[point]};
}
function survey(g,limit=8){
 let global=-1,worst=null;const records=[];
 for(let t=0;t<g.time.length;t++){const nodes=g.y[t].map(surface);const best=[];
  for(let j=0;j<nodes.length;j++){const p=nodes[j],pos=g.pos[j],mer=pos[0]+pos[1];
   for(let k=0;k<nodes.length;k++){const other=g.pos[k];
    const m=Math.abs(mer-other[0]-other[1]),m0=Math.min(m,6-m),u=Math.abs(pos[2]-other[2]);
    if(m0<.90&&Math.min(u,2*Math.PI-u)<Math.PI/2)continue;
    const q=nodes[k].x,dx=q[0]-p.x[0],dy=q[1]-p.x[1],dz=q[2]-p.x[2],l=dx*dx+dy*dy+dz*dz;
    if(l<.0025||l>2.25)continue;
    const v=2*Math.abs(dx*p.n[0]+dy*p.n[1]+dz*p.n[2])/l;
    if(v>global){global=v;worst=[t,...pos,...other,Math.sqrt(l)];}
    if(limit&&(best.length<limit||v>best[best.length-1].val)){best.push({t,j,k,val:v});
      best.sort((a,b)=>b.val-a.val);if(best.length>limit)best.pop();}
   }}
  records.push(...best);}
 return {max:global,upper_reach_from_pair:1/global,where:worst,records};
}
function fixture(){
 const p=[1,.3,.1,.23,.14,.8,-.2,1.12,.01],q=[-.4,.67,-.1,.3,-.7,.4,.2,1.3,-.6],
 a=p.map((_,i)=>.2*Math.cos(.8*i)),b=p.map((_,i)=>Math.sin(2.1*i)),h=2e-6;
 const m=evaluate(surface(p),surface(q)),fd=(evaluate(surface(p.map((v,i)=>v+h*a[i])),surface(q.map((v,i)=>v+h*b[i]))).mu-
 evaluate(surface(p.map((v,i)=>v-h*a[i])),surface(q.map((v,i)=>v-h*b[i]))).mu)/(2*h);
 const d=m.dp.flat().reduce((s,v,i)=>s+v*a[i],0)+dot(m.dq[0],b);
 if(Math.abs(fd-d)>1e-9)throw Error('nonlocal normal contact derivative');return Math.abs(fd-d);
}
module.exports={surface,evaluate,survey,fixture};
