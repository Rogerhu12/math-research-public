#!/usr/bin/env node
/* Floating diagnostic, December 6. MODE=2, phi=2*theta.
 * sharp reproduces the original radial mesh with discontinuous k. smooth uses a
 * fixed C1 u(tau) between the exact donor and the northern cap. Pole conditions
 * are imposed on the truncated domain. No true nonlinear root is certified.
 * node this-file.mjs sharp 16   or   node this-file.mjs smooth 16
 */
const MODE=2, smooth=process.argv[2]==='smooth', targetN=+(process.argv[3]||12);
/* Floating block-tridiagonal collocation of both complete Codazzi rows.
 * Physical inputs contain uniformly spaced Q and P over one material quarter.
 * Analysis and exact cap existence are in R466 and R470.
 */
const vec = n => new Float64Array(n);
const mx = (r,c) => Array.from({length:r},()=>vec(c));
const norm = y => y.reduce((v,x)=>Math.max(v,Math.abs(x)),0);
function spline(t,val,x) {
  const n=t.length, y=vec(n),work=vec(n);
  for(let i=1;i<n-1;i++){
    const w=(t[i]-t[i-1])/(t[i+1]-t[i-1]), p=w*y[i-1]+2;
    y[i]=(w-1)/p;
    const g=(val[i+1]-val[i])/(t[i+1]-t[i])-(val[i]-val[i-1])/(t[i]-t[i-1]);
    work[i]=(6*g/(t[i+1]-t[i-1])-w*work[i-1])/p;
  }
  for(let i=n-2;i>=0;i--)y[i]=y[i]*y[i+1]+work[i];
  let i=0;while(i<n-2&&t[i+1]<x)i++;
  const dt=t[i+1]-t[i],a=(t[i+1]-x)/dt,b=1-a;
  return a*val[i]+b*val[i+1]+((a*a*a-a)*y[i]+(b*b*b-b)*y[i+1])*dt*dt/6;
}
function metric(d,nc,tail,params) {
  const nodes=Array.from({length:params.length+2},(_,i)=>(1-Math.cos(Math.PI*i/(params.length+1)))/2);
  const vals=[0,...params,0], k=[],u=[],wt=[],un=[d.u0];
  const U=.626, alpha=1.176248,beta=-.568124;
  for(let i=0;i<nc;i++){
    const x=(i+.5)/nc, logk=Math.max(-7,Math.min(7,spline(nodes,vals,x)));
    k.push((.025*(1-x)+.04*x+5*Math.sin(Math.PI*x)**12)*Math.exp(logk));
  }
  const dt=(d.u0+U)/k.reduce((a,b)=>a+b,0);let w=d.w0;
  for(let i=0;i<nc;i++){un.push(un[i]-dt*k[i]);u.push((un[i]+un[i+1])/2);wt.push(w*Math.exp(dt*u[i]/2));w*=Math.exp(dt*u[i]);}
  const speed=x=>-x*Math.sqrt(1-alpha*x*x-beta*x**4), m=nc+Math.round(tail);
  let x=1;
  for(let i=nc;i<m;i++){
    const a=speed(x),b=speed(x+dt*a/2),c=speed(x+dt*b/2),d=speed(x+dt*c);
    const y=x+dt*(a+2*b+2*c+d)/6,uu=speed(y)/y;
    k.push((un[i]-uu)/dt);un.push(uu);u.push((un[i]+uu)/2);wt.push(w*(x+y)/2);x=y;
  }
  return {k,u,wt,un,dt,x,m,nc};
}

function refCore(x,y){let [p,v,H,E]=y,r=Math.exp(x),t=r*r,a=r*H,F=r**3*p,k=4+v,d=3+v,W=k/E-16,G=W*W*(1-16*F*F)-16*a*a/E*(16-1/E);
 const gamma=16*d*d*((H/E)**2-t*t*p*p*W*W)/G,V=-16*d*(d+t*gamma)/W-k*(k-1),D=16*d*d*(1/E-256*F*F)/G-1;
 return [p*v,V,H*D,2*t*E*gamma];}

