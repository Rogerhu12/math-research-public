#!/usr/bin/env node
'use strict';
// Direct position solver on two opposite exactly flat wing windows. The three
// levels share the complete rotational metric, radial interval and fold.
function wingShape(q,d){
 const {angle:a,width:w,eps:e}=d,k=a/(w-e);
 if(q<=0)return [0,0,0,0];if(q>=w)return [-a,0,0,0];
 if(q>=e&&q<=w-e)return [-k*(q-e/2),-k,0,0];
 const back=q>w-e,t=(back?w-q:q)/e,p=2.5*t**4-3*t**5+t**6;
 return [back?-a+k*e*p:-k*e*p,-k*t**3*(10-15*t+6*t*t),(back?1:-1)*k/e*30*t*t*(1-t)**2,-k/e**2*60*t*(1-t)*(1-2*t)];
}
const wx=[.09501250983763744,.2816035507792589,.4580167776572274,.6178762444026438,.755404408355003,.8656312023878318,.9445750230732326,.9894009349916499],ww=[.1894506104550685,.1826034150449236,.16915651939500254,.14959598881657673,.12462897125553387,.09515851168249278,.06225352393864789,.0271524594117541];
function wingInt(fn,a,b){let s=0;for(let i=0;i<8;i++){let h=(b-a)/2,c=(b+a)/2;s+=ww[i]*(fn(c-h*wx[i])+fn(c+h*wx[i]));}return s*(b-a)/2;}
function wingCZ(q,d){
 if(q<=0)return [q,0];let c=0,z=0,p=0;
 for(const b of [d.eps,d.width-d.eps,d.width,q]){const end=Math.min(q,b);if(end<=p)continue;c+=wingInt(v=>Math.cos(wingShape(v,d)[0]),p,end);z+=wingInt(v=>Math.sin(wingShape(v,d)[0]),p,end);p=end;}return [c,z];
}
function wingGeom(t,d){
 if(d.cache.has(t))return d.cache.get(t);const L=d.L;
 const ang=t=>.5*Math.PI*t**3*(10+t*(-15+6*t))+d.lens*t**3*(1-t)**2;
 const deriv=t=>.5*Math.PI*30*t*t*(1-t)**2+d.lens*t*t*(1-t)*(3-5*t);
 const r=d.R+L*wingInt(x=>Math.cos(ang(x)),0,t),z=d.waist+L*wingInt(x=>Math.sin(ang(x)),t,1),c=Math.cos(ang(t)),s=Math.sin(ang(t)),ht=r*s+(z-d.C)*c,g1=r*c-(z-d.C)*s,kr=-deriv(t)/L,kt=-s/r;
 const g={ae:L,B:r,r,z,ht,g1,kr,kt,K:kr*kt,fp:c,l:0};d.cache.set(t,g);return g;
}
function wingParams(angle,opt={}){const d={R:1.06,L:.76,b:.539,width:.205,eps:.025,waist:.22,C:0,lens:0,angle,cache:new Map(),...opt};d.z0=wingGeom(0,d).z;return d;}
function wingPol(c,t){let y=0,dy=0,ddy=0;for(let j=c.length-1;j>=0;j--){ddy=ddy*t+2*dy;dy=dy*t+y;y=y*t+c[j];}return [y,dy,ddy];}
const wingHerm=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5]];
function xyzBase(t,u,d){
 const g=wingGeom(t,d),R=g.r,L=d.L,a=Math.cos(u),b=Math.sin(u),q=R*a-d.b,[C,Z]=wingCZ(q,d),[th,k]=wingShape(q,d),c=Math.cos(th),s=Math.sin(th),dz=g.z-d.z0,rz=-Math.sqrt(Math.max(0,1-g.fp**2)),qS=g.fp*a,qU=-R*b,
 v=[d.b+C-dz*s-R*a,Z+dz*(c-1)],ds=[(c-dz*c*k-1)*qS-rz*s,(s-dz*s*k)*qS+rz*(c-1)],du=[(c-dz*c*k-1)*qU,(s-dz*s*k)*qU],w=wingPol(wingHerm[0],Math.min(t/(d.fade||1),1)),w1=w[1]/((d.fade||1)*L),
 P=[R+w[0]*a*v[0],-w[0]*b*v[0],g.z+w[0]*v[1]],
 S=[g.fp+a*(w[0]*ds[0]+w1*v[0]),-b*(w[0]*ds[0]+w1*v[0]),rz+w[0]*ds[1]+w1*v[1]],
 U=[w[0]*a*du[0],R-w[0]*b*du[0],w[0]*du[1]].map(x=>x/g.B);
 return {P,S,U};}
