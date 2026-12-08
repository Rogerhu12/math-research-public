'use strict';
const J=require('./joint_ray_world'),{radial}=require('./smooth_radial_fields'),{prepare}=require('./fixed_band_weld'),{material}=require('./material'),{convert}=require('./metric_data');
function gate(x,h){if(x<=0)return[0,0,0];if(x>=1)return[1,0,0];const u=Math.exp(-1/x),v=Math.exp(-1/(1-x)),p=u/(u+v),f=1/x**2+1/(1-x)**2,g=-2/x**3+2/(1-x)**3;return [p,p*(1-p)*f/h,p*(1-p)*((1-2*p)*f*f+g)/(h*h)];}
function build(data,m,x,{rad:radCount=15,nj=11,finish=.96,delta=.13,knownFront=null,pin=null}={}){const start=data.release,core=Array.from(data.gs).filter(z=>z.s<=start+.01).at(-1).s;
 function at(t){const z=m.at(t);let a=0,b=0,ap=0,bp=0,bpp=0;for(const [i,v,f,h] of radial(J.radial,t,start,1.50,data.rad)){const A=x[i*data.ff+data.ff-2],B=x[i*data.ff+data.ff-1];a+=v*A;b+=v*B;ap+=f*A;bp+=f*B;bpp+=h*B;}
 const [y,yd,ydd]=gate((t-core)/delta,delta);bpp=y*bpp+2*yd*bp+ydd*b;ap=y*ap+yd*a;bp=y*bp+yd*b;a*=y;b*=y;const h=z.h,r=z.r,v=h*z.p/r;
 return {r:r*Math.exp(b/2),p:Math.exp((b-a)/2)*(z.p+.5*r*bp/h),h:h*Math.exp(a/2),dhLog:z.dhLog+.5*ap,K:Math.exp(-a)*(z.K+(-v*bp-.5*bpp-.25*bp*bp+.5*ap*(v+.5*bp)+.5*z.dhLog*bp)/(h*h))};}
 const model={at,optical:()=>({first:core+.002})},cols=new Map(),zero=[[0,0,0],[0,0,0],[0,0,0]];J.evalWorld(data,x,false,{observe(t,r,list){cols.set(t,list.map(v=>v.a));}});const basic={...data,J:0,rad:0,nb:0,ff:2,gs:data.gs.map(z=>({...z,rs:[],pts:cols.get(z.s).map((base,i)=>({base,basis:[zero,zero],w:z.pts[i].w}))}))};
 const R=radCount,N=data.Q,bands=[[0,3,.30],[4,7,.25],[8,15,.16],[16,31,.10],[32,N/2,.06]],W=material({alpha:1.28,upper:3,low:1.28/(.88**2*3.4),width:.32,sigma:.16,eps:.008}),z=prepare(require,basic,[],model,W,{R,J:nj,Qfront:1024,steps:1040,bands,fixedLow:pin,knownFront,completeRest:true,cutAt:core+1e-8,end:finish}),d=convert(z.data,model);for(const row of d.gs)row.rs=radial(J.radial,row.s,core,finish,R,.15);
 return {data:d,model,weld:z,core};}
module.exports={build};