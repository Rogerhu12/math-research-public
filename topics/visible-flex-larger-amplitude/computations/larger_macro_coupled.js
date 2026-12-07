'use strict';
/** Static real-waist/GC front plus nonlinear pole-regular positive disk co-design.
 * Independent seed data are the angular law, old five-coefficient radial reference,
 * and the thirteen controls below. No computed field or output array is embedded.
 * This entry reports a finite-mode one-cut design. Positive and negative world
 * patches have their measured seam gaps; a common closed body is still pending.
 */
function factorize(matrix,n){
 let A=matrix.slice(),p=new Int32Array(n);for(let i=0;i<n;i++){let u=i;for(let j=i+1;j<n;j++)if(Math.abs(A[j*n+i])>Math.abs(A[u*n+i]))u=j;if(Math.abs(A[u*n+i])<1e-17)throw Error('singular Newton matrix');p[i]=u;
  if(u!==i)for(let k=0;k<n;k++){let a=A[i*n+k];A[i*n+k]=A[u*n+k];A[u*n+k]=a}
  for(let j=i+1;j<n;j++){let a=A[j*n+i]/A[i*n+i];A[j*n+i]=a;if(a)for(let k=i+1;k<n;k++)A[j*n+k]-=a*A[i*n+k]}
 }
 return function(rhs){const x=Float64Array.from(rhs);for(let i=0;i<n;i++)if(p[i]!==i){let a=x[i];x[i]=x[p[i]];x[p[i]]=a}for(let i=0;i<n;i++){let v=x[i];for(let k=0;k<i;k++)v-=A[i*n+k]*x[k];x[i]=v}for(let i=n-1;i>=0;i--){let v=x[i];for(let k=i+1;k<n;k++)v-=A[i*n+k]*x[k];x[i]=v/A[i*n+i]}return x};
}
function makeSpin(metric,J=7,N=14,mode='direction'){
 if(!(J>=1&&N>=4))throw Error('spin resolution');
 const k=Array.from({length:2*J+1},(_,i)=>2*(i-J)),H=2*J+1,F=3*J+2,sz=F*N,t=Array.from({length:N},(_,i)=>(1-Math.cos(Math.PI*i/(N-1)))/2),w=t.map((_,i)=>(i%2?-1:1)*(i===0||i===N-1?.5:1)),D=new Float64Array(N*N),m=t.map(metric),base=new Float64Array(sz);
 for(let i=0;i<N;i++){for(let j=0;j<N;j++)if(j!==i){D[i*N+j]=w[j]/(w[i]*(t[i]-t[j]));D[i*N+i]-=D[i*N+j]}base[J*N+i]=m[i][5];base[H*N+i]=m[i][4]}
 const L=new Float64Array(sz*sz),pairs=[],known=new Int32Array(J);
 const add=(r,c,v)=>{L[r*sz+c]+=v};
 for(let i=0;i<k.length;i++)for(let j=0;j<N;j++){
  const z=k[i],hp=H+Math.abs(z)/2,r=i*N+j,p=m[j][1],u=m[j][2];if(z<0&&j===N-1){const c=2-z;known[-z/2-1]=r;if(mode==='mixed'){add(r,(J+(-z)/2)*N+N-1,1);add(r,(J+z/2)*N+N-1,-1);continue;}if(mode==='normal'){add(r,(H+(-z)/2)*N+N-1,2);add(r,(J+(-z)/2)*N+N-1,-1);add(r,(J+z/2)*N+N-1,-1);continue;}add(r,r,-1);if(c<=2*J)add(r,(H+c/2)*N+N-1,2);if(c+2<=2*J)add(r,(J+(2+c)/2)*N+N-1,-1);continue}
  if(z>=0){for(let b=0;b<N;b++){add(r,i*N+b,2*t[j]*D[j*N+b]);add(r,hp*N+b,-2*D[j*N+b])}add(r,r,2*z+2+2*p)}
  else{for(let b=0;b<N;b++){add(r,i*N+b,D[j*N+b]);add(r,hp*N+b,-t[j]*D[j*N+b])}add(r,r,u);add(r,hp*N+j,z)}
 }
 for(let nn=0;nn<=J;nn++)for(let i of k){let n=2*nn,j=n-i;if(Math.abs(j)<=2*J)pairs.push([H+nn,H+Math.abs(i)/2,H+Math.abs(j)/2,(Math.abs(i)+Math.abs(j)-n)/2,1]);j=i-n;if(Math.abs(j)<=2*J)pairs.push([H+nn,J+i/2,J+j/2,(Math.abs(i+2)+Math.abs(j+2)-n)/2,-1])}
 const pow=Array.from({length:2*J+4},(_,n)=>t.map(x=>x**n));
 function residual(y,f,jac=false){let v=new Float64Array(sz),A=jac?L.slice():null;for(let i=0;i<H*N;i++){let z=0;for(let j=0;j<sz;j++)z+=L[i*sz+j]*(y[j]-base[j]);v[i]=z}for(let j=0;j<J;j++)v[known[j]]-=f[j]||0;for(let j=0;j<N;j++)v[H*N+j]=-m[j][3];
  for(let [i,a,b,r,s] of pairs)for(let j=0;j<N;j++){let p=s*pow[r][j],ix=i*N+j,ax=a*N+j,bx=b*N+j;v[ix]+=p*y[ax]*y[bx];if(jac){A[ix*sz+ax]+=p*y[bx];A[ix*sz+bx]+=p*y[ax]}}
  return {v,A,max:Math.max(...v.map(Math.abs))};
 }
 function fit(f,seed=null){let y=seed?Float64Array.from(seed):base.slice();let final=null;for(let step=0;step<28;step++){const c=residual(y,f,true);if(c.max<5e-11){final=c;break}const dx=factorize(c.A,sz)(c.v.map(v=>-v));let ok=false;for(let h=1;h>=1/8192;h/=2){const z=y.map((v,i)=>v+h*dx[i]);if(residual(z,f).max<c.max){y=z;ok=true;break}}if(!ok)throw Error('spin Newton stalled at '+c.max)}
  if(!final){final=residual(y,f,true);if(final.max>2e-9)throw Error('unconverged spin Newton '+final.max)}
  function interpolate(s){let psi=new Float64Array(N),sum=0,j0=t.findIndex(x=>Math.abs(s-x)<4e-16);if(j0>=0)psi[j0]=1;else{for(let j=0;j<N;j++){psi[j]=w[j]/(s-t[j]);sum+=psi[j]}for(let j=0;j<N;j++)psi[j]/=sum}
   const a=new Float64Array(F),g=metric(s);for(let i=0;i<F;i++)for(let j=0;j<N;j++)a[i]+=psi[j]*(y[i*N+j]-base[i*N+j]);a[J]+=g[5];a[H]+=g[4];return a}
  function coeff(x){const a=interpolate(x*x),v=k.map((z,i)=>x**Math.abs(z+2)*a[i]),out=[];for(let j=0;j<=J;j++){
    let h=(j?2:1)*x**(2*j)*a[H+j],re=j?v[J+j]+v[J-j]:v[J],im=j?v[J+j]-v[J-j]:0;out.push([h+re,im,h-re])}return out}
  function boundary(u=y){const b=z=>Math.abs(z)<=2*J?u[(J+z/2)*N+N-1]:0,h=z=>Math.abs(z)<=2*J?u[(H+z/2)*N+N-1]:0;let C=[h(0)-b(2)],B=[],l=[h(0)+b(0)],n=[h(0)-b(0)],mout=[];for(let j=1;j<=J+1;j++){let z=2*j;C.push(2*h(z)-b(2-z)-b(2+z));B.push(b(2+z)-b(2-z));l.push(2*h(z)+b(z)+b(-z));n.push(2*h(z)-b(z)-b(-z));mout.push(b(z)-b(-z))}return {C,B,l,n,mout}}
  function response(){let solve=factorize(final.A,sz),cols=[];for(let j=0;j<J;j++){let r=new Float64Array(sz);r[known[j]]=1;cols.push(boundary(solve(r)))}return cols}
  return {y,coeff,boundary,response,defect:final.max,metric:x=>metric(x*x)[0],KAt:x=>metric(x*x)[3]};
 }
 return {fit,seed:base,t};
}
function rayWorld(cap,Q=128,steps=160){
 const q=Array.from({length:Q},(_,i)=>2*Math.PI*i/Q),fr=q.map(v=>[0,0,0,Math.cos(v),Math.sin(v),0,-Math.sin(v),Math.cos(v),0,0,0,1]),max={gram:0,gauss:0,C:0,frame:0},h=1/steps,rings=[];
 const cs=q.map(q=>Array.from({length:cap.coeff(1).length},(_,k)=>Math.cos(2*k*q))),sn=q.map(q=>cs[0].map((_,k)=>Math.sin(2*k*q))),diff=q.map((a,i)=>i===0||2*i===Q?0:-.5*(i%2?-1:1)/Math.tan(a/2));
 function data(x){let a=cap.coeff(x),A=cap.metric(x),K=cap.KAt(x);return q.map((v,i)=>{let l=0,m=0,n=0;for(let j=0;j<a.length;j++){l+=a[j][0]*cs[i][j];m+=a[j][1]*sn[i][j];n+=a[j][2]*cs[i][j]}max.gauss=Math.max(max.gauss,Math.abs(l*n-m*m-K));max.C=Math.max(max.C,Math.abs((l+n)/2)+Math.hypot((l-n)/2,m));return [A,l,m]})}
 function rate(y,a){let z=new Float64Array(12);for(let j=0;j<3;j++){let t=y[j+3],u=y[j+6],n=y[j+9];z[j]=a[0]*t;z[j+3]=a[0]*a[1]*n;z[j+6]=a[0]*a[2]*n;z[j+9]=-a[0]*(a[1]*t+a[2]*u)}return z}
 let A=data(0);for(let s=0;s<steps;s++){let C=data((s+1)*h),B=data((s+.5)*h);for(let i=0;i<Q;i++){let y=fr[i],a=rate(y,A[i]),b=rate(y.map((v,j)=>v+h*a[j]/2),B[i]),c=rate(y.map((v,j)=>v+h*b[j]/2),B[i]),d=rate(y.map((v,j)=>v+h*c[j]),C[i]);for(let j=0;j<12;j++)y[j]+=h*(a[j]+2*b[j]+2*c[j]+d[j])/6}A=C;
  if((s+1)%Math.max(1,Math.floor(steps/18))===0||s+1===steps){let r=(s+1)*h*cap.metric((s+1)*h);for(let i=0;i<Q;i++){let v=[0,0,0],y=fr[i];for(let j=0;j<Q;j++)for(let k=0;k<3;k++)v[k]+=diff[j]*(fr[(i+j)%Q][k]-y[k])/r;let E=-1,G=-1,F=0;for(let k=0;k<3;k++){E+=y[3+k]**2;G+=v[k]**2;F+=y[3+k]*v[k];max.frame=Math.max(max.frame,Math.abs(v[k]-y[6+k]))}max.gram=Math.max(max.gram,Math.abs((E+G)/2)+Math.hypot((E-G)/2,F))}rings.push(fr.map(row=>row.slice()))}
 }
 return {max,rim:fr,rings};
}

