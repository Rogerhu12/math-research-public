'use strict';
const J=require('./joint_ray_world'),{radial}=require('./smooth_radial_fields'),{make}=require('./coherent_d2_strip'),{patch}=require('./coherent_mirror_patch');
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
function measure(data,model,options={}){const Q=options.Q||data.Q,part=options.part||1,strip=make(data),P=patch(strip,model,options),times=new Set(data.gs.map(r=>r.s));
 for(let j=1;j<data.gs.length;j++)for(let k=1;k<part;k++)times.add(data.gs[j-1].s+(data.gs[j].s-data.gs[j-1].s)*k/part);
 for(let j=0;j<127;j++)times.add(P.t0+(P.t1-P.t0)*(j+.321)/127);
 let C=data.base.world.Cpre,D=data.base.hardD,G=data.base.world.Gpre,S=data.base.hardS,ak=0,ag=0,s2=0,n=0,pk=[0],pc=null,pg=null,rms=0;
 for(const t of [...times].sort((a,b)=>a-b)){const f=P.at(t),o=model.at(t);
  for(let i=0;i<=Q/4;i++){const q=2*Math.PI*i/Q,[X,u,v,A,B,Cq]=f(q),e=dot(u,u),h=dot(u,v),g=dot(v,v),cross=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]],dd=dot(cross,cross),nu=cross.map(z=>z/Math.sqrt(dd)),l=dot(nu,A),m=dot(nu,B),k=dot(nu,Cq),K=(l*k-m*m)/dd,H=(g*l-2*h*m+e*k)/(2*dd),cur=Math.abs(H)+Math.sqrt(Math.max(0,H*H-K)),di=Math.abs(K-o.K),x=e/(o.h*o.h)-1,y=g-1,z=h/o.h,gm=Math.abs((x+y)/2)+Math.hypot((x-y)/2,z);if(!(dd>0&&Number.isFinite(gm)))throw Error('invalid reconstructed surface');
    D=Math.max(D,2*Math.hypot(...X));S=Math.min(S,-dot(X,nu));if(cur>C){C=cur;pc=[t,q];}if(gm>G){G=gm;pg=[t,q];}if(di>pk[0])pk=[di,t,q,K,o.K];if(t<=P.t1+1e-12&&(i===0||i===Q/4)){ak=Math.max(ak,di);ag=Math.max(ag,gm);}s2+=di*di;rms+=gm*gm;n++;
 }}return{N:times.size,Q,part,sub:options.sub||32,D,C,CD:C*D,G,ratio:data.base.world.waistMark*data.base.world.D/D,support:S,peakC:pc,peakG:pg,peakK:pk,rmsK:Math.sqrt(s2/n),axisK:ak,axisGram:ag,minDenom:P.minDenom};}
module.exports={measure};