const rightH=[[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]];
function xyzParam(M,E){
 const channels=[];for(let m=0;m<=M;m++)for(let c=0;c<3;c++)if(m||c!==1)channels.push({m,c});const N=channels.length,ind=Array.from({length:E+1},()=>[]);let n=0;
 for(let e=1;e<=E;e++)for(let j=0;j<(e===E?1:3);j++)ind[e][j]=channels.map(v=>e===E&&v.c===2?-1:n++);
 return {M,E,channels,N,ind,n};}
function xyzRow(t,u,d,p){
 const {E,channels,ind}=p,L=d.L,g=wingGeom(t,d),f=g.B,span=Math.min(E-1,Math.floor(t*E)),v=t*E-span,ds=L/E,A=[];
 for(const [side,hs] of [[0,wingHerm],[1,rightH]]){const e=span+side;if(!e)continue;for(let j=0;j<(e===E?1:3);j++){
 const h=wingPol(hs[j],v),rad=h[0]*ds**j,rs=h[1]*ds**(j-1);for(let k=0;k<channels.length;k++){const idx=ind[e][j][k];if(idx<0)continue;
 const {m,c}=channels[k],freq=2*m,co=Math.cos(freq*u),si=Math.sin(freq*u),b=c===1?si:co,bu=c===1?freq*co:-freq*si;
 const P=rad*b,S=rs*b,U=rad*bu/f,G=c===0?rad*b/f:c===1?-rad*b/f:0;
 A.push([idx,c,P,S,U,G]);}}}return {t,u,g,base:xyzBase(t,u,d),A};
}
function xyzField(row,x){
 const {P,S,U}=row.base,p=[...P],s=[...S],u=[...U];for(const [i,c,v,w,q,h] of row.A){p[c]+=v*x[i];s[c]+=w*x[i];u[c]+=q*x[i];if(c<2)u[1-c]+=h*x[i];}return {p,s,u};
}
function xyzGrid(d,p,nt,na,off=0){const ts=Array.from({length:nt},(_,i)=>off?(i+.37)/nt:i/(nt-1)),us=Array.from({length:na},(_,i)=>off?(i+.387)*Math.PI/(2*na):i*Math.PI/(2*(na-1)));return ts.map(t=>us.map(u=>xyzRow(t,u,d,p)));}
function xyzEvaluate(grid,x,tar=null,build=false,o={}){
 const n=x.length,H=build?new Float64Array(n*n):null,g=build?new Float64Array(n):null;let peak=0,ss=0,where,emax=0,gt=0,ft=0;
 for(const ring of grid){const fields=ring.map(r=>xyzField(r,x)),obs=fields.map(({s,u})=>[s.reduce((q,v)=>q+v*v,0),s.reduce((q,v,k)=>q+v*u[k],0),u.reduce((q,v)=>q+v*v,0)]);
 let t=ring[0].t,mean=[0,0];const weights=ring.map((r,j)=>j===0||j===ring.length-1?.5:1),ws=weights.reduce((a,b)=>a+b);
 for(let j=0;j<obs.length;j++){mean[0]+=obs[j][0]*weights[j]/ws;mean[1]+=obs[j][2]*weights[j]/ws;}
 const keep=o.anchor??.20;let trg=tar?tar(t):mean.map(v=>1+(1-keep)*(v-1));const blocks=[];let dmean=build&&!tar?[new Float64Array(n),new Float64Array(n)]:null;
 for(let j=0;j<ring.length;j++){
 const {u,s}=fields[j],[e,f,G]=obs[j],a=e/trg[0]-1,b=f/Math.sqrt(trg[0]*trg[1]),c=G/trg[1]-1,z=Math.abs(a+c)/2+Math.hypot((a-c)/2,b),r=ring[j];if(z>peak){peak=z;where=[t,r.u];}emax=Math.max(emax,Math.abs(a));gt=Math.max(gt,Math.abs(c));ft=Math.max(ft,Math.abs(b));ss+=a*a+2*b*b+c*c;
 if(build){const ids=new Int32Array(r.A.length),js=Array.from({length:3},()=>new Float64Array(r.A.length));for(let k=0;k<r.A.length;k++){const [idx,l,v,w,q,h]=r.A[k],hS=l<2?h*s[1-l]:0,hU=l<2?h*u[1-l]:0;ids[k]=idx;js[0][k]=2*s[l]*w/trg[0];js[1][k]=(u[l]*w+s[l]*q+hS)*Math.SQRT2/Math.sqrt(trg[0]*trg[1]);js[2][k]=2*(u[l]*q+hU)/trg[1];if(dmean){dmean[0][idx]+=(1-keep)*weights[j]*js[0][k]/ws;dmean[1][idx]+=(1-keep)*weights[j]*js[2][k]/ws;}}blocks.push({ids,js,res:[a,Math.SQRT2*b,c],weight:weights[j]});}}
 if(build)for(const {ids,js,res,weight} of blocks){for(let k=0;k<ids.length;k++){const i=ids[k],a=js[0][k]-(dmean?.[0][i]||0),b=js[1][k],c=js[2][k]-(dmean?.[1][i]||0);g[i]+=weight*(a*res[0]+b*res[1]+c*res[2]);for(let l=0;l<=k;l++){const id=ids[l];H[i*n+id]+=weight*(a*(js[0][l]-(dmean?.[0][id]||0))+b*js[1][l]+c*(js[2][l]-(dmean?.[1][id]||0)));}}}
 }return {H,g,peak,where,rms:Math.sqrt(ss/(3*grid.length*grid[0].length)),diags:[emax,ft,gt]};
}
function xyzStep(H,g,mu){
 const n=g.length,scale=Float64Array.from(g,(_,i)=>Math.sqrt(Math.max(1e-18,H[i*n+i]))),z=g.map((v,i)=>-v/scale[i]);for(let i=0;i<n;i++){for(let j=0;j<=i;j++)H[i*n+j]/=scale[i]*scale[j];H[i*n+i]+=mu;}
 for(let i=0;i<n;i++){for(let j=0;j<=i;j++){let y=H[i*n+j];for(let k=0;k<j;k++)y-=H[i*n+k]*H[j*n+k];if(j===i){if(y<=0)throw Error('bad H '+i);H[i*n+i]=Math.sqrt(y);}else H[i*n+j]=y/H[j*n+j];}}
 for(let i=0;i<n;i++){let y=z[i];for(let j=0;j<i;j++)y-=H[i*n+j]*z[j];z[i]=y/H[i*n+i];}for(let i=n-1;i>=0;i--){let y=z[i];for(let j=i+1;j<n;j++)y-=H[j*n+i]*z[j];z[i]=y/H[i*n+i];}return z.map((v,i)=>v/scale[i]);}
