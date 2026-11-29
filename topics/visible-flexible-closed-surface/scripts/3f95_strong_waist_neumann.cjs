#!/usr/bin/env node
'use strict';
const crypto=require('node:crypto');
const {r327Meridian}=require('./3f95_strong_oblate_native.cjs');
const {ellgeom,ellipseDirs,ellRim}=require('./3f95_strong_oblate_mouth.cjs');
const {momentOp,directions,conjugate}=require('./3f95_strong_oblate_modal_complete.cjs');
const {fullBoundary,shapeJet}=require('./3f95_strong_oblate_full_cauchy.cjs');
const {diskSpectrum,common}=require('./3f95_strong_oblate_positions.cjs');
const gx=[.09501250983763744,.2816035507792589,.4580167776572274,.6178762444026438,.755404408355003,.8656312023878318,.9445750230732326,.9894009349916499],gw=[.1894506104550685,.1826034150449236,.16915651939500254,.14959598881657673,.12462897125553388,.09515851168249279,.06225352393864789,.027152459411754096];
function phaseInner(y,d){const b=d.bend,n=d.order,flat=(k)=>((k+2)*y**k-k*y**(k+2))/2,
 dp=(k)=>k*(k+2)*y**(k-1)*(1-y*y)/2;let v=(1-b)*flat(1)+b*flat(n),p=(1-b)*dp(1)+b*dp(n);for(const [power,a] of d.extra||[]){v+=a*(flat(power)-flat(n));p+=a*(dp(power)-dp(n));}return [d.psiT*v,d.psiT*p];}
function phaseOuter(y,d){return [d.psiEnd+d.turnK*d.negativeLength*(1-y*y)/2,-d.turnK*d.negativeLength*y];}
function integratePhase(y,fn,d){let r=0,z=0;for(let i=0;i<gx.length;i++)for(const sg of [-1,1]){const [p]=fn(y*(1+sg*gx[i])/2,d);r+=gw[i]*Math.cos(p);z+=gw[i]*Math.sin(p);}
 return [r*y/2,z*y/2];}
function turnInput(src,negativeLength,bend,order=5,C=.24,extra=[]){
 const f=src.f,p=src.p,psiEnd=Math.acos(-p),turnK=src.mu2*f/Math.sin(psiEnd),d={C,f,p,bend,order,extra,negativeLength,psiEnd,turnK,
 psiT:psiEnd+turnK*negativeLength/2},a=integratePhase(1,phaseInner,d),b=integratePhase(1,phaseOuter,d),
 S0=(f-negativeLength*b[0])/a[0];if(!(S0>0))throw Error('Turning cap cannot reach this radius');
 const bc=fullBoundary(src.coeff,C);d.S0=S0;d.S=S0+negativeLength;d.r0=S0*a[0];d.z0=S0*a[1];d.D=d.z0+negativeLength*b[1];
 d.h=C+Math.sqrt(2*bc[0][0]-f*f)+d.D;d.turnEvaluate=turnGeom;return d;}
function turnGeom(t,d){
 const s=t*d.S,inner=s<=d.S0,y=inner?s/d.S0:(s-d.S0)/d.negativeLength,fn=inner?phaseInner:phaseOuter,
 [psi,pd]=fn(y,d),sn=Math.sin(psi),cs=Math.cos(psi),step=inner?d.S0:d.negativeLength,[x,h]=integratePhase(y,fn,d),
 r=(inner?0:d.r0)+x*step,z=d.h-(inner?0:d.z0)-h*step,kr=-pd/step,kt=r?-sn/r:kr;
 return {ae:d.S,B:r,fp:cs,l:0,ht:r*sn+(z-d.C)*cs,g1:r*cs-(z-d.C)*sn,kr,kt,K:kr*kt,z,r,v1:cs,v3:-sn,n1:sn,n3:cs};
}
function cuffAt(q,join=.11){
 const f0=1+10*join**4,p0=40*join**3,k=Math.sqrt(120*join**2/f0);
 if(q<=join)return [1+10*q**4,40*q**3,120*q*q];
 const y=q-join,c=Math.cosh(k*y),s=Math.sinh(k*y),f=f0*c+p0*s/k;
 return [f,p0*c+k*f0*s,k*k*f];}
