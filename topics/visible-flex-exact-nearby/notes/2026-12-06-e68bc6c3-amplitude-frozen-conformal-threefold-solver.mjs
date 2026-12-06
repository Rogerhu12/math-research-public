/* Floating collocation on an explicitly supplied R487 metric.
 * import {createFrozenMetric} from './2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric.mjs';
 * let K=createFocusedPolarComputation({frozenMetric:createFrozenMetric(data,{eta:0})});
 * K.mesh(c.fixedGamma,c) uses the legacy radial layout and returns 847 actual R487 panels.
 * The 17 extra points subdivide the support of R487's southern repair in exact conformal time.
 * K.refit(c,seed,maxIterations) fixes the metric and solves for all nodal fields and epsilon.
 * No angular/radial truncation is asserted to solve the full Euclidean embedding equations.
 */
/* Reproducible floating design and comparison. R478 and R484 give exact cap
 * maps. This file evaluates a truncated floating Volterra response for Newton.
 * Defaults use a four-step angular Magnus clock and sixth-order radial stencil.
 * Set {angularOrder:2, radialOrder:4} for the 34-mode fixed-gamma checkpoint.
 * Each stored polar cutoff and bridge node uses threefold physical material
 * angle and the real disk automorphism with parameter .43.
 */
export function createFocusedPolarComputation(options={}){
const MODE=3,WARP=options.warp??.43;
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
function phiMap(y){if(y>=Math.PI-1e-13)return Math.PI;if(y<=0)return 0;return Math.atan2((1-WARP*WARP)*Math.sin(y),(1+WARP*WARP)*Math.cos(y)+2*WARP);}
function invPhi(x){return Math.atan2((1-WARP*WARP)*Math.sin(x),(1+WARP*WARP)*Math.cos(x)-2*WARP);}
function firstMode(v,n){let H=0;for(let j=1;j<=n;j++)H+=j*(-WARP)**(j-1)*(1-WARP*WARP)*v[j-1];return H;}
function basis(n,m=5*n+14){let C=[],T=[];for(let j=0;j<m;j++){let a=(j+.5)*Math.PI/m;C.push(Array.from({length:n},(_,j)=>Math.cos((j+1)*a)));T.push(Array.from({length:n},(_,j)=>Math.sin((j+1)*a)));}const A=(1+WARP*WARP)/(1-WARP*WARP),B=2*WARP/(1-WARP*WARP),ds=Array.from({length:m},(_,i)=>(phiMap(Math.PI*(i+1)/m)-phiMap(Math.PI*i/m))/MODE),dW=C.map((r,i)=>r.map((v,j)=>{const y=(i+.5)*Math.PI/m,k=j+1;return -2*MODE/m*(A*k*v+B/2*((k-1)*Math.cos((k-1)*y)+(k+1)*Math.cos((k+1)*y)));}));return {C,T,m,n,ds,dW,A,B};}
function spin(m,ds,u,rho,eps,A,B,shift){
 let x=0,y=1,z=0;for(let j=0;j<m;j++){let l=-rho*(1+eps*(A[j]+shift)),v=rho*eps*B[j],w=-u,t2=l*l+v*v+w*w,t=Math.sqrt(t2),a=ds[j]*t,s=Math.sin(a)/t,c=Math.cos(a),d=2*(Math.sin(a/2)/t)**2*(l*x+v*y+w*z),xx=c*x+s*(v*z-w*y)+l*d,yy=c*y+s*(w*x-l*z)+v*d;z=c*z+s*(l*y-v*x)+w*d;x=xx;y=yy;}
 return y-Math.cos(Math.PI/MODE);}
const clockCache=new Map();
function spinFourth(m,ds,u,rho,eps,A,B,shift){if(options.angularOrder===2)return spin(m,ds,u,rho,eps,A,B,shift);
 let cw=clockCache.get(m);if(!cw){cw=Float64Array.from({length:m},(_,i)=>(Math.PI/m)*(1-WARP*WARP)/(MODE*(1+WARP*WARP+2*WARP*Math.cos((i+.5)*Math.PI/m))));clockCache.set(m,cw);}
 const a=vec(m),b=vec(m),c=vec(m);for(let i=0;i<m;i++){a[i]=-rho*(1+eps*(A[i]+shift))*cw[i];b[i]=rho*eps*B[i]*cw[i];c[i]=-u*cw[i];}
 let x=0,y=1,z=0;for(let i=0;i<m;i++){const j=Math.max(0,i-1),k=Math.min(m-1,i+1),l=a[i],v=b[i],w=c[i],bm=i===0?-b[j]:b[j],bp=i===m-1?-b[k]:b[k],ax=a[k]-a[j],by=bp-bm,cz=c[k]-c[j];
 const L=l+(a[k]-2*l+a[j]-v*cz+w*by)/24,V=v+(bp-2*v+bm-w*ax+l*cz)/24,W=w+(c[k]-2*w+c[j]-l*by+v*ax)/24,tt=Math.sqrt(L*L+V*V+W*W),sn=Math.sin(tt)/tt,co=Math.cos(tt),dd=2*(Math.sin(tt/2)/tt)**2*(L*x+V*y+W*z),nx=co*x+sn*(V*z-W*y)+L*dd,ny=co*y+sn*(W*x-L*z)+V*dd;
 z=co*z+sn*(L*y-V*x)+W*dd;x=nx;y=ny;}return y-Math.cos(Math.PI/MODE);
}
function clockGradient(mat,u,rho,eps,A,B,shift){
 const {m,n,ds,C,T}=mat,fourth=options.angularOrder!==2,cw=fourth?clockCache.get(m):ds;const G=Array(m),H=Array(m),X=Array(m),Gx=vec(m),Gy=vec(m);
 const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],minus=(a,b)=>a.map((q,j)=>q-b[j]),ghost=(i,sg)=>[G[i][0],sg*G[i][1],G[i][2]];
 for(let i=0;i<m;i++)G[i]=[-rho*(1+eps*(A[i]+shift))*cw[i],rho*eps*B[i]*cw[i],-u*cw[i]];
 function unpack(i){let l=ghost(Math.max(0,i-1),i?-1+2:-1),r=ghost(Math.min(m-1,i+1),i+1<m?1:-1);return [l,r,minus(r,l)];}
 const rot=(h,a,sg)=>{const w=Math.hypot(...h),s=sg*Math.sin(w)/w,c=Math.cos(w),dot=h[0]*a[0]+h[1]*a[1]+h[2]*a[2],v=2*(Math.sin(w/2)/w)**2*dot,p=cross(h,a);return a.map((x,j)=>c*x+s*p[j]+h[j]*v);};
 let x=[0,1,0];for(let i=0;i<m;i++){let h=G[i];if(fourth){const [l,r,d]=unpack(i),cr=cross(h,d);h=h.map((v,j)=>v+(l[j]+r[j]-2*v-cr[j])/24);}
 H[i]=h;x=rot(h,x,1);X[i]=x;}
 let lambda=[0,1,0];for(let i=m-1;i>=0;i--){const h=H[i],t=Math.hypot(...h),y=cross(X[i],lambda),hy=cross(h,y),hy2=cross(h,hy),a=2*(Math.sin(t/2)/t)**2,b=t<.05?1/6-t*t/120+t**4/5040:(t-Math.sin(t))/t**3,z=y.map((v,j)=>v-a*hy[j]+b*hy2[j]);lambda=rot(h,lambda,-1);
 if(!fourth){Gx[i]+=z[0];Gy[i]+=z[1];continue;}
 const [l,r,d]=unpack(i),zd=cross(z,d),gz=cross(G[i],z),j=Math.max(0,i-1),k=Math.min(m-1,i+1);
 Gx[i]+=(22*z[0]+zd[0])/24;Gy[i]+=(22*z[1]+zd[1])/24;
 Gx[j]+=(z[0]-gz[0])/24;Gy[j]+=(i?1:-1)*(z[1]-gz[1])/24;
 Gx[k]+=(z[0]+gz[0])/24;Gy[k]+=(i+1<m?1:-1)*(z[1]+gz[1])/24;
 }
 let d=vec(2*n),sum=0;for(let i=0;i<m;i++){const x=-rho*eps*cw[i]*Gx[i],y=rho*eps*cw[i]*Gy[i];sum+=x;for(let j=0;j<n;j++){d[j]+=x*C[i][j];d[n+j]+=y*T[i][j];}}return {d:Float64Array.from(d,v=>-v/sum),sum};
}
function spinMeanAD(mat,u,rho,eps,A,B,shift){
 const {m,ds}=mat,hi=options.angularOrder!==2;let cw=hi?clockCache.get(m):ds;if(!cw){cw=Float64Array.from({length:m},(_,i)=>(Math.PI/m)*(1-WARP*WARP)/(MODE*(1+WARP*WARP+2*WARP*Math.cos((i+.5)*Math.PI/m))));clockCache.set(m,cw);}
 let ax=mat._a||(mat._a=vec(m)),by=mat._b||(mat._b=vec(m)),cz=mat._c||(mat._c=vec(m));for(let i=0;i<m;i++){ax[i]=-rho*(1+eps*(A[i]+shift))*cw[i];by[i]=rho*eps*B[i]*cw[i];cz[i]=-u*cw[i];}
 let x=0,y=1,z=0,qx=0,qy=0,qz=0;for(let i=0;i<m;i++){const l=ax[i],p=by[i],k=cz[i];let a=l,b=p,c=k,ad=-rho*eps*cw[i],bd=0,cd=0;
 if(hi){const j=Math.max(0,i-1),h=Math.min(m-1,i+1),bm=i===0?-by[j]:by[j],bp=i===m-1?-by[h]:by[h],dx=ax[h]-ax[j],dy=bp-bm,dz=cz[h]-cz[j],dai=ad,dj=-rho*eps*cw[j],dk=-rho*eps*cw[h];
 a+=(ax[h]-2*l+ax[j]-p*dz+k*dy)/24;b+=(bp-2*p+bm-k*dx+l*dz)/24;c+=(cz[h]-2*k+cz[j]-l*dy+p*dx)/24;
 ad+=(dk-2*dai+dj)/24;bd=(-k*(dk-dj)+dai*dz)/24;cd=(-dai*dy+p*(dk-dj))/24;}
 const n2=a*a+b*b+c*c,v=Math.sqrt(n2),sn=Math.sin(v)/v,co=Math.cos(v),A2=2*(Math.sin(v/2)/v)**2,B2=v<.05?1/6-n2/120+n2*n2/5040:(v-Math.sin(v))/(v*n2),dp=A2*(a*x+b*y+c*z),dq=A2*(a*qx+b*qy+c*qz);
 const nx=co*x+sn*(b*z-c*y)+a*dp,ny=co*y+sn*(c*x-a*z)+b*dp,nz=co*z+sn*(a*y-b*x)+c*dp;
 const kx=b*cd-c*bd,ky=c*ad-a*cd,kz=a*bd-b*ad,jx=ad+A2*kx+B2*(b*kz-c*ky),jy=bd+A2*ky+B2*(c*kx-a*kz),jz=cd+A2*kz+B2*(a*ky-b*kx);
 const tx=co*qx+sn*(b*qz-c*qy)+a*dq+jy*nz-jz*ny,ty=co*qy+sn*(c*qx-a*qz)+b*dq+jz*nx-jx*nz,tz=co*qz+sn*(a*qy-b*qx)+c*dq+jx*ny-jy*nx;
 x=nx;y=ny;z=nz;qx=tx;qy=ty;qz=tz;}
 return [y-Math.cos(Math.PI/MODE),qy];}

