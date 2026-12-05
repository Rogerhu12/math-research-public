/** Floating joint Gaussian/spherical cap diagnostic, actual modified negative meridional arclength and material-waist input. Different from R395. A periodized C4 plateau cutoff protects |normal angle|<.471. Physical approach and exact parameters in the accompanying note. Curvature cofactors are sampled diagnostics. */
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
/** Original-spectral metric, then localized negative-potential controls and
 * exact circular-arc-preserving nonresonant angular basis. Floating diagnostic.
 *
 * node THIS_FILE.mjs --task physical --nodes 512 --modes 36 --res 390
 * node THIS_FILE.mjs --task chart --nodes 512 --modes 36 --res 420 --pole 8 --end .00005
 *
 * For the second command the dense 1536-quadrant-point sampled R393 projection
 * starts at a projected directional discrepancy .00028674, falls to .00007796
 * after one linear-response correction and settles at .00009765. The final
 * physical mixed sine-coefficient l2 is .00015848 and mixed rim sup on these
 * modes is .00053091. The elevated high angular projection is unresolved. This
 * is not the genuine infinite R371 chart or an equality of either full row.
 * These inputs use the altered oscillator's positive curvature, with a rounded
 * true positive pole below projected physical radius .002. They do not use
 * the separate Gaussian-and-sphere R395 positive metric.
 *
 * In raw angle r the additional g_m=cos(mr)+Re(e^{2ir}H_m(e^{6ir})) has
 * zero trace on the entire plateau in the continuum formula, since the outer
 * function F has boundary phase -chi/3 there, and the inner analytic factor
 * has real part -cos(m chi/6)/|F|. The code evaluates both Hilbert transforms
 * by finite FFTs. The full weighted circumference is subtracted before physical
 * integration. The fitted auxiliary m=2,8,... negative potential multipliers
 * start beyond the established local grip. Geometry of this perturbed input
 * is separate from the R392 and R395 certified frozen targets.
 */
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
let weights=c.gweights??[],ks=c.gmodes??[];if(weights.length){
 let cache=globalThis.rhfields??new Map();globalThis.rhfields=cache;
 let delta=c.grip??(Math.PI/6-.022),edge=6*delta;
 let Htrans=z=>{let a=Float64Array.from(z),b=new Float64Array(P);fft(a,b);for(let i=0;i<P;i++){let sg=(i===0||i===P/2)?0:(i<P/2?1:-1),v=a[i];a[i]=b[i]*sg;b[i]=-v*sg;}fft(a,b,true);return a;};
 function ramp(t){return t<=0?0:t>=1?1:1/(1+Math.exp(1/t-1/(1-t)));}
 if(!cache.has('F'+delta)){let X=Float64Array.from({length:P},(_,i)=>i<P/2?twopi*i/P:twopi*(i-P)/P),win=X.map(x=>1-ramp((Math.abs(x)-edge)/(Math.PI-edge)*1.15)),alpha=X.map((x,i)=>-x*win[i]/3),amp=Htrans(alpha).map(x=>Math.exp(-x));cache.set('F'+delta,{X,win,alpha,amp});}
 let {X,win,alpha,amp}=cache.get('F'+delta);
 for(let j=0;j<weights.length;j++){let m=ks[j],k='g'+m+'_'+delta;
 if(!cache.has(k)){let re=X.map((x,i)=>-Math.cos(m*x/6)*win[i]/amp[i]),im=Htrans(re);
 let gg=Float64Array.from({length:P},(_,i)=>{let ii=(6*i)%P,ang=2*i*twopi/P+alpha[ii];return Math.cos(m*i*twopi/P)+amp[ii]*(Math.cos(ang)*re[ii]-Math.sin(ang)*im[ii]);});cache.set(k,gg);}
 let arr=cache.get(k);for(let i=0;i<P;i++)co[i]+=weights[j]*arr[i]/q;
 }}