function radialK(d,o,controls,np=480,lend=7){
 const zcore=[d.f,d.b/d.f-4,d.a,d.E],logmin=-3.8,arr=[{e:d.E,k1:refCore(0,zcore)[3]}];let y=zcore;
 const rk=(f,t,y,h)=>{const a=f(t,y),b=f(t+h/2,y.map((v,i)=>v+h*a[i]/2)),c=f(t+h/2,y.map((v,i)=>v+h*b[i]/2)),z=f(t+h,y.map((v,i)=>v+h*c[i]));return y.map((v,i)=>v+h*(a[i]+2*b[i]+2*c[i]+z[i])/6)};
 for(let j=1;j<=np;j++){let h=logmin/np; y=rk(refCore,(j-1)*h,y,h);arr.push({e:y[3],k1:refCore(j*h,y)[3]});}
 let lo=[];for(let j=np;j>0;j--){let e=(arr[j].e+arr[j-1].e)/2,re=(arr[j].k1+arr[j-1].k1)/2,u=1/Math.sqrt(e),k=re/(2*e**2);lo.push({u,k,dt:(-logmin/np)/u,w:Math.exp(logmin*(j-.5)/np)*o.scale});}
 let Z=1/(1-1/d.E);for(let i=0;i<o.ks.length;i++){const a=o.radii[i],b=o.radii[i+1],kap=o.ks[i],inc=kap**2*Z**2,dt=Math.log(b/a)/8;
 for(let j=0;j<8;j++){let r=a*Math.exp(dt*(j+.5)),zz=Z+inc*(1-(a/r)**2),u=Math.sqrt(1-1/zz),k=-inc*(a/r)**2/zz**2;lo.push({u,k,dt:dt/u,w:r*o.scale});}Z+=inc*(1-(a/b)**2);}
 const r=metric({w0:o.radii.at(-1)*o.scale,u0:Math.sqrt(1-1/Z)},np,lend,controls),up=r.k.map((k,i)=>({u:r.u[i],k,w:r.wt[i],dt:r.dt}));return [lo,up];}
function tangent(rows,m,dir,ab){let [a,b]=ab;for(let i=0;i<rows.length;i++){const {k,u,dt}=rows[dir>0?i:rows.length-1-i],c=k/(1-u*u),s=dir*dt,ax=-u*c,ay=m,bx=m*c,by=-u,er=(ax-by)/2,delta=er**2+ay*bx,h=Math.sqrt(Math.abs(delta))*s,t=delta>0?Math.sinh(h)/Math.sqrt(delta):delta<0?Math.sin(h)/Math.sqrt(-delta):s,z=delta>0?Math.cosh(h):Math.cos(h);let aa=(z+t*er)*a+t*ay*b,bb=t*bx*a+(z-t*er)*b,norm=Math.hypot(aa,bb);a=aa/norm;b=bb/norm;}return [a,b];}
function phase(m,lu){const l=tangent(lu[0],m,1,[1,1]),r=tangent(lu[1],m,-1,[1,-1]);return {m,l,r,det:l[0]*r[1]-l[1]*r[0],angle:Math.atan2(l[0]*r[1]-l[1]*r[0],l[0]*r[0]+l[1]*r[1])};}

function elim(B,Y) {
  const n=B.length,c=Y[0].length;
  for(let i=0;i<n;i++){
    let p=i;
    for(let k=i+1;k<n;k++)if(Math.abs(B[k][i])>Math.abs(B[p][i]))p=k;
    if(Math.abs(B[p][i])<1e-14)throw Error("block rank loss");
    if(i!==p){[B[i],B[p]]=[B[p],B[i]];[Y[i],Y[p]]=[Y[p],Y[i]];}
    const bi=B[i],yi=Y[i];
    for(let k=i+1;k<n;k++){
      const bk=B[k],yk=Y[k],z=bk[i]/bi[i];if(z===0)continue;
      for(let l=i+1;l<n;l++)bk[l]-=z*bi[l];
      for(let l=0;l<c;l++)yk[l]-=z*yi[l];
    }
  }
  for(let i=n-1;i>=0;i--){
    const bi=B[i],yi=Y[i];
    for(let k=i+1;k<n;k++){
      const z=bi[k];if(z===0)continue;
      for(let l=0;l<c;l++)yi[l]-=z*Y[k][l];
    }
    for(let l=0;l<c;l++)yi[l]/=bi[i];
  }
  return Y;
}


function sharpMesh(g,cfg){
 const {donor,port,controls,nr,nt}=cfg, o={...port,ks:port.ks.map(v=>v*g)},two=radialK(donor,o,controls,nr,nt),seam=two[0].length;
 return {R:two.flat(),seam};}
function basis(n,m=5*n+14){let C=[],T=[];for(let j=0;j<m;j++){let a=(j+.5)*Math.PI/m;C.push(Array.from({length:n},(_,j)=>Math.cos((j+1)*a)));T.push(Array.from({length:n},(_,j)=>Math.sin((j+1)*a)));}return {C,T,m,n,ds:Math.PI/(MODE*m)};}
function spin(m,ds,u,rho,eps,A,B,shift){
 let x=0,y=1,z=0;for(let j=0;j<m;j++){let l=-rho*(1+eps*(A[j]+shift)),v=rho*eps*B[j],w=-u,t2=l*l+v*v+w*w,t=Math.sqrt(t2),a=ds*t,s=Math.sin(a)/t,c=Math.cos(a),d=ds*ds*(.5-a*a/24+a**4/720)*(l*x+v*y+w*z),xx=c*x+s*(v*z-w*y)+l*d,yy=c*y+s*(w*x-l*z)+v*d;z=c*z+s*(l*y-v*x)+w*d;x=xx;y=yy;}
 return y-Math.cos(Math.PI/MODE);}