function fields(mat,row,z,eps,jac=false){
 const {C,T,m,n,ds}=mat,{u,k}=row,rho=Math.sqrt(1-u*u),c=k/(rho*rho);if(!mat._rows)mat._rows=new WeakMap();let cache=mat._rows.get(z);if(!cache){let a=vec(m),b=vec(m);for(let i=0;i<m;i++)for(let j=0;j<n;j++){a[i]+=C[i][j]*z[j];b[i]+=T[i][j]*z[n+j];}cache={a,b};mat._rows.set(z,cache);}const A=cache.a,B=cache.b;
 let a0=cache.mean??(-A.reduce((v,x,i)=>v+x*ds[i]*MODE/Math.PI,0));if(eps){for(let j=0;j<6;j++){const [f,df]=spinMeanAD(mat,u,rho,eps,A,B,a0);if(Math.abs(f)<3e-15)break;a0-=f/df;if(!Number.isFinite(a0)||Math.abs(eps*a0)>2)throw Error('ring period');}cache.mean=a0;}
 let da0=jac&&eps?clockGradient(mat,u,rho,eps,A,B,a0).d:vec(2*n); 
 let out=vec(2*n),J=jac?mx(2*n,2*n):null,peak=0,minQ=3,va=jac?vec(2*n+2):null,vb=jac?vec(2*n+2):null;
 if(jac&&!mat.XC){mat.XC=[];mat.XS=[];for(let i=0;i<m;i++){const y=(i+.5)*Math.PI/m;mat.XC.push(Float64Array.from({length:2*n+2},(_,j)=>Math.cos(j*y)/m));mat.XS.push(Float64Array.from({length:2*n+2},(_,j)=>Math.sin(j*y)/m));}}
 for(let j=0;j<n;j++){out[n+j]=-u*(1+c)*z[n+j];if(jac)J[n+j][n+j]=-u*(1+c);for(let k=Math.max(0,j-1);k<=Math.min(n-1,j+1);k++){const q=MODE*(k+1)*(k===j?mat.A:mat.B/2);out[j]+=q*z[n+k];if(jac)J[j][n+k]+=q;}}
 for(let i=0;i<m;i++){const a=A[i]+a0,b=B[i],den=1+eps*a,V=(eps*b*b-c*a)/den,L=V-c*a;
 if(den<.002)throw Error('relative Q crossed');const qc=rho*den,p=rho*eps*b,sc=(p*p+k)/qc;peak=Math.max(peak,(Math.abs(sc+qc)+Math.hypot(sc-qc,2*p))/(2*row.w));minQ=Math.min(minQ,den);
 for(let j=0;j<n;j++){out[j]+=u*(2*C[i][j]/m)*L;out[n+j]+=mat.dW[i][j]*V;}
 if(jac){const a1=(-c-eps*eps*b*b)/(den*den),b1=2*eps*b/den,v=mat.XC[i],s=mat.XS[i];for(let j=0;j<2*n+2;j++){va[j]+=a1*v[j];vb[j]+=b1*s[j];}}}
 if(jac){const E=mx(n+2,2*n);for(let j=1;j<=n+1;j++)for(let l=0;l<2*n;l++){let k=l%n+1;E[j][l]=2*va[j]*da0[l]+(l<n?va[Math.abs(j-k)]+va[j+k]:vb[j+k]+Math.sign(k-j)*vb[Math.abs(k-j)]);}
 for(let j=1;j<=n;j++)for(let l=0;l<2*n;l++){J[j-1][l]+=u*(E[j][l]-(j===l+1?c:0));J[n+j-1][l]-=MODE*(mat.A*j*E[j][l]+mat.B*.5*((j-1)*E[j-1][l]+(j+1)*E[j+1][l]));}}
 return {out,J,peak,minQ,a0};}