function bern(R,p,K,v) {
 const M=v.length+1,last=K*R*R/4,total=(M+1)*(1-p)/2-last;
 const temp=[...v,0].map(Math.exp),sum=temp.reduce((a,b)=>a+b,0),u=[...temp.map(z=>total*z/sum),last];
 let coef=new Float64Array(M+1);
 const bin=(n,j)=>{let z=1;for(let k=1;k<=j;k++)z*=((n-k+1)/k);return z;};
 for(let j=0;j<=M;j++)for(let k=j;k<=M;k++)coef[k]+=u[j]*bin(M,j)*bin(M-j,k-j)*(-1)**(k-j);
 const int=Array.from(coef,(v,j)=>v/(j+1)),lg=int.map((v,j)=>v/(j+1)),bc=Array.from(coef.slice(1),(v,j)=>4*v*(j+1)/(j+2)),sumL=lg.reduce((a,b)=>a+b,0);
 const pol=(a,t)=>a.reduceRight((s,b)=>t*s+b,0);
 return t=>{let a=pol(coef,t),pm=-2*pol(int,t),la=R*Math.exp(sumL-t*pol(lg,t)),pp=1+pm*t,kk=4*a/la**2,z=Math.sqrt(-pm*(2+t*pm)),n=z/la,l=kk/n;return [la,pp,pm,kk,(l+n)/2,(pol(bc,t)+pm**2)/(2*la*z)]};
}
function initial(R,p,K,M) {let a=2*(1-p)-K*R**2/2,b=K*R**2/2-(1-p),u=Array.from({length:M+1},(_,j)=>a/2+b*j/M);return u.slice(0,-2).map(x=>Math.log(x/u[M-1]));}
function evaluation(port,J,N,v,ref=null){
 let f=port.m.slice(1,J+1),d=makeSpin(bern(port.r,port.p,port.K,v),J,N,'mixed');
 let cap=null;if(ref)try{cap=d.fit(f,ref)}catch(e){}
 if(!cap){let w=0,inc=.15;while(w<1){let wn=Math.min(1,w+inc);try{cap=d.fit(f.map(a=>a*wn),cap?.y);w=wn;inc=Math.min(.2,inc*1.3)}catch(e){inc*=.5;if(inc<.0005)throw e}}}
 let bd=cap.boundary(),rr=bd.C.slice(2).map((c,i)=>(bd.l[i+2]+bd.n[i+2]-c)-(port.l[i+2]+port.n[i+2]-port.C[i+2])),other=bd.B.map((v,i)=>v-port.B[i]),cs=[],maxC=0;
 for(let k=0;k<=22;k++){let row=cap.coeff(k/22),local=0;for(let i=0;i<48;i++){let l=0,m=0,n=0,q=i*Math.PI/94;for(let j=0;j<row.length;j++){l+=row[j][0]*Math.cos(2*j*q);n+=row[j][2]*Math.cos(2*j*q);m+=row[j][1]*Math.sin(2*j*q)}local=Math.max(local,Math.abs(l+n)/2+Math.hypot((l-n)/2,m));}cs.push(.35*Math.max(0,local-3.65)/Math.sqrt(23));maxC=Math.max(maxC,local);}
 let low=bd.C.slice(0,2).map((v,i)=>v-port.C[i]),ww=rayWorld(cap,64,50),pw=ww.rim,src=port.frames;let z=0;for(let i=0;i<=16;i++)z+=(pw[i][2]+src[i*(src.length-1)/16][2])/17;
 const extra=[];let pos=0,frame=0,maxR=z;for(let i=0;i<=16;i++){let a=pw[i],b=src[i*(src.length-1)/16],sums=[0,0,0,0];for(let j=0;j<12;j++){let c=a[j]*(j%3===2?-1:1)*(j>=3&&j<6?-1:1)+(j===2?z:0)-b[j];extra.push(c*(j<3?1.7:.30)/Math.sqrt(17));sums[Math.floor(j/3)]+=c*c;}pos=Math.max(pos,Math.sqrt(sums[0]));frame=Math.max(frame,...sums.slice(1).map(Math.sqrt));}
 for(const r of ww.rings)for(let i=0;i<=16;i++){const a=r[i];maxR=Math.max(maxR,Math.hypot(a[0],a[1],z-a[2]));}
 const geom={z,pos,frame,D:2*maxR,gram:ww.max.gram};
 let full=[...rr,...other.map(v=>.24*v),...low.map(v=>.20*v),...cs,...extra,1.3*Math.max(0,2*maxR-2.64)];
 return {v,geom,field:Array.from(cap.y),full,err:rr,b:other,low,C:maxC,cost:full.reduce((s,v)=>s+v*v,0),port:bd};
}

