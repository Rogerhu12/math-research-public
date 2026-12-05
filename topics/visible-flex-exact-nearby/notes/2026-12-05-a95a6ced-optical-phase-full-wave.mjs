/** Numerical nonlinear Gauss--Codazzi shooting for a positive Gaussian/spherical cap.
 *
 * The angular density uses a fixed finite triangle and normal-angle corrections
 * supported off |phi| <= .4925. The negative meridian uses an optical clock
 * ratio eta with two continuum moments:
 *   integral(eta-1) d optical_phase = dtau
 *   integral(eta^2-1) d log(a) = 0.
 * Consequently both end metric germs and the incoming radius/slope are fixed
 * at fixed H. The implementation evaluates these moments by quadrature. The
 * regular root is followed by an interior controlled Gaussian curvature and
 * a scalar shooting condition for a genuine spherical pole. All reported
 * samples, Fourier tails, integration and conditioning are floating evidence.
 * This is a changed R395-family profile.
 */
function fairbody(a0,l0,opts={}) {
 const p=opts.peak??.325,w=opts.width??.2225,F=opts.floor??.025,d=opts.begin??.015,dw=opts.delta??.16;
 const tau=p+3.3*w+1e-7, count=6000, ds=tau/count;
 const sm=t=>t<0?0:t>1?1:t*t*t*(10+t*(-15+6*t));

 const hk=globalThis.kControls??[],ccent=[.08,.15,.26,.39,.52,.66,.81,.93],wcent=[.08,.1,.125,.16,.16,.14,.14,.115];
 function ctl(s){if(!hk.length||s<=.025||s>=1.03)return 1;const g=sm((s-.025)/.10)*sm((1.03-s)/.18);return Math.exp(g*hk.reduce((a,h,i)=>a+h*Math.exp(-(((s-ccent[i])/wcent[i])**2)),0));}
 const kval=(s,A)=>{let z=(s-p)/w,E=1-sm((z-2.5)/.8),W=sm((s-d)/dw),base=(opts.k1??6.7)*s+(opts.k2??4)*s*s+(opts.k3??90)*s**3;
 return ((1-W)*base+W*(F+A*Math.exp(-z*z+(opts.skew??0)*z**3/(1+z*z)+(opts.flat??0)*z**4/(1+z**4))*E))*ctl(s);};
 const ga=Array.from({length:2*count+1},(_,j)=>kval(ds*j/2,1)-kval(ds*j/2,0)),ba=ga.map((_,j)=>kval(ds*j/2,0));
 const run=(A,save=false)=>{let a=a0,l=l0,x=[],v=[];for(let i=0;i<count;i++){if(save){x.push(a);v.push(l);}let k0=ba[2*i]+A*ga[2*i],km=ba[2*i+1]+A*ga[2*i+1],k1=ba[2*i+2]+A*ga[2*i+2],la=-k0*a,ab=l+ds*la/2,lb=-km*(a+ds*l/2),ac=l+ds*lb/2,lc=-km*(a+ds*ab/2),ad=l+ds*lc,ld=-k1*(a+ds*ac);a+=ds*(l+2*ab+2*ac+ad)/6;l+=ds*(la+2*lb+2*lc+ld)/6;}x.push(a);v.push(l);return {a,l,x,v,energy:l*l+F*a*a};};
 let lo=1,hi=7;for(let i=0;i<46;i++){let x=(lo+hi)/2;if(run(x).energy>1)hi=x;else lo=x;}
 let A=(lo+hi)/2,tail=run(A,true),L=tau+Math.asin(Math.sqrt(F)*tail.a)/Math.sqrt(F),square=Math.sqrt(F);
 function coeff(y){let r=L*Math.exp(y),s=L-r;
 if(s>=tau){let a=Math.sin(square*r)/square,v=Math.cos(square*r);return [r/a,v,1,square,a];}
 let t=Math.max(0,s/ds),j=Math.min(count-1,Math.floor(t)),f=t-j,aa=tail.x[j]*(1-f)+tail.x[j+1]*f,vl=tail.v[j]*(1-f)+tail.v[j+1]*f,cc=Math.sqrt(Math.max(0,1-vl*vl))/aa,k=kval(s,A);return [r/aa,-vl,k/cc**2,cc,aa];}
 return {coeff,L,tau,A,tail:tail.a,F,forK:s=>kval(s,A),v:s=>s<.001?l0:tail.v[Math.min(count,Math.floor(s/ds))],a:s=>s<.001?a0:tail.x[Math.min(count,Math.floor(s/ds))]};}