function cuffRise(q){
 function part(l,r){if(r<=l)return 0;let z=0;for(let i=0;i<gx.length;i++)for(const sg of [-1,1]){
 const y=(l+r)/2+sg*(r-l)*gx[i]/2,p=cuffAt(y)[1];z+=gw[i]*Math.sqrt(1-p*p);}return z*(r-l)/2;}
 return part(0,Math.min(.11,q))+part(.11,q);}
function waistTrace(core,M){
 const N=core.N/6,ch=[];if(M>N)throw Error('unresolved waist harmonics');for(let m=0;m<=M;m++)for(let k=0;k<3;k++){
  if(!m&&k===1)continue;const a=[0,0,0];for(let j=0;j<=N;j++){const u=Math.PI*m*j/N,w=(m===0||m===N?1:2)*(j===0||j===N?.5:1)/N,
    y=k===1?(j===0||j===N||m===N?0:Math.sin(u)):Math.cos(u);
   a[0]+=w*y*core.state[14*j+2+k];}
  a[1]=m===0&&k===2?1:0;ch.push({f:3*m,comp:k,c:a});}
 return ch;}
function motherInput(ch,Y,negativeLength,bend,order=5,C=.24,extra=[]){
 const q=.11+Y,[f,p,f2]=cuffAt(q),turn=turnInput({coeff:ch,f,p,mu2:f2/f},negativeLength,bend,order,C,extra);
 turn.h=.35+cuffRise(q)+turn.D;return {C,f:1,p:0,q,Y,h:turn.h,S:turn.S+q,inner:turn,turnEvaluate:motherGeom};}
function motherGeom(t,d){
 const s=t*d.S;if(s<=d.inner.S){const g=turnGeom(s/d.inner.S,d.inner);g.ae=d.S;return g;}
 const q=Math.max(0,d.S-s),[f,p,f2]=cuffAt(q),w=Math.sqrt(1-p*p),z=.35+cuffRise(q),
  kr=f2/w,kt=-w/f;return {ae:d.S,B:f,fp:-p,l:0,ht:f*w-(z-d.C)*p,g1:-f*p-(z-d.C)*w,
  kr,kt,K:-f2/f,z,r:f,v1:-p,v3:-w,n1:w,n3:-p};}
function linearTrace(d,data,M=30,n=1600){
 const ell=d.turnEvaluate||ellgeom,lim=9,dl=lim/n,samples=Array.from({length:2*n+1},(_,i)=>{
  const t=Math.exp(-lim+dl*i/2),g=ell(t,d),s=t*d.S,r=g.B,h=g.ht,ratio=g.kr/g.kt;
  return [1-s*(ratio*g.fp/r+2*g.K*g.g1/(h*g.kt)),s*s*ratio/(r*r),2*s*s*g.K/(h*g.kt)];});
 const out=[];for(let m=1;m<=M;m++){const k=3*m,k2=k*k;let A=1,B=k;
  for(let j=0;j<n;j++){const [x,a,b]=samples[2*j],[y,c,e]=samples[2*j+1],[z,f,g]=samples[2*j+2],
   l1=x*B+(a*k2+b)*A,u1=B,
   u2=B+dl*l1/2,l2=y*u2+(c*k2+e)*(A+dl*u1/2),
   u3=B+dl*l2/2,l3=y*u3+(c*k2+e)*(A+dl*u2/2),
   u4=B+dl*l3,l4=z*u4+(f*k2+g)*(A+dl*u3);
   A+=dl*(u1+2*u2+2*u3+u4)/6;B+=dl*(l1+2*l2+2*l3+l4)/6;
   const norm=Math.max(Math.abs(A),Math.abs(B)/k);if(norm>1e16||norm<1e-16){A/=norm;B/=norm;}}
  const v=B/d.S,b=data[m][0],a=data[m][1],wt=Math.hypot(A,v/k),e=(a*A-b*v)/wt;
  out.push({m,ratio:v/A,defect:e,weighted:k*e,actual:a/b});}
 return {out,peak:Math.max(...out.map(q=>Math.abs(q.weighted))),l2:Math.hypot(...out.map(q=>q.weighted))};}
