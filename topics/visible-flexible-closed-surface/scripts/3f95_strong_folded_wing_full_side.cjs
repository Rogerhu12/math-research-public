#!/usr/bin/env node
'use strict';
// The full side has two genuine folded disk boundaries, with free intermediate
// spatial jets. The meridian speed and warp are evaluated from the clamped ends.
const {wingShape,wingPol,wx,ww,wingHerm,rightH,xyzEvaluate,xyzField,xyzStep}=require('./3f95_strong_folded_wing_annulus.cjs');
function clampedSpec(o={}){
 const d={R:1.5,b:.025,width:.39,eps:.08,angle:.55,W:1.45,turn:1.38,fallStart:.98,fallWidth:.40,fallEps:.06,riseWidth:.41,riseEps:.07,B:.44,wave:0,z0:.9342774164465095,cache:new Map(),...o};
 d.splits=Array.from(new Set([0,d.b,d.b+d.eps,d.b+d.width-d.eps,d.b+d.width,d.riseEps,d.riseWidth-d.riseEps,d.riseWidth,d.fallStart,d.fallStart+d.fallEps,d.fallStart+d.fallWidth-d.fallEps,d.fallStart+d.fallWidth,d.W])).sort((a,b)=>a-b);d.top={width:d.width,eps:d.eps,angle:d.angle};d.bot1={width:d.riseWidth,eps:d.riseEps,angle:d.turn};d.bot2={width:d.fallWidth,eps:d.fallEps,angle:d.angle-d.turn};return d;
}
function bendAt(x,lam,d){const a=wingShape(x-d.b,d.top)[0],b=wingShape(x,d.bot1)[0]+wingShape(x-d.fallStart,d.bot2)[0];return [a+(b-a)*lam,b-a];}
function bendIntegral(x,lam,d){
 const v=[0,0,0,0],end=Math.min(d.W,Math.max(x,0));for(let j=1;j<d.splits.length&&d.splits[j-1]<end;j++){
 const a=d.splits[j-1],b=Math.min(d.splits[j],end),m=(a+b)/2,h=(b-a)/2;for(let k=0;k<8;k++)for(const sig of [-1,1]){const [th,dth]=bendAt(m+sig*h*wx[k],lam,d),w=ww[k]*h,c=Math.cos(th),s=Math.sin(th);v[0]+=w*c;v[1]+=w*s;v[2]-=w*s*dth;v[3]+=w*c*dth;}}
 if(x>d.W){v[0]+=(x-d.W)*Math.cos(d.angle);v[1]-=(x-d.W)*Math.sin(d.angle);}return v;
}
function coastGeom(t,d){
 if(d.cache.has(t))return d.cache.get(t);const w=Math.PI*t,l=t**3*(10-15*t+6*t*t),lt=30*t*t*(1-t)**2,s=Math.sin(w),c=Math.cos(w),f=d.R+d.B*s+d.wave*s*s*Math.sin(3*w),ft=Math.PI*(d.B*c+d.wave*(2*s*c*Math.sin(3*w)+3*s*s*Math.cos(3*w))),v=bendIntegral(d.W,l,d),v0=d.topIntegral||(d.topIntegral=bendIntegral(d.W,0,d)),si=Math.sin(d.angle),co=Math.cos(d.angle),ref=(v[0]-v0[0])/si,zt=v[2]*lt/si,off=d.z0+v0[1]+ref*co-v[1],ot=zt*co-v[3]*lt,ae=Math.hypot(ft,zt),g={t,l,lt,B:f,r:f,ft,fp:ft/ae,ae,z:d.z0+ref,zt,off,ot};
 if(!(ae>1e-5))throw Error('Singular meridian');d.cache.set(t,g);return g;
}
function coastBase(t,u,d){
 const g=coastGeom(t,d),a=Math.cos(u),b=Math.sin(u),x=g.r*a,v=bendIntegral(Math.abs(x),g.l,d),sg=x<0?-1:1,aa=sg*a,[th]=bendAt(Math.abs(x),g.l,d),c=Math.cos(th),s=Math.sin(th),cx=sg*v[0],bx=v[1],dx=cx-x,xt=g.ft*aa,yt=g.ft*b,
 xT=sg*(c*xt+v[2]*g.lt),zT=s*xt+g.ot+v[3]*g.lt,ux=-c*b,uy=a,uz=-sg*s*b;
 return {P:[g.r+a*dx,-b*dx,g.off+bx],S:[(a*xT+b*yt)/g.ae,(-b*xT+a*yt)/g.ae,zT/g.ae],U:[a*ux+b*uy,-b*ux+a*uy,uz]};}