function seed(cfg){
 let gg=(g)=>{let {R,seam}=mesh(g,cfg);return phase(MODE,[R.slice(0,seam),R.slice(seam)]).angle;};let [lo,hi]=cfg.br||[1.75,2.05];for(let j=0;j<35;j++){let g=(lo+hi)/2;if(gg(g)>0)hi=g;else lo=g;}let gamma=(lo+hi)/2,{R,seam}=mesh(gamma,cfg),Z=R.map(()=>vec(2*cfg.n));Z.push(vec(2*cfg.n));
 function prop(row,dir,ab){let c=row.k/(1-row.u**2),u=row.u,h=dir*row.dt,s=MODE,ax=-2*u*c,by=-u*(1+c),er=(ax-by)/2,me=(ax+by)/2,de=er*er+s*s*c,dd=Math.sqrt(Math.abs(de)),t=dd*h,f=dd>0?(de>0?Math.sinh(t):Math.sin(t))/dd:h,d=de>0?Math.cosh(t):Math.cos(t),ex=Math.exp(h*me);return [ex*((d+f*er)*ab[0]+f*s*ab[1]),ex*(f*s*c*ab[0]+(d-f*er)*ab[1])];}
 function set(j,z){Z[j][0]=z[0];Z[j][cfg.n]=z[1]};function get(j){return [Z[j][0],Z[j][cfg.n]];}
 set(0,[1,1]);for(let i=0;i<seam;i++)set(i+1,prop(R[i],1,get(i)));let f=1/Z[seam][0];for(let i=0;i<=seam;i++)set(i,get(i).map(x=>f*x));
 set(R.length,[1,-1]);for(let i=R.length-1;i>=seam;i--)set(i,prop(R[i],-1,get(i+1)));f=1/Z[seam][0];for(let i=seam;i<=R.length;i++)set(i,get(i).map(x=>f*x));
 return {Z:Z.map(x=>Array.from(x)),gamma};}



function rawRowCalc(mat,R,Z,i,eps,jac){const row=R[i],L=row.at(0),H=row.at(1),left=fields(mat,L,Z[i],eps,jac),right=fields(mat,H,Z[i+1],eps,jac),e=Z[i].length;
const fl=Float64Array.from(left.out,x=>L.dt*x),fr=Float64Array.from(right.out,x=>H.dt*x),mid=Float64Array.from(Z[i],(v,k)=>(v+Z[i+1][k])/2+(fl[k]-fr[k])/8),f=fields(mat,row,mid,eps,jac),res=Float64Array.from(f.out,(v,j)=>Z[i+1][j]-Z[i][j]-(fl[j]+4*row.dt*v+fr[j])/6);
let jl,jr;if(jac){jl=mx(e,e);jr=mx(e,e);for(let k=0;k<e;k++){const l=jl[k],r=jr[k],mu=f.J[k],la=left.J[k],ra=right.J[k];
 for(let j=0;j<e;j++){const v=2*row.dt*mu[j];l[j]=-(L.dt*la[j]+v)/6;r[j]=-(H.dt*ra[j]+v)/6;}l[k]-=1;r[k]+=1;
 for(let p=0;p<e;p++){const lo=-row.dt*L.dt*mu[p]/12,hi=row.dt*H.dt*mu[p]/12,Lp=left.J[p],Rp=right.J[p];for(let j=0;j<e;j++){l[j]+=lo*Lp[j];r[j]+=hi*Rp[j];}}}}
return {...f,mid,res,jl,jr,fl,fr};}

function secondJets(mat,R,Z,i,eps,f){
 const row=R[i],h=1e-5,evalG=(t,v)=>{let r=row.at(t);return Float64Array.from(fields(mat,r,v,eps,false).out,x=>x*r.dt);};
 return [0,1].map(q=>{let z=Z[i+q],v=q?f.fr:f.fl,up=evalG(q+h,z.map((x,j)=>x+h*v[j])),dn=evalG(q-h,z.map((x,j)=>x-h*v[j]));return Float64Array.from(up,(x,j)=>(x-dn[j])/(2*h));});
}
function quinticSample(a,b,fl,fr,ss,t){
 const h=hermiteSample(a,b,fl,fr,t),h0=2*t*(1-t)*(1-2*t),p=t*t*(1-t)*(1-t);
 for(let j=0;j<a.length;j++){const d=b[j]-a[j],left=(ss[0][j]-6*d+4*fl[j]+2*fr[j])/2,right=(ss[1][j]+6*d-2*fl[j]-4*fr[j])/2,v=left+(right-left)*t;h.y[j]+=p*v;h.der[j]+=h0*v+p*(right-left);}
 return h;
}
function rowCalc(mat,R,Z,i,eps,jac){if(options.radialOrder===4)return rawRowCalc(mat,R,Z,i,eps,jac);const v=rawRowCalc(mat,R,Z,i,eps,jac),ss=secondJets(mat,R,Z,i,eps,v),l=(1-1/Math.sqrt(5))/2,h=1-l;
 const fs=[l,h].map(t=>{const q=R[i].at(t),p=quinticSample(Z[i],Z[i+1],v.fl,v.fr,ss,t),d=fields(mat,q,p.y,eps,false).out;return Float64Array.from(d,a=>a*q.dt);});
 v.res=Float64Array.from(v.fl,(a,k)=>Z[i+1][k]-Z[i][k]-(a+v.fr[k]+5*(fs[0][k]+fs[1][k]))/12);v.jets=ss;return v;}

function hermiteSample(a,b,fl,fr,t){let y=Float64Array.from(a,(v,j)=>v+t*(fl[j]+t*(3*(b[j]-v)-2*fl[j]-fr[j]+t*(2*(v-b[j])+fl[j]+fr[j])))),der=Float64Array.from(a,(v,j)=>fl[j]+2*t*(3*(b[j]-v)-2*fl[j]-fr[j])+3*t*t*(2*(v-b[j])+fl[j]+fr[j]));return {y,der};}

function truePolarPort(A,north=false,N=160,T=14,iters=5){
 const jn=A.length,dt=T/N,alpha=.835,beta=-.3975,S=Math.acosh(Math.exp(4)/.998);
 function cap(t){if(!north){const s=S-t,u=Math.tanh(s),q=1/Math.cosh(s);return {u,e:0,T:q*q/.998};}
 const v=5.2-t,X=1/(alpha/2+(1-alpha/2)*Math.cosh(2*v)+.75*Math.sinh(2*v)),h=alpha+beta*X;return {u:Math.sqrt(1-X*h),e:beta*X/h,T:X*Math.sqrt(h)};}
 const tab=Array.from({length:N+1},(_,i)=>cap((i-N)*dt)),Q=mx(N+1,jn),M=mx(N+1,jn),H=vec(N+1),G=mx(N+1,jn+1),m=4*jn+12;
 const C=Array.from({length:m},(_,i)=>Array.from({length:jn},(_,j)=>Math.cos(Math.PI*(i+.5)*(j+1)/m))),V=Array.from({length:m},(_,i)=>Array.from({length:jn},(_,j)=>Math.sin(Math.PI*(i+.5)*(j+1)/m)));
 for(let i=0;i<=N;i++)for(let j=0;j<jn;j++)Q[i][j]=2*A[j]*Math.exp(3*(j+1)*(i-N)*dt)*tab[N].T/tab[i].T;
 const ga=[.0694318442029737,.330009478207572,.669990521792428,.930568155797026],wg=[.173927422568727,.326072577431273,.326072577431273,.173927422568727];
 const integ=Array.from({length:N},(_,i)=>ga.map((x,h)=>{const z=cap((i+x-N)*dt),ix=Math.max(0,Math.min(i-1,N-3)),p=i+x-ix,ww=[];
  for(let q=0;q<=3;q++){let w=1;for(let k=0;k<=3;k++)if(k!==q)w*=(p-k)/(q-k);ww.push(w);}
  return {u:z.u,wt:z.T*wg[h]*dt,ix,ww,forwardN:Array.from({length:jn},(_,j)=>Math.exp(-3*(j+1)*(1-x)*dt)),backN:Array.from({length:jn},(_,j)=>Math.exp(-3*(j+1)*x*dt))};
 }));
 let drift=0;for(let iter=0;iter<iters;iter++){for(let i=0;i<=N;i++){const g=G[i];g.fill(0);let e=tab[i].e;for(let l=0;l<m;l++){let a=H[i],b=0;for(let j=0;j<jn;j++){a+=(Q[i][j]+M[i][j])*C[l][j]/2;b+=(Q[i][j]-M[i][j])*V[l][j]/2;}const y=(b*b+(1+e)*a*a)/(1+a)-e*a;g[0]+=y/m;for(let j=0;j<jn;j++)g[j+1]+=2*y*C[l][j]/m;}}
  const old=M[N].slice();
  for(let i=0;i<N;i++){H[i+1]=H[i]*tab[i].T/tab[i+1].T;for(let j=0;j<jn;j++)M[i+1][j]=M[i][j]*Math.exp(-3*(j+1)*dt)*tab[i].T/tab[i+1].T;
   for(const x of integ[i]){for(let j=0;j<=jn;j++){let g=0;for(let k=0;k<4;k++)g+=x.ww[k]*G[x.ix+k][j];const v=x.wt/tab[i+1].T*g;if(!j)H[i+1]+=x.u*v;else M[i+1][j-1]+=x.forwardN[j-1]*(x.u+3*j)*v;}}}
  for(let j=0;j<jn;j++)Q[N][j]=2*A[j]-M[N][j];for(let i=N-1;i>=0;i--){for(let j=0;j<jn;j++)Q[i][j]=Q[i+1][j]*Math.exp(-3*(j+1)*dt)*tab[i+1].T/tab[i].T;
   for(const x of integ[i])for(let j=1;j<=jn;j++){let g=0;for(let k=0;k<4;k++)g+=x.ww[k]*G[x.ix+k][j];Q[i][j-1]+=x.backN[j-1]*(3*j-x.u)*x.wt/tab[i].T*g;}}
  drift=Math.max(...old.map((v,j)=>Math.abs(v-M[N][j])));
 }return {mean:H[N],db:Array.from(M[N],v=>-v),drift};
}