function isFixed(m,fixed){return Array.isArray(fixed)?fixed.includes(m):m===fixed;}
const Hbasis=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]];
function hd(a,t,r){let y=0;for(let j=r;j<a.length;j++){let v=a[j];for(let h=0;h<r;h++)v*=j-h;y+=v*t**(j-r);}return y;}
function legendreJet(x,n){const out=[];let a=1,b=0,c=0,p=0,q=0,r=0;for(let k=0;k<n;k++){out.push([a,b,c]);
 const f=(2*k+1)/(k+1),u=k/(k+1),aa=f*x*a-u*p,bb=f*(a+x*b)-u*q,cc=f*(2*b+x*c)-u*r;p=a;q=b;r=c;a=aa;b=bb;c=cc;}return out;}
function headMode(s,k,v,vx,vxx,w){
 const f=s**k,f1=k?k*s**(k-1):0,f2=k>=2?k*(k-1)*s**(k-2):0,
  a=2*s*vx,b=4*s*s*vxx+2*vx;return [f*v,(f1*v+f*a)/w,(f2*v+2*f1*a+f*b)/w**2];}
function elementJet(t,m,J,g,fixed,d){
 const knots=[0,...motherKnots(d),1],L=d.elements,N=11+4*L;if(J!==N)throw Error('Wrong element size');
 const seg=Math.max(0,knots.findIndex((v,i)=>i>0&&t<=v)-1),l=knots[seg],r=knots[seg+1],w=r-l,s=Math.max(0,Math.min(1,(t-l)/w)),k=3*m,
  B=Array.from({length:N},()=>[0,0,0,0,0,0]),zero=[0,0,0,0,0,0];let D=zero;
 function set(id,rv){const a=weightedShape(t,m,...rv,g);if(id===9&&isFixed(m,fixed))D=a;else B[id]=a;}
 if(seg===0){for(let j=0;j<3;j++){const V=j===0?1:0,Ds=j===1?1:0,DD=j===2?1:0,p=(w*Ds-k*V)/2,
    q=(w*w*DD-k*(k-1)*V-(4*k+2)*p)/4,X=s*s-1;set(j,headMode(s,k,V+p*X+q*X*X/2,p+q*X,q,w));}
  const n=L+(m===fixed?1:0),u=s*s,v=1-u,z=v**3,zd=-3*v*v,zdd=6*v,P=legendreJet(2*u-1,n);
  for(let j=0;j<n;j++){const [a,b,c]=P[j],rr=headMode(s,k,z*a,zd*a+2*z*b,zdd*a+4*zd*b+4*z*c,w);
   set(j===L?N+1:11+j,rr);if(j===L){B[9]=B[N+1];B.length=N;}}
 }else{
  for(let side=0;side<2;side++)for(let j=0;j<3;j++){const knot=seg+side;if(knot===4&&j===1)continue;
   const id=knot===4?(j===0?9:10):3*(knot-1)+j;set(id,[0,1,2].map(q=>hd(Hbasis[side*3+j],s,q)*w**(j-q)));}
  const z=s**3*(1-s)**3,zd=3*s*s*(1-s)**2*(1-2*s),zdd=6*s*(1-s)*(1-5*s+5*s*s),P=legendreJet(2*s-1,L);
  for(let j=0;j<L;j++){const [a,b,c]=P[j];set(11+seg*L+j,[z*a,(zd*a+2*z*b)/w,(zdd*a+4*zd*b+4*z*c)/w**2]);}
 }
 return {B,D};
}
function motherKnots(d){return [d.inner.S0/d.S,d.inner.S/d.S,1-.11/d.S];}
function weightedShape(t,m,y,v,a,g){const k=3*m,S=g.ae,
 gr=v/S,ga=t?-k*y/g.B:0,rr=(a-g.l*v)/S**2,ra=t?-k*(v/S-g.fp*y/g.B)/g.B:0,
 aa=t?g.fp*v/(g.B*S)-k*k*y/g.B**2:rr;return [y,gr,ga,rr,ra,aa];}