function makeProfile(H,pot,controls){let count=10000,top=5,dx=top/count,ZZ=new Float64Array(count+1),PP=new Float64Array(count+1),root=Math.cbrt(pot);ZZ[0]=1;
function Q(x){let q=pot-x*x*x;if(!controls.length||x<=.26||x>=root)return q;let t=Math.sqrt(x*x*x),rt=Math.sqrt(pot),phi=.5*(t*Math.sqrt(Math.max(q,0))+pot*Math.asin(Math.min(1,t/rt))),phase=phi*2/(pot* Math.PI/2),r=(x-.26)/(root-.26);
 function sm(u){if(u<=0)return 0;if(u>=1)return 1;return u**3*(10+u*(-15+6*u));}
 let w=sm(r/.08)*sm((1-r)/.08),v=0;for(let j=0;j<controls.length;j++){let freq=6*j+2;v+=controls[j]*Math.cos(2*freq*phi);}return q*Math.exp(w*v);}
for(let i=0;i<count;i++){let x=i*dx,z=ZZ[i],p=PP[i],a=-2.25*x*Q(x),b=-2.25*(x+dx/2)*Q(x+dx/2),c=-2.25*(x+dx)*Q(x+dx),z1=p,p1=a*z,z2=p+dx*p1/2,p2=b*(z+dx*z1/2),z3=p+dx*p2/2,p3=b*(z+dx*z2/2),z4=p+dx*p3,p4=c*(z+dx*z3);
 ZZ[i+1]=z+dx*(z1+2*z2+2*z3+z4)/6;PP[i+1]=p+dx*(p1+2*p2+2*p3+p4)/6;}
return function(x){let i=Math.min(count-1,Math.floor(x/dx)),u=x/dx-i,z=ZZ[i],p=PP[i],v=ZZ[i+1],d=PP[i+1],a=3*(v-z)-dx*(2*p+d),b=-2*(v-z)+dx*(p+d);return [z+u*(dx*p+u*(a+u*b)),p+u*(2*a+3*u*b)/dx,Q(x)];}}