function capAdjustment(cfg,row,eps,north){
 const k=12,m=128,n=cfg.n,A=Array(k).fill(0),inv=Array(n).fill(0);
 for(let i=0;i<m;i++){let ph=(i+.5)*Math.PI/m,y=invPhi(ph),s=0;for(let j=0;j<n;j++)s+=eps*row[j]*Math.cos((j+1)*y);for(let j=0;j<k;j++)A[j]+=2/m*s*Math.cos((j+1)*ph);}
 const D=truePolarPort(A,north,140,14,5);for(let i=0;i<m;i++){let y=(i+.5)*Math.PI/m,ph=phiMap(y),s=0;for(let j=0;j<k;j++)s+=D.db[j]*Math.sin((j+1)*ph);for(let j=0;j<n;j++)inv[j]+=2/m*s*Math.sin((j+1)*y)/eps;}
 return {adjust:inv,mean:D.mean,A,db:D.db};
}
function poleHead(row,v,eps,c){if(!c.cap2||MODE!==2)return [0,0,0];const a=v[0],b=v[1]||0,d=eps*a,h=Math.hypot(1,d),den=2+d*d,t=Math.abs(row.u)-1,V=row.k/(1-row.u*row.u)-1-t*d*d-2*h*eps*b;return [a*V/den,(V+a*(-2*t*d*eps-2*eps*eps*b*d/h))/den-2*a*V*d*eps/(den*den),-2*a*h*eps/den];}
function obs(cfg,Z,eps,unused){const g=cfg.fixedGamma;const {R,seam}=mesh(g,cfg),mat=basis(cfg.n,cfg.ma);let er=0,sh=0,mr=1,ms=0;for(let i=0;i<R.length;i++){const v=rowCalc(mat,R,Z,i,eps,false);er=Math.max(er,norm(v.res));sh=Math.max(sh,v.peak);mr=Math.min(mr,v.minQ);ms=Math.max(ms,Math.abs(v.a0));}let sAdj=capAdjustment(cfg,Z[0],eps,false).adjust,nAdj=capAdjustment(cfg,Z.at(-1),eps,true).adjust;let n=cfg.n,m=R.length,south=poleHead(R[0].at(0),Z[0],eps,cfg)[0],north=poleHead(R.at(-1).at(1),Z[m],eps,cfg)[0];for(let j=0;j<n;j++)er=Math.max(er,Math.abs(Z[0][j]-Z[0][n+j]+(j?0:south)+sAdj[j]),Math.abs(Z[m][j]+Z[m][n+j]+(j?0:north)+nAdj[j]));return {er:Math.max(er,Math.abs(firstMode(Z[seam],cfg.n)-1)),sh,mr,ms};}
function correction(cfg,Z,eps,unused){const g=cfg.fixedGamma;
 const n=cfg.n,e=2*n,mat=basis(n,cfg.ma),{R,seam}=mesh(g,cfg),t0=.00002,rm=R,rp=R;
 let S=mx(n,n+2),saved=[];for(let j=0;j<n;j++){S[j][j]=1;S[j][n]=Z[0][j]-Z[0][n+j];}
 const sAdj=capAdjustment(cfg,Z[0],eps,false).adjust,nAdj=capAdjustment(cfg,Z.at(-1),eps,true).adjust;for(let j=0;j<n;j++)S[j][n]+=sAdj[j];const cl=poleHead(R[0].at(0),Z[0],eps,cfg),cr=poleHead(R.at(-1).at(1),Z.at(-1),eps,cfg);S[0][0]+=cl[1];S[0][1]+=cl[2];S[0][n]+=cl[0];
 for(let i=0;i<R.length;i++){const row=R[i],f=rowCalc(mat,R,Z,i,eps,true),fm=rawRowCalc(mat,rm,Z,i,eps-t0,false).res,fp=rawRowCalc(mat,rp,Z,i,eps+t0,false).res;const B=mx(e,e),Y=mx(e,n+2);
 for(let k=0;k<e;k++){for(let j=0;j<n;j++){let la=f.jl[k][j],lb=f.jl[k][n+j];B[k][j]+=la;for(let p=0;p<n;p++)B[k][p]+=lb*S[j][p];B[k][n+j]=f.jr[k][n+j];Y[k][j]=-f.jr[k][j];Y[k][n]-=lb*S[j][n];Y[k][n+1]-=lb*S[j][n+1];}Y[k][n]-=f.res[k];Y[k][n+1]+=(fm[k]-fp[k])/(2*t0);}
 const X=elim(B,Y);saved.push({A:X.slice(0,n),S});S=X.slice(n);}
 const X=mx(n,n),Y=mx(n,2),m=R.length;for(let j=0;j<n;j++){for(let p=0;p<n;p++)X[j][p]=S[j][p]+(j===p?1:0);Y[j][0]=-Z[m][j]-Z[m][n+j]-S[j][n];Y[j][1]=-S[j][n+1];}
 for(let j=0;j<n;j++)Y[j][0]-=nAdj[j];X[0][0]+=cr[1];X[0][1]+=cr[2];Y[0][0]-=cr[0];
 let E=elim(X,Y),zz=Array(m+1),dd=Array(m+1);for(let i=m;i>=0;i--){let b=i===m?S:saved[i].S;let va=vec(e),vt=vec(e);for(let j=0;j<n;j++){va[j]=E[j][0];vt[j]=E[j][1];va[n+j]=b[j][n];vt[n+j]=b[j][n+1];for(let p=0;p<n;p++){va[n+j]+=b[j][p]*E[p][0];vt[n+j]+=b[j][p]*E[p][1];}}
 zz[i]=va;dd[i]=vt;if(i){let C=saved[i-1].A,F=mx(n,2);for(let j=0;j<n;j++){F[j][0]=C[j][n];F[j][1]=C[j][n+1];for(let p=0;p<n;p++){F[j][0]+=C[j][p]*E[p][0];F[j][1]+=C[j][p]*E[p][1];}}E=F;}}
 let dg=(1-firstMode(Z[seam],n)-firstMode(zz[seam],n))/firstMode(dd[seam],n);return {dg,dZ:zz.map((v,i)=>Float64Array.from(v,(x,j)=>x+dg*dd[i][j]))};}
function newton(cfg,previous,eps,itmax=12){let Z=previous.Z,g=previous.gamma,H=[];let r=obs(cfg,Z,g,eps);for(let t=0;t<itmax&&r.er>6e-12;t++){let d=correction(cfg,Z,g,eps),ok=false;for(let step=1;step>=.0002;step/=2){let z=Z.map((a,i)=>a.map((v,j)=>v+step*d.dZ[i][j])),gg=g+step*d.dg;try{let nr=obs(cfg,z,gg,eps);if(nr.er<r.er){Z=z;g=gg;r=nr;H.push([r.er,gg,step]);ok=true;break;}}catch{}}if(!ok)break;}return {Z:Z.map(a=>Array.from(a)),gamma:g,eps,r,H};}