let ep=c.ep??[e],W=co.map((_,i)=>1+ep.reduce((a,v,j)=>a+2*(j+1)*v*Math.cos(2*(j+1)*twopi*i/P),0)),mbar=co.reduce((a,v,j)=>a+v*W[j],0)/P;
let rho=co.map(z=>1+q*(z-mbar)/(1-mbar));let bctl=globalThis.phiCtl??[];
if(bctl.length){
 let pp=Array.from({length:P},(_,i)=>{let r=i*twopi/P;return r+ep.reduce((a,v,j)=>a+v*Math.sin(2*(j+1)*r),0);});
 let lim=.471,dt=.24,wm=pp.map(t=>{let z=t%Math.PI;if(z>Math.PI/2)z-=Math.PI;let u=(Math.abs(z)-lim)/dt;if(u<=0)return [0,0];if(u>=1)return [1,0];let f=u**5*(126-420*u+540*u**2-315*u**3+70*u**4);let df=630*u**4*(1-u)**4/dt*Math.sign(z);return [f,df];});
 let fmode=(k,i)=>wm[i][0]*Math.cos(k*pp[i])+wm[i][1]*Math.sin(k*pp[i])/k;
 let moments=bctl.map(([k])=>pp.reduce((a,t,i)=>a+W[i]*fmode(k,i)*Math.abs(Math.sin(t)),0)),base=pp.reduce((a,t,i)=>a+W[i]*fmode(2,i)*Math.abs(Math.sin(t)),0);
 for(let i=0;i<P;i++)rho[i]+=bctl.reduce((a,[k,w],j)=>a+w*(fmode(k,i)-moments[j]/base*fmode(2,i)),0);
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
let Fourier=(z,which)=>{let re=Float64Array.from(z),im=new Float64Array(n);fft(re,im);return Array.from({length:Math.min(48,n/4-1)},(_,j)=>(which===1?-im[2*j+2]:re[2*j+2])*2/n);};
let Yc=y[1].map(v=>-1/v),Ym=y[0].map((u,i)=>u/y[1][i]);let [a,s]=radial(Math.PI/2);let O=1+q,ap=0;
for(let i=0;i<P/4;i++){let t=twopi*(i+.5)/P,psi=t+ep.reduce((a,v,j)=>a+v*Math.sin(2*(j+1)*t),0);O-=.5*(rho[i]*W[i]+rho[i+1]*W[i+1])*Math.sin(psi)*twopi/P;}
let gp=Math.PI/6-.022;ap=2*(gp+ep.reduce((a,v,j)=>a+v*Math.sin(2*(j+1)*gp),0));
let range=z=>[Math.min(...z),Math.max(...z),z.reduce((x,y)=>x+y,0)/n];
return {a,s,O,ap,psimin:Math.min(...W),rmin:Math.min(...rho),C:Fourier(Yc,0),M:Fourier(Ym,1),cm:range(Yc)[2],foot:range(F),triple:range(F3),dmin:1+Math.min(...dd,...der(y[2])),optics:opt,tripleCos:Fourier(F3,0).slice(0,9),tripleSin:Fourier(F3,1).slice(0,9)};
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
let curv=0,cmin=Infinity;for(let i=0;i<=res;i++){let G=geo[i][2],C0=geo[i][3];for(let k=0;k<nth;k++){let c=1+E[i][0],b=0;for(let j=0;j<modes;j++){c+=E[i][j+1]*co[k][j];b+=M[i][j]*si[k][j];}let A=(G+b*b)/c;curv=Math.max(curv,.5*C0*(A+c+Math.hypot(A-c,2*b)));cmin=Math.min(cmin,c*C0);}}return {R,J,poleEta:E[0][1],sphereRadius:fb.tail,poleC0:Math.sqrt(fb.F),energyA:fb.A,curv,cmin,krim:geo.at(-1)[2]*geo.at(-1)[3]**2,p:Array.from(p.at(-1)),okay,trace:trace.slice(-4),mean:(1+E.at(-1)[0])*Cref,bt:bt,cap:Array.from(M.at(-1),x=>x*Cref)};
}