function fields(mat,row,z,eps,jac=false){
 const {C,T,m,n,ds}=mat,{u,k}=row,rho=Math.sqrt(1-u*u),c=k/(rho*rho);let A=vec(m),B=vec(m);for(let i=0;i<m;i++)for(let j=0;j<n;j++){A[i]+=C[i][j]*z[j];B[i]+=T[i][j]*z[n+j];}
 let a0=0,der=0;const doSpin=(x)=>spin(m,ds,u,rho,eps,A,B,x);
 if(eps){der=-eps*rho*rho*Math.PI/MODE*Math.sin(Math.PI/MODE);for(let jj=0;jj<5;jj++){const f=doSpin(a0),d=.0006;if(Math.abs(f)<3e-15)break;der=(doSpin(a0+d)-doSpin(a0-d))/(2*d);a0-=f/der;if(!Number.isFinite(a0)||Math.abs(eps*a0)>2)throw Error('ring period');}
 const d=.0005;der=(doSpin(a0+d)-doSpin(a0-d))/(2*d);}
 let da0=vec(2*n);if(jac&&eps)for(let j=0;j<2*n;j++){let d=.00004,ar=j<n?A:B,b=j<n?C:T;for(let i=0;i<m;i++)ar[i]+=d*b[i][j%n];let p=doSpin(a0);for(let i=0;i<m;i++)ar[i]-=2*d*b[i][j%n];let f=doSpin(a0);for(let i=0;i<m;i++)ar[i]+=d*b[i][j%n];da0[j]=-(p-f)/(2*d*der);}
 let out=vec(2*n),J=jac?mx(2*n,2*n):null,peak=0,minQ=3;for(let j=0;j<n;j++){let mm=MODE*(j+1);out[j]=mm*z[n+j];out[n+j]=-u*(1+c)*z[n+j];if(jac){J[j][n+j]=mm;J[n+j][n+j]=-u*(1+c);}}
 for(let i=0;i<m;i++){
 let a=A[i]+a0,b=B[i],den=1+eps*a,V=(eps*b*b-c*a)/den,L=V-c*a;
 if(den<.002)throw Error('relative Q crossed');let qc=rho*den,p=rho*eps*b,sc=(p*p+k)/qc,sv=(Math.abs(sc+qc)+Math.hypot(sc-qc,2*p))/(2*row.w);peak=Math.max(peak,sv);minQ=Math.min(minQ,den);
 const Va=(-c-eps*eps*b*b)/den**2,Vb=2*eps*b/den;
 for(let j=0;j<n;j++){let w=2*C[i][j]/m,mm=-MODE*(j+1);out[j]+=u*w*L;out[n+j]+=mm*w*V;
 if(jac)for(let l=0;l<2*n;l++){let aa=da0[l]+(l<n?C[i][l]:0),bb=l<n?0:T[i][l-n],v=Va*aa+Vb*bb;J[j][l]+=u*w*(v-c*aa);J[n+j][l]+=mm*w*v;}}}
 return {out,J,peak,minQ,a0};}
function seed(cfg){
 let gg=(g)=>{let {R,seam}=mesh(g,cfg);return phase(MODE,[R.slice(0,seam),R.slice(seam)]).angle;};let [lo,hi]=cfg.br||[1.75,2.05];for(let j=0;j<35;j++){let g=(lo+hi)/2;if(gg(g)>0)hi=g;else lo=g;}let gamma=(lo+hi)/2,{R,seam}=mesh(gamma,cfg),Z=R.map(()=>vec(2*cfg.n));Z.push(vec(2*cfg.n));
 function prop(row,dir,ab){let c=row.k/(1-row.u**2),u=row.u,h=dir*row.dt,s=MODE,ax=-2*u*c,by=-u*(1+c),er=(ax-by)/2,me=(ax+by)/2,de=er*er+s*s*c,dd=Math.sqrt(Math.abs(de)),t=dd*h,f=dd>0?(de>0?Math.sinh(t):Math.sin(t))/dd:h,d=de>0?Math.cosh(t):Math.cos(t),ex=Math.exp(h*me);return [ex*((d+f*er)*ab[0]+f*s*ab[1]),ex*(f*s*c*ab[0]+(d-f*er)*ab[1])];}
 function set(j,z){Z[j][0]=z[0];Z[j][cfg.n]=z[1]};function get(j){return [Z[j][0],Z[j][cfg.n]];}
 set(0,[1,1]);for(let i=0;i<seam;i++)set(i+1,prop(R[i],1,get(i)));let f=1/Z[seam][0];for(let i=0;i<=seam;i++)set(i,get(i).map(x=>f*x));
 set(R.length,[1,-1]);for(let i=R.length-1;i>=seam;i--)set(i,prop(R[i],-1,get(i+1)));f=1/Z[seam][0];for(let i=seam;i<=R.length;i++)set(i,get(i).map(x=>f*x));
 return {Z:Z.map(x=>Array.from(x)),gamma};}


