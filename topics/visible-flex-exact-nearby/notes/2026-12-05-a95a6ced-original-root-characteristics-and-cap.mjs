/**
 * Full original R383 negative-root material angles and positive-cap test.
 * Floating diagnostic at lambda=0.15 and true normal-angle waist inputs.
 * Run with node THIS_FILE.mjs --nodes 512 --layers 740 --e 0 --modes 36
 * or add --q 0 for the radial control F(theta)-theta=pi/3.
 * The negative core uses x=(2/3)^(1/3)sin(t)^2 to remove both square-root
 * endpoint singularities before RK4. Transport of the two inverse labels is
 * L_{+,s}=(u-nv)L_{+,theta}/a and L_{-,s}=(u+nv)L_{-,theta}/a. The folded
 * map F=L_+ o inverse(L_-) has its positive lift. For the original negative
 * root N512/740 with e=0 the three-fold drift above theta+pi lay between
 * .00269437 and .00615211 (mean .00392749), versus .00251727 and .00640384
 * at N256/450. This is a floating resonance diagnostic only.
 * The positive part tests the same original metric, y=-(t^2-2/3)/2.
 * The pole is truncated at finite negative y. Implemented physical positive
 * polar curvature eigenvalues depend on this approximation there. For e=0
 * at 36 modes, y=-8..-.00001 and 500 layers, the projected residual has
 * l2 norm .01234048, M4 error .00987296 and max error above n=16 .00214145.
 * No grid, individual cap match, complete match, smooth pole, or reach is
 * certified by this program. See R383/R388/R391 and the eight-mode fit note.
 */
function runNeg(c){
const n=c.nodes??512,P=8192,q=c.q??.15,e=c.e??0,X=Math.cbrt(2/3),cut=c.cut??X,nx=c.nx??700,twopi=2*Math.PI;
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
fft(co,im,true);let rho=co.map(z=>1+q*(z-e*A2)/(1-e*A2));let arc=rho.map((z,i)=>z*(1+2*e*Math.cos(2*twopi*i/P))-1);
im.fill(0);fft(arc,im);for(let i=0;i<P;i++){let k=i<P/2?i:i-P,ai=arc[i],bi=im[i];arc[i]=k?bi/k:0;im[i]=k?-ai/k:0;}fft(arc,im,true);
for(let i=0;i<P;i++)arc[i]+=i*twopi/P;
let y=Array.from({length:4},()=>new Float64Array(n)); for(let i=0,lo=0;i<n;i++){let z=i*twopi/n;while(lo<P-1&&arc[lo+1]<=z)lo++;let hi=(lo+1)%P,t=(z-arc[lo])/((hi?arc[hi]:twopi)-arc[lo]);y[1][i]=-((1-t)*rho[lo]+t*rho[hi]);}
let C=[1];for(let j=0;j<25;j++)C.push((-1.5*C[j]+2.25*(j?C[j-1]:0))/((3*j+3)*(3*j+2)));
function radial(t){let si=Math.sin(t),cs=Math.cos(t),x=cut*si*si,xx=x*x*x,z=C.at(-1),dz=0;for(let j=C.length-2;j>=0;j--){dz=dz*xx+z;z=z*xx+C[j];}
 let v=-2*x*x*dz,d=.09+v*v,k=-.09*x*(2/3-x*x*x)*z**4/d**2;
 return [1/z,v/Math.sqrt(d),k,3*cut*si*cs*Math.sqrt(d)/z**2];}
function der(z){let a=Float64Array.from(z),b=new Float64Array(n);fft(a,b);for(let i=0;i<n;i++){let k=i==n/2?0:i<n/2?i:i-n,ri=a[i];a[i]=-k*b[i];b[i]=k*ri;}fft(a,b,true);return a;}
function slope(Y,ro){let D=Y.map(der),Z=Y.map(x=>new Float64Array(n)),[a,b,k,cl]=ro,nn=Math.sqrt(Math.max(0,-k));b/=a;
 for(let i=0;i<n;i++){let u=Y[0][i],v=Y[1][i],du=D[0][i],dv=D[1][i],sq=u*u+k*v*v;
 Z[0][i]=cl*((u*du+k*v*dv)/a-b*u*(1+sq));Z[1][i]=cl*((u*dv-v*du)/a+b*v*(1-sq));
 Z[2][i]=cl*(u-nn*v)/a*(1+D[2][i]);Z[3][i]=cl*(u+nn*v)/a*(1+D[3][i]);}return Z;}
function plus(Y,Z,h){return Y.map((z,k)=>z.map((v,i)=>v+h*Z[k][i]));}
let h=Math.PI/(2*nx),opt=0;
for(let j=0;j<nx;j++){let a=radial(j*h),b=radial((j+.5)*h),d=radial((j+1)*h);let s1=slope(y,a),s2=slope(plus(y,s1,h/2),b),s3=slope(plus(y,s2,h/2),b),s4=slope(plus(y,s3,h),d);for(let i=0;i<n;i++)for(let k=0;k<4;k++)y[k][i]+=h*(s1[k][i]+2*s2[k][i]+2*s3[k][i]+s4[k][i])/6;
 let fac=z=>z[3]*Math.sqrt(Math.max(0,-z[2]))/Math.sqrt(1-z[1]*z[1]);opt+=h*(fac(a)+4*fac(b)+fac(d))/6;}
function interp(z,v){let w=(v/twopi*n)%n;if(w<0)w+=n;let i=Math.floor(w),t=w-i,a=z[(i+n-1)%n],b=z[i%n],d=z[(i+1)%n],f=z[(i+2)%n];return b+.5*t*(d-a+t*(2*a-5*b+4*d-f+t*(3*(b-d)+f-a)));}
let dd=der(y[3]);function hop(x){let z=x+.52;for(let j=0;j<7;j++)z-=(z+interp(y[3],z)-x)/(1+interp(dd,z));return z+interp(y[2],z);}
let F=Array.from({length:n},(_,i)=>hop(twopi*i/n)-twopi*i/n),F3=Array.from({length:n},(_,i)=>hop(hop(hop(twopi*i/n)))-twopi*i/n-Math.PI);
let Fourier=(z,which)=>{let re=Float64Array.from(z),im=new Float64Array(n);fft(re,im);return Array.from({length:Math.min(48,n/4-1)},(_,j)=>(which===1?-im[2*j+2]:re[2*j+2])*2/n);};
let Yc=y[1].map(v=>-1/v),Ym=y[0].map((u,i)=>u/y[1][i]);let [a,s]=radial(Math.PI/2);
let range=z=>[Math.min(...z),Math.max(...z),z.reduce((x,y)=>x+y,0)/n];
return {a,s,C:Fourier(Yc,0),M:Fourier(Ym,1),cm:range(Yc)[2],foot:range(F),triple:range(F3),dmin:1+Math.min(...dd,...der(y[2])),optics:opt,tripleCos:Fourier(F3,0).slice(0,9),tripleSin:Fourier(F3,1).slice(0,9)};
}