function smoothMesh(g,cfg){
 const donor=cfg.donor,upt=cfg.controls,o=cfg.port,dk=o.ks.map(k=>g*k),nr=cfg.nr,ht=cfg.nt,LM=cfg.lm||-4.8,nc=cfg.knots||72,sub=cfg.sub||3,neg=cfg.negknots||6,ntail=cfg.tailCells||200,LEN=cfg.tailLength||6.4;
 const dfield=(x,y)=>refCore(x,y),rk=(f,x,y,h)=>{const a=f(x,y),b=f(x+h/2,y.map((v,j)=>v+h*a[j]/2)),c=f(x+h/2,y.map((v,j)=>v+h*b[j]/2)),e=f(x+h,y.map((v,j)=>v+h*c[j]));return y.map((v,j)=>v+h*(a[j]+2*b[j]+2*c[j]+e[j])/6);};
 const evolve=(x,v,h)=>{let n=Math.ceil(Math.abs(h)/.002),r=v;for(let j=0;j<n;j++)r=rk(refCore,x+h*j/n,r,h/n);return r;};
 let y=[donor.f,donor.b/donor.f-4,donor.a,donor.E],L=[],du0=cfg.h0?-(cfg.h0**2):-refCore(0,y)[3]/(2*y[3]**2),us=cfg.h0?Math.sqrt(1-cfg.h0**2):1/Math.sqrt(donor.E);if(cfg.h0&&cfg.uniformSphericalTime){const lo=Math.acosh(1/cfg.h0),hi=Math.acosh(Math.exp(-LM)/cfg.h0),dt=(hi-lo)/nr;for(let j=0;j<nr;j++){const at=t=>{const x=lo+(j+1-t)*dt,sw=1/Math.cosh(x);return {u:Math.tanh(x),k:sw*sw,w:o.scale*sw/cfg.h0,dt};};let m=at(.5);m.at=at;L.push(m);}}else if(cfg.h0){for(let j=0;j<nr;j++){const h=-LM/nr,base=-h*(j+1),at=t=>{const w=Math.exp(base+h*t),k=cfg.h0**2*w*w,u=Math.sqrt(1-k);return {u,k,w:o.scale*w,dt:h/u};};let m=at(.5);m.at=at;L.push(m);}}else for(let j=0;j<nr;j++){let h=LM/nr,x=j*h;let yp=evolve(x,y,h/2),E=yp[3],rx=refCore(x+h/2,yp)[3],u=1/Math.sqrt(E);let yn=evolve(x+h/2,yp,h/2),yStart=y.slice();
 const at=(f)=>{let t=x+h*(1-f),yy=f===0?yn:f===1?yStart:f===.5?yp:evolve(x,yStart,h*(1-f)),ee=yy[3],uu=1/Math.sqrt(ee);return {k:refCore(t,yy)[3]/(2*ee*ee),u:uu,w:Math.exp(t)*o.scale,dt:-h/uu};};
 const m=at(.5);m.at=at;L.push(m);y=yn;}
 let R=L.reverse(),w=o.scale,points=[{u:us,der:du0,T:0}],Z=1/(1-us**2);const quad=(f,lo,hi)=>{const X=[.18343464249565,.52553240991633,.79666647741363,.96028985649754],W=[.36268378337836,.31370664587789,.22238103445337,.10122853629038];let s=0,ll=(hi-lo)/2,cc=(hi+lo)/2;for(let j=0;j<4;j++)s+=W[j]*(f(cc+ll*X[j])+f(cc-ll*X[j]));return ll*s;};
 for(let j=0;j<dk.length;j++){let w0=o.radii[j],w1=o.radii[j+1],h=Math.log(w1/w0)/neg,inc=(Z*dk[j])**2;let u=x=>Math.sqrt(1-1/(Z+inc*(1-Math.exp(-2*x)))),k=x=>-inc*Math.exp(-2*x)/(Z+inc*(1-Math.exp(-2*x)))**2;
 for(let l=1;l<=neg;l++){const x=l*h;points.push({u:u(x),T:points.at(-1).T+quad(x=>1/u(x),x-h,x),der:-k(x)});}Z+=inc*(1-(w0/w1)**2);
 if(j<dk.length-1)points.at(-1).der=(points.at(-1).der+dk[j+1]**2)/2;else points.at(-1).der=0;}
 const seamK=points.length-1,uu=points.at(-1).u,U=cfg.upperU||.626,alpha=2*(1-U*U)-.04,beta=.04-(1-U*U),extra=upt.length+1,nodes=Array.from({length:extra+1},(_,i)=>(1-Math.cos(Math.PI*i/extra))/2),vals=[0,...upt,0],upperK=x=>(.025*(1-x)+.04*x+(cfg.upperAmp||5)*Math.sin(Math.PI*x)**(cfg.upperPower||12))*Math.exp(spline(nodes,vals,x));
 let cost=Array.from({length:nc},(_,j)=>quad(upperK,j/nc,(j+1)/nc)),T=(uu+U)/cost.reduce((a,b)=>a+b,0),u=uu;
 for(let j=1;j<=nc;j++){u-=T*cost[j-1];points.push({u:j===nc?-U:u,T:points.at(-1).T+T/nc,der:-upperK(j/nc)});}

 const pieces=points.slice(0,-1).map((A,i)=>{const B=points[i+1],H=B.T-A.T,a=A.u,p=A.der*H,c=3*(B.u-a)-2*p-B.der*H,d=-2*(B.u-a)+p+B.der*H;return t=>{const x=(t-A.T)/H;return [a+x*(p+x*(c+x*d)),(p+x*(2*c+3*x*d))/H];};});
 const last=points.length-1,frac=cfg.round||.19,sn=cfg.roundPanels||1,d=points.map((A,i)=>frac*Math.min(i?A.T-points[i-1].T:Infinity,i<last?points[i+1].T-A.T:Infinity));
 for(let i=1;i<last;i++)if(i!==seamK){const t=points[i].T,probe=d[i],M=Math.max(...[pieces[i-1],pieces[i]].flatMap(f=>[-1,1].map(a=>Math.abs((f(t+a*probe)[1]-f(t)[1])/probe))));d[i]=Math.min(d[i],.055*Math.abs(points[i].der)/Math.max(1e-12,M));}
 const lowY=[donor.f,donor.b/donor.f-4,donor.a,donor.E],extLow=t=>{if(cfg.h0){const u=Math.tanh(Math.atanh(us)-t);return [u,u*u-1];}const fun=(s,Y)=>{const fac=1/Math.sqrt(Y[4]);return [fac,...refCore(Y[0],Y.slice(1)).map(y=>fac*y)];},Y=rk(fun,0,[0,...lowY],t),E=Y[4];return [1/Math.sqrt(E),-refCore(Y[0],Y.slice(1))[3]/(2*E*E)];};
 const extHigh=t=>{const x=rk((a,y)=>[-y[0]*Math.sqrt(1-alpha*y[0]**2-beta*y[0]**4)],0,[1],t-points[last].T)[0];return [-Math.sqrt(1-alpha*x*x-beta*x**4),-alpha*x*x-2*beta*x**4];};
 function blend(t,a,b,L,U){if(t<=a)return L(t);if(t>=b)return U(t);const x=(t-a)/(b-a),h=1/(1+Math.exp(1/x-1/(1-x))),hd=h*(1-h)*(1/x**2+1/(1-x)**2)/(b-a),l=L(t),r=U(t);return [l[0]+h*(r[0]-l[0]),l[1]+h*(r[1]-l[1])+hd*(r[0]-l[0])];}
 const zt=points[seamK].T,zh=d[seamK]*.0001,L2=f=>(f(zt+zh)[1]-f(zt-zh)[1])/(2*zh),leftGerm=cfg.weakGerm&&Math.abs(L2(pieces[seamK-1]))<Math.abs(L2(pieces[seamK]));
 const atRaw=(i,t)=>{const a=points[i].T,b=points[i+1].T;if(i===seamK&&t<a+d[i])return leftGerm?blend(t,a+.2*d[i],a+d[i],pieces[i-1],pieces[i]):pieces[i](t);if(i+1===seamK&&t>b-d[i+1])return leftGerm?pieces[i](t):blend(t,b-d[i+1],b-.2*d[i+1],pieces[i],pieces[i+1]);if(t<a+d[i])return i?blend(t,a-d[i],a+d[i],pieces[i-1],pieces[i]):blend(t,a,a+d[i],extLow,pieces[i]);if(t>b-d[i+1])return i+1<last?blend(t,b-d[i+1],b+d[i+1],pieces[i],pieces[i+1]):blend(t,b-d[i+1],b,pieces[i],extHigh);return pieces[i](t);};
 const range=points.slice(0,-1).map((A,i)=>{const B=points[i+1].T,l=A.T+d[i],r=B-d[i+1],cuts=[A.T]; for(const [x,y,m] of [[A.T,l,cfg.uniformRoundPanels?sn:i===0?6:i===seamK&&leftGerm?(cfg.turnPanels||12):sn],[l,r,sub],[r,B,cfg.uniformRoundPanels?sn:i+1===seamK&&!leftGerm?(cfg.turnPanels||12):i+1===last?5:sn]])for(let j=1;j<=m;j++)cuts.push(x+(y-x)*j/m);return cuts;});
 const smoothQ=(f,a,b)=>quad(f,a,(a+b)/2)+quad(f,(a+b)/2,b);
 const bumpA=points[seamK].T+.27*T,bumpB=points[seamK].T+.73*T,bump=t=>{if(t<=bumpA||t>=bumpB)return [0,0];const x=(t-bumpA)/(bumpB-bumpA),v=Math.exp(4-1/(x*(1-x)));return [v,v*(1-2*x)/((bumpB-bumpA)*x*x*(1-x)**2)];};
 let bias=0,bmass=0;for(let i=0;i<last;i++){const cuts=range[i];for(let h=0;h+1<cuts.length;h++){let l=cuts[h],r=cuts[h+1];bias+=smoothQ(t=>atRaw(i,t)[0]-pieces[i](t)[0],l,r);bmass+=smoothQ(t=>bump(t)[0],l,r);}}
 const adjustment=bias/bmass;
 for(let i=0;i<last;i++){const cuts=range[i];for(let j=0;j+1<cuts.length;j++){const a=cuts[j],b=cuts[j+1],dt=b-a,ww=w,cache=new Map(),uVal=t=>atRaw(i,t)[0]-adjustment*bump(t)[0];
 const at=f=>{if(cache.has(f))return cache.get(f);const t=a+f*dt,B=bump(t),[v,vp]=atRaw(i,t),out={u:v-adjustment*B[0],k:-vp+adjustment*B[1],w:ww*Math.exp(f?smoothQ(uVal,a,t):0),dt};cache.set(f,out);return out;};const m=at(.5);m.at=at;R.push(m);w=at(1).w;}}
 let s=x=>-x*Math.sqrt(1-alpha*x*x-beta*x**4),xx=1;for(let j=0;j<ntail;j++){let h=LEN/ntail,half=rk((t,y)=>[s(y[0])],0,[xx],h/2)[0],nu=s(half)/half,k=alpha*half**2+2*beta*half**4;const x0=xx,x1=rk((t,y)=>[s(y[0])],0,[xx],h)[0],ww=w,at=f=>{let x=f===0?x0:f===1?x1:f===.5?half:rk((t,y)=>[s(y[0])],0,[x0],f*h)[0];return {u:s(x)/x,k:alpha*x*x+2*beta*x**4,w:ww*x,dt:h};};let m=at(.5);m.at=at;R.push(m);xx=x1;}
 const gneg=range.slice(0,seamK).reduce((v,a)=>v+a.length-1,0),gpos=range.slice(seamK).reduce((v,a)=>v+a.length-1,0);return {R,seam:nr+gneg,group:[nr,gneg,gpos,ntail],upperT:T,adjustment,bias};}