function runNeg(c){
const n=c.nodes??512,P=8192,q=c.q??.15,e=c.e??0,H=c.H??.3,pot=c.pot??(2/3),X=Math.cbrt(pot),cut=c.cut??X,nx=c.nx??700,twopi=2*Math.PI;
function fft(re,im,inv=false){
 let n=re.length,j=0;
 for(let i=1;i<n;i++){let h=n>>1;for(;j&h;h>>=1)j^=h;j^=h;if(i<j){let z=re[i];re[i]=re[j];re[j]=z;z=im[i];im[i]=im[j];im[j]=z;}}
 for(let m=2;m<=n;m*=2){let th=(inv?1:-1)*twopi/m,cr=Math.cos(th),ci=Math.sin(th);
 for(let k=0;k<n;k+=m){let wr=1,wi=0;for(let j=0;j<m/2;j++){let u=k+j,v=u+m/2,rr=re[v]*wr-im[v]*wi,ii=re[v]*wi+im[v]*wr;
 re[v]=re[u]-rr;im[v]=im[u]-ii;re[u]+=rr;im[u]+=ii;let w=wr*cr-wi*ci;wi=wr*ci+wi*cr;wr=w;}}}
 if(inv)for(let i=0;i<n;i++){re[i]/=n;im[i]/=n;}}
let co=new Float64Array(P),im=new Float64Array(P),wm=new Float64Array(401),cc=1,den=0,B=1.7666387502854499;
for(let i=0;i<wm.length;i++){let t=2*(i+.5)/wm.length-1;wm[i]=Math.exp(-1/(1-t*t));den+=wm[i];}
let A2=0;for(let j=0;6*j+2<P/2;j++){let nk=6*j+2,h=0;
 for(let i=0;i<wm.length;i++)h+=wm[i]*Math.cos(nk*.022*(2*(i+.5)/wm.length-1));
 let w=(j%2===0?1:-1)*2/B*cc/(3*j+1)*h/den;if(j===0)A2=w;co[nk]=co[P-nk]=P*w/2;cc*=(j+2/3)/(j+1);}
fft(co,im,true);
let ep=c.ep??[e],W=co.map((_,i)=>1+ep.reduce((a,v,j)=>a+2*(j+1)*v*Math.cos(2*(j+1)*twopi*i/P),0)),mbar=co.reduce((a,v,j)=>a+v*W[j],0)/P;
let rho=co.map(z=>1+q*(z-mbar)/(1-mbar));let bctl=globalThis.phiCtl??[];
if(bctl.length){
 let pp=Array.from({length:P},(_,i)=>{let r=i*twopi/P;return r+ep.reduce((a,v,j)=>a+v*Math.sin(2*(j+1)*r),0);});
 let lim=.4925,dt=.27,wm=pp.map(t=>{let z=t%Math.PI;if(z>Math.PI/2)z-=Math.PI;let u=(Math.abs(z)-lim)/dt;if(u<=0)return [0,0];if(u>=1)return [1,0];let f=u**5*(126-420*u+540*u**2-315*u**3+70*u**4);let df=630*u**4*(1-u)**4/dt*Math.sign(z);return [f,df];});
 let fmode=(k,i)=>wm[i][0]*Math.cos(k*pp[i])+wm[i][1]*Math.sin(k*pp[i])/k;
 let moments=bctl.map(([k])=>pp.reduce((a,t,i)=>a+W[i]*fmode(k,i)*Math.abs(Math.sin(t)),0)),base=pp.reduce((a,t,i)=>a+W[i]*fmode(2,i)*Math.abs(Math.sin(t)),0);
 for(let i=0;i<P;i++)rho[i]+=(globalThis.looseMoment??0)*fmode(2,i)+bctl.reduce((a,[k,w],j)=>a+w*(fmode(k,i)-moments[j]/base*fmode(2,i)),0);
}
let arc=rho.map((z,i)=>z*W[i]-1);
im.fill(0);fft(arc,im);for(let i=0;i<P;i++){let k=i<P/2?i:i-P,ai=arc[i],bi=im[i];arc[i]=k?bi/k:0;im[i]=k?-ai/k:0;}fft(arc,im,true);
for(let i=0;i<P;i++)arc[i]+=i*twopi/P;
let y=Array.from({length:(c.labels===false?2:4)},()=>new Float64Array(n)); for(let i=0,lo=0;i<n;i++){let z=i*twopi/n;while(lo<P-1&&arc[lo+1]<=z)lo++;let hi=(lo+1)%P,t=(z-arc[lo])/((hi?arc[hi]:twopi)-arc[lo]);y[1][i]=-((1-t)*rho[lo]+t*rho[hi]);}
let C=[1];for(let j=0;j<25;j++)C.push((-2.25*pot*C[j]+2.25*(j?C[j-1]:0))/((3*j+3)*(3*j+2)));
let mer=globalThis.meridianFilter??null;function radial(t){let si=Math.sin(t),cs=Math.cos(t),x=cut*si*si,[z,zx,q]=globalThis.profile(x),v=-2*zx/3,d=H*H+v*v,k=-H*H*x*q*z**4/d**2,A0=1/z,[dA,w]=mer?mer(x):[0,1];return [A0+dA,v/Math.sqrt(d),k*A0/((A0+dA)*w),3*cut*si*cs*Math.sqrt(d)/z**2*w];}
function der(z){let a=Float64Array.from(z),b=new Float64Array(n);fft(a,b);for(let i=0;i<n;i++){let k=i==n/2?0:i<n/2?i:i-n,ri=a[i];a[i]=-k*b[i];b[i]=k*ri;}fft(a,b,true);return a;}
function slope(Y,ro){let D=Y.map(der),Z=Y.map(x=>new Float64Array(n)),[a,b,k,cl]=ro,nn=Math.sqrt(Math.max(0,-k));b/=a;
 for(let i=0;i<n;i++){let u=Y[0][i],v=Y[1][i],du=D[0][i],dv=D[1][i],sq=u*u+k*v*v;
 Z[0][i]=cl*((u*du+k*v*dv)/a-b*u*(1+sq));Z[1][i]=cl*((u*dv-v*du)/a+b*v*(1-sq));
 if(Y.length>2){Z[2][i]=cl*(u-nn*v)/a*(1+D[2][i]);Z[3][i]=cl*(u+nn*v)/a*(1+D[3][i]);}}return Z;}
function plus(Y,Z,h){return Y.map((z,k)=>z.map((v,i)=>v+h*Z[k][i]));}
let h=Math.PI/(2*nx),opt=0;
for(let j=0;j<nx;j++){let a=radial(j*h),b=radial((j+.5)*h),d=radial((j+1)*h);let s1=slope(y,a),s2=slope(plus(y,s1,h/2),b),s3=slope(plus(y,s2,h/2),b),s4=slope(plus(y,s3,h),d);for(let i=0;i<n;i++)for(let k=0;k<y.length;k++)y[k][i]+=h*(s1[k][i]+2*s2[k][i]+2*s3[k][i]+s4[k][i])/6;
 let fac=z=>z[3]*Math.sqrt(Math.max(0,-z[2]))/Math.sqrt(1-z[1]*z[1]);opt+=h*(fac(a)+4*fac(b)+fac(d))/6;}
function interp(z,v){let w=(v/twopi*n)%n;if(w<0)w+=n;let i=Math.floor(w),t=w-i,a=z[(i+n-1)%n],b=z[i%n],d=z[(i+1)%n],f=z[(i+2)%n];return b+.5*t*(d-a+t*(2*a-5*b+4*d-f+t*(3*(b-d)+f-a)));}
let labels=y.length==4;if(!labels){y.push(new Float64Array(n));y.push(new Float64Array(n));}let dd=der(y[3]);function hop(x){let z=x+.52;for(let j=0;j<7;j++)z-=(z+interp(y[3],z)-x)/(1+interp(dd,z));return z+interp(y[2],z);}
let F=Array.from({length:n},(_,i)=>hop(twopi*i/n)-twopi*i/n),F3=Array.from({length:n},(_,i)=>hop(hop(hop(twopi*i/n)))-twopi*i/n-Math.PI);
let Fourier=(z,which)=>{let re=Float64Array.from(z),im=new Float64Array(n);fft(re,im);return Array.from({length:Math.min(c.maxm??128,n/4-1)},(_,j)=>(which===1?-im[2*j+2]:re[2*j+2])*2/n);};
let Yc=y[1].map(v=>-1/v),Ym=y[0].map((u,i)=>u/y[1][i]);let [a,s]=radial(Math.PI/2);let O=1+q,ap=0;
for(let i=0;i<P/4;i++){let t=twopi*(i+.5)/P,psi=t+ep.reduce((a,v,j)=>a+v*Math.sin(2*(j+1)*t),0);O-=.5*(rho[i]*W[i]+rho[i+1]*W[i+1])*Math.sin(psi)*twopi/P;}
let gp=Math.PI/6-.022;ap=2*(gp+ep.reduce((a,v,j)=>a+v*Math.sin(2*(j+1)*gp),0));
let range=z=>[Math.min(...z),Math.max(...z),z.reduce((x,y)=>x+y,0)/n];
let RR=Float64Array.from(rho),RI=new Float64Array(P);fft(RR,RI);for(let i=0;i<P;i++){let k=i===P/2?0:i<P/2?i:i-P,r=RR[i];RR[i]=-k*RI[i];RI[i]=k*r;}fft(RR,RI,true);let rGp=Math.max(...RR.map((z,i)=>Math.abs(z)/W[i]));let Jfold=[];if(labels){let Wf=Float64Array.from({length:n},(_,i)=>{let x=twopi*i/n,t=hop(x);return (t+hop(t)-2*x-Math.PI)/3;}),Wd=der(Wf);for(let j=0;j<=6;j++){let co=0,si=0;for(let i=0;i<n;i++){let xx=twopi*i/n+Wf[i],w=(1+Wd[i])*F3[i]/n;co+=w*Math.cos(6*j*xx);si+=w*Math.sin(6*j*xx);}if(j>0)Jfold.push(2*co,2*si);else Jfold.push(co);}}return {Jfold,a,s,O,ap,rGp,rmax:Math.max(...rho),psimin:Math.min(...W),rmin:Math.min(...rho),C:Fourier(Yc,0),M:Fourier(Ym,1),cm:range(Yc)[2],foot:range(F),triple:range(F3),dmin:1+Math.min(...dd,...der(y[2])),optics:opt,tripleCos:Fourier(F3,0).slice(0,9),tripleSin:Fourier(F3,1).slice(0,9)};
}
function runPositive(a,sigma,cs,bt,beta,bas,rmi=0.01,xmax=.999,res=650,steps=25,maxit=200){
const modes=cs.length,nth=3*modes+4,log0=-rmi,dy=(xmax-log0)/res,Nx=2500,dx=1/Nx;
let nn=Array.from({length:modes},(_,i)=>2*(i+1));let co=Array.from({length:nth},(_,i)=>nn.map(n=>Math.cos(Math.PI/2*(i+.5)*n/nth))),si=Array.from({length:nth},(_,i)=>nn.map(n=>Math.sin(Math.PI/2*(i+.5)*n/nth)));
const fb=fairbody(a,sigma,globalThis.fairOpt??{}),coeff=fb.coeff,R=fb.L,J=fb.tau;
let geo=Array.from({length:res+1},(_,i)=>coeff(log0+i*dy));let mid=Array.from({length:res},(_,i)=>coeff(log0+(i+.5)*dy));
let matrix=n=>Array.from({length:res+1},()=>new Float64Array(n));let p=matrix(modes);p[0].fill(1);
for(let i=0;i<res;i++)for(let j=0;j<modes;j++){
 let [d,v,G]=mid[i],n=nn[j],b=v*(G-1),s=Math.hypot(b,2*n*Math.sqrt(G));
 let ep=(b+s)/(2*n),em=(b-s)/(2*n),P=p[i][j],h=Math.exp(-d*s*dy),diff=ep-em;
 p[i+1][j]=ep+(P-ep)*h*diff/((P-em)-(P-ep)*h);
}
if(globalThis.linearOnly) return {R,J,okay:true,p:Array.from(p.at(-1)),energyA:fb.A,C0:geo.at(-1)[3],curv:0,mean:0,cap:cs.map((x,j)=>x*p[res][j]),cfmax:(()=>{let val=0;for(let j=1;j<=1600;j++){let s=j*.00065,d=.00001,k=fb.forK(s),kp=fb.forK(s+d),km=fb.forK(s-d),a=fb.a(s),v=fb.v(s);val=Math.max(val,4*k-((kp+km-2*k)/d**2+v/a*(kp-km)/(2*d))/k);}return val;})()};
function step(z,k,f,dt){let e=Math.expm1(k*dt);return z*(e+1)+f*(Math.abs(k)>1e-10?e/k:dt);}
let E=matrix(modes+1),M=matrix(modes),N=matrix(modes+1),Cref=geo.at(-1)[3];let trace=[],result,okay=false;
for(let jj=1;jj<=steps;jj++){let lam=jj/steps,dam=.38,it=0;for(it=0;it<maxit;it++){
let cmin=Infinity;for(let i=0;i<=res;i++){N[i].fill(0);let g=geo[i][2];for(let k=0;k<nth;k++){let d=E[i][0],v=0;for(let j=0;j<modes;j++){d+=E[i][j+1]*co[k][j];v+=M[i][j]*si[k][j]};cmin=Math.min(cmin,1+d);
let val=(g*d*d+v*v)/(1+d);N[i][0]+=val/nth;for(let j=0;j<modes;j++)N[i][j+1]+=2*val*co[k][j]/nth;}}
if(cmin<.001||!Number.isFinite(cmin)){trace.push(["negative",jj,it,cmin]);break;}
let eta=matrix(modes+1),mix=matrix(modes),src=matrix(modes);
for(let i=0;i<res;i++){let [d,v,g]=mid[i];for(let j=0;j<modes;j++){let n=nn[j],t=.5*(p[i][j]+p[i+1][j]),Q=.5*(N[i][j+1]+N[i+1][j+1]);src[i+1][j]=step(src[i][j],-d*(v*(1+g)+n*t),-d*(n+v*t)*Q,dy);}}
for(let j=0;j<modes;j++)eta[res][j+1]=cs[j]*lam/Cref;
for(let i=res-1;i>=0;i--){let [d,v,g]=mid[i];for(let j=0;j<modes;j++){let n=nn[j],t=.5*(p[i][j]+p[i+1][j]),Q=.5*(N[i][j+1]+N[i+1][j+1]),s=.5*(src[i][j]+src[i+1][j]);eta[i][j+1]=step(eta[i+1][j+1],d*(n*t-2*v*g),d*(n*s+v*Q),-dy);}}
eta[0][0]=Math.hypot(1,eta[0][1])-1;
for(let i=0;i<res;i++){let [d,v,g]=mid[i],s=.5*(N[i][0]+N[i+1][0]);eta[i+1][0]=step(eta[i][0],-2*d*v*g,d*v*s,dy);}
let delta=0;for(let i=0;i<=res;i++){for(let j=0;j<modes;j++)mix[i][j]=p[i][j]*eta[i][j+1]+src[i][j];for(let j=0;j<=modes;j++){let dd=eta[i][j]-E[i][j];delta=Math.max(delta,Math.abs(dd));E[i][j]+=dam*dd;}for(let j=0;j<modes;j++)M[i][j]+=dam*(mix[i][j]-M[i][j]);}
if(delta<2e-6){trace.push([lam,it,cmin,eta[0][1],(1+E[res][0])*Cref,M[res][0]*Cref]);break;}
}
if(it>=maxit||trace.at(-1)?.[0]==="negative")break;if(jj===steps)okay=true;
}
let curv=0,cmin=Infinity;for(let i=0;i<=res;i++){let G=geo[i][2],C0=geo[i][3];for(let k=0;k<nth;k++){let c=1+E[i][0],b=0;for(let j=0;j<modes;j++){c+=E[i][j+1]*co[k][j];b+=M[i][j]*si[k][j];}let A=(G+b*b)/c;curv=Math.max(curv,.5*C0*(A+c+Math.hypot(A-c,2*b)));cmin=Math.min(cmin,c*C0);}}
const aR=geo[res][4],aE=geo[0][4];
const bulk=cs.map((target,j)=>{
  const n=2*(j+1);
  let value=-aR*geo[res][1]*Cref*M[res][j]/n+aE*geo[0][3]*(E[0][j+1]+geo[0][1]*M[0][j]/n);
  for(let i=0;i<res;i++){
    const span=fb.L*Math.exp(log0+i*dy)*Math.expm1(dy);
    const [d,vo,G,C0,r]=mid[i],u=(geo[i][3]*M[i][j]+geo[i+1][3]*M[i+1][j])/(2*n);
    value+=span*(n*n-vo*vo-r*r*G*C0*C0)*u;
  }
  return value/aR-target;
});
return {R,J,bulk,poleEta:E[0][1],sphereRadius:fb.tail,poleC0:Math.sqrt(fb.F),energyA:fb.A,curv,cmin,krim:geo.at(-1)[2]*geo.at(-1)[3]**2,p:Array.from(p.at(-1)),okay,trace:trace.slice(-4),mean:(1+E.at(-1)[0])*Cref,bt:bt,cap:Array.from(M.at(-1),x=>x*Cref)};
}


