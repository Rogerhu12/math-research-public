'use strict';
function transfer(k,t){const w=k*t*t;let C,S,dS;if(Math.abs(w)<1e-5){C=1-w/2+w*w/24-w*w*w/720;S=t*(1-w/6+w*w/120-w*w*w/5040);dS=t**3*(-1/6+w/60-w*w/1680);}else{const a=Math.sqrt(Math.abs(k));C=k>0?Math.cos(a*t):Math.cosh(a*t);S=(k>0?Math.sin(a*t):Math.sinh(a*t))/a;dS=(t*C-S)/(2*k);}return {C,S,dS};}
function evolve(rows,init,N){let y=init.r,p=init.p,L=0;const steps=[];for(let i=1;i<rows.length;i++){
 const u=rows[i-1],v=rows[i],dt=v.t-u.t,t=dt*(u.h+v.h)/2,k=(u.k+v.k)/2,{C,S,dS}=transfer(k,t),yp=C*y+S*p,pp=-k*S*y+C*p;
 steps.push([C,S,k,dt,pp,-k*yp,-t*S*y/2+dS*p,-(S+k*dS)*y-t*S*p/2]);y=yp;p=pp;L+=t;}
 const Jacob=[0,1,2].map(i=>new Float64Array(N));if(N)for(let o=0;o<3;o++){let a=Number(o===0),b=Number(o===1),e=Number(o===2);const g=Jacob[o];for(let j=steps.length-1;j>=0;j--){const [C,S,k,dt,yh,ph,yk,pk]=steps[j],A=(a*yh+b*ph+e)*dt/2,B=(a*yk+b*pk)/2;for(const node of [rows[j],rows[j+1]]){for(let l=0;l<node.ids.length;l++)g[node.ids[l]]+=A*node.dh[l]+B*node.dk[l];}[a,b]=[a*C-b*k*S,a*S+b*C];}}return {v:[y,p,L],d:Jacob};}
function attach(evalWorld,{modes=3,count=8,weight=.10,positions=[.5,.75,1],velocityWeight=.3}={}){
 return (data,x,needs,options)=>{if((data.Q/4)%count!==0)throw Error("ray count must divide angular quadrant");const size=needs?data.nb:0,store=[];let idx=0;
 const r=evalWorld(data,x,needs,{...options,axw:0,kw:options.kw||1e-12,checkK(t,k,rows,dk,ids){if(options.checkK)options.checkK(t,k,rows,dk,ids);const station=data.gs[idx++],R=station.rs,F=data.ff;let av=0;for(const [i,v] of R)av+=v*x[i*F+F-2];const h=station.radialMetric.A*Math.exp(av/2),dH=needs?new Float64Array(ids.length):[];if(needs)for(let i=0;i<R.length;i++)dH[i*F+F-2]=h*R[i][1]/2;const real=Array.from({length:count+1},(_,j)=>{const z=rows[Math.round((rows.length-1)*j/count)],a=Math.sqrt(z.E);return {t,h:a,k:z.kk,ids,dh:needs?z.jE.map(x=>x/(2*a)):[],dk:z.jK};});store.push({real,goal:{t,h,k,ids,dh:dH,dk}});}});
 const src=options.ax0,pole=data.base.sPole,s0=data.release;const rank=[];let penalty=0,mx=0;const rec=[];
 for(const fraction of positions){const top=s0+fraction*(pole-s0);const part=store.filter(z=>z.goal.t<=top+1e-12),rs=part.map(z=>z.goal),last=rs.at(-1);
 if(fraction===1)rs.push({t:pole,h:1,k:last.k,ids:last.ids,dk:last.dk,dh:needs?last.dh.map(()=>0):[]});
 const goal=evolve(rs,src,size),samples=[];
 for(let q=0;q<=count;q++){const a=part.map(z=>z.real[q]),last=a.at(-1);if(fraction===1)a.push({t:pole,h:1,k:last.k,ids:last.ids,dk:last.dk,dh:needs?last.dh.map(()=>0):[]});samples.push(evolve(a,src,size));}
 const worst=[0,0,0];for(let k=0;k<=modes;k++)for(let j=0;j<3;j++){let v=0;const grad=new Float64Array(size),weights=(j===1?velocityWeight:1)*weight/Math.sqrt(positions.length);
 for(let q=0;q<=count;q++){const f=(q===0||q===count?.5:1)*(k?2:1)*Math.cos(k*q*Math.PI/count)/count,s=samples[q];v+=f*(s.v[j]-goal.v[j]);worst[j]=Math.max(worst[j],Math.abs(s.v[j]-goal.v[j]));if(needs)for(let i=0;i<size;i++)grad[i]+=f*(s.d[j][i]-goal.d[j][i]);}
 const scale=weights*Math.sqrt(r.mass);rank.push([scale*v,grad.map(g=>scale*g)]);penalty+=weights*weights*v*v;mx=Math.max(mx,Math.abs(v));}
 rec.push({t:rs.at(-1).t,worst,radialMeshError:[goal.v[0],goal.v[1]]});}
 r.obj+=penalty;r.rankRows.push(...rank);r.metrics.rayPeak=mx;r.metrics.rayReturn=rec;return r;};}
module.exports={transfer,evolve,attach};