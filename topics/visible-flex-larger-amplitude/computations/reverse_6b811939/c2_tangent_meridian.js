'use strict';
const Cap=require('./circle_front/explicit_flexible_cap');
function make(data){const {u=.33,mu=.83,w0=-.11,w1=.025,w2=0,w3=0,w4=0,rw=1,flat=.009}=data,sc=2*u*(1-u*u),P=Cap.point(1,0,u,sc*sc),angle=Math.asin(P.N[2]),cm=P.shape[1][1],max=192,tab=[[0,0]],dx=1/max;
 function th(x){const c=2*x-1,h=x*(1-x),b=16*h*h,sh=x*x*(3-2*x),d=(3*x*x-2*x)*mu*cm,co=w0+w1*c+w2*(2*c*c-1)+w3*(4*c**3-3*c)+w4*(8*c**4-8*c*c+1);return [sh*angle+mu*cm*x*x*(x-1)+b*co,6*x*(1-x)*angle+d+32*h*(1-2*x)*co+b*(2*w1+8*w2*c+w3*(24*c*c-6)+w4*(64*c**3-32*c))];}
 function pair(x){const t=th(x)[0];return [Math.sin(t),Math.cos(t)];}
 function interval(a,h){const l=pair(a),m=pair(a+h/2),r=pair(a+h);return l.map((v,j)=>h*(v+4*m[j]+r[j])/6);}
 for(let i=0;i<max;i++){const f=interval(i*dx,dx);tab.push(f.map((v,j)=>v+tab[i][j]));}const rb=rw/(1+mu*tab[max][0]),L=mu*rb,Z=flat+L*tab[max][1]-rb*P.F[2];
 function ref(x){const m=Math.min(max-1,Math.max(0,Math.floor(x*max))),d=interval(m*dx,x-m*dx),t=th(x),integr=tab[m].map((a,i)=>a+d[i]),R=rw-L*integr[0],p=Math.sin(t[0]),z=flat+L*integr[1],zp=L*Math.cos(t[0]);return {R,Rp:-L*p,z,zp,E:L*L,theta:t[0],curvature:t[1]/L,K:Math.cos(t[0])*t[1]/(L*R)};}
 const p={...data,meridian:{u,mu,w0,w1,w2,w3,w4,rw,flat},rw,flat,u,nu:mu,W:L,rb,Z};return {p,ref,theta:th};}
module.exports={make};