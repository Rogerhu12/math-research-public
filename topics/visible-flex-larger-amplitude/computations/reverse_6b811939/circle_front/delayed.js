'use strict';const {step}=require('../three_moment_polar_metric'),{capCircle}=require('./circle_leaf');
const primitive=[0],ng=256;for(let i=0;i<ng;i++){const t=i/ng,h=1/ng;primitive.push(primitive[i]+h*(step(t)[0]+4*step(t+h/2)[0]+step(t+h)[0])/6);}
function integ(x){if(x<=0)return 0;if(x>=1)return x-.5;const i=Math.min(ng-1,Math.floor(x*ng)),z=i/ng,h=x-z;return primitive[i]+h*(step(z)[0]+4*step(z+h/2)[0]+step(x)[0])/6;}
function delayed(t,a,low,opt){const [m,d,gamma]=opt,x=(t-m)/d,[S,der]=step(x),v=1-(1+gamma)*S,vv=-(1+gamma)*der/d,phi=t-(1+gamma)*d*integ(x),z=capCircle(phi,a,low);return{alpha:z.alpha*v,dAlpha:z.dAlpha*v*v+z.alpha*vv,p:z.p,phi,v};}
module.exports={delayed};