function rowCalc(mat,R,Z,i,eps,jac){let row=R[i],mid=Float64Array.from(Z[i],(v,j)=>(v+Z[i+1][j])/2),f=fields(mat,row,mid,eps,jac),res=Float64Array.from(f.out,(v,j)=>Z[i+1][j]-Z[i][j]-row.dt*v);return {...f,mid,res};}
function obs(cfg,Z,g,eps){const {R,seam}=mesh(g,cfg),mat=basis(cfg.n,cfg.ma);let er=0,sh=0,mr=1,ms=0;for(let i=0;i<R.length;i++){const v=rowCalc(mat,R,Z,i,eps,false);er=Math.max(er,norm(v.res));sh=Math.max(sh,v.peak);mr=Math.min(mr,v.minQ);ms=Math.max(ms,Math.abs(v.a0));}let n=cfg.n,m=R.length;for(let j=0;j<n;j++)er=Math.max(er,Math.abs(Z[0][j]-Z[0][n+j]),Math.abs(Z[m][j]+Z[m][n+j]));return {er:Math.max(er,Math.abs(Z[seam][0]-1)),sh,mr,ms};}
function correction(cfg,Z,g,eps){
 const n=cfg.n,e=2*n,mat=basis(n,cfg.ma),{R,seam}=mesh(g,cfg),t0=.00002,rm=mesh(g-t0,cfg).R,rp=mesh(g+t0,cfg).R;
 let S=mx(n,n+2),saved=[];for(let j=0;j<n;j++){S[j][j]=1;S[j][n]=Z[0][j]-Z[0][n+j];}
 for(let i=0;i<R.length;i++){const row=R[i],f=rowCalc(mat,R,Z,i,eps,true),fm=fields(mat,rm[i],f.mid,eps).out,fp=fields(mat,rp[i],f.mid,eps).out;const B=mx(e,e),Y=mx(e,n+2);
 for(let k=0;k<e;k++){for(let j=0;j<n;j++){let la=-(k===j?1:0)-row.dt*f.J[k][j]/2,lb=-(k===j+n?1:0)-row.dt*f.J[k][n+j]/2;B[k][j]+=la;for(let p=0;p<n;p++)B[k][p]+=lb*S[j][p];B[k][n+j]=(k===n+j?1:0)-row.dt*f.J[k][n+j]/2;Y[k][j]=-((k===j?1:0)-row.dt*f.J[k][j]/2);Y[k][n]-=lb*S[j][n];Y[k][n+1]-=lb*S[j][n+1];}Y[k][n]-=f.res[k];Y[k][n+1]+=(rp[i].dt*fp[k]-rm[i].dt*fm[k])/(2*t0);}
 const X=elim(B,Y);saved.push({A:X.slice(0,n),S});S=X.slice(n);}
 const X=mx(n,n),Y=mx(n,2),m=R.length;for(let j=0;j<n;j++){for(let p=0;p<n;p++)X[j][p]=S[j][p]+(j===p?1:0);Y[j][0]=-Z[m][j]-Z[m][n+j]-S[j][n];Y[j][1]=-S[j][n+1];}
 let E=elim(X,Y),zz=Array(m+1),dd=Array(m+1);for(let i=m;i>=0;i--){let b=i===m?S:saved[i].S;let va=vec(e),vt=vec(e);for(let j=0;j<n;j++){va[j]=E[j][0];vt[j]=E[j][1];va[n+j]=b[j][n];vt[n+j]=b[j][n+1];for(let p=0;p<n;p++){va[n+j]+=b[j][p]*E[p][0];vt[n+j]+=b[j][p]*E[p][1];}}
 zz[i]=va;dd[i]=vt;if(i){let C=saved[i-1].A,F=mx(n,2);for(let j=0;j<n;j++){F[j][0]=C[j][n];F[j][1]=C[j][n+1];for(let p=0;p<n;p++){F[j][0]+=C[j][p]*E[p][0];F[j][1]+=C[j][p]*E[p][1];}}E=F;}}
 let dg=(1-Z[seam][0]-zz[seam][0])/dd[seam][0];return {dg,dZ:zz.map((v,i)=>Float64Array.from(v,(x,j)=>x+dg*dd[i][j]))};}
