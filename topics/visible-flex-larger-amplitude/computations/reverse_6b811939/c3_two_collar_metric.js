'use strict';
const Caps=require('./c3_cap_height_band'),Polar=require('./threefold_receiver_north'),Spline=require('./c3_frozen_arc_design');
const basis=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]];
function poly(co,t,h){let u=co[5],d=0,dd=0;for(let i=4;i>=0;i--){dd=dd*t+2*d;d=d*t+u;u=u*t+co[i];}return [u,d/h,dd/(h*h)];}
function coefficients(jet,h){const co=Array(6).fill(0);for(let i=0;i<6;i++)for(let j=0;j<6;j++)co[j]+=basis[i][j]*jet[i]*h**(i%3);return co;}
function radialMetric(g,prior,shape,o){
 const c=Caps.input,ls=c.lambda*(c.S[2]-o.south),old=g.L+c.N[2]-o.cut,L=old+ls;
 const cap=(x,cut,sign,la)=>{
  const tab=Polar.scalar({C:x[0],b0:x[1],S:x[2],radial:4096}),ds=tab.ds;
  const cs=tab.rows.slice(1).map((b,i)=>{const a=tab.rows[i];return coefficients([a.r,a.p,-a.K*a.r,b.r,b.p,-b.K*b.r],ds);});
  return t=>{const v=Math.min(x[2],Math.max(cut,t)),i=Math.min(tab.rows.length-2,Math.floor(v/ds)),a=tab.rows[i],b=tab.rows[i+1],u=(v-i*ds)/ds;
    const [r,p,dd]=poly(cs[i],u,ds);return [0,2*Math.log(la*r),0,2*sign*p/(la*r),2*(dd/r-(p/r)**2)/la**2];};
 },south=cap(c.S,o.south,1,c.lambda),north=cap(c.N,o.cut,-1,1);
 const table=g.knots.slice(1).map((v,i)=>{const a=g.knots[i],h=v[0]-a[0],cs=[];
  for(const k of [1,4]){const jet=[...a.slice(k,k+3),...v.slice(k,k+3)],cc=Array(6).fill(0);
   for(let j=0;j<6;j++)for(let m=0;m<6;m++)cc[m]+=jet[j]*h**(j%3)*basis[j][m];cs.push(cc);}return cs;});
 function original(s){
 let i=0,j=g.knots.length-1;while(j-i>1){const m=(i+j)>>1;if(s<g.knots[m][0])j=m;else i=m;}
 const left=g.knots[i][0],h=g.knots[j][0]-left,t=(s-left)/h,k=s<g.L/2?0:1,d=k?s-g.L:s,w=Math.min(1,Math.abs(d)/g.width),
 blend=w**3*(10-15*w+6*w*w),wp=w<1?(k?-1:1)*30*w*w*(1-w)**2/g.width:0,e=g.ends[k],wpp=w<1?60*w*(1-w)*(1-2*w)/g.width**2:0,out=[0,0,0,0,0];
 for(let a=0;a<2;a++){
  const [val,der,dd]=poly(table[i][a],t,h);
  const b=a?e[0]+d*e[1]+.5*d*d*e[2]:0,bd=a?e[1]+d*e[2]:0;
  out[a]=b+blend*(val-b);out[a+2]=bd+wp*(val-b)+blend*(der-bd);if(a)out[4]=e[2]+wpp*(val-b)+2*wp*(der-bd)+blend*(dd-e[2]);
 }return out;}
 const p=Spline.controls(old,13,5),m=Spline.controls(L,o.K,o.J);
 function logs(t,z,model,at){for(const [off,f,d,dd] of model.radial(at)){const a=off/model.d*(model.d+2)+model.d;for(let j=0;j<2;j++){t[j]+=f*z[a+j];t[j+2]+=d*z[a+j];if(j===1)t[4]+=dd*z[a+j];}}}
 return s=>{if(s< -1e-13||s>L+1e-13)throw Error('chart leaves entire receiver');s=Math.max(0,Math.min(L,s));
  const u=s-ls,t=u<0?south(o.south+s/c.lambda):u>g.L?north(c.N[2]-(u-g.L)):original(u);
  if(u>=0)logs(t,prior,p,u);logs(t,shape,m,s);
  const A=Math.exp(t[0]);return [A,Math.exp(t[1]),t[2],t[3],-(.5*t[4]+.25*t[3]*(t[3]-t[2]))/A];
 };
}
module.exports={radialMetric};