const E0=[0.025787485927693726,-0.01396476898176856,-0.009436620122505223,-0.004508596104744795,-0.0004251855697270804,0.002526516656604447,0.0006175430231490779],pot0=2/3-.0000993993685275221;
function exactOpticalMeridian(p,co,dtau) {
 const N=6000,a=.045,b=.87,dx=(b-a)/N,tw=Math.PI*2;
 const ramp=t=>t<=0?0:t>=1?1:1/(1+Math.exp(1/t-1/(1-t)));
 const arr=Array.from({length:N+1},(_,i)=>{let x=a+dx*i,[Z,V,Q]=p(x),h=.5*(Math.sqrt(x**3)*Math.sqrt(Math.max(0,pot0-x**3))+pot0*Math.asin(Math.min(1,Math.sqrt(x**3/pot0)))),c=ramp((x-a)/.055)*ramp((b-x)/.042),bg=co.map((v,j)=>c*(j%2?Math.sin:Math.cos)(2*(2+6*Math.floor(j/2))*h));return {x,la:-V/Z,ta:1.5*Math.sqrt(x*Q),f:h,c,bg,A:1/Z};});
 const sum=fn=>arr.reduce((T,z,i)=>T+(i===0||i===N?.5:1)*dx*fn(z),0);
 const st=sum(z=>z.c*z.ta),mt=sum(z=>z.c*z.ta*z.f)/st;
 for(let z of arr)z.z=z.c*(z.f-mt);
 const zl=sum(z=>z.z*z.la),cl=sum(z=>z.c*z.la),mis=co.map((_,j)=>sum(z=>z.bg[j]*z.ta)/st);
 for(let z of arr)z.dy=z.c*dtau/st+co.reduce((t,v,j)=>t+v*(z.bg[j]-z.c*mis[j]),0);
 let dy0=sum(z=>z.la*z.dy)/zl;
 for(let z of arr)z.dy-=dy0*z.z;
 const A=sum(z=>z.la*z.z*z.z),B=sum(z=>z.la*z.z*(1+z.dy)),C=sum(z=>z.la*z.dy*(2+z.dy));
 const disc=B**2-A*C,t=-C/(B+Math.sign(B)*Math.sqrt(disc));if(!Number.isFinite(t))throw Error('incompatible radial constraints');
 let logr=[0],tmp=arr.map(z=>{let q=1+z.dy+t*z.z;if(q<.12)throw Error('radial orientation');return q*q;});
 for(let i=0;i<N;i++)logr.push(logr[i]+dx/2*(arr[i].la*(tmp[i]-1)+arr[i+1].la*(tmp[i+1]-1)));
 let sc=arr.map((z,i)=>Math.exp(logr[i])),sh=arr.map((z,i)=>z.A*(sc[i]-1)),wr=tmp.map((q,i)=>q*sc[i]);
 let filt=x=>{if(x<=a||x>=b)return [0,1];let zz=(x-a)/dx,i=Math.min(N-1,Math.floor(zz)),f=zz-i;return [sh[i]+f*(sh[i+1]-sh[i]),wr[i]+f*(wr[i+1]-wr[i])];};
 filt.range=[Math.min(...wr),Math.max(...wr)];filt.maxshift=Math.max(...sh.map(Math.abs));filt.end=logr.at(-1);return filt;
}
function allHigh(v,cf,mode='full',ind=0,pre){
 let nw=cf.nw??47,nj=cf.nj??32,nk=8,H=v.at(-1),wa=v.slice(0,nw),mer=v.slice(nw,nw+nj),K=v.slice(nw+nj,nw+nj+8),psCount=cf.npsi??0,ep=E0.map((z,j)=>z+(j<psCount?v[nw+nj+8+j]:0)),dt=v.at(-2),m=cf.m??48;
 globalThis.profile=makeProfile(H,pot0,[]);globalThis.Hcap=H;globalThis.Ccap=pot0;globalThis.kControls=K;globalThis.linearOnly=false;
 globalThis.looseMoment=(cf.freeMoment??false)?v[nw+nj+8+psCount]:0;globalThis.phiCtl=wa.map((w,j)=>[4+2*j,w]);globalThis.meridianFilter=exactOpticalMeridian(globalThis.profile,mer,dt);
 let b=pre??runNeg({nodes:cf.n??512,nx:cf.nx??600,m,H,pot:pot0,maxm:128,ep,labels:mode==='fold'||(cf.fold??false)});
 let out={C:b.C,M:b.M,cm:b.cm,a:b.a,s:b.s,range:globalThis.meridianFilter.range,sh:globalThis.meridianFilter.maxshift,fold:b.Jfold,rmin:b.rmin,rmax:b.rmax,gp:b.rGp,O:b.O,wgrid:Array.from({length:90},(_,j)=>globalThis.meridianFilter(.045+.825*(j+.5)/90)[1])};
 if(mode==='neg')return out;if(mode==='fold')return {...out,triple:b.triple,dmin:b.dmin,optics:b.optics,tripleCos:b.tripleCos,tripleSin:b.tripleSin};
 let c=b.C.slice(0,m);if(mode==='C')c[ind]+=.00001;
 let P=runPositive(b.a,b.s,c,b.M.slice(0,m),0,0,cf.pole??8,-(cf.end??.00003),cf.res??460,cf.steps??3,100);
 let gg=geoK(b,K);
 return {...out,bulk:P.bulk,p:P.p,cap:P.cap,mean:P.mean,peak:P.curv,geo:gg,kfloor:P.cmin,err:P.cap.map((x,i)=>x-b.M[i])};
}
function geoK(b,kk){globalThis.kControls=kk;let f=fairbody(b.a,b.s);let kkf=[];for(let j=0;j<240;j++){let s=.005+1.045*(j+.5)/240,h=.00002,k=f.forK(s),kp=f.forK(s+h),km=f.forK(s-h),del=(km+kp-2*k)/h**2+f.v(s)/f.a(s)*(kp-km)/(2*h);kkf.push(4*k-del/k);}return [f.L,...kkf];}
import fs from 'node:fs';
const args=process.argv.slice(2),spec=JSON.parse(fs.readFileSync(args[0],'utf8')),v=[...spec.v],cf=spec.cf,tag=args[1]??'base',j=+(args[2]??0),nw=cf.nw,nj=cf.nj;let mode='full',pre;
if(tag==='C'){mode='C';pre=spec.b;}
if(tag==='ang'){v[j]+=.000006;mode='neg';}
if(tag==='mer'){v[nw+j]+=.00015;mode='neg';}
if(tag==='pos'){v[nw+nj+j]+=.0002;pre=spec.b;}
if(tag==='psi'){v[nw+nj+8+j]+=.000003;mode='neg';}
if(tag==='free'){v[nw+nj+8+(cf.npsi??0)]+=.000006;mode='neg';}
if(tag==='dt'){v[v.length-2]+=.00002;mode='neg';}
if(tag==='H'){v[v.length-1]+=.00015;}
if(tag==='fold')mode=tag;