function newton(cfg,previous,eps,itmax=12){let Z=previous.Z,g=previous.gamma,H=[];let r=obs(cfg,Z,g,eps);for(let t=0;t<itmax&&r.er>2e-9;t++){let d=correction(cfg,Z,g,eps),ok=false;for(let step=1;step>=.0002;step/=2){let z=Z.map((a,i)=>a.map((v,j)=>v+step*d.dZ[i][j])),gg=g+step*d.dg;try{let nr=obs(cfg,z,gg,eps);if(nr.er<r.er){Z=z;g=gg;r=nr;H.push([r.er,gg,step]);ok=true;break;}}catch{}}if(!ok)break;}return {Z:Z.map(a=>Array.from(a)),gamma:g,eps,r,H};}


function smoothMesh(g,cfg){
 const donor=cfg.donor,upt=cfg.controls,o=cfg.port,dk=o.ks.map(k=>g*k),nr=cfg.nr,ht=cfg.nt,LM=cfg.lm||-4.8,nc=cfg.knots||72,sub=cfg.sub||3,neg=cfg.negknots||6,ntail=cfg.tailCells||200,LEN=cfg.tailLength||6.4;
 const dfield=(x,y)=>refCore(x,y),rk=(f,x,y,h)=>{const a=f(x,y),b=f(x+h/2,y.map((v,j)=>v+h*a[j]/2)),c=f(x+h/2,y.map((v,j)=>v+h*b[j]/2)),e=f(x+h,y.map((v,j)=>v+h*c[j]));return y.map((v,j)=>v+h*(a[j]+2*b[j]+2*c[j]+e[j])/6);};
 const evolve=(x,v,h)=>{let n=Math.ceil(Math.abs(h)/.002),r=v;for(let j=0;j<n;j++)r=rk(refCore,x+h*j/n,r,h/n);return r;};
 let y=[donor.f,donor.b/donor.f-4,donor.a,donor.E],L=[],du0=-refCore(0,y)[3]/(2*y[3]**2),us=1/Math.sqrt(donor.E);for(let j=0;j<nr;j++){let h=LM/nr,x=j*h;let yp=evolve(x,y,h/2),E=yp[3],rx=refCore(x+h/2,yp)[3],u=1/Math.sqrt(E);L.push({k:rx/(2*E*E),u,w:Math.exp(x+h/2)*o.scale,dt:-h/u});y=evolve(x+h/2,yp,h/2);}
 let R=L.reverse(),w=o.scale,points=[{u:us,der:du0,T:0}],Z=1/(1-us**2);const quad=(f,lo,hi)=>{const X=[.18343464249565,.52553240991633,.79666647741363,.96028985649754],W=[.36268378337836,.31370664587789,.22238103445337,.10122853629038];let s=0,ll=(hi-lo)/2,cc=(hi+lo)/2;for(let j=0;j<4;j++)s+=W[j]*(f(cc+ll*X[j])+f(cc-ll*X[j]));return ll*s;};
 for(let j=0;j<dk.length;j++){let w0=o.radii[j],w1=o.radii[j+1],h=Math.log(w1/w0)/neg,inc=(Z*dk[j])**2;let u=x=>Math.sqrt(1-1/(Z+inc*(1-Math.exp(-2*x)))),k=x=>-inc*Math.exp(-2*x)/(Z+inc*(1-Math.exp(-2*x)))**2;
 for(let l=1;l<=neg;l++){const x=l*h;points.push({u:u(x),T:points.at(-1).T+quad(x=>1/u(x),x-h,x),der:-k(x)});}Z+=inc*(1-(w0/w1)**2);
 if(j<dk.length-1)points.at(-1).der=(points.at(-1).der+dk[j+1]**2)/2;else points.at(-1).der=0;}
 const seamK=points.length-1,uu=points.at(-1).u,U=.626,alpha=1.176248,beta=-.568124,extra=upt.length+1,nodes=Array.from({length:extra+1},(_,i)=>(1-Math.cos(Math.PI*i/extra))/2),vals=[0,...upt,0],upperK=x=>(.025*(1-x)+.04*x+5*Math.sin(Math.PI*x)**12)*Math.exp(spline(nodes,vals,x));
 let cost=Array.from({length:nc},(_,j)=>quad(upperK,j/nc,(j+1)/nc)),T=(uu+U)/cost.reduce((a,b)=>a+b,0),u=uu;
 for(let j=1;j<=nc;j++){u-=T*cost[j-1];points.push({u:j===nc?-U:u,T:points.at(-1).T+T/nc,der:-upperK(j/nc)});}
 for(let i=0;i<points.length-1;i++){const A=points[i],B=points[i+1],H=B.T-A.T,a=A.u,p=A.der*H,c=3*(B.u-a)-2*p-B.der*H,d=-2*(B.u-a)+p+B.der*H,f=x=>a+p*x+c*x*x+d*x**3,primitive=x=>H*x*(a+x*(p/2+x*(c/3+x*d/4)));for(let j=0;j<sub;j++){let t=(j+.5)/sub;R.push({u:f(t),k:-(p+2*c*t+3*d*t*t)/H,w:w*Math.exp(primitive(t)),dt:H/sub});}w*=Math.exp(primitive(1));}
 let s=x=>-x*Math.sqrt(1-alpha*x*x-beta*x**4),xx=1;for(let j=0;j<ntail;j++){let h=LEN/ntail,half=rk((t,y)=>[s(y[0])],0,[xx],h/2)[0],nu=s(half)/half,k=alpha*half**2+2*beta*half**4;R.push({u:nu,k,w:w*half,dt:h});xx=rk((t,y)=>[s(y[0])],0,[xx],h)[0];}
 return {R,seam:nr+seamK*sub,group:[nr,seamK*sub,nc*sub,ntail],upperT:T};}