function newModel(word){
const r0=.8590125446526646,W0=1.3859281964837653,p0=.8010943018221144,L0=.02,c0=word.c,om=word.om;
const beta=[-4.783275276183692,-2.343454979354222,6.021432729541594,-.24828328884301643,-.2699991271766052];
const Gx=[.09501250983763744,.2816035507792589,.4580167776572274,.6178762444026438,.755404408355003,.8656312023878318,.9445750230732326,.9894009349916499],Gw=[.1894506104550685,.1826034150449236,.16915651939500254,.14959598881657673,.12462897125553388,.09515851168249278,.06225352393864789,.027152459411754095];
function gi(fun,a,b){let v=0,m=(a+b)/2,h=(b-a)/2;for(let i=0;i<8;i++)v+=Gw[i]*(fun(m+h*Gx[i])+fun(m-h*Gx[i]));return h*v;}
function weight(q){let A=word.a,B=word.b;if(q>=B)return 0;let w=1;if(q>A){let u=(q-A)/(B-A);w=1/(1+Math.exp(1/(1-u)-1/u));}let v=word.turn||[];return w*Math.pow(Math.cos(q),word.pow)*Math.exp(v.reduce((s,k,j)=>s+k*Math.cos(2*(j+1)*q),0));}
const amp=(1-om)*Math.PI/2/Array.from({length:18},(_,i)=>gi(weight,word.b*i/18,word.b*(i+1)/18)).reduce((s,v)=>s+v,0);
const ri=r0+om*(1-Math.cos(c0*L0))/c0,A=-om*Math.sin(c0*L0)-p0,B=2*A-W0*om*c0*Math.cos(c0*L0);
function refPort(t,v){let f=A+B*t,d=B;for(let j=0;j<5;j++){const jpi=j*Math.PI,c=Math.cos(jpi*t),s=Math.sin(jpi*t);f+=beta[j]*t*t*c;d+=beta[j]*(2*t*c-t*t*jpi*s);}return [p0+(1-t)**2*f+v*t*t*(1-t)*(1.5-2.5*t),(1-t)**2*d-2*(1-t)*f+v*(3*t-12*t*t+10*t**3)];}
const rb=ri-W0*gi(t=>refPort(t,0)[0],0,1),shelf=W0*(1-p0**2)/rb;
function reference(s){if(s<=L0){const r=r0+om*(1-Math.cos(c0*s))/c0,p=om*Math.sin(c0*s);return [r,p,-om*c0*Math.cos(c0*s)/r];}const t=(s-L0)/W0,[p,pt]=refPort(t,shelf),r=ri-W0*gi(z=>refPort(z,shelf)[0],0,t);return [r,-p,pt/(W0*r)];}
class FFT {
 constructor(n){this.n=n;this.rev=new Int32Array(n);this.cs=new Float64Array(n);this.sn=new Float64Array(n);for(let i=0;i<n;i++){this.rev[i]=(this.rev[i>>1]>>1)|((i&1)*(n>>1));this.cs[i]=Math.cos(2*Math.PI*i/n);this.sn[i]=Math.sin(2*Math.PI*i/n);}this.re=new Float64Array(n);this.im=new Float64Array(n);}
 run(re,im,rev){const n=this.n;for(let i=0;i<n;i++)if(this.rev[i]>i){let j=this.rev[i],v=re[i];re[i]=re[j];re[j]=v;v=im[i];im[i]=im[j];im[j]=v;}for(let h=1;h<n;h*=2){const w=n/(2*h);for(let i=0;i<n;i+=2*h)for(let k=0;k<h;k++){let j=i+k,g=j+h,co=this.cs[k*w],si=(rev?1:-1)*this.sn[k*w],u=re[g]*co-im[g]*si,v=re[g]*si+im[g]*co;re[g]=re[j]-u;im[g]=im[j]-v;re[j]+=u;im[j]+=v;}}if(rev)for(let i=0;i<n;i++){re[i]/=n;im[i]/=n;}}
 op(a,order,cut=false){const re=this.re,im=this.im,n=this.n;re.set(a);im.fill(0);this.run(re,im,false);for(let k=0;k<n;k++){const f=k<n/2?k:k-n;if(cut&&Math.abs(f)>n/3){re[k]=im[k]=0;continue;}if(order===1){let w=re[k];re[k]=-f*im[k];im[k]=f*w;}else if(order===2){re[k]*=-f*f;im[k]*=-f*f;}}this.run(re,im,true);return re.slice();}
}
function spectra(v,q,j,sin){const a=Array(j+1).fill(0);for(let m=0;m<=j;m++){for(let i=0;i<q.length;i++)a[m]+=v[i]*(sin?Math.sin(2*m*q[i]):Math.cos(2*m*q[i]));a[m]*=(m?2:1)/q.length;}return a;}
function forward(cfg){
 const {n=128,steps=100,width=.15,kedge=.25,tail=.012,kctrl=[],ectrl=[],j=7}=cfg;if(n<128||(n&(n-1)))throw Error('the angular FFT requires a power of two >=128');
 const end=cfg.stop??(L0+width),dt=end/steps,ft=new FFT(n),q=Float64Array.from({length:n},(_,i)=>2*Math.PI*i/n);
 const mat=Array.from(q,v=>Math.acos(Math.min(1,Math.abs(Math.cos(v))))),aa=ectrl.map((v,i)=>.049*Math.tanh(v)/((3+Math.PI*i)*ectrl.length));
 const R=Float64Array.from(mat,v=>{let e=0;const u=(v/.72)**2;if(u<1){const ch=Math.exp(-u/(1-u));for(let i=0;i<aa.length;i++){const k=i*Math.PI/.72;e+=aa[i]*ch*((1-2*u/(1-u)**2)*Math.cos(k*v)-v*k*Math.sin(k*v));}}return r0/(om+amp*weight(v)+e);});
 let V=new Float64Array(n),Y=[R,V],rad=[r0,0],maxC=0,minR=Infinity,optic=0,sing=false;
 const nrad=cfg.worldQ?cfg.worldQ/4:32,ids=Array.from({length:nrad+1},(_,j)=>Math.round(j*n/(4*nrad)));
let ph=0,dh=Math.PI/2/(nrad*512),pX=0,pY=0;const rimW=[[0,0,0,0,0,1,0,1,0,-1,0,0]];
for(let jj=1;jj<=nrad*512;jj++){const a=(jj-1)*dh,b=jj*dh,spd=(x)=>om+amp*weight(x),dph=dh*(spd(a)+4*spd((a+b)/2)+spd(b))/6,phiMid=ph+dph/2;pX-=dh*Math.sin(phiMid);pY+=dh*Math.cos(phiMid);ph+=dph;
 if(jj%512===0)rimW.push([pX,pY,0,0,0,1,-Math.sin(ph),Math.cos(ph),0,-Math.cos(ph),-Math.sin(ph),0]);}
for(const v of rimW){v[0]=r0*(v[0]-pX);v[1]*=r0;}
function frameSlope(y,rv,K){const A=rv[0],V=rv[1],m=V/A,l=K*A+V*m;let z=Array(12);for(let j=0;j<3;j++){z[j]=y[j+3];z[j+3]=l*y[j+9];z[j+6]=m*y[j+9];z[j+9]=-l*y[j+3]-m*y[j+6];}return z;}
function addu(y,k,h){return y.map((v,j)=>v+h*k[j]);}

 const Ks=Array.from({length:2*steps+1},(_,i)=>{let s=dt*i/2,r=reference(s);if(s<L0)return r[2];let u=(s-L0)/width,ss=Math.sin(Math.PI*u),d=0;for(let k=0;k<kctrl.length;k++)d+=kctrl[k]*ss*ss*Math.cos(k*Math.PI*u);let t=Math.max(0,Math.min(1,(s-L0-width+tail)/tail)),blend=t*t*t*(10+t*(-15+6*t));return (1-blend)*r[2]*Math.exp(Math.max(-4,Math.min(4,d)))+blend*kedge;});
 function deriv(z,rad,K){const [R,V]=z,qr=ft.op(R,1),qv=ft.op(V,1),r=rad[0],p=-rad[1],fr=new Float64Array(n),fv=new Float64Array(n);
 for(let i=0;i<n;i++){let a=R[i],b=V[i],h=b*b+K*a*a;fr[i]=(b*qr[i]-a*qv[i]-p*a*(1-h))/r;fv[i]=(K*a*qr[i]+b*qv[i]+p*b*(1+h))/r;}return [[ft.op(fr,0,true),ft.op(fv,0,true)],[rad[1],-K*r]];}
 function ay(y,k,h){return y.map((v,i)=>v.map((w,j)=>w+h*k[i][j]));}function ar(a,b,h){return [a[0]+h*b[0],a[1]+h*b[1]];}
const wantAudit=!!cfg.worldQ,fullQ=4*nrad,fqa=wantAudit?new FFT(fullQ):null;
 let globalAudit={relativeGram:0.,actualCurvature:0.,minArea:1e20,centered2R:0.,minActualSupport:1e20,minFractionHorizontal:1.};
 function checkWorld(K){
  let C=0,gram=0,r=rad[0],lgrid=Y[0].map((R,j)=>K*R+Y[1][j]**2/R),grid=Array.from({length:fullQ},(_,j)=>{
   let ix=j<=2*nrad?j:fullQ-j,fi=ix>nrad?2*nrad-ix:ix,sx=(j>nrad&&j<3*nrad)?-1:1,sy=(j>2*nrad)?-1:1;
   return rimW[fi].map((v,k)=>v*(k%3===0?sx:k%3===1?sy:1));});
  let A=Array.from({length:3},(_,k)=>fqa.op(grid.map(z=>z[k]),1)),B=Array.from({length:3},(_,k)=>fqa.op(grid.map(z=>z[k]),2)),D=Array.from({length:3},(_,k)=>fqa.op(grid.map(z=>z[k+3]),1));
  for(let i=0;i<fullQ;i++){const z=grid[i],T=z.slice(3,6),Xq=A.map(v=>v[i]),Xqq=B.map(v=>v[i]),Tq=D.map(v=>v[i]),N=[T[1]*Xq[2]-T[2]*Xq[1],T[2]*Xq[0]-T[0]*Xq[2],T[0]*Xq[1]-T[1]*Xq[0]],area=Math.hypot(...N),dot=(a,b)=>a.reduce((s,v,j)=>s+v*b[j],0);for(let j=0;j<3;j++)N[j]/=area;
   const E=dot(T,T),F=dot(T,Xq),G=dot(Xq,Xq),a=lgrid[i*n/fullQ]*dot(N,z.slice(9,12)),b=dot(N,Tq),c=dot(N,Xqq),tr=(G*a-2*F*b+E*c)/(2*area**2),kg=(a*c-b*b)/area**2;
   C=Math.max(C,Math.abs(tr)+Math.sqrt(Math.max(0,tr*tr-kg)));gram=Math.max(gram,Math.abs((E-1+G/r**2-1)/2)+Math.hypot((E-G/r**2)/2,F/r));
   globalAudit.minArea=Math.min(globalAudit.minArea,area/r);globalAudit.centered2R=Math.max(globalAudit.centered2R,2*Math.hypot(...z.slice(0,3)));
   globalAudit.minActualSupport=Math.min(globalAudit.minActualSupport,-dot(N,z.slice(0,3)));globalAudit.minFractionHorizontal=Math.min(globalAudit.minFractionHorizontal,Math.hypot(Xq[0],Xq[1])/Math.sqrt(G));}
  globalAudit.relativeGram=Math.max(globalAudit.relativeGram,gram);globalAudit.actualCurvature=Math.max(globalAudit.actualCurvature,C);
 }

 function score(k){if(wantAudit)checkWorld(k);for(let i=0;i<n;i++){let a=Y[0][i],v=Y[1][i],m=v/a,n0=1/a,l=k*a+m*v;minR=Math.min(minR,a);maxC=Math.max(maxC,Math.abs((n0+l)/2)+Math.hypot((n0-l)/2,m));}}
 score(Ks[0]);for(let k=0;k<steps;k++){const [a,ra]=deriv(Y,rad,Ks[2*k]),[b,rb]=deriv(ay(Y,a,dt/2),ar(rad,ra,dt/2),Ks[2*k+1]),[c,rc]=deriv(ay(Y,b,dt/2),ar(rad,rb,dt/2),Ks[2*k+1]),[d,rd]=deriv(ay(Y,c,dt),ar(rad,rc,dt),Ks[2*k+2]);for(let j=0;j<ids.length;j++){let i=ids[j],y=rimW[j];const g1=frameSlope(y,[Y[0][i],Y[1][i]],Ks[2*k]);const g2=frameSlope(addu(y,g1,dt/2),[Y[0][i]+dt*a[0][i]/2,Y[1][i]+dt*a[1][i]/2],Ks[2*k+1]);const g3=frameSlope(addu(y,g2,dt/2),[Y[0][i]+dt*b[0][i]/2,Y[1][i]+dt*b[1][i]/2],Ks[2*k+1]);const g4=frameSlope(addu(y,g3,dt),[Y[0][i]+dt*c[0][i],Y[1][i]+dt*c[1][i]],Ks[2*k+2]);for(let z=0;z<12;z++)y[z]+=dt*(g1[z]+2*g2[z]+2*g3[z]+g4[z])/6;}for(let g=0;g<2;g++){rad[g]+=dt/6*(ra[g]+2*rb[g]+2*rc[g]+rd[g]);for(let i=0;i<n;i++)Y[g][i]+=dt/6*(a[g][i]+2*b[g][i]+2*c[g][i]+d[g][i]);}if(Ks[2*k+1]<0){if(Math.abs(rad[1])<om)optic+=dt*Math.sqrt(-Ks[2*k+1]/(om*om-rad[1]*rad[1]));else sing=true;}if(k%5===4||k===steps-1)score(Ks[2*k+2]);if(!(minR>.025&&maxC<45))return {bad:true,minR,maxC};}
 const [A,VV]=Y,N=A.map(v=>1/v),M=VV.map((v,i)=>-v/A[i]),el=A.map((v,i)=>Ks.at(-1)*v+VV[i]**2/v);
 const cc=el.map((l,i)=>(l+N[i])/2-(l-N[i])/2*Math.cos(2*q[i])-M[i]*Math.sin(2*q[i]));
 const bv=el.map((l,i)=>-(l-N[i])/2*Math.sin(2*q[i])+M[i]*Math.cos(2*q[i]));
 return {rimW,audit:wantAudit?globalAudit:null,optic,sing,r:rad[0],p:-rad[1],K:Ks.at(-1),q,N,M,el,C:spectra(cc,q,j+1,false),B:spectra(bv,q,j+1,true).slice(1),mass:rad[0]*N.reduce((a,b)=>a+b)/n,maxC,minR};
}


function waistBudget(M=512){let dx=Math.PI/(2*M),phi=0,x=0,y=0,turn=[],rings=[[0,0]],C=0,mi=1e9,pm=[];for(let i=0;i<=M;i++){let q=i*dx,sp=om+amp*weight(q);C=Math.max(C,sp/r0);mi=Math.min(mi,sp/r0);turn.push(sp/r0);}
 for(let i=0;i<M;i++){let q=(i+.5)*dx,v=om+amp*weight(q),d=dx*(turn[i]*r0+4*v+turn[i+1]*r0)/6;x-=r0*dx*Math.sin(phi+d/2);y+=r0*dx*Math.cos(phi+d/2);phi+=d;rings.push([x,y]);}
 let norm=rings.map(([a,b])=>Math.hypot(a-x,b)),h=Math.min(Math.PI/2,Math.PI-2*word.b-.025),ih=Math.floor(h/dx),gap=0,q0=0;
 for(let i=0;i<2*M;i++){let a=i>M?2*M-i:i,b=(i+ih)%(2*M);b=b>M?2*M-b:b;let v=norm[a]-norm[b];if(v>gap){gap=v;q0=i*dx;}}
 let nc=[],rc=[];for(let k=0;k<=10;k++){let a=0,b=0;for(let j=0;j<M;j++){let v=(turn[j]+turn[j+1])/2,t=Math.cos(2*k*(j+.5)*dx);a+=v*t/M;b+=t/(v*M);}nc.push(a*(k?2:1));rc.push(b*(k?2:1));}
 return {gap,q0,h:ih*dx,C,mi,a:-x,b:y,nc,rc};}
function evalWord(cfg,nu,v,seed){const h=forward(cfg);if(h.bad)throw Error('shoulder singular');const J=cfg.j,q=h.q;
const port={r:h.r,p:h.p,K:h.K,C:h.C,B:h.B,n:spectra(h.N,q,J+4,false),l:spectra(h.el,q,J+4,false),m:spectra(h.M,q,J+4,true),frames:h.rimW};
let cv=initial(h.r,h.p,h.K,6);if(cfg.gctrl)cv=cv.map((a,k)=>a+cfg.gctrl.reduce((s,v,j)=>s+v*Math.cos(j*Math.PI*k/4),0));let r=evaluation(port,J,cfg.nr,v||cv,seed),w=waistBudget(400),C=Math.max(h.maxC,r.C),D=r.geom.D;
let F=[...r.full,3.0*Math.max(0,C*D-9.93)/D,5.0*Math.max(0,.2*D+.02-w.gap),.9*Math.max(0,Math.PI/2-word.b+.025-h.optic),.45*Math.max(0,w.C-3.7)];
return {base:r,full:F,cost:F.reduce((s,v)=>s+v*v,0),word,cfg:{width:cfg.width,kedge:cfg.kedge,kctrl:cfg.kctrl,tail:cfg.tail},waist:w.gap,waistC:w.C,opt:h.optic,shoulderC:h.maxC,shp:h.p,C:r.C,D,pose:r.geom.pos,frame:r.geom.frame,high:r.err,range:r.geom.z,port};}
return {forward,waistBudget,evalWord};}
function globalRun(state,opts){const n=opts.n||128,j=opts.j||5,steps=opts.steps||150,nr=opts.nr||10;const factory=(_,word)=>newModel(word).evalWord;const lo=[.25,.12,.67,-1.9,-1.9,1,.17,.08,-.55,-.55,-3,-3,-3],hi=[.47,.60,1.05,1.9,1.9,9,.36,.55,.55,.55,3,3,3],scale=[.055,.08,.065,.55,.45,1.5,.038,.07,.22,.28,.38,.38,.38];function score(v,y){const w={om:v[0],c:3.5,a:v[1],b:v[2],turn:[v[3],v[4]],pow:v[5]};
 if(w.a>w.b-.2)throw Error('transition narrow');let cfg={n,j,steps,nr,width:v[6],kedge:v[7],kctrl:[v[8],v[9],-.12],ectrl:[],tail:.012,gctrl:v.slice(10)};let c=factory({},w)(cfg,null,null,y);if(c.C>6.2||c.shoulderC>6.5)throw Error('high curvature');return c;}
const dot=(a,b)=>a.reduce((v,x,i)=>v+x*b[i],0);let v=state.v.slice(),cur=score(v,state.y),hist=[],reg=state.reg??.03;for(let it=0;it<(opts.iter??1);it++){let A=[],eps=.001;for(let i=0;i<v.length;i++){let dv=v.slice();dv[i]+=eps*scale[i];try{let c=score(dv,cur.base.field);A.push(c.full.map((z,i)=>(z-cur.full[i])/eps));}catch(e){dv[i]-=2*eps*scale[i];let c=score(dv,cur.base.field);A.push(c.full.map((z,i)=>(cur.full[i]-z)/eps));}}
 const M=A.length,H=A.map(c=>A.map(z=>dot(c,z))),rhs=A.map(c=>-dot(c,cur.full));let ok=false;
 for(let d=0;d<5&&!ok;d++){let k=Float64Array.from(H.flat());for(let i=0;i<M;i++)k[i*M+i]+=.00004+reg*Math.max(.001,H[i][i]);let dv=factorize(k,M)(rhs),m=Math.max(1,...dv.map(Math.abs));for(let h of [1,.50,.22,.10]){let nn=v.map((a,i)=>Math.max(lo[i],Math.min(hi[i],a+h*dv[i]/m*scale[i])));try{let c=score(nn,cur.base.field);if(c.waist>.20*c.D+.008 && c.opt>Math.PI/2-c.word.b+.004 && c.shoulderC*c.D<10.1 && c.cost<cur.cost-1e-9){cur=c;v=nn;reg=Math.max(.001,reg*.7);ok=true;break}}catch(e){}}
 if(!ok)reg*=4;}const {base,full,port,...summary}=cur;hist.push({v:v.slice(),...summary,reg});if(!ok)break;}
 const {base,full,port,...z}=cur;return {v,y:base.field,rec:z,reg,hist};}
