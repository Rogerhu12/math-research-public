'use strict';
const tau=2*Math.PI;
function zLat(b,mu,R){let a=0,N=100,h=b/N,f=t=>Math.sqrt(1-mu*mu*Math.sin(t)**2);for(let i=0;i<N;i++)a+=h*(f(i*h)+4*f((i+.5)*h)+f((i+1)*h))/6;return R*a;}
function at(s,q,mu,R=1){const si=Math.sin(s),co=Math.cos(s),sq=Math.sin(q),cq=Math.cos(q),b=Math.asin(si*sq),cb=Math.cos(b),sb=Math.sin(b),longitude=Math.atan2(si*cq,co),l=longitude/mu,cl=Math.cos(l),sl=Math.sin(l),v=Math.sqrt(1-mu*mu*sb*sb),a=cq/cb,d=co*sq/cb;
 const E=[cl,0,-sl],A=[-mu*sb*sl,v,-mu*sb*cl],N=[v*sl,mu*sb,v*cl],U=E.map((e,i)=>a*e+d*A[i]),T=E.map((e,i)=>-d*e+a*A[i]),X=[R*mu*cb*sl,zLat(b,mu,R),R*mu*(cb*cl-1)],k=v/(R*mu*cb),ell=k*a*a+d*d/(R*R*k),n=k*d*d+a*a/(R*R*k),m=(1/(R*R*k)-k)*a*d;
 return {X,U,T,N,n,m,ell,k,lat:b,longitude};}
function rim(mu=.26,s=.65,Q=512,R=1){if(!(s>0&&s<Math.min(Math.PI/2,Math.PI*mu)&&mu*Math.sin(s)<1))throw Error('outside single regular spindle chart');
 const r=R*Math.sin(s),p=Math.cos(s),K=1/(R*R),n=[],m=[],V=[];let minPhi=Infinity,gs=0,period=0;for(let j=0;j<Q;j++){const d=at(s,tau*j/Q,mu,R);V.push(...d.X,...d.U.map(x=>-x),...d.T,...d.N.map(x=>-x));n.push(d.n);m.push(-d.m);const nq=d.T.map((t,k)=>r*(d.n*t+d.m*d.U[k])),dphi=(d.N[0]*nq[1]-d.N[1]*nq[0])/(1-d.N[2]**2);minPhi=Math.min(minPhi,dphi);period+=dphi*tau/Q;gs+=(1-d.N[2])*dphi*tau/Q;}
 const k=y=>Math.sqrt(1-mu*mu*Math.sin(y)**2)/(R*mu*Math.cos(y)),C=Math.max(k(0),k(s),1/(R*R*k(0)),1/(R*R*k(s))),x=at(s,0,mu,R),y=at(s,Math.PI/2,mu,R),gap=Math.abs(y.X[1]-x.X[0]),DfromGauss=2*y.X[1]+2*(1-mu*Math.sin(s))/C;
 return {tip:{r,p:-p,K},field:{n,m,V},report:{mu,s,R,C,gap,Dmark:5*gap,minPhi,area:gs,areaExact:tau*(1-p),period,axes:[x.X,y.X],CDfloor:2*C*y.X[1]+2*(1-mu*Math.sin(s)),DfromGauss}};}
module.exports={at,rim};if(require.main===module)console.log(JSON.stringify(rim(...process.argv.slice(2).map(Number)).report));