function mesh(g,cfg){return smooth?smoothMesh(g,cfg):sharpMesh(g,cfg);}
function realHalfGap(cap,extension,centres) {
 const fold=z=>{const r=Math.hypot(z[0],z[1]),t=Math.acos(Math.max(-1,Math.min(1,Math.cos(MODE*Math.atan2(z[1],z[0])))))/MODE;return [r*Math.cos(t),r*Math.sin(t),z[2],z[3]]},rot=p=>fold([p[0]*Math.cos(Math.PI/MODE)-p[1]*Math.sin(Math.PI/MODE),p[0]*Math.sin(Math.PI/MODE)+p[1]*Math.cos(Math.PI/MODE),p[2],p[3]]);
 const H=cap.concat(extension).map(fold),vis=H.map(rot);
 function tree(pts,dim=0){if(pts.length<=8)return {v:pts};pts.sort((x,y)=>x[dim]-y[dim]);let k=pts.length>>1;return {m:pts[k],d:dim,a:tree(pts.slice(0,k),(dim+1)%3),b:tree(pts.slice(k+1),(dim+1)%3)}}
 function nearest(t,z,win=Infinity){const v=t.v;if(v){for(const y of v){let d=(z[0]-y[0])**2+(z[1]-y[1])**2+(z[2]-y[2])**2;if(d<win)win=d;}return win}const d=z[t.d]-t.m[t.d];win=Math.min(win,(z[0]-t.m[0])**2+(z[1]-t.m[1])**2+(z[2]-t.m[2])**2);const l=d<0?t.a:t.b,r=d<0?t.b:t.a;win=nearest(l,z,win);if(d*d<win)win=nearest(r,z,win);return win}
 const lo=tree(H.slice()),ri=tree(vis.slice()),ret=[];for(const h of centres){let best=-1,bnew=-1,win=null,wnew=null,rad=0;for(let i=0;i<H.length;i++){let z=vis[i],v=nearest(lo,z);if(h!==null)v=nearest(ri,[z[0],z[1],2*h-z[2]],v);if(v>best){best=v;win=z;}if(i>=cap.length&&v>bnew){bnew=v;wnew=z;}if(h!==null)rad=Math.max(rad,Math.hypot(H[i][0],H[i][1],H[i][2]-h));}ret.push({h,gap:Math.sqrt(best),newGap:Math.sqrt(bnew),w:win,wn:wnew,D:h===null?null:2*rad});}return ret;
}