function xyzSolve(angle,M,E,geom={},o={}){
 const d=wingParams(angle,geom),p=xyzParam(M,E),g=xyzGrid(d,p,o.nr||4*E+5,o.na||3*M+17),v=xyzGrid(d,p,o.vn||5*E+7,o.va||4*M+19,1),tar=o.tar||null;let x=o.initial?Float64Array.from(o.initial):new Float64Array(p.n),mu=o.mu||.00003,hist=[];const start=xyzEvaluate(v,x,tar,false,o);
 for(let it=0;it<(o.iter||10);it++){const z=xyzEvaluate(g,x,tar,true,o),dx=xyzStep(z.H,z.g,mu);let good=false;for(let a of [1,.65,.35,.17,.07,.025,.008]){const y=x.map((v,k)=>v+a*dx[k]),nz=xyzEvaluate(g,y,tar,false,o);if(nz.rms<z.rms*.999999&&Number.isFinite(nz.peak)){x=y;hist.push([nz.peak,nz.rms,a]);good=true;mu=Math.max(1e-9,mu*.55);break;}}if(!good){mu*=12;if(mu>.15)break;}}
 const zz=xyzEvaluate(v,x,tar,false,o);return {p,d,x:Array.from(x),hist,start:{peak:start.peak,rms:start.rms},end:{peak:zz.peak,rms:zz.rms,where:zz.where,diags:zz.diags}};}
