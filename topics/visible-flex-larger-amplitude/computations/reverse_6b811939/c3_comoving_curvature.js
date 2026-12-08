'use strict';
const R=require('./c3_transport_ring_jets'),T=require('./c3_coherent_transport_movie'),F=require('./c3_marked_cartesian_collocation'),S=require('./c3_coherent_static_repair');
const spin=(v,h)=>T.rot(v,h),dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
function stations(b,body,r){const t=[0,b.mark,b.L],knots=body.st;
 for(let j=1;j<120;j++)t.push(b.L*j/119);
 for(let i=0;i<knots.length-1;i+=r.stride){t.push(knots[i]);const h=knots[i+1]-knots[i];for(const f of [.2113248654,.5,.7886751346])t.push(knots[i]+f*h);}
 for(const [lo,hi] of r.windows||[])for(let i=0;i<knots.length-1;i++)if(knots[i+1]>=lo&&knots[i]<=hi){for(let j=0;j<r.radial;j++)t.push(knots[i]+(knots[i+1]-knots[i])*j/r.radial);}
 return [...new Set(t)].sort((a,b)=>a-b);}
function scan(b,body,g,o,x,D,options){
 const {Q,ut,offset,goal,margin,columns,K,J}=options,sites=stations(b,body,options),modes=F.dims(J,K,true),rows=[],best=[];let C=b.capC,maxG=0,minSup=Infinity,minArea=Infinity,n=0;
 for(const s of sites){const z=R.ring(b,g,o,x,s,Q,offset),cache=new Map(),worst={s,C:0};
  for(let u=0;u<=ut;u++)for(let j=0;j<Q;j++){const y=z.at(j,u,ut),ob=F.obs(y,z.initial[j]),ip=(j+Q*u/(2*ut))%Q,pp=z.angle(ip);n++;if(ob.C>worst.C)Object.assign(worst,{C:ob.C,u:u/ut,p:z.angle(j),originalP:pp});
   C=Math.max(C,ob.C);maxG=Math.max(maxG,ob.gram);minSup=Math.min(minSup,dot(ob.N,[y[0][0],y[0][1],y[0][2]-2.4]));minArea=Math.min(minArea,ob.area);
   if(!columns||ob.C*D<goal-margin)continue;
   if(!cache.has(ip))cache.set(ip,F.col(s,pp,0,b.L,b.mark,K,modes).map(([id,J])=>[id,J.map(v=>spin(v,-pp))]));
   const der=F.directions(y,ob,z.initial[j]),a=cache.get(ip).map(([id,J])=>[id,der(J)[3]]).filter(v=>Math.abs(v[1])>1e-12),sq=a.reduce((sum,v)=>sum+v[1]**2,0);
   if(sq>1e-18)rows.push({a,sq,hi:goal/D-ob.C,s,p:pp,u:u/ut});
  }best.push(worst);
 }
 best.sort((a,b)=>b.C-a.C);return {rows,C,CD:C*D,maxG,minSup,minArea,n,best:best.slice(0,30),ns:sites.length};}
function bounded(rows,n,limit,sw){
 const x=new Float64Array(n),dual=new Float64Array(rows.length),box=new Float64Array(n);let blocked=0;
 const usable=rows.map(r=>{const room=limit*r.a.reduce((v,p)=>v+Math.abs(p[1]),0);if(1.04*r.hi < -room){blocked++;return false;}return true;});
 for(let it=0;it<sw;it++){
  for(let j=0;j<rows.length;j++)if(usable[j]){const r=rows[j],v=r.a.reduce((v,p)=>v+x[p[0]]*p[1],0)-1.04*r.hi,step=Math.max(-dual[j],v/r.sq);dual[j]+=step;for(const [i,c] of r.a)x[i]-=step*c;}
  for(let k=0;k<n;k++){const y=x[k]+box[k];x[k]=Math.max(-limit,Math.min(limit,y));box[k]=y-x[k];}
 }
 const bad=rows.reduce((v,r)=>Math.max(v,r.a.reduce((w,[i,c])=>w+c*x[i],0)-r.hi),0);
 return {x:Array.from(x),maxCoeff:Math.max(...x.map(Math.abs)),active:dual.filter(v=>v>0).length,blocked,finalLinearGap:bad};}
function correct(b,body,o,x,D,config={},emit=()=>{}){
 const opt={K:72,J:5,goal:9.82,margin:.14,sw:70,Q:32,ut:16,maxWindows:8,half:.055,rounds:3,...config},basis=S.make(b,body,opt.K,opt.J),z=Array(basis.n).fill(0),history=[];
 let geom=body.geom;
 for(let it=0;it<opt.rounds;it++){
  const coarse=scan(b,body,geom,o,x,D,{...opt,columns:false,stride:2,radial:1,windows:[],offset:it%2?.5:0}),windows=[];
  for(const hit of coarse.best){if(windows.length>=opt.maxWindows)break;if(hit.C*D<=opt.goal-.10)break;if(!windows.some(([lo,hi])=>hit.s>=lo&&hit.s<=hi))windows.push([Math.max(0,hit.s-opt.half),Math.min(b.L,hit.s+opt.half)]);}
  const fine=scan(b,body,geom,o,x,D,{...opt,columns:true,stride:5,radial:3,windows,offset:it%2?.25:0}),move=bounded(fine.rows,basis.n,opt.trust||.0007,opt.sw);
  const step=1,mx=move.maxCoeff;for(let k=0;k<z.length;k++)z[k]+=step*move.x[k];
  const h={iteration:it,worstCoarse:coarse.best[0],worstFine:fine.best[0],C:fine.C,maxG:fine.maxG,minSup:fine.minSup,ns:fine.ns,evaluations:coarse.n+fine.n,rows:fine.rows.length,active:move.active,maxCoeff:mx,linearGap:move.finalLinearGap,blocked:move.blocked,windows,step};history.push(h);emit(h);geom=basis.shape(z);
  if(!move.active)break;
 }
 return {world:{...body,geom},history,z};}
module.exports={scan,correct,stations};
