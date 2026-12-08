'use strict';
function bell(x){return Math.abs(x)<1?Math.exp(1-1/(1-x*x)):0;}
function integral(f,h){const z=new Float64Array(f.length);for(let i=0;i+2<f.length;i+=2){z[i+1]=z[i]+h*(5*f[i]+8*f[i+1]-f[i+2])/12;z[i+2]=z[i]+h*(f[i]+4*f[i+1]+f[i+2])/3;}return z;}
function step(t,h){if(t<=0||t>=1)return[t<=0?0:1,0,0];const a=Math.exp(-1/t),b=Math.exp(-1/(1-t)),v=a/(a+b);if(!v||v===1)return[v,0,0];const l=1/t**2+1/(1-t)**2,d=-2/t**3+2/(1-t)**3;return[v,v*(1-v)*l/h,v*(1-v)*((1-2*v)*l*l+d)/h**2];}
function graft(g,metric,onset=.255,width=.16,lo=.45,hi=.78,N=2000){const omega=1.28/(.88*3.4),ds=hi/N,rows=[],seen=new Map(),inverse=Array.from({length:513},(_,i)=>g.at(12*i/512)),raw=s=>{if(!seen.has(s)){let lo=0,hi=inverse.length-1;while(hi-lo>1){const j=(lo+hi)>>1;if(inverse[j].s<s)lo=j;else hi=j;}let t=(lo+(s-inverse[lo].s)/(inverse[hi].s-inverse[lo].s))*12/512,v=g.at(t);for(let i=0;i<3&&Math.abs(v.s-s)>2e-14;i++){t=Math.max(0,t+(s-v.s)/v.r);v=g.at(t);}seen.set(s,v);}return seen.get(s);};
for(let i=0;i<=N;i++){const s=i*ds,c=raw(s),m=metric.shape(s,c.r,c.p,c.K),velocity=3.4*(1-(1+.50)*step((s-onset)/width,width)[0]);rows.push({s,c,m,velocity,dt:m.h*velocity});}
const theta=integral(rows.map(t=>t.dt),ds),radius=integral(rows.map((t,i)=>t.m.h*omega*Math.sin(theta[i])),ds);
function at(s){const c=raw(s),m=metric.shape(s,c.r,c.p,c.K);if(s>=hi)return m;if(s<=.045)return m;
const u=s/ds,i=Math.min(N-1,Math.floor(u)),z=u-i,interp=(arr,dd)=>{const a=arr[i],b=arr[i+1],d=dd(i)*ds,e=dd(i+1)*ds;return (1+2*z)*(1-z)**2*a+z*z*(3-2*z)*b+z*(1-z)*((1-z)*d-z*e);};
const t=interp(theta,k=>rows[k].dt),rL=.88+interp(radius,k=>rows[k].m.h*omega*Math.sin(theta[k])),pL=omega*Math.sin(t),v=3.4*(1-1.5*step((s-onset)/width,width)[0]),kL=-omega*Math.cos(t)*v/rL,H=m.h,[w,d,e]=step((s-lo)/(hi-lo),hi-lo),R=(1-w)*rL+w*m.r,P=(1-w)*pL+w*m.p+d*(m.r-rL)/H,K=((1-w)*H*H*kL*rL+w*H*H*m.K*m.r-2*d*H*(m.p-pL)-(e-m.dhLog*d)*(m.r-rL))/(H*H*R);return {h:H,r:R,p:P,K};}
function optical(omega){let sum=0,first=0,peak=0;for(let i=0;i<N;i++){const s=(i+.5)*ds,q=at(s);if(q.K>=0){first=s;break;}if(Math.abs(q.p)>=omega)return{A:Infinity,consumedByPole:true};sum+=ds*q.h*Math.sqrt(-q.K)/Math.sqrt(omega**2-q.p*q.p);peak=Math.max(peak,Math.abs(q.p));}return{A:sum,first,peak};}
const point=(s,r)=>{const t=at(s);return[t.h*t.h,(t.r/r)**2];};return {at,point,optical};}
module.exports={graft};