function originalMesh(g,cfg){const m=smoothMesh(g,cfg);if(!cfg.radialFocus)return m;let rows=[],counts=[0,0,0,0],bounds=[0];for(const h of m.group)bounds.push(bounds.at(-1)+h);let p=0;for(let i=0;i<m.R.length;i++){while(i>=bounds[p+1])p++;const j=i-bounds[1],mult=j>=-3&&j<27?cfg.radialFocus:j>=27&&j<68?Math.max(1,Math.round(cfg.radialFocus/3)):1,raw=m.R[i];for(let l=0;l<mult;l++){const at=t=>{let item=raw.at((l+t)/mult);return {w:item.w,u:item.u,k:item.k,dt:item.dt/mult};};let r=at(.5);r.at=at;rows.push(r);}counts[p]+=mult;}return {...m,R:rows,group:counts,seam:counts[0]+counts[1]};}
const meshCache=new WeakMap();
function mesh(g,cfg){if(!options.frozenMetric)return originalMesh(g,cfg);if(meshCache.has(cfg))return meshCache.get(cfg);
 const pin=options.frozenMetric,r=pin.wrapMesh(originalMesh(cfg.fixedGamma,cfg)),cuts=Array.from({length:17},(_,i)=>pin.southJoin+.02632+i*.002/16),groups=[],R=[];let j=0,rt=0;
 for(const count of r.group){let len=0;for(let h=0;h<count;h++){const item=r.R[j++],s0=rt;rt+=item.dt;const edges=[s0,...cuts.filter(t=>t>s0+1e-13&&t<rt-1e-13),rt];for(let v=1;v<edges.length;v++){const start=edges[v-1],dt=edges[v]-start,cache=new Map();const at=t=>{if(!cache.has(t))cache.set(t,{...pin.at(start+t*dt),dt});return cache.get(t);};const m=at(.5);R.push({...m,at});len++;}}groups.push(len);}
 const ans={...r,R,group:groups,seam:groups[0]+groups[1]};meshCache.set(cfg,ans);return ans;}
function meanOnly(mat,row,z,eps){
 const {C,T,m,n,ds}=mat,u=row.u,rho=Math.sqrt(1-u*u);let A=vec(m),B=vec(m);for(let i=0;i<m;i++)for(let j=0;j<n;j++){A[i]+=C[i][j]*z[j];B[i]+=T[i][j]*z[n+j];}let a0=-A.reduce((v,x,i)=>v+x*ds[i]*MODE/Math.PI,0),run=q=>spinFourth(m,ds,u,rho,eps,A,B,q);if(eps)for(let j=0;j<5;j++){let f=run(a0);let d=.0005;if(Math.abs(f)<1.0e-14)break;a0-=f/((run(a0+d)-run(a0-d))/(2*d));}return a0;}