function fullImage(cfg,z,angles=64){let {R,seam}=mesh(z.gamma,cfg),eps=z.eps,n=cfg.n,mat=basis(n,cfg.ma),th=Array.from({length:angles+1},(_,j)=>Math.PI*j/(MODE*angles)),U0=Math.sqrt(1/cfg.donor.E);
 let w0=R[0].w*Math.exp(-R[0].dt*R[0].u/2),rho0=Math.sqrt(1-R[0].u**2)*Math.exp(-R[0].dt*R[0].u/2),u0=Math.sqrt(1-rho0*rho0);
 let F=th.map(t=>{let c=Math.cos(t),s=Math.sin(t),D=MODE===2?eps*z.Z[0][0]:0,M=Math.hypot(1,D),a=rho0*(M-D*Math.cos(2*t)),b=rho0*D*Math.sin(2*t),u=Math.sqrt(1-a*a),en=b*a/u,vv=Math.sqrt(1-b*b-en*en);let U=[u*c,u*s,a],V=[-vv*s-en*c,vv*c-en*s,b],N=[U[1]*b-a*V[1],a*V[0]-U[0]*b,U[0]*V[1]-U[1]*V[0]];return [w0*c,w0*s,w0*a/2,...U,...V,...N]});let cloud=[],rings=[],negH=[Infinity,-Infinity],checks=[],frames=[],maxMis=0;
 let heading=0,peak=0;const record=(w,idx)=>{rings.push(F.map(v=>v.slice(0,3)));frames.push(F.map(v=>v.slice()));for(let j=0;j<F.length;j++)cloud.push([...F[j].slice(0,3),idx]);let sy=Math.max(Math.abs(F[0][1]),Math.abs(F[angles][0]*Math.sin(Math.PI/MODE)-F[angles][1]*Math.cos(Math.PI/MODE)));maxMis=Math.max(maxMis,sy);};
 record(w0,0);
 for(let i=0;i<R.length;i++){const r=R[i],h=r.dt,mid=z.Z[i].map((v,j)=>(v+z.Z[i+1][j])/2),rho=Math.sqrt(1-r.u*r.u),f=fields(mat,r,mid,eps);peak=Math.max(peak,f.peak);
 for(let j=0;j<=angles;j++){let a=f.a0,b=0;for(let k=0;k<n;k++){a+=mid[k]*Math.cos(MODE*(k+1)*th[j]);b+=mid[n+k]*Math.sin(MODE*(k+1)*th[j]);}
 let Q=rho*(1+eps*a),P=rho*eps*b,S=(r.k+P*P)/Q,g=Math.hypot(S,P),ca=S/g,cb=P/g,st=Math.sin(g*h),ct=Math.cos(g*h),d=1-ct,T=[],v=F[j];for(let k=0;k<3;k++){let u=v[3+k],b=v[6+k],N=v[9+k],t=ca*u+cb*b;v[k]+=r.w*(h*u+ca*((st/g-h)*t+d/g*N));let dd=-d*t+st*N;v[3+k]+=ca*dd;v[6+k]+=cb*dd;v[9+k]=ct*N-st*t;}}
 record(r.w*Math.exp(r.dt*r.u/2),i+1);}
 let npoint=F[0],nHeight=F.reduce((s,v)=>s+v[2],0)/F.length+R.at(-1).w*Math.sqrt(1-R.at(-1).u**2)/2,zmax=-Infinity,zmin=Infinity;for(let v of cloud){zmin=Math.min(zmin,v[2]);zmax=Math.max(zmax,v[2]);}let h=(zmax+zmin)/2;const radius=hh=>cloud.reduce((s,v)=>Math.max(s,Math.hypot(v[0],v[1],v[2]-hh)),0);
 let l=zmin,u=zmax;for(let j=0;j<32;j++){let a=(2*l+u)/3,b=(l+2*u)/3;if(radius(a)<radius(b))u=b;else l=a;}h=(l+u)/2;let g=realHalfGap([],cloud,[null])[0];let minSupp=Infinity,angMis=0,maxAt=[],selected=[];
 for(let i=0;i<frames.length;i++){let row=frames[i],w=i===0?w0:R[i-1].w*Math.exp(R[i-1].dt*R[i-1].u/2);for(let j=0;j<=angles;j++){let a=row[j];minSupp=Math.min(minSupp,-(a[9]*a[0]+a[10]*a[1]+a[11]*(a[2]-h)));if(j>0&&j<angles){let dx=row[j+1].slice(0,3).map((v,k)=>(v-row[j-1][k])*(MODE*angles/(2*Math.PI)));let d=Math.hypot(...dx.map((v,k)=>v-w*a[6+k]));if(d>angMis){angMis=d;maxAt=[i,j,w,a[2]];}if(j===angles>>1&&(i%20===0||i===frames.length-1))selected.push([i,d,w]);}}}
 return {maxAt,selected,eps,n:cfg.n,angles,peak,angMis,minSupp,gap:g.gap,witness:g.w,D:2*radius(h),height:nHeight,h,ratio:g.gap/(2*radius(h)),axisLeak:maxMis,north:F.filter((_,i)=>i===0||i===angles).map(v=>v.slice(0,3)),rim:rings[seam].filter((_,i)=>i===0||i===angles)};}


