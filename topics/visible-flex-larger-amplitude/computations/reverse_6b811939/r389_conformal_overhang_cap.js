'use strict';
function polarDonor(a0=.55,cut=1.1795,C=.25,num=3500){
 const h=cut/num,f=(s,y)=>{const [r,p,a,e]=y,g=1/Math.sqrt(1-C*r*r),G=g*g;return [p,-r*G*(G-a*a),r?a*(2*g-p*(1+G))/r:0,s&&r?(s-r)/(s*r):0];},add=(a,b,w)=>a.map((v,k)=>v+w*b[k]);
 let y=[0,1,a0,0],rows=[y],d=[f(0,y)];for(let i=0;i<num;i++){let s=i*h,A=d.at(-1),B=f(s+h/2,add(y,A,h/2)),D=f(s+h/2,add(y,B,h/2)),E=f(s+h,add(y,D,h));y=y.map((v,k)=>v+h*(A[k]+2*B[k]+2*D[k]+E[k])/6);rows.push(y);d.push(f(s+h,y));}
 const [rc,pr,ac,ec]=y,gc=1/Math.sqrt(1-C*rc*rc),kb=rc*rc*gc*gc*(gc*gc-ac*ac),xx=rows.map((y,i)=>i/num*Math.exp(y[3]-ec)),inv=i=>i?rows[i][0]/xx[i]:cut*Math.exp(ec);
 function at(x){x=Math.max(0,Math.min(1,x));let l=0,r=num;while(r-l>1){let k=(l+r)>>1;if(xx[k]<=x)l=k;else r=k;}const hx=xx[r]-xx[l],u=(x-xx[l])/hx,v=u*u*(3-2*u),s=(1-v)*l*h+v*r*h+u*(1-u)*hx*((1-u)*inv(l)-u*inv(r)),t=(s-l*h)/h,z=t*t*(3-2*t);
 const tw=rows[l].map((v,i)=>(1-z)*v+z*rows[r][i]+h*t*(1-t)*((1-t)*d[l][i]-t*d[r][i]));const [rr,p,a]=tw,g=1/Math.sqrt(1-C*rr*rr),la=x?rr/x:inv(0);return [la,g,a,rr,p];}
 function cap(scale=1){return {metric:x=>scale*at(x)[0],coeff:x=>{const [,g,a]=at(x),w=1/scale;return [[w*g**3,0,w*g],[w*g*g*a,-w*g*a,-w*a]];},KAt:x=>{const [,g,a]=at(x);return g*g*(g*g-a*a)/(scale*scale);}};}
 return {a0,cut,C,at,spinMetric(t){const x=Math.sqrt(t),[lambda,g,a,r,p]=at(x),K=g*g*(g*g-a*a),K0=1-a0*a0,B=t>1e-8?(1-p*p)/(r*r):K0,nt=Math.sqrt(B),l=K/nt,K2=C*(2-a0*a0)-a0*a0*K0,base=t>1e-8?(l-nt)/(2*t):K2*lambda*lambda/(4*Math.sqrt(K0)),u=t>1e-8?(p-1)/t:-K0*lambda*lambda/2;return [lambda,p,u,K,(nt+l)/2,base];},r:rc,p:pr,k:kb,n:[rc*gc,-rc*ac],m:[-rc*gc*ac],gamma:gc,cap:(physicalRadius=rc)=>cap(physicalRadius/rc)};
}
function receiverMetric(b,donor){
 const r0=b.r0||1,E=b.E,pr=donor.p,pi=Math.PI,c=b.coeff,m=c.length;
 if(!(E>.12&&E<2.8))throw Error('shoulder length range');
 let integ=pr*2/pi,dp=0;for(let i=0;i<m;i++){let k=i+1;dp+=k*pi*(k%2?-1:1)*c[i];if(k%2)integ+=c[i]*2/(k*pi);}
 const R=r0-E*integ,beta=E*donor.k/R-dp;
 if(!(R>.3&&R<1.8))throw Error('shoulder radius range');
 function at(x){const t=pi*x,s1=Math.sin(t),s3=Math.sin(3*t),c1=Math.cos(t),c3=Math.cos(3*t);let p=pr*Math.sin(t/2)+beta*(s1-3*s3)/(8*pi),I=2*pr/pi*(1-Math.cos(t/2))+beta*(c3-c1)/(8*pi*pi),px=pr*pi*Math.cos(t/2)/2+beta*(c1-9*c3)/8;
 for(let i=0;i<m;i++){const k=i+1,a=k*t,v=c[i];p+=v*Math.sin(a);px+=v*k*pi*Math.cos(a);I+=v*(1-Math.cos(a))/(k*pi);}
 const r=r0-E*I;if(!(r>.25&&Math.abs(p)<.965))throw Error('singular radial slope');return {r,p,K:px/(r*E)};}
 return {E,at,base:b,tip:{R,p:pr,k:donor.k}};}
function mTransfer(g,m,samples=90){const h=1/samples;let a=1,v=0,lo=1,hi=0,rr=0,z=0,km=0,gm=0;
 function data(x){const t=g.at(x),du=g.E/t.r,co=Math.sqrt(1-t.p*t.p),k=t.K*t.r*t.r/(co*co);return [du,t.p,k,co,t.r];}function f(y,z,g){const [rate,p,k]=g;return [rate*(m*z+2*p*k*y),rate*(m*k*y+p*(1+k)*z)];}
 let left=data(0);for(let i=0;i<samples;i++){const middle=data((i+.5)*h),right=data((i+1)*h),A=f(a,v,left),B=f(a+h*A[0]/2,v+h*A[1]/2,middle),C=f(a+h*B[0]/2,v+h*B[1]/2,middle),D=f(a+h*C[0],v+h*C[1],right);a+=h*(A[0]+2*B[0]+2*C[0]+D[0])/6;v+=h*(A[1]+2*B[1]+2*C[1]+D[1])/6;lo=Math.min(lo,Math.abs(a));hi=Math.max(hi,Math.hypot(a,v));rr=Math.max(rr,middle[4]);z+=middle[3]*g.E*h;km=Math.max(km,Math.abs(middle[3]*middle[2]/middle[4]),middle[3]/middle[4]);gm+=h*g.E*middle[3]*middle[4];left=right;}
 return {a,v,amp:hi,peak:km,z,R:rr};}
module.exports={polarDonor,receiverMetric,mTransfer};
