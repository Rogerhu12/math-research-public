'use strict';
/** Regular spin-2 equations for D2 positive radial disks, including an overhanging cut.
 * metric(t=x^2) -> [lambda,p,(p-1)/t,K,H_rotation,(l_rotation-n_rotation)/(2t)].
 * Complete input is C4,C6,... in the R371 horizontal direction curvature chart.
 * All m in the output refer to the outward radial direction; shoulder direction reverses m.
 */
function positiveMetric(R,p,KB=null){
 if(!(R>0&&p>-1&&p<1&&(! (KB!==null)||KB>0)))throw Error('invalid cut');
 if(KB===null){const b=(1-p)/(1+p),k=(1-p*p)/(R*R);return t=>{let u=-2*b/(1+b*t);return [R*(1+b)/(1+b*t),1+t*u,u,k,Math.sqrt(k),0]}}
 const v=KB*R*R/2,b=v-(1-p),a=(1-p)-b;if(Math.min(a,a+2*b)<=0)throw Error('polynomial metric loses positive curvature');
 return t=>{const c=a+b*t,g=R*Math.exp(a*(1-t)/2+b*(1-t*t)/4),K=2*(a+2*b*t)/(g*g),z=Math.sqrt(c*(2-c*t)),n=z/g,l=K/n;return [g,1-t*c,-c,K,(l+n)/2,(2*b+c*c)/(2*g*z)]};
}
function factorize(matrix,n){
 let A=matrix.slice(),p=new Int32Array(n);for(let i=0;i<n;i++){let u=i;for(let j=i+1;j<n;j++)if(Math.abs(A[j*n+i])>Math.abs(A[u*n+i]))u=j;if(Math.abs(A[u*n+i])<1e-17)throw Error('singular Newton matrix');p[i]=u;
  if(u!==i)for(let k=0;k<n;k++){let a=A[i*n+k];A[i*n+k]=A[u*n+k];A[u*n+k]=a}
  for(let j=i+1;j<n;j++){let a=A[j*n+i]/A[i*n+i];A[j*n+i]=a;if(a)for(let k=i+1;k<n;k++)A[j*n+k]-=a*A[i*n+k]}
 }
 return function(rhs){const x=Float64Array.from(rhs);for(let i=0;i<n;i++)if(p[i]!==i){let a=x[i];x[i]=x[p[i]];x[p[i]]=a}for(let i=0;i<n;i++){let v=x[i];for(let k=0;k<i;k++)v-=A[i*n+k]*x[k];x[i]=v}for(let i=n-1;i>=0;i--){let v=x[i];for(let k=i+1;k<n;k++)v-=A[i*n+k]*x[k];x[i]=v/A[i*n+i]}return x};
}
function makeSpin(metric,J=7,N=14,chart="C"){
 if(!(J>=1&&N>=4))throw Error('spin resolution');
 const k=Array.from({length:2*J+1},(_,i)=>2*(i-J)),H=2*J+1,F=3*J+2,sz=F*N,t=Array.from({length:N},(_,i)=>(1-Math.cos(Math.PI*i/(N-1)))/2),w=t.map((_,i)=>(i%2?-1:1)*(i===0||i===N-1?.5:1)),D=new Float64Array(N*N),m=t.map(metric),base=new Float64Array(sz);
 for(let i=0;i<N;i++){for(let j=0;j<N;j++)if(j!==i){D[i*N+j]=w[j]/(w[i]*(t[i]-t[j]));D[i*N+i]-=D[i*N+j]}base[J*N+i]=m[i][5];base[H*N+i]=m[i][4]}
 const L=new Float64Array(sz*sz),pairs=[],known=new Int32Array(J);
 const add=(r,c,v)=>{L[r*sz+c]+=v};
 for(let i=0;i<k.length;i++)for(let j=0;j<N;j++){
  const z=k[i],hp=H+Math.abs(z)/2,r=i*N+j,p=m[j][1],u=m[j][2];if(z<0&&j===N-1){if(typeof chart==="number"){
 const c=-z,xt=chart,tv=xt*xt,j0=t.findIndex(a=>Math.abs(a-tv)<5e-16),psi=new Float64Array(N);
 if(j0>=0)psi[j0]=1;else{let sum=0;for(let i=0;i<N;i++){psi[i]=w[i]/(tv-t[i]);sum+=psi[i];}for(let i=0;i<N;i++)psi[i]/=sum;}
 known[c/2-1]=r;for(let h=0;h<N;h++){add(r,(J+c/2)*N+h,psi[h]*xt**Math.abs(c+2));add(r,(J-c/2)*N+h,-psi[h]*xt**Math.abs(2-c));}continue;}
 if(chart==="m"){const c=-z;known[c/2-1]=r;add(r,(J+c/2)*N+N-1,1);add(r,r,-1);continue;}if(chart==="n"){const c=-z;known[c/2-1]=r;add(r,(H+c/2)*N+N-1,2);add(r,(J+c/2)*N+N-1,-1);add(r,r,-1);continue;}const c=2-z;known[-z/2-1]=r;add(r,r,-1);if(c<=2*J)add(r,(H+c/2)*N+N-1,2);if(c+2<=2*J)add(r,(J+(2+c)/2)*N+N-1,-1);continue}
  if(z>=0){for(let b=0;b<N;b++){add(r,i*N+b,2*t[j]*D[j*N+b]);add(r,hp*N+b,-2*D[j*N+b])}add(r,r,2*z+2+2*p)}
  else{for(let b=0;b<N;b++){add(r,i*N+b,D[j*N+b]);add(r,hp*N+b,-t[j]*D[j*N+b])}add(r,r,u);add(r,hp*N+j,z)}
 }
 for(let nn=0;nn<=J;nn++)for(let i of k){let n=2*nn,j=n-i;if(Math.abs(j)<=2*J)pairs.push([H+nn,H+Math.abs(i)/2,H+Math.abs(j)/2,(Math.abs(i)+Math.abs(j)-n)/2,1]);j=i-n;if(Math.abs(j)<=2*J)pairs.push([H+nn,J+i/2,J+j/2,(Math.abs(i+2)+Math.abs(j+2)-n)/2,-1])}
 const pow=Array.from({length:2*J+4},(_,n)=>t.map(x=>x**n));
 function residual(y,f,jac=false){let v=new Float64Array(sz),A=jac?L.slice():null;for(let i=0;i<H*N;i++){let z=0;for(let j=0;j<sz;j++)z+=L[i*sz+j]*(y[j]-base[j]);v[i]=z}for(let j=0;j<J;j++)v[known[j]]-=f[j]||0;for(let j=0;j<N;j++)v[H*N+j]=-m[j][3];
  for(let [i,a,b,r,s] of pairs)for(let j=0;j<N;j++){let p=s*pow[r][j],ix=i*N+j,ax=a*N+j,bx=b*N+j;v[ix]+=p*y[ax]*y[bx];if(jac){A[ix*sz+ax]+=p*y[bx];A[ix*sz+bx]+=p*y[ax]}}
  return {v,A,max:Math.max(...v.map(Math.abs))};
 }
 function fit(f,seed=null,evaluateOnly=false){let y=seed?Float64Array.from(seed):base.slice();let final=evaluateOnly?{max:NaN}:null;for(let step=0;!evaluateOnly&&step<28;step++){const c=residual(y,f,true);if(c.max<5e-11){final=c;break}const dx=factorize(c.A,sz)(c.v.map(v=>-v));let ok=false;for(let h=1;h>=1/8192;h/=2){const z=y.map((v,i)=>v+h*dx[i]);if(residual(z,f).max<c.max){y=z;ok=true;break}}if(!ok)throw Error('spin Newton stalled at '+c.max)}
  if(!final){final=residual(y,f,true);if(final.max>2e-9)throw Error('unconverged spin Newton '+final.max)}
  function interpolate(s){let psi=new Float64Array(N),sum=0,j0=t.findIndex(x=>Math.abs(s-x)<4e-16);if(j0>=0)psi[j0]=1;else{for(let j=0;j<N;j++){psi[j]=w[j]/(s-t[j]);sum+=psi[j]}for(let j=0;j<N;j++)psi[j]/=sum}
   const a=new Float64Array(F),g=metric(s);for(let i=0;i<F;i++)for(let j=0;j<N;j++)a[i]+=psi[j]*(y[i*N+j]-base[i*N+j]);a[J]+=g[5];a[H]+=g[4];return a}
  function coeff(x){const a=interpolate(x*x),v=k.map((z,i)=>x**Math.abs(z+2)*a[i]),out=[];for(let j=0;j<=J;j++){
    let h=(j?2:1)*x**(2*j)*a[H+j],re=j?v[J+j]+v[J-j]:v[J],im=j?v[J+j]-v[J-j]:0;out.push([h+re,im,h-re])}return out}
  function boundary(u=y){const b=z=>Math.abs(z)<=2*J?u[(J+z/2)*N+N-1]:0,h=z=>Math.abs(z)<=2*J?u[(H+z/2)*N+N-1]:0;let C=[h(0)-b(2)],B=[],l=[h(0)+b(0)],n=[h(0)-b(0)],mout=[];for(let j=1;j<=J+1;j++){let z=2*j;C.push(2*h(z)-b(2-z)-b(2+z));B.push(b(2+z)-b(2-z));l.push(2*h(z)+b(z)+b(-z));n.push(2*h(z)-b(z)-b(-z));mout.push(b(z)-b(-z))}return {C,B,l,n,mout}}
  function response(){let solve=factorize(final.A,sz),cols=[];for(let j=0;j<J;j++){let r=new Float64Array(sz);r[known[j]]=1;cols.push(boundary(solve(r)))}return cols}
  let fac=null;function tangent(rhs){if(!fac)fac=factorize(final.A,sz);return fac(rhs);}return {y,coeff,boundary,response,tangent,defect:final.max,metric:x=>metric(x*x)[0],KAt:x=>metric(x*x)[3]};
 }
 return {fit,at:y=>fit([],y,true),res:(y,f)=>residual(y,f).v,seed:base,t};
}
// C audits every radial step of the differentiated Cartesian development; formC is prescribed II.
// Stored rings alone remain sparse. All extrema are finite-grid diagnostics.
function rayWorld(cap,Q=128,steps=160,FFTClass=null){
 const q=Array.from({length:Q},(_,i)=>2*Math.PI*i/Q),fr=q.map(v=>cap.initial?cap.initial(v):[0,0,0,Math.cos(v),Math.sin(v),0,-Math.sin(v),Math.cos(v),0,0,0,1]),max={gram:0,gauss:0,C:0,formC:0,frame:0,minArea:1,poleCompatibility:0},h=1/steps,rings=[];
 const cs=q.map(q=>Array.from({length:cap.coeff(1).length},(_,k)=>Math.cos((cap.fundamental||2)*k*q))),sn=q.map(q=>cs[0].map((_,k)=>Math.sin((cap.fundamental||2)*k*q))),diff=q.map((a,i)=>i===0||2*i===Q?0:-.5*(i%2?-1:1)/Math.tan(a/2));
 function data(x){let a=cap.coeff(x),A=cap.metric(x),K=cap.KAt(x);return q.map((v,i)=>{let l=0,m=0,n=0;for(let j=0;j<a.length;j++){l+=a[j][0]*cs[i][j];m+=a[j][1]*sn[i][j];n+=a[j][2]*cs[i][j]}max.gauss=Math.max(max.gauss,Math.abs(l*n-m*m-K));max.formC=Math.max(max.formC,Math.abs((l+n)/2)+Math.hypot((l-n)/2,m));return [A,l,m]})}
 function rate(y,a){let z=new Float64Array(12);for(let j=0;j<3;j++){let t=y[j+3],u=y[j+6],n=y[j+9];z[j]=a[0]*t;z[j+3]=a[0]*a[1]*n;z[j+6]=a[0]*a[2]*n;z[j+9]=-a[0]*(a[1]*t+a[2]*u)}return z}
 const ft=FFTClass?new FFTClass(Q):null;
 function angularDerivative(rows,offset,r){
  const out=Array.from({length:Q},()=>new Float64Array(3));
  if(ft){for(let k=0;k<3;k++){const d=ft.op(rows.map(v=>v[offset+k]),1);for(let i=0;i<Q;i++)out[i][k]=d[i]/r;}}
  else for(let i=0;i<Q;i++)for(let j=0;j<Q;j++)for(let k=0;k<3;k++)out[i][k]+=diff[j]*(rows[(i+j)%Q][offset+k]-rows[i][offset+k])/r;
  return out;
 }
 let A=data(0),pole=cap.coeff(0),l0=pole[0][0],l2=pole[1]?.[0]||0;
 max.C=Math.max(Math.abs(l0+l2),Math.abs(l0-l2));
 max.poleCompatibility=Math.max(Math.abs(pole[0][2]-l0),Math.abs((pole[1]?.[1]||0)+l2),Math.abs((pole[1]?.[2]||0)+l2),...pole.slice(2).flat().map(Math.abs));
for(let s=0;s<steps;s++){let C=data((s+1)*h),B=data((s+.5)*h);for(let i=0;i<Q;i++){let y=fr[i],a=rate(y,A[i]),b=rate(y.map((v,j)=>v+h*a[j]/2),B[i]),c=rate(y.map((v,j)=>v+h*b[j]/2),B[i]),d=rate(y.map((v,j)=>v+h*c[j]),C[i]);for(let j=0;j<12;j++)y[j]+=h*(a[j]+2*b[j]+2*c[j]+d[j])/6}A=C;
  {
   const r=cap.radius?cap.radius((s+1)*h):(s+1)*h*cap.metric((s+1)*h),V=angularDerivative(fr,0,r),Uq=angularDerivative(fr,3,r),Vq=angularDerivative(V,0,r);
   for(let i=0;i<Q;i++){
    const y=fr[i],v=V[i],uq=Uq[i],vq=Vq[i];let E=0,G=0,F=0;
    for(let k=0;k<3;k++){E+=y[3+k]**2;G+=v[k]**2;F+=y[3+k]*v[k];max.frame=Math.max(max.frame,Math.abs(v[k]-y[6+k]));}
    const det=E*G-F*F;if(!(det>1e-20&&Number.isFinite(det)))throw Error('nonimmersed developed cap ring');
    const area=Math.sqrt(det),normal=[y[4]*v[2]-y[5]*v[1],y[5]*v[0]-y[3]*v[2],y[3]*v[1]-y[4]*v[0]].map(x=>x/area);
    let ss=0,sq=0,qq=0;for(let k=0;k<3;k++){ss+=normal[k]*A[i][1]*y[9+k];sq+=normal[k]*uq[k];qq+=normal[k]*vq[k];}
    const mean=(G*ss+E*qq-2*F*sq)/(2*det),curvature=Math.abs(mean)+Math.sqrt(Math.max(0,mean*mean-(ss*qq-sq*sq)/det));
    max.C=Math.max(max.C,curvature);max.minArea=Math.min(max.minArea,area);
    max.gram=Math.max(max.gram,Math.abs((E+G-2)/2)+Math.hypot((E-G)/2,F));
   }
   if(cap.captureWorldRing)cap.captureWorldRing((s+1)*h,fr,A);if((s+1)%Math.max(1,Math.floor(steps/18))===0||s+1===steps)rings.push(fr.map(row=>row.slice()));
  }
 }
 return {max,rim:fr,rings};
}
if(typeof module!=='undefined')module.exports={positiveMetric,makeSpin,rayWorld};