function coastRaw(o={},nt=42,na=64){const d=clampedSpec(o);let max=0,where,ms=99,mz=99,zmax=-99,rmax=0,foldGap=99,P0=[],P1=[];for(let i=0;i<=nt;i++){const g=coastGeom(i/nt,d);ms=Math.min(ms,g.ae);for(let j=0;j<=na;j++){const u=Math.PI*j/(2*na),b=coastBase(i/nt,u,d),E=b.S.reduce((q,v)=>q+v*v,0)-1,F=b.S.reduce((q,v,k)=>q+v*b.U[k],0),G=b.U.reduce((q,v)=>q+v*v,0)-1,e=Math.abs(E+G)/2+Math.hypot((E-G)/2,F);if(e>max){max=e;where=[i/nt,u];}mz=Math.min(mz,b.P[2]);zmax=Math.max(zmax,b.P[2]);rmax=Math.max(rmax,Math.hypot(b.P[0],b.P[1]));}}
 const g=coastGeom(1,d);for(let i=0;i<=100;i++){const x=d.R*i/100,v=bendIntegral(x,0,d),b=bendIntegral(x,1,d);foldGap=Math.min(foldGap,d.z0+v[1]-g.off-b[1]);}
 return {max,where,minSpeed:ms,zmin:mz,zmax,rmax,foldGap,referenceDrop:d.z0-g.z,bottomCenter:g.off};}
function xyzParam(M,E){
 const channels=[];for(let m=0;m<=M;m++)for(let c=0;c<3;c++)if(m||c!==1)channels.push({m,c});const N=channels.length,ind=Array.from({length:E+1},()=>[]);let n=0;
 for(let e=1;e<E;e++)for(let j=0;j<(e===E?1:3);j++)ind[e][j]=channels.map(v=>e===E&&v.c===2?-1:n++);
 return {M,E,channels,N,ind,n};}
function xyzRow(t,u,d,p){
 const {E,channels,ind}=p,L=1,g=coastGeom(t,d),f=g.B,span=Math.min(E-1,Math.floor(t*E)),v=t*E-span,ds=L/E,A=[];
 for(const [side,hs] of [[0,wingHerm],[1,rightH]]){const e=span+side;if(!e||e===E)continue;for(let j=0;j<(e===E?1:3);j++){
 const h=wingPol(hs[j],v),rad=h[0]*ds**j,rs=h[1]*ds**(j-1)/g.ae;for(let k=0;k<channels.length;k++){const idx=ind[e][j][k];if(idx<0)continue;
 const {m,c}=channels[k],freq=2*m,co=Math.cos(freq*u),si=Math.sin(freq*u),b=c===1?si:co,bu=c===1?freq*co:-freq*si;
 const P=rad*b,S=rs*b,U=rad*bu/f,G=c===0?rad*b/f:c===1?-rad*b/f:0;
 A.push([idx,c,P,S,U,G]);}}}return {t,u,g,base:coastBase(t,u,d),A};
}
function xyzGrid(d,p,nt,na,off=0){const ts=Array.from({length:nt},(_,i)=>off?(i+.37)/nt:i/(nt-1)),us=Array.from({length:na},(_,i)=>off?(i+.387)*Math.PI/(2*na):i*Math.PI/(2*(na-1)));return ts.map(t=>us.map(u=>xyzRow(t,u,d,p)));}
function xyzSolve(angle,M,E,geom={},o={}){
 const d=clampedSpec({...geom,angle}),p=xyzParam(M,E),g=xyzGrid(d,p,o.nr||4*E+5,o.na||3*M+17),v=xyzGrid(d,p,o.vn||5*E+7,o.va||4*M+19,1),tar=o.tar||null;let x=o.initial?Float64Array.from(o.initial):new Float64Array(p.n),mu=o.mu||.00003,hist=[];const start=xyzEvaluate(v,x,tar,false,o);
 for(let it=0;it<(o.iter||10);it++){const z=xyzEvaluate(g,x,tar,true,o),dx=xyzStep(z.H,z.g,mu);let good=false;for(let a of [1,.65,.35,.17,.07,.025,.008]){const y=x.map((v,k)=>v+a*dx[k]),nz=xyzEvaluate(g,y,tar,false,o);if(nz.rms<z.rms*.999999&&Number.isFinite(nz.peak)){x=y;hist.push([nz.peak,nz.rms,a]);good=true;mu=Math.max(1e-9,mu*.55);break;}}if(!good){mu*=12;if(mu>.15)break;}}
 const zz=xyzEvaluate(v,x,tar,false,o);return {p,d,x:Array.from(x),hist,start:{peak:start.peak,rms:start.rms},end:{peak:zz.peak,rms:zz.rms,where:zz.where,diags:zz.diags}};}