if(tag==='qcheck'){
  const {solvePhysicalMixedCap}=await import('./2026-12-05-a95a6ced-physical-mixed-potential.mjs');
  const b=allHigh(v,cf,'neg'),K=v.slice(nw+nj,nw+nj+8);
  globalThis.kControls=K;
  const metric=fairbody(b.a,b.s),cells=1250,X=5.25,dx=X/cells;
  let z=0,samples=[];
  for(let i=0;i<=cells;i++){
    const [d,polarSlope,G,C0,a]=metric.coeff(-z);
    samples.push({a,v:-polarSlope,d:G,d0:C0,y:metric.L*(1-Math.exp(-z))});
    const change=t=>1/metric.coeff(-t)[0],g1=1/d,g2=change(z+dx*g1/2),g3=change(z+dx*g2/2),g4=change(z+dx*g3);
    z+=dx*(g1+2*g2+2*g3+g4)/6;
  }
  const modes=cf.m+32;
  const out=solvePhysicalMixedCap(b.M.slice(0,cf.m),samples,X,{modes,angles:2*modes+16,iterations:22});
  const e=out.rootAngularCosine.slice(0,cf.m).map((value,i)=>value-b.C[i]);
  console.log(JSON.stringify({norm:Math.hypot(...e),first48:Math.hypot(...e.slice(0,48)),mean:out.rootAngularMean-b.cm,axis:[out.history.at(-1).firstAxis,out.history.at(-1).secondAxis],change:out.history.at(-1).largestSourceChange,max:Math.max(...e.map(Math.abs))}));
}else console.log(JSON.stringify(allHigh(v,cf,mode,j,pre)));
