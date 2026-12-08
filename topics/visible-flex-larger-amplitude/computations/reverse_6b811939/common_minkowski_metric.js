'use strict';
const cap=require('./centered_minkowski_cap'),P=2*Math.PI;
const quint=t=>t*t*t*(10+t*(-15+6*t));
function jets(x,l,h){const t=(x-l)/(h-l),b=h-l;if(t<=0)return [0,0,0,0];if(t>=1)return [1,0,0,x-(l+h)/2];return [quint(t),30*t*t*(1-t)**2/b,60*t*(1-t)*(1-2*t)/(b*b),b*t**4*(2.5+t*(-3+t))];}
function make({T=1.5,depth=.18,left=.45,right=.95,Qmean=4096}={}){const opt={L:3.1,flat:.03,A:2.25,base:3.3,eps:.065,R:1.08,mid:.56,n:1600},b=cap.make(opt),G=[0,.25,.5,.75,1].map(t=>b.along(0,t)),r0=G[0].r;
 function weight(alpha){let p=((alpha%(P/2))+(P/2))%(P/2);if(p>P/4)p=P/2-p;return 1/Math.pow(G.reduce((sum,g)=>sum+g.arc(p).rho**8,0),1/8);}
 let mean=0,wlo=Infinity,whi=0;for(let j=0;j<Qmean;j++){const w=weight((j+.5)*P/(4*Qmean));mean+=Math.exp(w*depth)/Qmean;wlo=Math.min(wlo,w);whi=Math.max(whi,w);}const k=1/(r0*mean),S=(left+right)/2+Math.PI/(2*k);
 function coefficients(s){let [h,dh,,y]=jets(s,left,right),[D,D1,D2]=jets(s,0,T);D*=depth;D1*=depth;D2*=depth;const tan=Math.tan(k*y),R=r0*Math.cos(k*y),z=-k*h*tan,base=k*k*h*h+k*dh*tan;
 return w=>({r:R*Math.exp(w*D),p:R*Math.exp(w*D)*(z+w*D1),K:base+(2*k*h*tan*D1-D2)*w-D1*D1*w*w});}
 return {opt,T,depth,left,right,k,S,r0,mean,wlo,whi,weight,coefficients};}
function scan(n=2000,opts={}){const g=make(opts);let lo=Infinity,hi=-Infinity,firstPositive=null,lastNonpositive=0,start=null,maxr=0;
 for(let i=0;i<n;i++){const s=g.S*i/n,c=g.coefficients(s),a=c(g.wlo),b=c(g.whi),mid=c((g.wlo+g.whi)/2),min=Math.min(a.K,b.K);lo=Math.min(lo,min);hi=Math.max(hi,a.K,b.K,mid.K);if(Math.max(a.K,b.K,mid.K)>0&&start===null)start=s;if(min>0&&firstPositive===null)firstPositive=s;if(min<=0)lastNonpositive=s;maxr=Math.max(maxr,a.r,b.r);}
 let l=lastNonpositive,h=l+g.S/n;for(let j=0;j<50;j++){let mid=(h+l)/2,c=g.coefficients(mid);if(Math.min(c(g.wlo).K,c(g.whi).K)>0)h=mid;else l=mid;}const cut=h+.001;let c=g.coefficients(cut),a=c(g.wlo),b=c(g.whi);return {n,S:g.S,k:g.k,r0:g.r0,mean:g.mean,wlo:g.wlo,whi:g.whi,lo,hi,start,firstPositive,lastNonpositive,cut,cutValues:[a,b],maxr};}
module.exports={make,scan};if(require.main===module)console.log(JSON.stringify(scan()));