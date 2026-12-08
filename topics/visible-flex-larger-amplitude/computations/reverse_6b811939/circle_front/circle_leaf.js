'use strict';
// The angular speed of the protected circular waist sector is omega.
const r0=.88,low=2.0561/3.4,omega=r0*low;
function capCircle(t,alpha0=1.5922131657251157,circleLow=low){
 const omega=r0*circleLow;
 const C=alpha0/(r0*r0*circleLow),a=C*r0+omega,b=omega,k=Math.sqrt(a*a-b*b),v=k*t/2;
 if(v>=Math.PI/2)throw Error('first meridional leaf coordinates end');
 const th=2*Math.atan(Math.sqrt((a-b)/(a+b))*Math.tan(v)),co=Math.cos(th),si=Math.sin(th),r=r0+omega*(1-co)/C,p=omega*si,K=-C*omega*co/r,rate=C*r,dp=omega*rate*co;
 const alpha=dp/(1-p*p),ddp=omega*(rate*p*co-rate*rate*si),dAlpha=ddp/(1-p*p)+2*p*dp*dp/(1-p*p)**2;
 return{tau:t,s:th/C,r,p,K,formCap:C,theta:th,alpha,dAlpha};}
module.exports={capCircle,omega};