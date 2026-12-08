'use strict';
const S=require('./coherent_d2_strip'),C=require('./local_cartesian_rows'),P=require('./last_positive_port');
const sj=[0,1,0,2,1,0],qj=[0,0,1,0,1,2],turn=(v,c,s)=>[c*v[0]+s*v[1],-s*v[0]+c*v[1],v[2]],mix=(a,b,z)=>a.map((x,k)=>x+(b[k]-x)*z);
function build(base,g,x,cfg,tip,options={}){const cut=options.cut??1.35,finish=cut+(options.width??.17),Q=options.Q??128,gs=[],lo=S.make(base);
 const receipt=P.solve(base,g,x,cfg,tip,{cut,M:options.M??200,J:options.J??13,Q,edgeQ:options.edgeQ??512,sub:2,smooth:options.smooth??4},v=>{const z=g.at(v.t),r={s:v.t,pts:[]};for(let i=0;i<=Q/4;i++){const q=i*2*Math.PI/Q,c=Math.cos(q),s=Math.sin(q),f=v.X[i],u=v.U[i],a=v.A[i];r.pts.push({base:[turn(f,c,s),turn(u.map(x=>x*z.h),c,s),[],turn(a.map((x,k)=>x*z.h*z.h+u[k]*z.h*z.dhLog),c,s)]});}gs.push(r);});
 const pole=receipt.pole,np={s:tip,pts:[]};for(let i=0;i<=Q/4;i++){const q=2*Math.PI*i/Q;np.pts.push({base:[[0,0,pole.height],[-1,0,0],[],[0,0,pole.acc0+pole.acc2*Math.cos(2*q)]]});}gs.push(np);gs.sort((a,b)=>a.s-b.s);const hi=S.make({Q,gs});
 function prepare(t){const z=g.at(t),r=z.r,old=t<finish?lo.prepare(t):null,cap=t>cut?hi.prepare(t):null;return q=>{const c=Math.cos(q),s=Math.sin(q);function jets(fn){return sj.map((d,i)=>turn(fn(q,d,qj[i]),c,s).map(v=>v*r**-qj[i]));}
 let a;if(old){a=jets(old);for(const u of C.support(t,q,base.release,cfg.finish,cfg.nr,cfg.na,r)){const v=x[u.id];for(let k=0;k<6;k++)for(let j=0;j<3;j++)a[k][j]+=v*u.jets[k][j];}}if(!cap)return a;
 const b=jets(cap);if(!old)return b;const w=finish-cut,u=(t-cut)/w,y=u**3*(10+u*(-15+6*u)),dy=30*u*u*(1-u)**2/w,ddy=60*u*(1-u)*(1-2*u)/(w*w),d=b.map((v,i)=>v.map((x,l)=>x-a[i][l])),out=a.map((v,i)=>mix(v,b[i],y));
 for(let j=0;j<3;j++){out[1][j]+=dy*d[0][j];out[3][j]+=2*dy*d[1][j]+ddy*d[0][j];out[4][j]+=dy*d[2][j];}return out;};}
 const times=Array.from(new Set([...base.gs.map(v=>v.s).filter(s=>s<finish),...gs.map(v=>v.s).filter(s=>s>cut&&s<tip),cut,finish])).sort((a,b)=>a-b);
 return{prepare,times,receipt,cut,finish,Q,tip};}
function audit(base,g,w,{Q=128,split=2}={}){let G=base.base.world.Gpre,Cmax=Math.max(base.base.world.Cpre,w.receipt.cap.poleC),D=Math.max(base.base.hardD,2*w.receipt.pole.height),conn=[0],kp=[0],cp=[],gp=[],wg=0,ge=0,ke=0,blend={G:0,C:0,Kgap:0},pre={G:0,C:0},cap={G:0,C:0};const times=w.times;let rings=0;
 for(let i=0;i<times.length;i++){const s=times[i],h=((times[i+1]??w.tip)-s)/split;for(let v=0;v<split;v++){const t=s+v*h,p=w.prepare(t),z=g.at(t);rings++;for(let j=0;j<=Q/4;j++){const q=2*Math.PI*j/Q,a=p(q),o=C.invariants(a,z),K=Math.abs(o.K-z.K),section=t<w.cut?pre:t<=w.finish?blend:cap,ww=h*z.h*z.r*(j===0||j===Q/4?.5:1);
 section.G=Math.max(section.G,o.gram);section.C=Math.max(section.C,o.C);if(section===blend)section.Kgap=Math.max(section.Kgap,K);if(o.gram>G){G=o.gram;gp=[t,q];}if(o.C>Cmax){Cmax=o.C;cp=[t,q];}if(K>kp[0])kp=[K,t,q,o.K,z.K];for(let k=5;k<11;k++)if(Math.abs(o.rows[k])>conn[0])conn=[Math.abs(o.rows[k]),t,q,k-5];D=Math.max(D,2*Math.hypot(...a[0]));wg+=ww;ge+=ww*o.gram**2;ke+=ww*K*K;}}}
 return{rings,Q,G,C:Cmax,sampleDbar:D,sampleCD:D*Cmax,materialOverDbar:base.base.world.waistMark*base.base.world.D/D,rmsGram:Math.sqrt(ge/wg),rmsGauss:Math.sqrt(ke/wg),peakGram:gp,peakC:cp,peakGauss:kp,connection:conn,pre,blend,cap};}
module.exports={build,audit};
