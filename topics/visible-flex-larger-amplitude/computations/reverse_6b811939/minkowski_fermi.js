'use strict';
const {make}=require('./centered_minkowski_cap');
const P=2*Math.PI;
function derive(i,n,j,m,Y,step,inv){
 const a=k=>Y[((i+k+n)%n)*step+j]; if(m===2)return (-a(-4)/560+8*a(-3)/315-a(-2)/5+8*a(-1)/5-205*a(0)/72+8*a(1)/5-a(2)/5+8*a(3)/315-a(4)/560)*inv*inv;
 return ((a(1)-a(-1))*4/5-(a(2)-a(-2))/5+(a(3)-a(-3))*4/105-(a(4)-a(-4))/280)*inv;
}
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
function solve({Q=256,N=600,L=1.5,phase=0,amp=.72,gate=.55,snapshots=6,onRow=null,metric=null}={}){
 const opt={L:3.1,flat:.03,A:2.25,base:3.3,eps:.065,R:1.08,mid:.56,n:1024},b=make(opt),g=[0,.25,.5,.75,1].map(t=>b.along(0,t)),ref=b.along(0,phase),weights=new Float64Array(Q),y=new Float64Array(Q*16),z=new Float64Array(y.length),k=[0,1,2,3].map(()=>new Float64Array(y.length)),inv=Q/P,ds=L/N,quarter=P/4;
 const full=(g,q)=>{let j=Math.floor(q/quarter),f=q-j*quarter;if(j%2)f=quarter-f;let e=g.arc(f),a=j%2?(j+1)*quarter-e.ph:j*quarter+e.ph;return {p:e.p,p1:j%2?-e.p1:e.p1,rho:e.rho,a};};
 for(let i=0;i<Q;i++){let off=16*i,q=i/inv,e=full(ref,q),sn=Math.sin(e.a),co=Math.cos(e.a);weights[i]=1/Math.pow(g.reduce((s,a)=>s+full(a,q).rho**8,0),1/8);
 y.set([ref.r,0,1/e.rho,0,opt.flat,e.p*co-e.p1*sn,e.p*sn+e.p1*co,1,0,0,0,-sn,co,0,-co,-sn],off);}
 function factor(s){const t=Math.max(0,Math.min(1,s/gate));return -amp*t**3*(10-15*t+6*t*t);}
 function rhs(s,x,d){const fac=factor(s),kg=metric?metric.coefficients(s):null,K=i=>kg?kg(weights[i]).K:fac*weights[i],ell=new Float64Array(Q);for(let i=0;i<Q;i++){const n=x[16*i+2],m=x[16*i+3];ell[i]=(K(i)+m*m)/n;}
 for(let i=0;i<Q;i++){let o=16*i,r=x[o],p=x[o+1],n=x[o+2],m=x[o+3],l=ell[i];d[o]=p;d[o+1]=-K(i)*r;d[o+2]=(derive(i,Q,3,1,x,16,inv)+p*(l-n))/r;d[o+3]=(derive(i,Q,0,1,ell,1,inv)-2*p*m)/r;
 for(let j=0;j<3;j++){const u=x[o+7+j],T=x[o+10+j],nn=x[o+13+j];d[o+4+j]=u;d[o+7+j]=l*nn;d[o+10+j]=m*nn;d[o+13+j]=-l*u-m*T;}}}
 function read(s){let G=0,C=0,modelC=0,minN=Infinity,maxN=0,minSup=Infinity,maxRadius=0,secondResidual=0,kLo=0,kHi=-Infinity,rLo=Infinity,rHi=0,where=null,K=0;const fac=factor(s),kg=metric?metric.coefficients(s):null;
 for(let i=0;i<Q;i++){const o=16*i,r=y[o],n=y[o+2],m=y[o+3],kk=kg?kg(weights[i]).K:fac*weights[i],l=(kk+m*m)/n,U=Array.from(y.subarray(o+7,o+10)),normal=Array.from(y.subarray(o+13,o+16)),F=Array.from(y.subarray(o+4,o+7)),Dq=[0,1,2].map(j=>derive(i,Q,4+j,1,y,16,inv)),DDq=[0,1,2].map(j=>derive(i,Q,4+j,2,y,16,inv)),DqU=[0,1,2].map(j=>derive(i,Q,7+j,1,y,16,inv)),N=cross(U,Dq),area=Math.hypot(...N);for(let j=0;j<3;j++)N[j]/=area;
 const E=dot(U,U),F1=dot(U,Dq),H=dot(Dq,Dq),det=E*H-F1*F1,lw=l*dot(normal,N),mw=dot(DqU,N),nw=dot(DDq,N),h=(lw*H+E*nw-2*mw*F1)/(2*det),kw=(lw*nw-mw*mw)/det,Ci=Math.abs(h)+Math.sqrt(Math.max(0,h*h-kw)),u=E-1,v=H/(r*r)-1;
 G=Math.max(G,Math.abs((u+v)/2)+Math.hypot((u-v)/2,F1/r));if(Ci>C){C=Ci;where=i/inv;}
 modelC=Math.max(modelC,Math.abs(l+n)/2+Math.hypot((l-n)/2,m));secondResidual=Math.max(secondResidual,Math.abs(nw/(r*r)-n),Math.abs(mw/r-m));minN=Math.min(minN,n);maxN=Math.max(maxN,n);minSup=Math.min(minSup,-dot(F,N));maxRadius=Math.max(maxRadius,Math.hypot(...F));kLo=Math.min(kLo,kk);kHi=Math.max(kHi,kk);K=Math.max(K,Math.abs(kw-kk));rLo=Math.min(rLo,r);rHi=Math.max(rHi,r);}
 return {s,G,C,modelC,secondResidual,where,minN,maxN,minSup,maxRadius,kLo,kHi,K,rLo,rHi};}
 if(onRow)onRow(0,y);const out=[read(0)];let stage=0;for(let i=0;i<N;i++){let s=i*ds;for(let a=0;a<4;a++){let h=a===0?0:a===3?ds:ds/2;if(a)for(let j=0;j<y.length;j++)z[j]=y[j]+h*k[a-1][j];rhs(s+h,a?z:y,k[a]);}for(let j=0;j<y.length;j++)y[j]+=ds*(k[0][j]+2*k[1][j]+2*k[2][j]+k[3][j])/6;
 if(onRow)onRow((i+1)*ds,y);if(!Number.isFinite(y[2])||y[2]<=0){stage=i+1;break;}if(Math.floor((i+1)*snapshots/N)>Math.floor(i*snapshots/N))out.push(read((i+1)*ds));}
 return {Q,N,L,phase,amp,gate,stage,out};}
module.exports={solve};if(require.main===module){const [Q,N,L,phase,amp,gate]=process.argv.slice(2).map(Number);console.log(JSON.stringify(solve({Q,N,L,phase,amp,gate})));}