function fullDefect4(cfg,z,m=145,radial=5){
 const n=cfg.n,e=z.eps,R=mesh(z.gamma,cfg).R,small=basis(n,cfg.ma),big=basis(n,m),cur=vec(m),pos=vec(m),maxes=[0,0],maxAt=[null,null],stagePeak=vec(radial+1);let entire=0,meanPeak=0,shape=0,retPeak=[0,0],tailPeak=[0,0],intRet=0,intTail=0,clockMean=0,tloc=[null,null];
 for(let i=0;i<R.length;i++){let f=rowCalc(small,R,z.Z,i,e,false),jets=f.jets||secondJets(small,R,z.Z,i,e,f),prLast=null,umax=0,rtmax=0,tlmax=0;for(let l=0;l<=radial;l++){let t=l/radial,r=R[i].at(t),{u,w,k,dt}=r,rho=Math.sqrt(1-u*u),c=k/(rho*rho),h=quinticSample(z.Z[i],z.Z[i+1],f.fl,f.fr,jets,t),Z=h.y,D=Float64Array.from(h.der,v=>v/dt),dd=Math.min(2e-5,Math.max(1e-7,(1-Math.abs(u))/(Math.abs(k)+1e-8)/80)),a0=meanOnly(big,r,Z,e),dh=(meanOnly(big,{u:u-dd*k},Z.map((v,j)=>v+dd*D[j]),e)-meanOnly(big,{u:u+dd*k},Z.map((v,j)=>v-dd*D[j]),e))/(2*dd);
 let sums=0,vv=vec(m),RA=vec(m),RB=vec(m);clockMean=Math.max(clockMean,Math.abs(a0-meanOnly(small,r,Z,e))*e);for(let j=0;j<m;j++){let a=a0,b=0,at=0,bt=0,ad=dh,bd=0;for(let p=0;p<n;p++){let cc=big.C[j][p],ss=big.T[j][p],om=MODE*(p+1)*(big.A+big.B*Math.cos((j+.5)*Math.PI/m));a+=cc*Z[p];b+=ss*Z[n+p];at-=om*ss*Z[p];bt+=om*cc*Z[n+p];ad+=cc*D[p];bd+=ss*D[n+p];}
 let den=1+e*a,v=(e*b*b-c*a)/den,va=(-c-e*e*b*b)/den**2,vb=2*e*b/den,rr=e*rho*(ad-bt-u*(v-c*a)),rp=e*rho*(bd-va*at-vb*bt+u*(1+c)*b),aa=[rr,rp],q=rho*den,mixed=rho*e*b,S=(k+mixed*mixed)/q;shape=Math.max(shape,(Math.abs(S+q)+Math.hypot(S-q,2*mixed))/(2*w));sums+=rr*big.ds[j]*MODE/Math.PI;for(let tt=0;tt<2;tt++)if(Math.abs(aa[tt])>maxes[tt]){maxes[tt]=Math.abs(aa[tt]);maxAt[tt]=[i,t,j,w,aa[tt]];}
 RA[j]=rr;RB[j]=rp;vv[j]=Math.hypot(rr,rp);umax=Math.max(umax,vv[j]);stagePeak[l]=Math.max(stagePeak[l],vv[j]);}
 const ac=vec(n),bc=vec(n),aMean=RA.reduce((h,y)=>h+y,0)/m;for(let j=0;j<m;j++)for(let p=0;p<n;p++){ac[p]+=2/m*RA[j]*big.C[j][p];bc[p]+=2/m*RB[j]*big.T[j][p];}for(let j=0;j<m;j++){let a=aMean,b=0;for(let p=0;p<n;p++){a+=ac[p]*big.C[j][p];b+=bc[p]*big.T[j][p];}let v=[Math.abs(a),Math.abs(b)],tl=[Math.abs(RA[j]-a),Math.abs(RB[j]-b)];for(let h=0;h<2;h++){retPeak[h]=Math.max(retPeak[h],v[h]);if(tl[h]>tailPeak[h]){tailPeak[h]=tl[h];tloc[h]=[i,t,j,w];}}rtmax=Math.max(rtmax,Math.hypot(...v));tlmax=Math.max(tlmax,Math.hypot(...tl));}
 meanPeak=Math.max(meanPeak,Math.abs(sums));if(prLast)for(let j=0;j<m;j++){let hdt=(dt+prLast.dt)/(2*radial);let adv=(vv[j]+prLast.v[j])*hdt/2;pos[j]+=(cur[j]+adv/2)*hdt*(w+prLast.w)/2;cur[j]+=adv;}
 prLast={dt,w,v:vv};}entire+=umax*R[i].dt;intRet+=rtmax*R[i].dt;intTail+=tlmax*R[i].dt;}
 return {retPeak,tailPeak,intRet,intTail,clockMean,tloc,maxes,maxAt,stagePeak:Array.from(stagePeak),meanPeak,shape,integratedMax:Math.max(...cur),spatial:Math.max(...pos),supInt:entire};}
function byTime(z,oldMesh,newMesh,n0,n1){const times=(m)=>{let a=[0];for(const r of m.R)a.push(a.at(-1)+(r.at(0).dt+4*r.at(.5).dt+r.at(1).dt)/6);return a;},To=times(oldMesh),Tn=times(newMesh),cum=g=>g.reduce((a,x)=>a.concat(a.at(-1)+x),[0]),GO=cum(oldMesh.group),GN=cum(newMesh.group),Z=[];let p=0;for(let i=0;i<Tn.length;i++){while(p<3&&i>GN[p+1])p++;const f=(Tn[i]-Tn[GN[p]])/(Tn[GN[p+1]]-Tn[GN[p]]),t=To[GO[p]]+f*(To[GO[p+1]]-To[GO[p]]);let a=GO[p],b=GO[p+1];while(b-a>1){let m=(a+b)>>1;if(To[m]<t)a=m;else b=m;}let h=(t-To[a])/(To[b]-To[a]),row=Array(2*n1).fill(0);for(let j=0;j<Math.min(n0,n1);j++)for(let k=0;k<2;k++)row[j+k*n1]=(1-h)*z.Z[a][j+k*n0]+h*z.Z[b][j+k*n0];Z.push(row);}return {Z,gamma:z.gamma};}
function angularRing(c,M,r,y,eps,count){let mean=meanOnly(M,r,y,eps),n=c.n,L=Math.PI/MODE,h=L/count,rho=Math.sqrt(1-r.u*r.u);let state=Float64Array.from([0,0,0,1,0,0,0,1,0,0,0,1]),F=[state];
 const dy=(t,Y)=>{const ya=invPhi(MODE*t);let si=Math.sin(ya),co=Math.cos(ya),st=si,ct=co,a=mean,b=0;for(let j=0;j<n;j++){a+=y[j]*ct;b+=y[n+j]*st;let v=st*co+ct*si;ct=ct*co-st*si;st=v;}let q=rho*(1+eps*a),p=rho*eps*b,Z=vec(12);for(let k=0;k<3;k++){let U=Y[k+3],V=Y[k+6],N=Y[k+9];Z[k]=r.w*V;Z[k+3]=r.u*V+p*N;Z[k+6]=-r.u*U+q*N;Z[k+9]=-p*U-q*V;}return Z;};
 for(let j=0;j<count;j++){let t=j*h,Y=state,a=dy(t,Y),b=dy(t+h/2,Y.map((v,k)=>v+h*a[k]/2)),d=dy(t+h/2,Y.map((v,k)=>v+h*b[k]/2)),e=dy(t+h,Y.map((v,k)=>v+h*d[k]));state=Y.map((v,k)=>v+h*(a[k]+2*b[k]+2*d[k]+e[k])/6);F.push(state);}
 let E=F.at(-1),ss=Math.hypot(E[6],E[8]),cb=-E[6]/ss,sb=E[8]/ss,dx=cb*E[0]-sb*E[2],rad0=E[1]*Math.cos(L)/Math.sin(L)-dx;
 for(let row of F){for(let j=0;j<12;j+=3){let x=row[j],z=row[j+2];row[j]=cb*x-sb*z;row[j+2]=sb*x+cb*z;}row[0]+=rad0;}return {F,sb,period:E[7]-Math.cos(L),rad0};}
