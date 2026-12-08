'use strict';
const D=require('./gauss_area_dirichlet'),V=require('./gauss_area_check'),A=require('./gauss_area_potential'),H=require('./gauss_area_control'),step=t=>t<=0?0:t>=1?1:1/(1+Math.exp(1/t-1/(1-t)));
function budget(z,bd,g,s0,pre,o){
 const m=V.model(z,bd,g,s0,o),L=bd.span,N=Math.max(256,o.rad||640),dy=1/N,ub=bd.ub,sc=bd.rimR/Math.sqrt(1-ub*ub),integ=new Float64Array(N+1);
 const yn=i=>i===0?0:i===N?1:1-.985*(1-i/N)**3-.015*(1-i/N);
 function rate(y){if(y<2e-8)return 0;const u=1-L*y*y;return 2*L*y*u*(m.lambda(u)-1/(1-u*u));}
 for(let j=N;j>0;j--){const y=yn(j),h=y-yn(j-1);integ[j-1]=integ[j]-h*(rate(y)+4*rate(y-h/2)+rate(y-h))/6;}
 const axes=[[0,0],[0,0]],low=[1e6,1e6,1e6];let C=0,worst=[],Q=o.Qbud||37,circ=0,maxr=0;
 for(let j=1;j<=N;j++){const h=yn(j)-yn(j-1),y=yn(j)-h/2,f=y*y,u=1-L*f,r=sc*Math.exp((integ[j]+integ[j-1])/2)*Math.sqrt(1-u*u),lm=m.lambda(u),K=1/(lm*r*r),ds=2*L*y*lm*r*h,b=m.bands(f);maxr=Math.max(maxr,r);
 for(let a=0;a<Q;a++){const ph=Math.PI*a/(2*(Q-1)),v=m.coord(f,ph,[],b),sn=Math.sqrt(Math.max(0,v.S)),ca=Math.cos(v.alpha),sa=Math.sin(v.alpha),n=v.A/(r*sn*v.w),mixed=(ca*v.bpp+sa*v.S)/(r*sn*v.w),l=(K+mixed*mixed)/n,c=(l+n)/2+Math.hypot((l-n)/2,mixed);
 if(c>C){C=c;worst=[u,ph,r,l,n,mixed];}low[0]=Math.min(low[0],v.w);low[1]=Math.min(low[1],v.S/(1-u*u));low[2]=Math.min(low[2],v.A/(1-u*u));
 if(a===0||a===Q-1){const ax=axes[a===0?0:1];ax[0]+=ds*v.z;ax[1]-=ds*sn;}}}
 const rim=[0,pre.field.n.length/4].map((j,k)=>[pre.field.V[12*j+k],pre.field.V[12*j+2]]),zshift=(rim[0][1]+rim[1][1]-axes[0][1]-axes[1][1])/2,seams=axes.map((a,i)=>[a[0]-rim[i][0],a[1]+zshift-rim[i][1]]);
 return {zshift,poleD:2*Math.abs(zshift),maxr,C,worst,seams,low};}
function word(x,j=9,N=56,qn=256,sn=360,budgetIt=true){const o={upper:x[0],c:x[1],start:x[2],width:x[3],extra:.0035,bends:x.slice(4,7),sigma:x[7],angularWidth:x[10]||.28,turn:x.slice(11,14)},
 sh=H.run(qn,sn,o),bd=A.boundary(sh.pre,j,2*qn),cfg={width:.002,logs:x.slice(8,10),scales:[.45,.75,1]},z=D.run(bd,sh.g,sh.summary.cut,j,N,2*j+3,cfg),b=budgetIt?budget(z,bd,sh.g,sh.summary.cut,sh.pre,cfg):null;
 return {g:z.qGap,qr:z.qGapRms,d:z.lowGap,cap:b,hard:sh.summary,fit:z.hist.at(-1)};}
module.exports={budget,word};