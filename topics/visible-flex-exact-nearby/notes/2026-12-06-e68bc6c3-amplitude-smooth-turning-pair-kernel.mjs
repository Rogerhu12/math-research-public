/* Numerical two-pole system with C-infinity radial curvature and analytic
 * turning germs.  Each donor continuation inside a rounding window means the
 * exact local ODE for the mathematical metric. This observer uses short RK4.
 * Pole impedance cap2 includes the explicit quadratic finite-cut correction.
 * Artifact hypotheses and unresolved infinite-dimensional steps are in the
 * accompanying checkpoint. No interval certificate is produced here. */
export const twofoldConfiguration = {
  "donor": {
    "f": 0.01892,
    "b": 0.10406,
    "a": 1.5669113906699488,
    "E": 3.4
  },
  "port": {
    "radii": [
      1,
      1.2285714285714286,
      1.4571428571428573,
      1.685714285714286,
      1.9142857142857144,
      2.142857142857143,
      2.371428571428572,
      2.6
    ],
    "ks": [
      0.12263930686530566,
      0.18915767302890682,
      0.29175495345067937,
      0.45,
      0.6940756192995785,
      1.0705354784579857,
      1.6511835004286601
    ],
    "scale": 1
  },
  "controls": [
    0.45650487542326995,
    -0.002519846466979925,
    -0.5258747086526351,
    -0.3824439292909458,
    -0.5380273418635019,
    0.16956987282273955,
    -0.45740863044354435,
    -0.5151763807352083,
    -0.5606161396375867,
    -0.5070230426942931,
    -0.5660627087353902,
    -0.3329078714231831
  ],
  "n": 18,
  "nr": 62,
  "nt": 115,
  "ma": 114,
  "br": [
    0.68,
    0.94
  ],
  "knots": 48,
  "negknots": 5,
  "sub": 2,
  "tailLength": 5.8,
  "tailCells": 120,
  "cap2": true
};
export function createSmoothKernel(MODE=2){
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



function rowCalc(mat,R,Z,i,eps,jac){const row=R[i],L=row.at(0),H=row.at(1),left=fields(mat,L,Z[i],eps,jac),right=fields(mat,H,Z[i+1],eps,jac),e=Z[i].length;
const fl=Float64Array.from(left.out,x=>L.dt*x),fr=Float64Array.from(right.out,x=>H.dt*x),mid=Float64Array.from(Z[i],(v,k)=>(v+Z[i+1][k])/2+(fl[k]-fr[k])/8),f=fields(mat,row,mid,eps,jac),res=Float64Array.from(f.out,(v,j)=>Z[i+1][j]-Z[i][j]-(fl[j]+4*row.dt*v+fr[j])/6);
let jl,jr;if(jac){jl=mx(e,e);jr=mx(e,e);for(let k=0;k<e;k++){for(let j=0;j<e;j++){const id=k===j?1:0;let vl=0,vr=0;for(let p=0;p<e;p++){vl+=f.J[k][p]*left.J[p][j];vr+=f.J[k][p]*right.J[p][j];}
jl[k][j]=-id-(L.dt*left.J[k][j]+2*row.dt*f.J[k][j]+row.dt*L.dt*vl/2)/6;jr[k][j]=id-(H.dt*right.J[k][j]+2*row.dt*f.J[k][j]-row.dt*H.dt*vr/2)/6;}}}
return {...f,mid,res,jl,jr,fl,fr};}
function hermiteSample(a,b,fl,fr,t){let y=Float64Array.from(a,(v,j)=>v+t*(fl[j]+t*(3*(b[j]-v)-2*fl[j]-fr[j]+t*(2*(v-b[j])+fl[j]+fr[j])))),der=Float64Array.from(a,(v,j)=>fl[j]+2*t*(3*(b[j]-v)-2*fl[j]-fr[j])+3*t*t*(2*(v-b[j])+fl[j]+fr[j]));return {y,der};}
function poleHead(row,v,eps,c){if(!c.cap2||MODE!==2)return [0,0,0];const a=v[0],b=v[1]||0,d=eps*a,h=Math.hypot(1,d),den=2+d*d,t=Math.abs(row.u)-1,V=row.k/(1-row.u*row.u)-1-t*d*d-2*h*eps*b;return [a*V/den,(V+a*(-2*t*d*eps-2*eps*eps*b*d/h))/den-2*a*V*d*eps/(den*den),-2*a*h*eps/den];}
function obs(cfg,Z,g,eps){const {R,seam}=mesh(g,cfg),mat=basis(cfg.n,cfg.ma);let er=0,sh=0,mr=1,ms=0;for(let i=0;i<R.length;i++){const v=rowCalc(mat,R,Z,i,eps,false);er=Math.max(er,norm(v.res));sh=Math.max(sh,v.peak);mr=Math.min(mr,v.minQ);ms=Math.max(ms,Math.abs(v.a0));}let n=cfg.n,m=R.length,south=poleHead(R[0].at(0),Z[0],eps,cfg)[0],north=poleHead(R.at(-1).at(1),Z[m],eps,cfg)[0];for(let j=0;j<n;j++)er=Math.max(er,Math.abs(Z[0][j]-Z[0][n+j]+(j?0:south)),Math.abs(Z[m][j]+Z[m][n+j]+(j?0:north)));return {er:Math.max(er,Math.abs(Z[seam][0]-1)),sh,mr,ms};}
function correction(cfg,Z,g,eps){
 const n=cfg.n,e=2*n,mat=basis(n,cfg.ma),{R,seam}=mesh(g,cfg),t0=.00002,rm=mesh(g-t0,cfg).R,rp=mesh(g+t0,cfg).R;
 let S=mx(n,n+2),saved=[];for(let j=0;j<n;j++){S[j][j]=1;S[j][n]=Z[0][j]-Z[0][n+j];}
 const cl=poleHead(R[0].at(0),Z[0],eps,cfg),cr=poleHead(R.at(-1).at(1),Z.at(-1),eps,cfg);S[0][0]+=cl[1];S[0][1]+=cl[2];S[0][n]+=cl[0];
 for(let i=0;i<R.length;i++){const row=R[i],f=rowCalc(mat,R,Z,i,eps,true),fm=rowCalc(mat,rm,Z,i,eps,false).res,fp=rowCalc(mat,rp,Z,i,eps,false).res;const B=mx(e,e),Y=mx(e,n+2);
 for(let k=0;k<e;k++){for(let j=0;j<n;j++){let la=f.jl[k][j],lb=f.jl[k][n+j];B[k][j]+=la;for(let p=0;p<n;p++)B[k][p]+=lb*S[j][p];B[k][n+j]=f.jr[k][n+j];Y[k][j]=-f.jr[k][j];Y[k][n]-=lb*S[j][n];Y[k][n+1]-=lb*S[j][n+1];}Y[k][n]-=f.res[k];Y[k][n+1]+=(fm[k]-fp[k])/(2*t0);}
 const X=elim(B,Y);saved.push({A:X.slice(0,n),S});S=X.slice(n);}
 const X=mx(n,n),Y=mx(n,2),m=R.length;for(let j=0;j<n;j++){for(let p=0;p<n;p++)X[j][p]=S[j][p]+(j===p?1:0);Y[j][0]=-Z[m][j]-Z[m][n+j]-S[j][n];Y[j][1]=-S[j][n+1];}
 X[0][0]+=cr[1];X[0][1]+=cr[2];Y[0][0]-=cr[0];
 let E=elim(X,Y),zz=Array(m+1),dd=Array(m+1);for(let i=m;i>=0;i--){let b=i===m?S:saved[i].S;let va=vec(e),vt=vec(e);for(let j=0;j<n;j++){va[j]=E[j][0];vt[j]=E[j][1];va[n+j]=b[j][n];vt[n+j]=b[j][n+1];for(let p=0;p<n;p++){va[n+j]+=b[j][p]*E[p][0];vt[n+j]+=b[j][p]*E[p][1];}}
 zz[i]=va;dd[i]=vt;if(i){let C=saved[i-1].A,F=mx(n,2);for(let j=0;j<n;j++){F[j][0]=C[j][n];F[j][1]=C[j][n+1];for(let p=0;p<n;p++){F[j][0]+=C[j][p]*E[p][0];F[j][1]+=C[j][p]*E[p][1];}}E=F;}}
 let dg=(1-Z[seam][0]-zz[seam][0])/dd[seam][0];return {dg,dZ:zz.map((v,i)=>Float64Array.from(v,(x,j)=>x+dg*dd[i][j]))};}
function newton(cfg,previous,eps,itmax=12){let Z=previous.Z,g=previous.gamma,H=[];let r=obs(cfg,Z,g,eps);for(let t=0;t<itmax&&r.er>2e-9;t++){let d=correction(cfg,Z,g,eps),ok=false;for(let step=1;step>=.0002;step/=2){let z=Z.map((a,i)=>a.map((v,j)=>v+step*d.dZ[i][j])),gg=g+step*d.dg;try{let nr=obs(cfg,z,gg,eps);if(nr.er<r.er){Z=z;g=gg;r=nr;H.push([r.er,gg,step]);ok=true;break;}}catch{}}if(!ok)break;}return {Z:Z.map(a=>Array.from(a)),gamma:g,eps,r,H};}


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

function mesh(g,cfg){return smoothMesh(g,cfg);}
function byTime(z,oldMesh,newMesh,n0,n1){const times=(m)=>{let a=[0];for(const r of m.R)a.push(a.at(-1)+(r.at(0).dt+4*r.at(.5).dt+r.at(1).dt)/6);return a;},To=times(oldMesh),Tn=times(newMesh),cum=g=>g.reduce((a,x)=>a.concat(a.at(-1)+x),[0]),GO=cum(oldMesh.group),GN=cum(newMesh.group),Z=[];let p=0;for(let i=0;i<Tn.length;i++){while(p<3&&i>GN[p+1])p++;const f=(Tn[i]-Tn[GN[p]])/(Tn[GN[p+1]]-Tn[GN[p]]),t=To[GO[p]]+f*(To[GO[p+1]]-To[GO[p]]);let a=GO[p],b=GO[p+1];while(b-a>1){let m=(a+b)>>1;if(To[m]<t)a=m;else b=m;}let h=(t-To[a])/(To[b]-To[a]),row=Array(2*n1).fill(0);for(let j=0;j<Math.min(n0,n1);j++)for(let k=0;k<2;k++)row[j+k*n1]=(1-h)*z.Z[a][j+k*n0]+h*z.Z[b][j+k*n0];Z.push(row);}return {Z,gamma:z.gamma};}

function meanOnly(mat,row,z,eps){
 const {C,T,m,n,ds}=mat,u=row.u,rho=Math.sqrt(1-u*u);let A=vec(m),B=vec(m);for(let i=0;i<m;i++)for(let j=0;j<n;j++){A[i]+=C[i][j]*z[j];B[i]+=T[i][j]*z[n+j];}let a0=0,run=q=>spin(m,ds,u,rho,eps,A,B,q);if(eps)for(let j=0;j<5;j++){let f=run(a0);let d=.0005;if(Math.abs(f)<1.0e-14)break;a0-=f/((run(a0+d)-run(a0-d))/(2*d));}return a0;}
function fullDefect4(cfg,z,m=145,radial=5){
 const n=cfg.n,e=z.eps,R=mesh(z.gamma,cfg).R,small=basis(n,cfg.ma),big=basis(n,m),cur=vec(m),pos=vec(m),maxes=[0,0],maxAt=[null,null],stagePeak=vec(radial+1);let entire=0,meanPeak=0,shape=0;
 for(let i=0;i<R.length;i++){let f=rowCalc(small,R,z.Z,i,e,false),prLast=null,umax=0;for(let l=0;l<=radial;l++){let t=l/radial,r=R[i].at(t),{u,w,k,dt}=r,rho=Math.sqrt(1-u*u),c=k/(rho*rho),h=hermiteSample(z.Z[i],z.Z[i+1],f.fl,f.fr,t),Z=h.y,D=Float64Array.from(h.der,v=>v/dt),dd=Math.min(2e-5,Math.max(1e-7,(1-Math.abs(u))/(Math.abs(k)+1e-8)/80)),a0=meanOnly(big,r,Z,e),dh=(meanOnly(big,{u:u-dd*k},Z.map((v,j)=>v+dd*D[j]),e)-meanOnly(big,{u:u+dd*k},Z.map((v,j)=>v-dd*D[j]),e))/(2*dd);
 let sums=0,vv=vec(m);for(let j=0;j<m;j++){let a=a0,b=0,at=0,bt=0,ad=dh,bd=0;for(let p=0;p<n;p++){let cc=big.C[j][p],ss=big.T[j][p],om=MODE*(p+1);a+=cc*Z[p];b+=ss*Z[n+p];at-=om*ss*Z[p];bt+=om*cc*Z[n+p];ad+=cc*D[p];bd+=ss*D[n+p];}
 let den=1+e*a,v=(e*b*b-c*a)/den,va=(-c-e*e*b*b)/den**2,vb=2*e*b/den,rr=e*rho*(ad-bt-u*(v-c*a)),rp=e*rho*(bd-va*at-vb*bt+u*(1+c)*b),aa=[rr,rp],q=rho*den,mixed=rho*e*b,S=(k+mixed*mixed)/q;shape=Math.max(shape,(Math.abs(S+q)+Math.hypot(S-q,2*mixed))/(2*w));sums+=rr/m;for(let tt=0;tt<2;tt++)if(Math.abs(aa[tt])>maxes[tt]){maxes[tt]=Math.abs(aa[tt]);maxAt[tt]=[i,t,j,w,aa[tt]];}
 vv[j]=Math.hypot(rr,rp);umax=Math.max(umax,vv[j]);stagePeak[l]=Math.max(stagePeak[l],vv[j]);}
 meanPeak=Math.max(meanPeak,Math.abs(sums));if(prLast)for(let j=0;j<m;j++){let hdt=(dt+prLast.dt)/(2*radial);let adv=(vv[j]+prLast.v[j])*hdt/2;pos[j]+=(cur[j]+adv/2)*hdt*(w+prLast.w)/2;cur[j]+=adv;}
 prLast={dt,w,v:vv};}entire+=umax*R[i].dt;}
 return {maxes,maxAt,stagePeak:Array.from(stagePeak),meanPeak,shape,integratedMax:Math.max(...cur),spatial:Math.max(...pos),supInt:entire};}


function opticalReturn(c,z,nlab=212,step=3){
 const n=c.n,eps=z.eps,mat=basis(n,c.ma),meshR=mesh(z.gamma,c).R,period=2*Math.PI/MODE;
 function coefficients(row,y){
 const zz=meanOnly(mat,row,y,eps),rho=Math.sqrt(1-row.u**2),k= Math.sqrt(Math.max(0,-row.k));return {y,zz,rho,k,k0:row.k,dt:row.dt};
 }
 let panels=[];for(let i=0;i<meshR.length;i++){
 const row=meshR[i];if(row.k>=0&&row.at(0).k>=0&&row.at(1).k>=0)continue;const f=rowCalc(mat,meshR,z.Z,i,eps,false),at=t=>coefficients(row.at(t),hermiteSample(z.Z[i],z.Z[i+1],f.fl,f.fr,t).y);
 for(let j=0;j<step;j++){let t0=j/step,t1=(j+1)/step,v0=row.at(t0).k,v1=row.at(t1).k;if(v0>0&&v1>0)continue;if((v0>0)!==(v1>0)){let a=t0,b=t1;for(let p=0;p<25;p++){let m=(a+b)/2;if((row.at(m).k>0)===(v0>0))a=m;else b=m;}if(v0>0)t0=(a+b)/2;else t1=(a+b)/2;}
 panels.push({a:at(t0),b:at((t0+t1)/2),c:at(t1),h:t1-t0});}}
 function speed(th,p,s){let y=p.y,rr=p.rho,si=Math.sin(MODE*th),co=Math.cos(MODE*th),st=si,ct=co,a=p.zz,b=0;for(let j=0;j<n;j++){a+=y[j]*ct;b+=y[n+j]*st;let ta=st*co+ct*si;ct=ct*co-st*si;st=ta;}return -(eps*b+s*p.k/rr)/(1+eps*a)*p.dt;}
 function lift(t,sg,reverse){for(let i=0;i<panels.length;i++){let v=panels[reverse?panels.length-1-i:i],h=v.h*(reverse?-1:1),l=reverse?v.c:v.a,r=reverse?v.a:v.c,k1=speed(t,l,sg),k2=speed(t+h*k1/2,v.b,sg),k3=speed(t+h*k2/2,v.b,sg),k4=speed(t+h*k3,r,sg);t+=h*(k1+2*k2+2*k3+k4)/6;}return t;}
 const off=[];for(let i=0;i<nlab;i++){let t=i*period/nlab,tt=lift(lift(t,1,false),-1,true);off.push((tt-t)/period);}let dd=off.map((x,i)=>1+nlab*(off[(i+1)%nlab]-x)),min=Math.min(...dd),max=Math.max(...dd);
 function rot(t){let a=(t-Math.floor(t))*nlab,i=Math.floor(a)%nlab,d=a-Math.floor(a),x=k=>off[(i+k+nlab)%nlab];return t+x(0)+.5*d*(x(1)-x(-1)+d*(2*x(-1)-5*x(0)+4*x(1)-x(2)+d*(3*(x(0)-x(1))+x(2)-x(-1))));}
 let rr=[],N=5000;for(let j=0;j<32;j++){let x=j/32,t=x;for(let i=0;i<N;i++)t=rot(t);rr.push((t-x)/N);}let omega=(Math.min(...rr)+Math.max(...rr))/2,pq=Array.from({length:55},(_,j)=>[j+1,Math.round((j+1)*omega),Math.abs((j+1)*omega-Math.round((j+1)*omega))]).sort((a,b)=>a[2]-b[2]).slice(0,8);
 return {off,panels:panels.length,min,max,rotation:omega,rotationSamples:[Math.min(...rr),Math.max(...rr)],pq};
}
return {vec,basis,mesh,hermiteSample,rowCalc,meanOnly,obs,seed,newton,byTime,fullDefect4,opticalReturn,poleHead};
}