function radialScalar(c,z,opt={}){
 const n=c.n,e=z.eps,na=opt.na||64,ns=opt.ns||2,R=mesh(z.gamma,c).R,M=basis(n,c.ma),big=basis(n,opt.ma||255),L=Math.PI/MODE, O=opt.O||2.1030447759;
 const ys=Array.from({length:na+1},(_,j)=>{let x=invPhi(Math.PI*j/na),d=MODE*(1+WARP*WARP+2*WARP*Math.cos(x))/(1-WARP*WARP),dd=-MODE*2*WARP/(1-WARP*WARP)*Math.sin(x)*d;
 return {d,dd,C:Array.from({length:n},(_,i)=>Math.cos((i+1)*x)),T:Array.from({length:n},(_,i)=>Math.sin((i+1)*x))};});
 const port=(r,row,mean,a)=>{const angle=ys[a],{C,T,d,dd}=angle;let A=mean,B=0,Ay=0,By=0,Ayy=0,Byy=0;
 for(let i=0;i<n;i++){let j=i+1,rc=row[i],rs=row[n+i];A+=rc*C[i];B+=rs*T[i];Ay-=j*rc*T[i];By+=j*rs*C[i];Ayy-=j*j*rc*C[i];Byy-=j*j*rs*T[i];}
 const ro=Math.sqrt(1-r.u*r.u),q=ro*(1+e*A),p=ro*e*B,qt=ro*e*Ay*d,pt=ro*e*By*d,qtt=ro*e*(Ayy*d*d+Ay*dd),ptt=ro*e*(Byy*d*d+By*dd),s=(r.k+p*p)/q,st=(2*p*pt-s*qt)/q,stt=(2*(pt*pt+p*ptt)-2*st*qt-s*qtt)/q;
 return [s,p,st,pt,stt,ptt,q,qt];};
 const anchor=opt.anchor||0,sg=opt.backward?-1:1, ri=Math.min(anchor,R.length-1),r0=R[ri].at(anchor===R.length?1:0),z0=z.Z[anchor],a0=meanOnly(big,r0,z0,e),f0=angularRing(c,big,r0,z0,e,na*(opt.init||6)),Y=vec(36*(na+1)),ys0=f0.F;
 for(let a=0;a<=na;a++){const f=ys0[a*(opt.init||6)],X=f.slice(0,3),U=f.slice(3,6),V=f.slice(6,9),N=f.slice(9),[s,p,st,pt,stt,ptt,q,qt]=port(r0,z0,a0,a);let off=a*36;for(let k=0;k<3;k++){
 const u=r0.u,w=r0.w,Ut=u*V[k]+p*N[k],Vt=-u*U[k]+q*N[k],Nt=-p*U[k]-q*V[k];
 for(let j=0;j<4;j++)Y[off+3*j+k]=f[3*j+k];if(k===2)Y[off+2]+=(opt.z0||0);Y[off+12+k]=w*V[k];Y[off+15+k]=Ut;Y[off+18+k]=Vt;Y[off+21+k]=Nt;
 Y[off+24+k]=w*Vt;Y[off+27+k]=u*Vt+pt*N[k]+p*Nt;Y[off+30+k]=-u*Ut+qt*N[k]+q*Nt;Y[off+33+k]=-pt*U[k]-qt*V[k]-p*Ut-q*Vt;}}
 const deriv=(r,ports,x,out)=>{for(let a=0;a<=na;a++){const [s,p,st,pt,stt,ptt]=ports[a],base=a*36;for(let k=0;k<3;k++)for(let j=0;j<3;j++){const v=base+12*j+k,Un=x[v+3],Vn=x[v+6],Nn=x[v+9],Ut=j?x[v-9]:0,Vt=j?x[v-6]:0,Nt=j?x[v-3]:0,U0=j===2?x[base+k+3]:0,V0=j===2?x[base+k+6]:0,N0=j===2?x[base+k+9]:0;
 out[v]=r.dt*r.w*Un;out[v+3]=r.dt*(s*Nn+j*st*Nt+stt*N0);out[v+6]=r.dt*(p*Nn+j*pt*Nt+ptt*N0);out[v+9]=r.dt*(-s*Un-p*Vn-j*(st*Ut+pt*Vt)-stt*U0-ptt*V0);}}};
 const mk=()=>vec(Y.length),K1=mk(),K2=mk(),K3=mk(),K4=mk(),temp=mk(),fill=(k,h)=>{for(let j=0;j<Y.length;j++)temp[j]=Y[j]+h*k[j];};const jets=new Map(),boxes=[],peak=[0,null],shapeObs=[0,null];
 let globalW=1e9,maxd=0,tau=0;
 const observe=(i,t,r,ports)=>{let ff=0,where=0,Wmin=1e9,Rabs=0,mu=0,dx=0;let latest=opt.jets?vec((opt.vectorJets?12:6)*(na+1)):null,box=null;for(let j=0;j<=na;j++){let k=36*j,x=[Y[k],Y[k+1],Y[k+2]-O],U=Y.subarray(k+3,k+6),V=Y.subarray(k+6,k+9),N=Y.subarray(k+9,k+12),Xt=Y.subarray(k+12,k+15),Ut=Y.subarray(k+15,k+18),Xtt=Y.subarray(k+24,k+27),dot=(x,y)=>x[0]*y[0]+x[1]*y[1]+x[2]*y[2];
 let S=ports[j][0],vv=dot(x,x)/2,vr=r.w*dot(x,U),vx=dot(x,Xt),vrr=r.w*r.w*dot(U,U)+r.w*dot(x,U)*r.u+r.w*S*dot(x,N),vrx=r.w*(dot(Xt,U)+dot(x,Ut)),vxx=dot(Xt,Xt)+dot(x,Xtt),W2=r.w*r.w,vs=2*vv-(vr*vr+vx*vx)/W2,aa=(vrr-r.u*vr)/W2-1,bb=(vrx-r.u*vx)/W2,cc=(vxx+r.u*vr)/W2-1,F=aa*cc-bb*bb-r.k/W2*vs,met=Math.max(Math.abs(dot(U,Xt)/r.w),Math.abs(dot(Xt,Xt)/W2-1)),d=Math.hypot(Xt[0]/r.w-V[0],Xt[1]/r.w-V[1],Xt[2]/r.w-V[2]);
 if(latest){if(opt.vectorJets)latest.set([vv,vr,vx,...x,r.w*U[0],r.w*U[1],r.w*U[2],Xt[0],Xt[1],Xt[2]],12*j);else latest.set([vv,vr,vx,vrr,vrx,vxx],6*j);}if(Math.abs(F)>ff){ff=Math.abs(F);where=j;box=[vv,vr,vx,aa,bb,cc,vs,F];} Rabs=Math.max(Rabs,met);dx=Math.max(dx,d);Wmin=Math.min(Wmin,vs);mu=Math.max(mu,(Math.abs(aa+cc)+Math.hypot(aa-cc,2*bb))/(2*Math.sqrt(Math.max(vs,1e-15))));}
 if(ff>peak[0]){peak[0]=ff;peak[1]=[i,t,r.w,where,...box];}if(mu>shapeObs[0]){shapeObs[0]=mu;shapeObs[1]=[i,t,r.w];}globalW=Math.min(globalW,Wmin);maxd=Math.max(maxd,dx);
 if(latest)jets.set(Math.round(ns*(i+t)),latest);boxes.push([i,t,r.w,r.k,ff,Rabs,dx,Wmin,mu,where,tau,Y[2]]);};
 for(let i=sg>0?anchor:anchor-1;i>=0&&i<R.length;i+=sg){let row=R[i],f=rowCalc(M,R,z.Z,i,e,false),ss=secondJets(M,R,z.Z,i,e,f);
 const get=t=>{let r=row.at(t),zv=quinticSample(z.Z[i],z.Z[i+1],f.fl,f.fr,ss,t).y,mean=meanOnly(big,r,zv,e),ports=ys.map((_,j)=>port(r,zv,mean,j));return [r,ports];};let prev=get(sg>0?0:1);if(i===(sg>0?anchor:anchor-1))observe(i,sg>0?0:1,...prev);
 for(let l=0;l<ns;l++){let h=sg/ns,t0=sg>0?0:1,mid=get(t0+(l+.5)*h),end=get(t0+(l+1)*h);deriv(...prev,Y,K1);fill(K1,h/2);deriv(...mid,temp,K2);fill(K2,h/2);deriv(...mid,temp,K3);fill(K3,h);deriv(...end,temp,K4);for(let j=0;j<Y.length;j++)Y[j]+=h*(K1[j]+2*K2[j]+2*K3[j]+K4[j])/6;tau+=h*(prev[0].dt+4*mid[0].dt+end[0].dt)/6;observe(i,t0+(l+1)*h,...end);prev=end;}
 if(sg>0?i>= (opt.maxRow??R.length):i<=(opt.minRow??0))break;}
 return {jets,peak,shapeObs,globalW,maxd,initialClock:f0.period,boxes,endpoint:Array.from(Y.subarray(0,12)),samples:Array.from({length:6},(_,k)=>Array.from(Y.subarray(36*Math.round(k*na/5),36*Math.round(k*na/5)+3)))};}
function refit(c,z,nit=10){const in0={Z:z.Z,gamma:z.eps};const r=newton(c,in0,z.eps,nit);return {...r,eps:r.gamma,gamma:c.fixedGamma};}
return {basis,mesh,originalMesh,byTime,fields,fullDefect4,meanOnly,angularRing,radialScalar,quinticSample,secondJets,rawRowCalc,rowCalc,refit,truePolarPort,capAdjustment,materialPhase:invPhi};
}