function all(v,cfg){let H=cfg.H??.32,pot=2/3+v[0],ep=v.slice(1,1+(cfg.ne??7)),qc=v.slice(1+(cfg.ne??7),1+(cfg.ne??7)+(cfg.nc??100)),gw=v.slice(1+(cfg.ne??7)+(cfg.nc??100));globalThis.profile=makeProfile(H,pot,qc);let b=runNeg({nodes:cfg.n??256,nx:cfg.nx??400,H,pot,ep,gweights:gw,gmodes:cfg.gm??[],grip:cfg.grip,labels:cfg.labels??false});globalThis.Hcap=H;globalThis.Ccap=pot;let m=cfg.m??24,a=runPositive(b.a,b.s,b.C.slice(0,m),b.M.slice(0,m),0,0,cfg.pole??6,-(cfg.ends??.00005),cfg.res??230,cfg.steps??3,120),err=a.cap.map((v,i)=>v-b.M[i]);return {err,R:a.R,curv:a.curv,mean:a.mean-b.cm,ok:a.okay,psimin:b.psimin,O:b.O,width:b.ap,rhomin:b.rmin,foot:b.triple,optics:b.optics,norm:Math.hypot(...err)};}
function solve(A,b){let n=b.length;A=A.map((a,i)=>[...a,b[i]]);for(let k=0;k<n;k++){let p=k;for(let i=k+1;i<n;i++)if(Math.abs(A[i][k])>Math.abs(A[p][k]))p=i;[A[k],A[p]]=[A[p],A[k]];let d=A[k][k];for(let j=k;j<=n;j++)A[k][j]/=d;for(let i=0;i<n;i++)if(i!==k){let f=A[i][k];for(let j=k;j<=n;j++)A[i][j]-=f*A[k][j];}}return A.map(x=>x[n]);}
function opt(v,cfg,report){let K=v.length,errs=[];for(let it=0;it<cfg.its;it++){let b=all(v,cfg);report({it,v:[...v],b});errs.push(b);if(b.norm<1e-8)break;
 let J=[];for(let j=0;j<K;j++){let vv=[...v],ep=.00002/(1+j*.12);vv[j]+=ep;let z=all(vv,cfg);J.push(z.err.map((f,i)=>(f-b.err[i])/ep));}
 let reg=cfg.reg??.001,ww=b.err.map((_,i)=>(1+i)**(cfg.weight??0)),G=J.map((a,i)=>J.map((b,j)=>a.reduce((o,p,k)=>o+p*b[k]*ww[k]*ww[k],0)+(i===j?(reg*(i>=(cfg.ne??7)+1?.08:1+i*i*.18))**2:0))),rhs=J.map(a=>-a.reduce((o,p,k)=>o+p*b.err[k]*ww[k]*ww[k],0)),d=solve(G,rhs);let t=Math.min(1,.025/Math.max(...d.map((v,i)=>Math.abs(v)*(i>=(cfg.ne??7)+1?.2:1)),1e-10));for(let tries=0;tries<5;tries++){let vv=v.map((x,j)=>x+t*d[j]),z=all(vv,cfg);if(z.ok&&z.norm<b.norm){v=vv;break;}t*=.5;}if(t<.02)break;}return {v,errs};}
