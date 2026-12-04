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
let rho=co.map(z=>1+q*(z-mbar)/(1-mbar));let arc=rho.map((z,i)=>z*W[i]-1);
im.fill(0);fft(arc,im);for(let i=0;i<P;i++){let k=i<P/2?i:i-P,ai=arc[i],bi=im[i];arc[i]=k?bi/k:0;im[i]=k?-ai/k:0;}fft(arc,im,true);
for(let i=0;i<P;i++)arc[i]+=i*twopi/P;
let y=Array.from({length:(c.labels===false?2:4)},()=>new Float64Array(n)); for(let i=0,lo=0;i<n;i++){let z=i*twopi/n;while(lo<P-1&&arc[lo+1]<=z)lo++;let hi=(lo+1)%P,t=(z-arc[lo])/((hi?arc[hi]:twopi)-arc[lo]);y[1][i]=-((1-t)*rho[lo]+t*rho[hi]);}
let C=[1];for(let j=0;j<25;j++)C.push((-2.25*pot*C[j]+2.25*(j?C[j-1]:0))/((3*j+3)*(3*j+2)));
function radial(t){let si=Math.sin(t),cs=Math.cos(t),x=cut*si*si,[z,zx,q]=globalThis.profile(x),v=-2*zx/3,d=H*H+v*v,k=-H*H*x*q*z**4/d**2;return [1/z,v/Math.sqrt(d),k,3*cut*si*cs*Math.sqrt(d)/z**2];}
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
let H=globalThis.Hcap??.3,pot=globalThis.Ccap??(2/3),poleR=globalThis.poleR??.001,poleP;
if(poleR>0){let lo=2,hi=4;for(let j=0;j<55;j++){let x=(lo+hi)/2;if(1/globalThis.profile(x)[0]>poleR)lo=x;else hi=x;}let [Z,Zx]=globalThis.profile((lo+hi)/2);poleP=1.5*H*Z/Zx;}
function coeff(y){let z=pot-2*y,t=Math.sqrt(z),b=Math.cbrt(t),x=b*b,[Z,Zx,q]=globalThis.profile(x),V=-2*Zx/3,d=H*H+V*V,r=1/Z;
 if(poleR>0&&r<2*poleR&&V<0){let P=-H*Z/V,wi=0,dwi=0,T=r/poleR-1;if(T>=1)wi=1;else if(T>0){wi=1/(1+Math.exp(1/T-1/(1-T)));dwi=wi*(1-wi)*(1/T**2+1/(1-T)**2)*r/poleR;}let PN=poleP+wi*(P-poleP),PD=dwi*(P-poleP)+wi*P*(-1-x*q*Z*Z/(V*V)),D0=1+(r*PN)**2;return [-V/(t*b*Z)*Math.sqrt(D0),1/Math.sqrt(D0),(1+PD/PN)/D0,PN/Math.sqrt(D0),r];}
 return [Math.sqrt(d)/(t*b*Z),-V/Math.sqrt(d),-x*q*Z*Z/d,H*Z/Math.sqrt(d),r];}
let R=0,J=0;for(let i=0;i<4000;i++){let c=coeff(-50+(i+.5)*50/4000);R+=c[0]*c[4]*50/4000;}
let geo=Array.from({length:res+1},(_,i)=>coeff(log0+i*dy));let mid=Array.from({length:res},(_,i)=>coeff(log0+(i+.5)*dy));
let matrix=n=>Array.from({length:res+1},()=>new Float64Array(n));let p=matrix(modes);p[0].fill(1);
for(let i=0;i<res;i++)for(let j=0;j<modes;j++){
 let [d,v,G]=mid[i],n=nn[j],b=v*(G-1),s=Math.hypot(b,2*n*Math.sqrt(G));
 let ep=(b+s)/(2*n),em=(b-s)/(2*n),P=p[i][j],h=Math.exp(-d*s*dy),diff=ep-em;
 p[i+1][j]=ep+(P-ep)*h*diff/((P-em)-(P-ep)*h);
}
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
let curv=0,cmin=Infinity;for(let i=0;i<=res;i++){let G=geo[i][2],C0=geo[i][3];for(let k=0;k<nth;k++){let c=1+E[i][0],b=0;for(let j=0;j<modes;j++){c+=E[i][j+1]*co[k][j];b+=M[i][j]*si[k][j];}let A=(G+b*b)/c;curv=Math.max(curv,.5*C0*(A+c+Math.hypot(A-c,2*b)));cmin=Math.min(cmin,c*C0);}}return {R,J,curv,cmin,krim:geo.at(-1)[2]*geo.at(-1)[3]**2,p:Array.from(p.at(-1)),okay,trace:trace.slice(-4),mean:(1+E.at(-1)[0])*Cref,bt:bt,cap:Array.from(M.at(-1),x=>x*Cref)};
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
 tr.push({it,Dmax:Math.max(...rr.map(Math.abs)),Dl2:Math.hypot(...rr)/Math.sqrt(ns),Mmax:Math.max(...bm.map(Math.abs)),Ml2:Math.hypot(...bm),Minf:Math.max(...M.map((v,i)=>Math.abs(v-targetMfull[i]))),K,a0:K/(a.mean+cs.reduce((s,v,k)=>s+v*(-1)**(k+1),0)),kmax:a.curv,mean:a.mean-b.cm,low:[m0,m2],bm});
 if(it===its)break;
 let G=Array.from({length:m+2},()=>new Float64Array(m+2)),rhs=new Float64Array(m+2);
 for(let i=0;i<ns;i++){let [s,c]=SC[i],cder=c*c-(K+M[i]**2)*s*s/C[i]**2,bder=2*s*(M[i]*s/C[i]-c),row=cs.map((_,j)=>cder*co[i][j]+bder*a.p[j]*si[i][j]);row.push(-1,-co[i][0]);for(let j=0;j<m+2;j++){rhs[j]-=row[j]*deltaT[i]/ns;for(let k=0;k<=j;k++)G[j][k]+=row[j]*row[k]/ns;}}
 for(let j=0;j<m+2;j++){for(let k=0;k<j;k++)G[k][j]=G[j][k];G[j][j]+=reg**2;}
 let upd=solve(G,Array.from(rhs));cs=cs.map((c,j)=>c+.8*upd[j]);}
 return {tr,cs};}
const command = {};
for(let i=2;i<process.argv.length;i+=2) command[process.argv[i].slice(2)]=process.argv[i+1];
const input=[-0.0021678677538326425,0.02844661620062195,-0.016537376299816785,-0.009075161183168708,-0.004508596104744795,-0.0004251855697270804,0.002526516656604447,0.0006175430231490779,0.021670674240929076,0.008597949364037965,0.0030856562494560994,-0.0008078897599076297,-0.0009933381355685742,0.000003000036430341391,-0.000058064286883363824,0.000018026783063283182,-0.00005709890699695114,-0.0001589161634960078,0.00006510553412958817,0.00008556530520043845,-0.0000879754702519514,-0.000044485734336946074,0.00009788581595867173,0.000021061101335719855,-0.00009453751137966502],modes=[4,6,10,12,16,18,22,24,28,30,34,36],cfg={ne:7,nc:5,gm:modes,H:.32,n:+(command.nodes??512),nx:+(command.layers??650),m:+(command.modes??36),res:+(command.res??390),pole:+(command.pole??7),ends:+(command.end??.00001),steps:+(command.steps??3),its:+(command.iters??8),ns:+(command.angles??1536),angle:1000};
console.log(JSON.stringify(command.task==='chart'?chart(input,cfg):all(input,cfg)));