function xyzObserver(d,p,x,nt=38,na=72){
 let peak=0,loc,curv=0,locK,reachSupport=9,rmax=0,zmax=0,zmin=10,detMin=10;const h=1e-5,J=v=>[-v[1],v[0],0],plus=(a,b)=>a.map((v,i)=>v+b[i]),dd=(a,b,w)=>a.map((v,i)=>(v-b[i])/w),
 dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],field=(t,u)=>xyzField(xyzRow(t,u,d,p),x);
 for(let i=0;i<=nt;i++)for(let j=0;j<=na;j++){
 const t=i/nt,u=j*Math.PI/(2*na),g=wingGeom(t,d),v=field(t,u),s=v.s,uu=v.u,a=field(Math.max(0,t-h),u),b=field(Math.min(1,t+h),u),l=field(t,u-h),r=field(t,u+h),
 f=g.B,T=cross(s,uu),len=Math.hypot(...T),normal=T.map(q=>q/len),E=dot(s,s),F=dot(s,uu),G=dot(uu,uu),det=E*G-F*F,
 A=dot(dd(b.s,a.s,(Math.min(1,t+h)-Math.max(0,t-h))*d.L),normal),B=dot(plus(dd(r.s,l.s,2*h),J(s)),normal)/f,C=dot(plus(dd(r.u,l.u,2*h),J(uu)),normal)/f,
 tr=(A*G+C*E-2*B*F)/det,K=Math.abs(tr)/2+Math.sqrt(Math.max(0,tr*tr/4-(A*C-B*B)/det)),def=Math.abs(E+G-2)/2+Math.hypot((E-G)/2,F);
 if(def>peak){peak=def;loc=[t,u];}if(K>curv){curv=K;locK=[t,u];}rmax=Math.max(rmax,Math.hypot(v.p[0],v.p[1]));zmax=Math.max(zmax,v.p[2]);zmin=Math.min(zmin,v.p[2]);detMin=Math.min(detMin,det);reachSupport=Math.min(reachSupport,dot(v.p,normal));}
 return {grid:[nt+1,na+1],Gram:peak,where:loc,curvatureSample:curv,whereK:locK,supportSample:reachSupport,radius:rmax,zmin,zmax,detMin};}

function run(){const crypto=require('node:crypto'),hash=x=>crypto.createHash('sha256').update(Buffer.from(Float64Array.from(x).buffer)).digest('hex');for(const [M,E,iter] of [[4,3,13],[6,4,17],[9,5,16]]){
 const geom={R:1.5,b:.025,width:.39,eps:.08,waist:.22,L:.84,fade:.8,lens:0};
 // Translate the observed upper cap and reflect through the longer middle band.
 const z=xyzSolve(.55,M,E,geom,{tar:t=>[1,1],iter,nr:7*E+5,na:4*M+13,mu:.001});
 const d=wingParams(.55,{...geom,waist:.44});console.log(JSON.stringify({M,E,coefficientSHA:hash(z.x),steps:z.hist.length,common:xyzObserver(d,z.p,z.x,30,42)}));}}
module.exports={wingShape,wingInt,wingCZ,wingPol,wingGeom,wingParams,wx,ww,wingHerm,rightH,xyzEvaluate,xyzField,xyzStep,xyzSolve,xyzObserver};
if(require.main===module)run();