function chart(V,fg){let {ne=7,nc=5,gm=[],m=36,n=512,nx=560,res=400,pole=8,steps=5,ends=.0001,turn=1,H=.32,its=8,ns=3072,reg=.00005}=fg,pot=2/3+V[0],ep=V.slice(1,ne+1),qc=V.slice(ne+1,ne+1+nc),gw=V.slice(ne+1+nc);
 globalThis.Hcap=H;globalThis.Ccap=pot;globalThis.poleR=fg.poleRadius??.001;globalThis.profile=makeProfile(H,pot,qc);
 let b=runNeg({nodes:n,nx,H,pot,ep,gweights:gw,gmodes:gm,labels:false}),targetC=b.C.slice(0,m),targetM=b.M.slice(0,m),cs=[...targetC],tr=[];
 const A=fg.angle??1000,theta=Array.from({length:ns},(_,j)=>(j+.5)*Math.PI/(2*ns)),co=theta.map(t=>cs.map((_,k)=>Math.cos(2*(k+1)*t))),si=theta.map(t=>cs.map((_,k)=>Math.sin(2*(k+1)*t))),SC=theta.map(t=>{let g=.62*t+.38*Math.atan2(Math.sin(t)/A,Math.cos(t));return [Math.sin(g),Math.cos(g)];});
 function val(K,B,C,si,co){return C*co*co-2*B*si*co+(K+B*B)/C*si*si;}
 let dot=(a,b)=>a.reduce((s,x,k)=>s+x*b[k],0),targetCfull=co.map(w=>b.cm+dot(w,targetC)),targetMfull=si.map(w=>dot(w,targetM));let res0=0,res2=0;
 for(let it=0;it<=its;it++){let a=runPositive(b.a,b.s,cs,targetM,0,0,pole,-ends,res,steps,120);if(!a.okay)return {it,error:a.trace};let K=a.krim,M=si.map(w=>dot(w,a.cap)),C=co.map(w=>a.mean+dot(w,cs)),deltaT=SC.map(([s,c],i)=>val(K,M[i],C[i],s,c)-val(K,targetMfull[i],targetCfull[i],s,c)),m0=deltaT.reduce((s,x)=>s+x)/ns,m2=2*deltaT.reduce((s,x,i)=>s+x*co[i][0],0)/ns,rr=deltaT.map((v,i)=>v-m0-m2*co[i][0]),bm=a.cap.map((v,i)=>v-targetM[i]);
 tr.push({it,Dmax:Math.max(...rr.map(Math.abs)),Dl2:Math.hypot(...rr)/Math.sqrt(ns),Mmax:Math.max(...bm.map(Math.abs)),Ml2:Math.hypot(...bm),Minf:Math.max(...M.map((v,i)=>Math.abs(v-targetMfull[i]))),K,a0:K/(a.mean+cs.reduce((s,v,k)=>s+v*(-1)**(k+1),0)),kmax:a.curv,poleEta:a.poleEta,poleC0:a.poleC0,sphereRadius:a.sphereRadius,mean:a.mean-b.cm,low:[m0,m2],bm});
 if(it===its)break;
 let G=Array.from({length:m+2},()=>new Float64Array(m+2)),rhs=new Float64Array(m+2);
 for(let i=0;i<ns;i++){let [s,c]=SC[i],cder=c*c-(K+M[i]**2)*s*s/C[i]**2,bder=2*s*(M[i]*s/C[i]-c),row=cs.map((_,j)=>cder*co[i][j]+bder*a.p[j]*si[i][j]);row.push(-1,-co[i][0]);for(let j=0;j<m+2;j++){rhs[j]-=row[j]*deltaT[i]/ns;for(let k=0;k<=j;k++)G[j][k]+=row[j]*row[k]/ns;}}
 for(let j=0;j<m+2;j++){for(let k=0;k<j;k++)G[k][j]=G[j][k];G[j][j]+=reg**2;}
 let upd=solve(G,Array.from(rhs));cs=cs.map((c,j)=>c+.8*upd[j]);}
 return {tr,cs};}