function arcTails(t,c,m,N,g){
 const out=[];if(t<=c)return Array.from({length:N},()=>[0,0,0,0,0,0]);
 const s=(t-c)/(1-c),z=2*s-1,w=1/(1-c),b=s**3*(1-s)**2,
 b1=s*s*(3-8*s+5*s*s),b2=6*s-24*s*s+20*s**3;
 let a=1,a1=0,a2=0,p=0,p1=0,p2=0;
 for(let j=0;j<N;j++){out.push(weightedShape(t,m,b*a,(b1*a+b*a1)*w,(b2*a+2*b1*a1+b*a2)*w*w,g));
  const f=(2*j+1)/(j+1),h=j/(j+1),z0=f*z*a-h*p,z1=f*(2*a+z*a1)-h*p1,
  z2=f*(4*a1+z*a2)-h*p2;p=a;p1=a1;p2=a2;a=z0;a1=z1;a2=z2;}
 return out;
}
function piecewiseNeumannJet(t,m,J,g,fixed,d){
 if(d.elements)return elementJet(t,m,J,g,fixed,d);
 if(!d.local)return neumannJet(t,m,J,g,fixed);
 const [global,loc]=d.local;if(J!==global+3*loc)throw Error('Inconsistent local radial basis');
 const z=neumannJet(t,m,global,g,fixed);
 for(const cut of motherKnots(d))z.B.push(...arcTails(t,cut,m,loc,g));return z;
}
function localRadii(d,check=false){
 const [g,l]=d.elements?[d.elements+6,d.elements]:d.local,cuts=[0,...motherKnots(d),1],ts=[0,1],counts=[2*g+13,2*l+12,2*l+15,2*l+15];
 for(let i=0;i<4;i++){const n=counts[i]+(check?5:0),a=cuts[i],b=cuts[i+1];ts.push(a,b);
  for(let j=0;j<n;j++){const v=check?(j+.319)/n:(1-Math.cos(Math.PI*(j+.5)/n))/2;ts.push(a+(b-a)*v);}}
 return [...new Set(ts)].sort((a,b)=>a-b);
}
function neumannJet(t,m,J,g,fixed){
 const z=shapeJet(t,m,J,g,true),k=3*m,l=z.base.map((q,i)=>q+k*z.edge[i]/2);
 return {B:m===fixed?z.B:[l,...z.B.slice(0,J-1)],D:l};
}
function neumannGrid(d,amp,M,J,ts,na,fixed=1){
 const nm=M+1,n=nm*J,cosine=Array.from({length:na},(_,j)=>Float64Array.from({length:nm},(_,m)=>Math.cos(m*Math.PI*j/(na-1)))),
  sine=Array.from({length:na},(_,j)=>Float64Array.from({length:nm},(_,m)=>Math.sin(m*Math.PI*j/(na-1))));
 const rings=ts.map(t=>{const geo=motherGeom(t,d),modes=Array.from({length:nm},(_,m)=>piecewiseNeumannJet(t,m,J,geo,fixed,d)),jet=modes[fixed].D,
  base=Array.from({length:na},(_,j)=>Float64Array.from(jet,(q,i)=>amp*q*(i===2||i===4?sine[j][fixed]:cosine[j][fixed])));
  return {t,geo,B:modes.map(z=>z.B),base};});
 return {d,M,J,n,nm,na,nr:ts.length,cosine,sine,rings};
}
function newmannPhysical(p,d){return {M:p.M,J:p.J,x:p.x,d,amount:[],breakpoints:motherKnots(d),prepareMode(t,m,g){
 const b=piecewiseNeumannJet(t,m,p.J,g,p.fixed,d),z=Float64Array.from(b.D,q=>m===p.fixed?q*p.amp:0);
 for(let j=0;j<p.J;j++)for(let k=0;k<6;k++)z[k]+=b.B[j][k]*p.x[m*p.J+j];return z;}};}
