"use strict";
function makeBank(create,ng=3){
 const ys=Array.from({length:57},(_,i)=>(i+.31)/57*.0776-.0388);for(const ll of [-1,1])for(let j=0;j<4;j++)for(const v of [.00714,.16,.46,.5,.524,.68,.99286])ys.push(ll*(j+v)*.0097);
 for(const y of [.009594,.0096,-.00278,.005])ys.push(y);ys.sort((a,b)=>a-b);
 const phases=Array.from({length:9},(_,i)=>Math.PI*i/8),api=create({ys,phases,held:false,ng});
 const nx=47,tr=[],te=[];for(let i=0;i<nx;i++){const s=(i+.46)/nx,x=.111+.309*s,r=api.ring(x),rows=phases.map((_,j)=>r.jets[j].map(([P,V,U,A,B,C],l)=>[P[0]-x,P[2],...V,...U,...r.target[l]]));(i%2?te:tr).push([s,rows]);}
 return {tr,te,ys,phases,ng};
}
function rotationSolve(bank,spans=10){
 const L=.309,p=5,knots=[...Array(6).fill(0),...Array.from({length:spans-1},(_,i)=>(i+1)/spans),...Array(6).fill(1)],n=spans-1;
 function bases(s){let b=knots.slice(0,-1).map((v,j)=>v<=s&&s<knots[j+1]?1:0),d=b.map(()=>0);for(let k=1;k<=5;k++){let v=[],w=[];for(let i=0;i<b.length-1;i++){const h=knots[i+k]-knots[i],l=knots[i+k+1]-knots[i+1];v.push((h?(s-knots[i])*b[i]/h:0)+(l?(knots[i+k+1]-s)*b[i+1]/l:0));w.push((h?k*b[i]/h:0)-(l?k*b[i+1]/l:0));}b=v;d=w;}return [b.slice(3,-3),d.slice(3,-3).map(q=>q/L)];}
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
 function solve(A,b){let m=b.length,T=A.map((x,i)=>[...x,b[i]]);for(let i=0;i<m;i++){let k=i;for(let j=i+1;j<m;j++)if(Math.abs(T[j][i])>Math.abs(T[k][i]))k=j;[T[i],T[k]]=[T[k],T[i]];const q=T[i][i];if(Math.abs(q)<1e-23)throw Error("rank");for(let h=i;h<=m;h++)T[i][h]/=q;for(let j=0;j<m;j++)if(i!==j){const q=T[j][i];for(let h=i;h<=m;h++)T[j][h]-=q*T[i][h];}}
  return T.map(v=>v[m]);}
 function obs(grids,co,j,power,peak,reg=0){const a=Array.from({length:n},()=>Array(n).fill(0)),v=Array(n).fill(0);let worst=0,site=null,average=0,count=0;
 for(const group of grids)for(const [s,rows] of group){const [b,d]=bases(s),ang=dot(b,co),vel=dot(d,co),ca=Math.cos(ang),si=Math.sin(ang);
  for(let y=0;y<rows[j].length;y++){const [dx,z,Vx,Vy,Vz,Ux,Uy,Uz,E,F,G]=rows[j][y],u=Vx+(ca-1)+vel*z,w=Vz+si-vel*dx,vm2=u*u+Vy*Vy+w*w,fx=u*Ux+Vy*Uy+w*Uz,ed=vm2-E,fd=fx-F,k=F/E,gper=G-k*F;
   const a0=ed/E,a1=(fd-k*ed)/Math.sqrt(E*gper),a2=(k*k*ed-2*k*fd)/gper,R=(Math.abs(a0+a2)+Math.hypot(a0-a2,2*a1))/2;
   if(R>worst){worst=R;site=[s,bank.ys[y],ed,fd];}
   average+=R*R;count++;if(!power)continue;
   const signed=(a0+a2)>=0?1:-1,angle=.5*Math.atan2(signed*2*a1,signed*(a0-a2)),c=Math.cos(angle),h=Math.sin(angle),pv=c/Math.sqrt(E)-k*h/Math.sqrt(gper),pu=h/Math.sqrt(gper);
   const wa=2*signed*(pv*pv*(-u*si+w*ca)+pv*pu*(-si*Ux+ca*Uz)),wv=2*signed*(pv*pv*(u*z-w*dx)+pv*pu*(z*Ux-dx*Uz)),J=b.map((bi,i)=>wa*bi+wv*d[i]);
   const wt=(Math.min(1.3,R/peak))**power+1e-8;for(let i=0;i<n;i++){v[i]-=wt*J[i]*R;for(let l=0;l<=i;l++)a[i][l]+=wt*J[i]*J[l];}
  }}
 for(let i=0;i<n;i++){a[i][i]+=reg;for(let l=0;l<i;l++)a[l][i]=a[i][l];}return {worst,site,rms:Math.sqrt(average/count),d:power?solve(a,v):null};}
 const phases=[];
 for(let j=0;j<bank.phases.length;j++){let c=Array(n).fill(0);const initial=[obs([bank.tr],c,j,0),obs([bank.te],c,j,0)],log=[];let old=initial;
 for(let st=0;st<14;st++){let best=null;for(const power of [2,8,24,64]){const o=obs([bank.tr],c,j,power,old[0].worst,.00002);for(const alpha of [1,.5,.25,.125,.0625,.03125]){
 let q=c.map((v,i)=>v+alpha*o.d[i]);const sm=Math.max(...q.map(Math.abs));if(sm>.00055)q=q.map(v=>v*.00055/sm);
 const tr=obs([bank.tr],q,j,0),te=obs([bank.te],q,j,0);
 if(tr.worst<old[0].worst-2e-13&&te.worst<old[1].worst-2e-13&&(!best||Math.max(tr.worst,te.worst)<Math.max(best.a.worst,best.b.worst)))best={a:tr,b:te,q,power,alpha};}}
 if(!best)break;c=best.q;old=[best.a,best.b];log.push([best.power,best.alpha,old[0].worst,old[1].worst]);}
 phases.push({t:bank.phases[j],initial:initial.map(q=>[q.worst,q.site]),final:old.map(q=>[q.worst,q.site]),controls:c,log});
 }
 return {spans,phases};
}
function run(){const parent=require("./3f95_r262_spatial_wing_jet_table.cjs"),successor=require("./3f95_r262_spatial_wing_ring_rotations.cjs"),out=rotationSolve(makeBank(parent.create,3),10),raw=out.phases.map(v=>v.controls.map(z=>Math.round(z*2**40)));
 const maximum=(g,k)=>Math.max(...g.phases.map(z=>Math.max(...z[k].map(a=>a[0]))));return {accepted:out.phases.map(v=>v.log.length),parent:maximum(out,"initial"),final:maximum(out,"final"),matchesLiteral:JSON.stringify(raw)===JSON.stringify(successor.controls),steps:out.phases.map(v=>v.log)};}
if(typeof module!=="undefined")module.exports={makeBank,rotationSolve,run};
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run()));