function makeMer(p,v,mode=0){if(!v.length)return null;const a=.265,b=.865,N=4500,dx=(b-a)/N;let bases=Array.from({length:N+1},(_,i)=>{let t=i/N,x=a+t*(b-a),s=t===0||t===1?0:Math.exp(-.02/(t*(1-t))+.08),[z,zx]=p(x),ax=-zx/z**2;
let cc=v.map((_,j)=>{let w=j<8?.115:.0575,c=j<8?(j+.5)/8:(j-7.5)/8;return Math.exp(-(((t-c)/w)**2))*s;});return [ax,s,cc];});let total=0,g=Array(v.length).fill(0);for(let i=0;i<=N;i++){let [ax,s,cc]=bases[i],q=ax*(i===0||i===N?.5:1);total+=q*s;cc.forEach((z,j)=>g[j]+=q*z);}
let gauge=g.reduce((z,x,j)=>z+x*v[j]/total,0),wa=bases.map(([ax,s,cc])=>1+cc.reduce((z,x,j)=>z+v[j]*x,0)-s*gauge),shift=[0];for(let i=0;i<N;i++)shift.push(shift[i]+dx/2*((wa[i]-1)*bases[i][0]+(wa[i+1]-1)*bases[i+1][0]));
return x=>{if(x<=a||x>=b)return [0,1];let z=(x-a)/dx,j=Math.min(N-1,Math.floor(z)),f=z-j;return [shift[j]+f*(shift[j+1]-shift[j]),wa[j]+f*(wa[j+1]-wa[j])];};}
const E0=[.025787485927693726,-.01396476898176856,-.009436620122505223,-.004508596104744795,-.0004251855697270804,.002526516656604447,.0006175430231490779],pot0=2/3-.0000993993685275221;
function probe(w,cf={},want=0){let ks=cf.ks??w.map((_,j)=>4+2*j),n=cf.n??256,nx=cf.nx??380,m=cf.m??24;globalThis.profile=makeProfile(.32,pot0,[]);globalThis.meridianFilter=makeMer(globalThis.profile,cf.mer??[]);globalThis.Ccap=pot0;globalThis.Hcap=.32;globalThis.phiCtl=w.map((x,j)=>[ks[j],x]);globalThis.fairOpt=cf.opt??{};
 let b=runNeg({nodes:n,nx,H:.32,pot:pot0,ep:E0,labels:false});
 if(!want)return b;
 let a=runPositive(b.a,b.s,b.C.slice(0,m),b.M.slice(0,m),0,0,cf.pole??7,-(cf.end??.00001),cf.res??260,cf.steps??2,90);
 let err=a.cap.map((v,i)=>v-b.M[i]);
 return {err,norm:Math.hypot(...err),k:a.curv,min:b.rmin,p:a.p,pc:a,meta:[b.O,b.cm,b.psimin],b};
}
function jacwaist(w,cfg){let k=w.length,m=cfg.m??24,b=probe(w,cfg,1),D=[],d=.00002;for(let j=0;j<k;j++){let v=[...w];v[j]+=d;let a=probe(v,cfg);D.push(b.p.map((p,i)=>(p*(a.C[i]-b.b.C[i])-(a.M[i]-b.b.M[i]))/d));}return {D,b};}
function fit(w,cfg,mu,tr=1){let {D,b}=jacwaist(w,cfg),k=w.length,m=cfg.m??24;let G=Array.from({length:k},(_,j)=>Array.from({length:k},(_,l)=>D[j].reduce((s,v,i)=>s+v*D[l][i]*(cfg.weight?.[i]??1)**2,0)+(j===l?mu**2*(1+(j/k)**2):0))),rhs=D.map(row=>row.reduce((s,v,i)=>s-v*b.err[i]*(cfg.weight?.[i]??1)**2,0));let dx=solve(G,rhs);return {w:w.map((v,j)=>v+tr*dx[j]),dx,b:{err:b.err,norm:b.norm,k:b.k,min:b.min},D};}
function kprobe(b,kk,cf,only){globalThis.kControls=kk;globalThis.linearOnly=only;let m=cf.m??24;return runPositive(b.a,b.s,b.C.slice(0,m),b.M.slice(0,m),0,0,cf.pole??7,-(cf.end??.00001),cf.res??260,cf.steps??2,90);}
function kder(b,kk,cf){let pre=kprobe(b,kk,cf,true),delta=.0005;return kk.map((_,j)=>{let v=[...kk];v[j]+=delta;let a=kprobe(b,v,cf,true);return a.cap.map((x,i)=>(x-pre.cap[i])/delta);});}
function geoK(b,kk){globalThis.kControls=kk;let f=fairbody(b.a,b.s);let kkf=[];for(let j=0;j<240;j++){let s=.005+1.045*(j+.5)/240,h=.00002,k=f.forK(s),kp=f.forK(s+h),km=f.forK(s-h),del=(km+kp-2*k)/h**2+f.v(s)/f.a(s)*(kp-km)/(2*h);kkf.push(4*k-del/k);}return [f.L,...kkf];}
const INITIAL=[0.0011844138891809104,0.0009153805167225705,-0.00021423418096691994,-0.0007969187511740044,-0.0008367057801345119,0.0003359438070070464,0.0008239285239298137,0.0006700124855004578,-0.0004736155246293813,-0.0009104102302977662,-0.00039089146280417013,0.0006253399511696723,0.000824143147923552,0.00022835349644069784,-0.0007961407561608927,-0.0007843533148167278,0.00008226441555762089,0.0009408425034711662,0.0005789740883045259,-0.00038319175296368566,-0.0009874243333045452,-0.0003067345100633185,0.0005369344115491105,-0.08103278217387025,0.31109487112810535,0.10668384730954025,0.11879933146338978,0.031268186030368114,-0.48255174139543106,-0.15659002905218716,0.2309926589669481,-0.04000021769192384,-0.36090603782050057,-0.13781622922843018,0.0180654268081422,0.31047795896676694,0.714213741564128,0.40200602387404677,-0.20794839128969295,0.000040175515010802214,0.24878584212164287,0.19695616512510752,0.06250477849209816,0.03786244560526462,-0.5970079646785857,-0.15819133509962424,-0.027065182124533748];