function runPositive(a,sigma,cs,bt,beta,bas,rmi=0.01,xmax=.999,res=650,steps=25,maxit=200){
const modes=cs.length,nth=3*modes+4,log0=-rmi,dy=(xmax-log0)/res,Nx=2500,dx=1/Nx;
let nn=Array.from({length:modes},(_,i)=>2*(i+1));let co=Array.from({length:nth},(_,i)=>nn.map(n=>Math.cos(Math.PI/2*(i+.5)*n/nth))),si=Array.from({length:nth},(_,i)=>nn.map(n=>Math.sin(Math.PI/2*(i+.5)*n/nth)));
function coeff(y){let z=2/3-2*y,t=Math.sqrt(z),b=Math.cbrt(t),term=1,F=1,F1=0;
 for(let k=1;k<500;k++){term*=((k-1+1/6)/(k-1+2/3))*z/k;F+=term;F1+=k/z*term;if(k>z+12&&term<F*1e-16)break;}
 let E=Math.exp(-z/2),Z=E*F,Zt=t*E*(2*F1-F),V=-b*Zt,d=.09+V*V,x=b*b;
 return [Math.sqrt(d)/(t*b*Z),-V/Math.sqrt(d),x*(z-2/3)*Z*Z/d,.3*Z/Math.sqrt(d),1/Z];}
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
let curv=0,cmin=Infinity;for(let i=0;i<=res;i++){let G=geo[i][2],C0=geo[i][3];for(let k=0;k<nth;k++){let c=1+E[i][0],b=0;for(let j=0;j<modes;j++){c+=E[i][j+1]*co[k][j];b+=M[i][j]*si[k][j];}let A=(G+b*b)/c;curv=Math.max(curv,.5*C0*(A+c+Math.hypot(A-c,2*b)));cmin=Math.min(cmin,c*C0);}}return {R,J,curv,cmin,p:Array.from(p.at(-1)),okay,trace:trace.slice(-4),mean:(1+E.at(-1)[0])*Cref,bt:bt,cap:Array.from(M.at(-1),x=>x*Cref)};
}


let o={};for(let j=2;j<process.argv.length;j+=2)o[process.argv[j].replace(/^--/,'')]=Number(process.argv[j+1]);
let r=runNeg({nodes:o.nodes??512,nx:o.layers??740,e:o.e??0,q:o.q??.15});
let m=o.modes??36,a=runPositive(r.a,r.s,r.C.slice(0,m),r.M.slice(0,m),0,0,o.pole??8,-.00001,o.res??500,5,110),err=a.cap.map((v,i)=>v-r.M[i]);
console.log(JSON.stringify({negative:r,positive:{ok:a.okay,length:a.R,sampledCurvature:a.curv,meanError:a.mean-r.cm,mixed:err,error2:Math.hypot(...err),iterations:a.trace}}));