const initialControls=[.39,.37,.77,.45,.035,5,.26,.25,.11,-.03,0,0,0];
function capWorld(cap,breaks,xi,trace,Q=96,nr=150){
 let q=Array.from({length:Q},(_,i)=>2*Math.PI*i/Q),rays=q.map(t=>[0,0,0,Math.cos(t),Math.sin(t),0,-Math.sin(t),Math.cos(t),0,0,0,1]),M=cap.coeff(1).length,cs=q.map(t=>Array.from({length:M},(_,j)=>Math.cos(2*j*t))),ss=q.map(t=>Array.from({length:M},(_,j)=>Math.sin(2*j*t)));
 let dc=Array.from({length:Q},(_,i)=>!i||i===Q/2?0:-.5*(i%2?-1:1)/Math.tan(Math.PI*i/Q)),d2=Array.from({length:Q},(_,i)=>i?-.5*(i%2?-1:1)/Math.sin(Math.PI*i/Q)**2:0);
 let current=0,world=[],inner=null;let maxC=0,G=0,gauss=0,C0=0,minP=1e99;
 const obs=x=>{let K=cap.KAt(x),A=cap.metric(x),c=cap.coeff(x);return q.map((v,i)=>{let l=0,m=0,n=0;for(let j=0;j<c.length;j++){l+=c[j][0]*cs[i][j];m+=c[j][1]*ss[i][j];n+=c[j][2]*cs[i][j];}let u=Math.hypot((l-n)/2,m);C0=Math.max(C0,Math.abs(l+n)/2+u);minP=Math.min(minP,(l+n)/2-u);gauss=Math.max(gauss,Math.abs(l*n-m*m-K));return [A,l,m,n];});};
 function rate(y,f){let z=Array(12);for(let k=0;k<3;k++){z[k]=f[0]*y[k+3];z[k+3]=f[0]*f[1]*y[k+9];z[k+6]=f[0]*f[2]*y[k+9];z[k+9]=-f[0]*(f[1]*y[k+3]+f[2]*y[k+6])}return z}
 const add=(x,y,h)=>x.map((v,i)=>v+h*y[i]),dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],len=a=>Math.hypot(...a);
 const audit=(x,f)=>{if(!x)return;let rad=x*f[0][0],ring=[];for(let i=0;i<Q;i++){const X=rays[i];let a=[0,0,0],b=[0,0,0],c=[0,0,0];for(let j=0;j<Q;j++){const v=rays[(i+j)%Q];for(let k=0;k<3;k++){a[k]+=dc[j]*(v[k]-X[k]);b[k]+=d2[j]*(v[k]-X[k]);c[k]+=dc[j]*(v[k+3]-X[k+3]);}}let U=X.slice(3,6),normal=cross(U,a),size=len(normal);normal=normal.map(v=>v/size);const E=dot(U,U),F=dot(U,a),GG=dot(a,a),A=f[i][1]*dot(normal,X.slice(9,12)),B=dot(normal,c),C=dot(normal,b),tr=(GG*A-2*F*B+E*C)/(2*size*size),kg=(A*C-B*B)/(size*size);
 maxC=Math.max(maxC,Math.abs(tr)+Math.sqrt(Math.max(0,tr*tr-kg)));G=Math.max(G,Math.abs((E-1+GG/rad**2-1)/2)+Math.hypot((E-GG/rad**2)/2,F/rad));ring.push({x:X.slice(0,3),n:normal});}world.push(ring);};
 let fa=obs(0);for(let j=0;j<breaks.length-1;j++){let xl=Math.sqrt(breaks[j]),xr=Math.sqrt(breaks[j+1]),count=Math.max(14,Math.ceil(nr*(xr-xl))),h=(xr-xl)/count;
 for(let n=0;n<count;n++){let a=xl+h*n,fb=obs(a+h/2),fc=obs(a+h);for(let i=0;i<Q;i++){let y=rays[i],u=rate(y,fa[i]),v=rate(add(y,u,h/2),fb[i]),w=rate(add(y,v,h/2),fb[i]),z=rate(add(y,w,h),fc[i]);rays[i]=y.map((a,k)=>a+h*(u[k]+2*v[k]+2*w[k]+z[k])/6);}fa=fc;if((n+1)%Math.max(1,Math.floor(count/25))===0||n===count-1)audit(a+h,fc);}if(Math.abs(xr-xi)<1e-12)inner=rays.map(z=>z.slice());}
 const D=v=>[v[0],v[1],-v[2]],dist=(a,b)=>len(a.map((v,i)=>v-b[i])),quarter=Q/4;
 const same=(t,i)=>t.frame[i*32/quarter],src=trace[0],z=q.slice(0,quarter+1).reduce((s,_,i)=>s+(same(src,i)[2]+rays[i][2])/(quarter+1),0);
 const pose=(t,ring)=>{const peak=[0,0,0,0];for(let i=0;i<=quarter;i++){let a=same(t,i),b=ring[i];for(let j=0;j<4;j++){let n=D(b.slice(3*j,3*j+3));if(j===0)n[2]+=z;if(j===1)n=n.map(v=>-v);peak[j]=Math.max(peak[j],dist(a.slice(3*j,3*j+3),n));}}return peak;};
 let support=z,R=Math.abs(z);for(let ring of world)for(let t of ring){let a=D(t.x);a[2]+=z;let n=D(t.n).map(v=>-v);support=Math.min(support,dot(a,n));R=Math.max(R,len(a));}
 let az=1e99,rimSupport=1e99,zh=1e99,ring=world.at(-1),tau=.262;
 for(let i=0;i<Q;i++){let a=D(ring[i].x);a[2]+=z;let nu=D(ring[i].n).map(v=>-v),nuq=[0,0,0];for(let j=0;j<Q;j++)for(let k=0;k<3;k++)nuq[k]+=dc[j]*((k===2?1:-1)*ring[(i+j)%Q].n[k]-nu[k]);let B=a.map((v,j)=>v-tau*nu[j]);az=Math.min(az,(nu[0]*nuq[1]-nu[1]*nuq[0])/(1-nu[2]**2));zh=Math.min(zh,B[2]);rimSupport=Math.min(rimSupport,dot(B,nu));}
 return {poleZ:z,centered2RSample:2*R,minSupportSample:support,Csample:maxC,Ctensor:C0,GaussSample:gauss,GramSample:G,minimumPositiveTensor:minP,outerPose:pose(src,rays),innerPose:pose(trace[1],inner),offset:tau,rimAzDerivative:az,rimBz:zh,rimBnu:rimSupport};
}
function splitWord(v){return {om:v[0],c:3.5,a:v[1],b:v[2],turn:[v[3],v[4]],pow:v[5]};}
function runCli(opts){
 const fs=require('node:fs'),st=opts.start?JSON.parse(fs.readFileSync(opts.start,'utf8')):{v:initialControls};
 if(opts.word)st.v=opts.word;
 if(opts.mode==='design'){
 let state=st;for(let k=0;k<opts.iter;k++){state=globalRun(state,{...opts,iter:1});console.log(JSON.stringify({k,v:state.v,...state.rec}));if(opts.out)fs.writeFileSync(opts.out,JSON.stringify(state)+'\n');}
 return;}
 const v=st.v,word=splitWord(v),model=newModel(word),cfg={n:opts.n,j:opts.j,nr:opts.nr,steps:opts.steps,width:v[6],kedge:v[7],kctrl:[v[8],v[9],-.12],gctrl:v.slice(10),ectrl:[],tail:.012};
 // The positive cap is coupled through the mixed Fourier row at the same cut.
 // Compare all omitted Fourier content and true Cartesian 2-jets separately
 // before applying any theorem requiring equality on two distinct circles.
 const z=model.evalWord(cfg,null,null,null),{base,port,full,...summary}=z;
 const ring=model.forward({...cfg,worldQ:opts.n}),w=model.waistBudget(4096),rel=opts.n/4;
 const V=[...ring.M].slice(0,rel+1).reduce((s,m,i)=>s+Math.hypot(ring.p,ring.r*m)*(i===0||i===rel?.5:1),0)*2*Math.PI/opts.n;
 const rinkAudit=ring.audit;
 let ctrl=initial(ring.r,ring.p,ring.K,6).map((a,k)=>a+cfg.gctrl.reduce((s,v,j)=>s+v*Math.cos(j*Math.PI*k/4),0));
 let cap=makeSpin(bern(ring.r,ring.p,ring.K,ctrl),cfg.j,cfg.nr,'mixed').fit(port.m.slice(1,cfg.j+1),base.field);
 const one={frame:port.frames},capActual=capWorld(cap,[0,1],1,[one,one],128,Math.max(180,opts.steps/3));
 capActual.singleCutPose=capActual.outerPose;delete capActual.outerPose;delete capActual.innerPose;
 console.log(JSON.stringify({...summary,resolution:opts,controls:v,waistSample:w,
 fOuterCFull:port.C,fMixed:port.m,capShape:base.port,Vquarter:V,
 meanNGap:base.port.n[0]-port.n[0],
 outerPrimaryCResidual:base.port.C.map((v,i)=>v-port.C[i]),actualPerpendicularHigh:base.err,
 sampledShoulderPrescribedIICurvature:summary.shoulderC,actualShoulder:rinkAudit,actualCap:capActual,capFieldCurvature:summary.C,
 phaseRange:Math.min(Math.PI/2,Math.PI-2*word.b-.025),state:undefined}));
 if(opts.out)fs.writeFileSync(opts.out,JSON.stringify({v,port,rim:pointArray(ring),summary,waist:w})+'\n');
 function pointArray(row){return {q:Array.from(row.q),n:Array.from(row.N),mout:Array.from(row.M),ell:Array.from(row.el),frames:row.rimW};}
}
if(require.main===module){const a=process.argv[2]?JSON.parse(process.argv[2]):{};runCli({mode:'design',n:128,steps:150,j:5,nr:10,iter:1,...a});}
module.exports={newModel,globalRun,runCli,splitWord,initialControls};