function waistBranch(ch,options,prior=null){
 const {M=6,J=8,amp=.03,fixed=1,L=.05,bend=.88,order=5,design=true,iterations=12,cg=55,startY=.16488}=options,
  nt=options.nt||4*J+27,na=options.na||3*M+16,
  t0=Array.from({length:nt},(_,i)=>(1-Math.cos(Math.PI*i/(nt-1)))/2),
  tv=[0,1,...Array.from({length:nt+9},(_,i)=>(i+.31)/(nt+9))],vangle=na+8;
 let Y=startY,amplitude=amp,x=new Float64Array((M+1)*J);if(prior){Y=prior.Y;
  for(let m=0;m<=Math.min(M,prior.M);m++){if(options.elements&&prior.elements){for(let j=0;j<11;j++)x[m*J+j]=prior.x[m*prior.J+j];for(let k=0;k<4;k++)for(let j=0;j<Math.min(options.elements,prior.elements);j++)x[m*J+11+k*options.elements+j]=prior.x[m*prior.J+11+k*prior.elements+j];continue;}const g=options.local?.[0]||J,pg=prior.local?.[0]||prior.J;for(let j=0;j<Math.min(g,pg);j++)x[m*J+j]=prior.x[m*prior.J+j];if(prior.local&&options.local){for(let c=0;c<3;c++)for(let j=0;j<Math.min(prior.local[1],options.local[1]);j++)x[m*J+g+c*options.local[1]+j]=prior.x[m*prior.J+pg+c*prior.local[1]+j];}}}
 function model(y,which,angles,aa=amplitude){const d=motherInput(ch,y,L,bend,order);d.local=options.local||null;d.elements=options.elements||null;
  return [d,neumannGrid(d,aa,M,J,d.local||d.elements?localRadii(d,which===tv):which,angles,fixed)];}
 const hist=[];for(let n=0;n<iterations;n++){const [d,grid]=model(Y,t0,na),a=momentOp(grid,x,true),
  dx=conjugate(grid,a,1e-6,cg).x,da=directions(grid,a.coef,dx),eps=.00008;let dy=0,eta=new Float64Array(x.length);
  if(design||options.varyAmplitude){const [dn,G]=design?model(Y+eps,t0,na):model(Y,t0,na,amplitude+eps),q=momentOp(G,x),df=q.res.map((v,i)=>(v-a.res[i])/eps);
   eta=conjugate(grid,{coef:a.coef,res:df},1e-6,cg).x;const r=directions(grid,a.coef,eta);
   let num=0,den=.00002;for(let i=0;i<r.length;i++){r[i]+=df[i];num-=r[i]*(a.res[i]+da[i]);den+=r[i]*r[i];}const lim=design?.018:.0025;dy=Math.max(-lim,Math.min(lim,num/den));}
  for(let j=0;j<dx.length;j++)dx[j]+=dy*eta[j];let moved=false;
  for(const w of [1,.65,.35,.15,.06,.02]){
   const y=design?Y+w*dy:Y,aa=design?amplitude:amplitude+w*dy;if(y<.015||y>.34||aa<amp*.7||aa>amp*1.3)continue;const G=dy?model(y,t0,na,aa)[1]:grid,xx=x.map((v,i)=>v+w*dx[i]),b=momentOp(G,xx);
   if(b.rms<a.rms*.9999999&&b.h2>.02&&b.Kmax<9.5){Y=y;amplitude=aa;x=xx;hist.push([Y,b.rms,b.max,b.Kmax,aa]);moved=true;break;}}
  if(!moved)break;}
 const [d,gv]=model(Y,tv,vangle),v=momentOp(gv,x),p={Y,L,bend,order,M,J,amp:amplitude,fixed,local:d.local,elements:d.elements,x:Array.from(x),hist,err:v.max,rms:v.rms,K:v.Kmax};
 return {p,d};
}
function shoulderStats(p){
 const B=Array.from({length:p.M+1},(_,m)=>m===p.fixed?p.amp:p.x[m*p.J]);B[0]+=.5*(1+.11**2);
 const R=1/.617,A=.9027109043003549,d=A-R,H=Math.PI/3,w=[],all=[];
 for(let i=0;i<=360;i++){const q=H*i/360,u=H-q;let rho=0,ru=0,ruu=0;B.forEach((v,m)=>{const k=3*m;rho+=v*Math.cos(k*u);ru-=k*v*Math.sin(k*u);ruu-=k*k*v*Math.cos(k*u);});
 const v=(1-ruu)/Math.sqrt(2*rho-.11**2-ru**2),goal=.5*(R*R+d*d+2*R*d*Math.cos(.617*q)+.11**2);all.push(v);if(q<=.79)w.push([rho-goal,v]);}
 return {beta:B,shoulderRhoMax:Math.max(...w.map(a=>Math.abs(a[0]))),shoulderK:[Math.min(...w.map(a=>a[1])),Math.max(...w.map(a=>a[1]))],allK:[Math.min(...all),Math.max(...all)]};}function reflectReceiver(p,d,options={}){
 const {angles=144,steps=576,spans=96,modes=60,width=[.15,.13,.065]}=options,
   field=newmannPhysical(p,d),sp=ellRim(field,angles,steps,spans,(r,g)=>diskSpectrum(r,g,modes)),
   ch=[],last=sp.at(-1);for(let m=0;m<=modes;m++)for(let k=0;k<3;k++){if(!m&&k===1)continue;
    ch.push({f:3*m,comp:k,c:[k===2?m===0?.35:0:last[m][k][0],m===0&&k===2?1:0,0]});}
 const cap=common(ch,sp,d,width),cylinder={gram:0,K:0,minRadius:2,maxRadius:0,pairWidth:0};
 for(let n=0;n<=512;n++){const u=Math.PI*n/(3*512),A=[0,0],D=[0,0],E=[0,0];for(const q of ch){
   if(q.comp>=2)continue;const k=q.f,y=q.c[0],a=q.comp===1?Math.sin(k*u):Math.cos(k*u),b=k*(q.comp===1?Math.cos(k*u):-Math.sin(k*u));
   A[q.comp]+=y*a;D[q.comp]+=y*b;E[q.comp]-=k*k*y*a;}
  const x=D[0]-A[1],y=D[1]+A[0],xx=E[0]-2*D[1]-A[0],yy=E[1]+2*D[0]-A[1],sp=x*x+y*y,r=Math.hypot(...A);
  cylinder.gram=Math.max(cylinder.gram,Math.abs(sp-1));cylinder.K=Math.max(cylinder.K,Math.abs(x*yy-y*xx)/sp**1.5);
  cylinder.minRadius=Math.min(cylinder.minRadius,r);cylinder.maxRadius=Math.max(cylinder.maxRadius,r);}
 return {cap,cylinder,sp,ch,width};
}

