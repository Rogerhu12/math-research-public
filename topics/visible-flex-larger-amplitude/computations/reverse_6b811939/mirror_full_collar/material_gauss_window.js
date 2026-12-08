'use strict';
const r=.88,P=Math.PI/2,upper=3.4,low=2.0561/upper,eps=.008;
const beta=x=>x>0?Math.exp(-1/x):0,cut=x=>x<=0?0:x>=1?1:beta(x)/(beta(x)+beta(1-x));
function family(sigma=.065,width=.28,res=8192,angularLow=low){
 const low=angularLow;
 const highMass=P*(1/r-low)/(upper-low),H=highMass+width,mu=(highMass-eps*H/2)/(1-eps),b=H-mu;
 function cumulative(center,width,sd){const dx=2*width/res,x0=center-width,f=t=>Math.exp(-.5*((t-center)/sd)**2)*cut((width-Math.abs(t-center))/(.2*width)),u=[0];for(let i=0;i<res;i++){const x=x0+dx*i;u.push(u[i]+dx*(f(x)+4*f(x+dx/2)+f(x+dx))/6);}const norm=u[res];return q=>{if(q<=x0)return 0;if(q>=center+width)return 1;const i=Math.min(res-1,Math.floor((q-x0)/dx)),x=x0+dx*i,h=q-x;return(u[i]+h*(f(x)+4*f(x+h/2)+f(q))/6)/norm;};}
 const F=cumulative(mu,b,sigma),G=cumulative(H/2,H/2,H/5);
 const n=q=>low+(upper-low)*(1-(1-eps)*F(q)-eps*G(q));return {n,r,H,W:2*(P-H),mu,b,upper,low};}
module.exports={family};