function xyzObserver(d,p,x,nt=38,na=72){
 let peak=0,loc,curv=0,locK,reachSupport=9,rmax=0,zmax=0,zmin=10,detMin=10;const h=1e-5,J=v=>[-v[1],v[0],0],plus=(a,b)=>a.map((v,i)=>v+b[i]),dd=(a,b,w)=>a.map((v,i)=>(v-b[i])/w),
 dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],field=(t,u)=>xyzField(xyzRow(t,u,d,p),x);
 for(let i=0;i<=nt;i++)for(let j=0;j<=na;j++){
 const t=i/nt,u=j*Math.PI/(2*na),g=coastGeom(t,d),v=field(t,u),s=v.s,uu=v.u,a=field(Math.max(0,t-h),u),b=field(Math.min(1,t+h),u),l=field(t,u-h),r=field(t,u+h),
 f=g.B,T=cross(s,uu),len=Math.hypot(...T),normal=T.map(q=>q/len),E=dot(s,s),F=dot(s,uu),G=dot(uu,uu),det=E*G-F*F,
 A=dot(dd(b.s,a.s,(Math.min(1,t+h)-Math.max(0,t-h))*g.ae),normal),B=dot(plus(dd(r.s,l.s,2*h),J(s)),normal)/f,C=dot(plus(dd(r.u,l.u,2*h),J(uu)),normal)/f,
 tr=(A*G+C*E-2*B*F)/det,K=Math.abs(tr)/2+Math.sqrt(Math.max(0,tr*tr/4-(A*C-B*B)/det)),def=Math.abs(E+G-2)/2+Math.hypot((E-G)/2,F);
 if(def>peak){peak=def;loc=[t,u];}if(K>curv){curv=K;locK=[t,u];}rmax=Math.max(rmax,Math.hypot(v.p[0],v.p[1]));zmax=Math.max(zmax,v.p[2]);zmin=Math.min(zmin,v.p[2]);detMin=Math.min(detMin,det);reachSupport=Math.min(reachSupport,dot(v.p,normal));}
 return {grid:[nt+1,na+1],Gram:peak,where:loc,curvatureSample:curv,whereK:locK,supportSample:reachSupport,radius:rmax,zmin,zmax,detMin};}

function run(){const crypto=require('node:crypto'),hash=x=>crypto.createHash('sha256').update(Buffer.from(Float64Array.from(x).buffer)).digest('hex');for(const [M,E] of [[4,4],[6,5],[9,7]]){const d={wave:.13,turn:1.38},z=xyzSolve(.55,M,E,d,{tar:t=>[1,1],iter:M<7?14:22,nr:7*E+5,na:4*M+13,mu:.0008});console.log(JSON.stringify({M,E,coefficientSHA:hash(z.x),steps:z.hist.length,common:xyzObserver(z.d,z.p,z.x,26,36)}));}}
if(require.main===module)run();