function main(argv){
 const ch=waistTrace(r327Meridian(768),128),bc=fullBoundary(ch,.24),hash=v=>crypto.createHash('sha256').update(Buffer.from(Float64Array.from(v).buffer)).digest('hex'),
 elements=argv.includes('--elements'),fixedG=argv.includes('--fixed-Y'),flag=argv.indexOf('--Y'),Y=flag>=0?Number(argv[flag+1]):.16485,
 L=.05,bend=.88,amp=.025;
 console.log(JSON.stringify({stage:'waist-input',data:hash(ch.flatMap(q=>q.c)),degree:bc.length-1,first:bc.slice(0,4),
  linearTrace:linearTrace(motherInput(ch,Y,L,bend),bc,8,2000).out}));
 let p=null;for(const [M,g,l] of [[6,9,4],[9,11,6],[13,13,8],[17,15,10]]){
  const c=elements?l-1:0,J=elements?11+4*c:g+3*l,opts={M,J,local:elements?null:[g,l],elements:c||null,
  amp,design:!fixedG,L,bend,startY:Y,iterations:elements&&M===6?14:12,cg:elements?75:70};
  const out=waistBranch(ch,opts,p);p=out.p;const a=ellRim(newmannPhysical(p,out.d),144,576,72,null,144);
  const row={M,J,Y:p.Y,amp:p.amp,state:hash(p.x),scalarRMS:p.rms,scalarMax:p.err,
   physicalGram:a.gram,formK:a.maxAbsK,top:a.top,shoulder:shoulderStats(p),accepted:p.hist.length};
  if(argv.includes('--reflect')){const b=reflectReceiver(p,out.d);row.closedCap=b.cap;row.cylinder=b.cylinder;
    row.positionRingSHA=hash(b.sp.flat(4));row.waistSHA=hash(b.ch.flatMap(x=>x.c));}
  console.log(JSON.stringify(row));}
}
module.exports={waistTrace,cuffAt,cuffRise,motherInput,motherGeom,motherKnots,turnInput,turnGeom,
 linearTrace,elementJet,localRadii,waistBranch,newmannPhysical,shoulderStats,reflectReceiver};
if(require.main===module)main(process.argv.slice(2));