import fs from 'node:fs';
const arg={};for(let i=2;i<process.argv.length;i+=2)arg[process.argv[i].slice(2)]=process.argv[i+1];
const cfg={n:+(arg.nodes??256),nx:+(arg.layers??400),m:+(arg.modes??24),res:+(arg.res??290),pole:+(arg.pole??7),end:+(arg.end??.00001),steps:+(arg.steps??2),H:.32,ne:7,nc:0,gm:[],ns:+(arg.angles??1536),angle:1000,its:+(arg.iters??6)},spec=arg.json?JSON.parse(fs.readFileSync(arg.json,'utf8')):{w:INITIAL},v=[...spec.w],mode=arg.mode??'physical',j=+(arg.j??0);
if(spec.cfg)Object.assign(cfg,spec.cfg);if(mode==='ang')v[j]+=.00001;if(mode==='mer')v[j+23]+=.0005;if(mode==='pos')v[j+39]+=.0003;
if(v.length!==47) throw Error('Supply 23 normal-angle, 16 arclength, and 8 positive-curvature controls');
cfg.mer=v.slice(23,39);globalThis.kControls=v.slice(39);globalThis.linearOnly=false;
const shape=() => {globalThis.profile=makeProfile(.32,pot0,[]);globalThis.meridianFilter=makeMer(globalThis.profile,cfg.mer);globalThis.phiCtl=v.slice(0,23).map((w,j)=>[2*j+4,w]);};
if(mode==='chart'){shape();cfg.ends=cfg.end;console.log(JSON.stringify(chart([pot0-2/3,...E0],cfg)));}
else if(mode==='fold'){shape();console.log(JSON.stringify(runNeg({nodes:cfg.n,nx:cfg.nx,H:.32,pot:pot0,ep:E0,labels:true})));}
else{let b=(mode==='pos'||mode==='C')?spec.base:probe(v.slice(0,23),cfg,0);if(mode==='C')b.C[j]+=.00001;
 let o={a:b.a,s:b.s,C:b.C,M:b.M,cm:b.cm,min:b.rmin,O:b.O};if(mode!=='ang'&&mode!=='mer'){let p=kprobe(b,v.slice(39),cfg,false),g=geoK(b,v.slice(39));Object.assign(o,{cap:p.cap,mean:p.mean,p:p.p,curv:p.curv,geo:g,err:p.cap.map((v,i)=>v-b.M[i])});}
 console.log(JSON.stringify(o));}
