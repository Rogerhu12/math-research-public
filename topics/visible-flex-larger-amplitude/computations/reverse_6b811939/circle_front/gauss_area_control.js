'use strict';
const {material}=require('./material'),{develop}=require('./hard_prefix'),{gates}=require('./circle_order');
const {supportTrace}=require('./polar_full_support');
const step=x=>x<=0?0:x>=1?1:1/(1+Math.exp(1/x-1/(1-x)));
function metric(shape,c=1.30,start=.43,width=.18,N=2048,turn=[]){
 const omega=shape.r*shape.low,vel=s=>{const t=s/(start+width);let v=0;if(t>0&&t<1)for(let i=0;i<turn.length;i++)v+=turn[i]*Math.cos((i+1)*Math.PI*t);return c*Math.exp(v*(t>0&&t<1?Math.exp(4-1/(t*(1-t))):0))*(1-1.5*step((s-start)/width));},end=start+width+.02,ds=end/N,theta=[0],p=[0],r=[shape.r],A=[0];let l=start,h=start+width;
 for(let j=0;j<53;j++){const m=(l+h)/2;if(vel(m)>0)l=m;else h=m;}const root=(l+h)/2;
 for(let i=0;i<N;i++){const s=i*ds,v0=vel(s),vm=vel(s+ds/2),v1=vel(s+ds),thm=theta[i]+ds*(5*v0+8*vm-v1)/24,th1=theta[i]+ds*(v0+4*vm+v1)/6,pm=omega*Math.sin(thm),p1=omega*Math.sin(th1),r1=r[i]+ds*(p[i]+4*pm+p1)/6;
 const wave=(v,t,rr)=>Math.sqrt(Math.max(0,v)/(omega*rr*Math.cos(t)));
 A.push(A[i]+ds*(wave(v0,theta[i],r[i])+4*wave(vm,thm,(r[i]+r1)/2)+wave(v1,th1,r1))/6);
 theta.push(th1);p.push(p1);r.push(r1);}
 function at(s){const i=Math.min(N-1,Math.floor(s/ds)),u=s/ds-i,H=(v,d0,d1)=>(1+2*u)*(1-u)**2*v[i]+u*u*(3-2*u)*v[i+1]+ds*u*(1-u)*((1-u)*d0-u*d1),
 th=H(theta,vel(i*ds),vel((i+1)*ds)),R=H(r,p[i],p[i+1]),P=omega*Math.sin(th),v=vel(s),K=-omega*Math.cos(th)*v/R;
 return {r:R,p:P,K,lapse:1/R,s,proper:s,velocity:v,theta:th};}
 return {end,root,cut:root+.0001,omega,at,action:A.at(-1)};
}
function run(Q=512,N=680,o={}){const sh=material({alpha:1.28,upper:o.upper||3.4,low:1.28/(.88**2*3.4),sigma:o.sigma||.065,width:o.angularWidth||.28,bends:o.bends||[]}),
 g=metric(sh,o.c||1.30,o.start||.43,o.width||.18,o.metricN||3200,o.turn||[]),s=g.root+(o.extra||.0001),pre=develop(sh,g,s,Q,N,16,{samples:Math.max(1,Math.floor(N/38))});
 const gate=gates(pre,128),r=supportTrace(pre),axes=[r.rows[0],r.rows[Q/4]];let C=0,D=0;
 for(const f of pre.samples)for(let i=0;i<Q;i++){const n=f.field.n[i],m=f.field.m[i],l=(f.g.K+m*m)/n;C=Math.max(C,Math.abs((n+l)/2)+Math.hypot((l-n)/2,m));
 D=Math.max(D,2*Math.hypot(...f.field.V.slice(12*i,12*i+3)));}
 return {pre,g,sh,summary:{cut:s,r:pre.tip.r,p:pre.tip.p,K:pre.tip.K,action:g.action,W:sh.W,gap:sh.A-sh.B,G:pre.G,hardWorld2R:D,hardFormC:C,nmin:pre.minN,gate,angle:axes.map(z=>Math.acos(z.N[2])),X:axes.map(z=>z.X),normalPhi:r.report.summary.normalPhiQ}};}
module.exports={metric,run};
if(require.main===module){const [Q=1024,N=1040,c=1.3,start=.43,width=.18,upper=3.4]=process.argv.slice(2).map(Number);console.log(JSON.stringify(run(Q,N,{c,start,width,upper}).summary));}