function remainder(cfg,z,na=128){
 const n=cfg.n,eps=z.eps,G=mesh(z.gamma,cfg),R=G.R,N=R.length,ma=basis(n,cfg.ma),mb=basis(n,na),M=mb.m;let node=[],nodes=[],sum=0,mina=0,peak=0,space=0,rqmax=0,rpmax=0,pr=0,kpoint=[],integrated=vec(M),peakShape=0,gauss=0;
 for(let i=0;i<=N;i++){let u=i===N?R.at(-1).u-R.at(-1).k*R.at(-1).dt/2:R[i].u+R[i].k*R[i].dt/2;u=Math.min(1-1e-10,Math.max(-1+1e-10,u));let row={u,k:0,w:1},A=fields(mb,row,z.Z[i],eps);node.push(A.a0);nodes.push(u);}
 for(let i=0;i<N;i++){const row=R[i],{k,u,w,dt}=row,rho=Math.sqrt(1-u*u),c=k/(rho*rho),mid=z.Z[i].map((v,j)=>(v+z.Z[i+1][j])/2),D=mid.map((v,j)=>(z.Z[i+1][j]-z.Z[i][j])/dt),a0=fields(mb,row,mid,eps).a0;let p=0,e=0;
 for(let j=0;j<M;j++){let a=a0,b=0,at=0,bt=0,ad=(node[i+1]-node[i])/dt,bd=0;for(let l=0;l<n;l++){const m=MODE*(l+1),c0=mb.C[j][l],s=mb.T[j][l];a+=mid[l]*c0;b+=mid[n+l]*s;at-=m*s*mid[l];bt+=m*c0*mid[n+l];ad+=D[l]*c0;bd+=D[n+l]*s;}
 let den=1+eps*a,vr=(eps*b*b-c*a)/den,va=(-c-eps*eps*b*b)/den**2,vb=2*eps*b/den,ra=eps*rho*(ad-bt-u*(vr-c*a)),rb=eps*rho*(bd-va*at-vb*bt+u*(1+c)*b),q=rho*den,pp=rho*eps*b,S=(k+pp*pp)/q;
 gauss=Math.max(gauss,Math.abs(S*q-pp*pp-k));peakShape=Math.max(peakShape,(Math.abs(S+q)+Math.hypot(S-q,2*pp))/(2*w));let o=Math.hypot(ra,rb);rqmax=Math.max(rqmax,Math.abs(ra));rpmax=Math.max(rpmax,Math.abs(rb));integrated[j]+=o*dt;if(o>peak){peak=o;kpoint=[i,j,w,ra,rb];}p=Math.max(p,o);}
 sum+=p*dt;space+=dt*w*Math.max(...integrated);}
 return {peak,kpoint,rqmax,rpmax,gauss,peakShape,sum,perRay:Math.max(...integrated),space,poles:[z.Z[0].slice(0,n),z.Z.at(-1).slice(0,n)]};}

function mapProfile(z,gr0,gr1,n0,n1,lm0,lm1,len0,len1){let a=[0],b=[0];for(let x of gr0)a.push(a.at(-1)+x);for(let x of gr1)b.push(b.at(-1)+x);
let Z=[];for(let i=0;i<=b[4];i++){let s=0;while(s<3&&i>b[s+1])s++;let f=(i-b[s])/gr1[s];if(s===0)f=1-(1-f)*lm1/lm0;if(s===3)f*=len1/len0;let t=a[s]+f*gr0[s],x=Math.max(0,Math.min(a[4],t)),j=Math.floor(x),d=x-j,last=z.Z[Math.min(j+1,a[4])],cur=z.Z[j],row=Array(2*n1).fill(0);
for(let m=0;m<Math.min(n1,n0);m++){let fac=t<0?Math.exp(lm0*(-f)*Math.max(0,MODE*(m+1)-2)):t>a[4]?Math.exp((1-f)*len0*Math.max(0,MODE*(m+1)-2)):1;for(let q=0;q<2;q++)row[q*n1+m]=fac*((1-d)*cur[q*n0+m]+d*last[q*n0+m]);}Z.push(row);}return {Z,gamma:z.gamma};}
const cfg={"donor":{"E":3.4,"a":1.5669113906699488,"f":0.01892,"b":0.10406},"port":{"radii":[1,1.2285714285714286,1.4571428571428573,1.685714285714286,1.9142857142857144,2.142857142857143,2.371428571428572,2.6],"ks":[0.12263930686530566,0.18915767302890682,0.29175495345067937,0.45,0.6940756192995785,1.0705354784579857,1.6511835004286601],"scale":1},"controls":[0.45650487542326995,-0.002519846466979925,-0.5258747086526351,-0.3824439292909458,-0.5380273418635019,0.16956987282273955,-0.45740863044354435,-0.5151763807352083,-0.5606161396375867,-0.5070230426942931,-0.5660627087353902,-0.3329078714231831],"n":5,"nr":48,"nt":115,"ma":38,"br":[0.6847650965830883,0.9247650965830883]};
function carry(state,n1,n2){return {gamma:state.gamma,Z:state.Z.map(x=>[...x.slice(0,n1),...Array(n2-n1).fill(0),...x.slice(n1),...Array(n2-n1).fill(0)])};}
let C={...cfg,n:5,ma:38,...(smooth?{nr:88,knots:48,negknots:5,sub:3,tailLength:5.8,tailCells:170}:{} )};
let initial=seed(C),snap;
for(const e of [.12,.25,.39,.52,.62,.69]){initial=newton(C,initial,e,16);if(e===.39)snap=initial;if(initial.r.er>1e-6)throw Error("five-mode continuation stalled");}
let result=initial;
if(targetN>5){C={...C,n:targetN,ma:5*targetN+20};result=carry(snap,5,targetN);for(const e of [.39,.52,.62,.69]){result=newton(C,result,e,18);if(result.r.er>1e-6)break;}}
const image=fullImage(C,result,85),curl=remainder(C,result,166);
console.log(JSON.stringify({smooth,n:C.n,epsilon:result.eps,physicalParameter:result.gamma,retainedResidual:result.r.er,shapeRatioMin:result.r.mr,unprojected:curl,image},null,2));
