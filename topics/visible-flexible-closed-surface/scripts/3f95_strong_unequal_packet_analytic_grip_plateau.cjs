"use strict";
// Nonruled transverse-helix extension of common two-port centerline data.
// All target dot products are from the 48 native R407 first and second jets.
// The regular transverse torsion -b and the mixed native P_xxy column give
// all six spatial jets by analytic differentiation; definite integrals use quadrature.
const atlas=require("./3f95_strong_unequal_packet_cooriented_gauss_atlas.cjs");
const reference=require("./3f95_strong_unequal_packet_cooriented_first_moment.cjs");
const {ajet4}=require("./3f95_strong_unequal_packet_cooriented_polynomial.cjs");
const dot=(a,b)=>a.reduce((v,x,j)=>v+x*b[j],0);
function nativePhase(S,t,ys,N=4,order=5){
 const w=.0097,T=.0406,theta=T*T,c=Math.cos(t),d=N+1,jmin=-4*w,jmax=4*w;
 const bnodes=Array.from({length:d},(_,i)=>(1-Math.cos(i*Math.PI/N))/2);
 function inverse(nodes){
 const aa=nodes.map((v,i)=>[...nodes.map((q,j)=>v**j),...nodes.map((q,j)=>+(j===i))]);for(let k=0;k<d;k++){let ix=k;for(let i=k+1;i<d;i++)if(Math.abs(aa[i][k])>Math.abs(aa[ix][k]))ix=i;[aa[k],aa[ix]]=[aa[ix],aa[k]];let v=aa[k][k];aa[k]=aa[k].map(u=>u/v);for(let i=0;i<d;i++)if(i!==k){let p=aa[i][k];for(let j=0;j<2*d;j++)aa[i][j]-=p*aa[k][j];}}return aa.map(row=>row.slice(d));}
 const mat=inverse(bnodes),pulses=[0,.00714,.46886,.476,.524,.53114,.99286,1],ph=[c,Math.sin(t),-.673*Math.sin(t),-.673*c];
 const sw=x=>Math.abs(x)<1e-6?1-x*x/6:Math.sin(x)/x,ga=S.P.gauss(12),tn=[];
 for(let j=0;j<pulses.length-1;j++){const h=pulses[j+1]-pulses[j];for(let n=0;n<ga[0].length;n++){const p=S.P.packet(pulses[j]+h*(1+ga[0][n])/2,.048,.015)[0];tn.push([p,4*p*(1-p),h*ga[1][n]/2]);}}
 const baseB=bnodes.map(b=>{let n=0,d=0;for(const [p,q,wt] of tn)for(const ci of ph){const v=T*p*ci,k=Math.sqrt(b)*v;n+=wt*.5*v*v*sw(k/2)**2;d+=wt*q*Math.cos(k);}return n/d;});
 const key=y=>Math.round(y*1e14),cuts=[...new Set([...ys,jmin,jmax,3.55*w,...Array.from({length:8},(_,j)=>pulses.map(u=>(j-4+u)*w)).flat()].map(key))].sort((a,b)=>a-b).map(v=>v/1e14);
 if(cuts[0]<jmin-1e-12||cuts.at(-1)>jmax+1e-12)throw Error("latitude beyond the material patch");
 const [n,weight]=S.P.gauss(order),node=n.map(v=>(v+1)/2),weights=weight.map(v=>v/2),pMul=(a,b)=>{const r=Array(a.length+b.length-1).fill(0);a.forEach((v,i)=>b.forEach((u,j)=>r[i+j]+=u*v));return r;};
 const IW=node.map(v=>node.map((u,i)=>{let a=[1];node.forEach((b,j)=>{if(i!==j)a=pMul(a,[-b/(u-b),1/(u-b)]);});return a.reduce((r,b,j)=>r+b*v**(j+1)/(j+1),0);}));
 function raw(y){
 const z=Math.min(3.999999999999999,Math.abs(y/w)),j=Math.floor(z),u=z-j,[p,dp]=S.P.packet(u,.048,.015),q=4*p*(1-p),dpy=dp*Math.sign(y)/w,dqy=4*(1-2*p)*dpy,chi=Math.sign(y)*p*T*ph[j],chiy=T*ph[j]*dp/w,cols=[];
 for(let i=0;i<d;i++){const b=bnodes[i],bh=baseB[i],la=1+b*bh*q,v=Math.sqrt(b)*chi,co=Math.cos(v),sd=sw(v);
 cols.push([bh*q*co-.5*chi*chi*sw(v/2)**2,la*chi*sd,bh*dqy*co-la*chi*chiy*sd,b*bh*dqy*chi*sd+la*chiy*co]);}
 return Array.from({length:4},(_,q)=>mat.map(rr=>rr.reduce((a,b,i)=>a+b*cols[i][q],0)));}
 const zero=()=>Array(d).fill(0),zz=()=>[zero(),zero()],up=(z,h,rows,wt)=>z.map((v,j)=>v.map((u,k)=>u+h*rows.reduce((s,row,i)=>s+wt[i]*row[j][k],0)));
 const E=[zz()],cells=cuts.slice(0,-1).map((v,i)=>{let h=cuts[i+1]-v;const rows=node.map(u=>raw(v+h*u));E.push(up(E[i],h,rows,weights));return rows;});
 function smooth(y,a,b){const h=b-a,u=(y-a)/h;if(u<=0)return [0,0,0];if(u>=1)return [1,0,0];return [u**3*(10+u*(-15+6*u)),30*u*u*(1-u)**2/h,60*u*(1-u)*(1-2*u)/h**2];}
 const rim=E.at(-1);
 function repair(y,p,m){const s=smooth(y,3.55*w,jmax);const sub=(z,r,c)=>z.map((v,i)=>v-c*rim[r][i]);return [p.map((v,j)=>sub(v,j,s[0])),m.map((v,j)=>sub(v,j%2,s[j<2?1:2]))];}
 function du(p,m,which=0){const u=Array(2*d+1).fill(0);for(let i=0;i<d;i++){const c0=(2*i+2)*(which?m[0][i]:p[0][i]),c1=(2*i+1)*(which?m[1][i]:p[1][i]);u[i]+=c0;
 for(let j=0;j<d;j++){u[i+j+1]+=c0*m[0][j];u[i+j]+=c1*m[1][j];if(which){u[i+j+1]+=(2*i+2)*p[0][i]*m[2][j];u[i+j]+=(2*i+1)*p[1][i]*m[3][j];}}}return u;}
 let Uint=Array(2*d+1).fill(0);const keep=new Set(ys.map(key)),out=new Map();
 for(let i=0;i<cuts.length;i++){const a=cuts[i];if(keep.has(key(a))){const [p,m]=repair(a,E[i],raw(a));out.set(key(a),{y:a,p,m,U:Uint.slice(),Uy:du(p,m),Uyy:du(p,m,1)});}
 if(i>=cells.length)break;const h=cuts[i+1]-a,rows=cells[i];for(let q=0;q<node.length;q++){const [p,m]=repair(a+h*node[q],up(E[i],h,rows,IW[q]),rows[q]),b=du(p,m);for(let j=0;j<Uint.length;j++)Uint[j]+=h*weights[q]*b[j];}}
 for(const r of out.values()){const s=smooth(r.y,jmin,jmax);[r.U,r.Uy,r.Uyy].forEach((p,i)=>p.forEach((v,j)=>p[j]-=s[i]*Uint[j]));}
 function ev(c,a,degree){let v=0,d1=0,d2=0;for(let i=0;i<c.length;i++){const k=degree+2*i;v+=c[i]*a**k;if(k>0)d1+=c[i]*k*a**(k-1);if(k>1)d2+=c[i]*k*(k-1)*a**(k-2);}return [v,d1,d2];}
 function sample(x){const [a,p,d,d3]=ajet4(x);return ys.map(y=>{const r=out.get(key(y)),u=ev(r.U,a,1),v=ev(r.Uy,a,1),vv=ev(r.Uyy,a,1),A=ev(r.p[0],a,2),B=ev(r.p[1],a,1),C=ev(r.m[0],a,2),D=ev(r.m[1],a,1),E=ev(r.m[2],a,2),F=ev(r.m[3],a,1);
 return [[x-p*u[0],y+A[0],B[0]],[1-d*u[0]-p*p*u[1],p*A[1],p*B[1]],[-p*v[0],1+C[0],D[0]],
 [-d3*u[0]-3*p*d*u[1]-p**3*u[2],d*A[1]+p*p*A[2],d*B[1]+p*p*B[2]],[-d*v[0]-p*p*v[1],p*C[1],p*D[1]],[-p*vv[0],E[0],F[0]],[-d3*v[0]-3*p*d*v[1]-p**3*v[2],d*C[1]+p*p*C[2],d*D[1]+p*p*D[2]]];});}
 return {sample,t,rawRim:rim,rawLongitudinal:Uint};}
function metricLine(S,N,y=.005,a=.111){
 const b=.42,dx=(b-a)/N,rows=Array.from({length:N},()=>Array(12).fill(0));
 for(let j=0;j<48;j++){const q=nativePhase(S,j*Math.PI/48,[y],4,5);for(let i=0;i<N;i++){
  const [p,V,D,Pxx,H,Pyy,Dxx]=q.sample(a+(i+.5)*dx)[0],z=[dot(V,V),dot(D,D),dot(V,D),dot(H,D),dot(H,V),dot(H,H),dot(Pxx,D),dot(Pxx,V),dot(Dxx,D),dot(Dxx,V),dot(Dxx,H),dot(Pxx,H)];for(let k=0;k<12;k++)rows[i][k]+=z[k]/48;}}
 return rows.map(([e,g,f,f1,b1,m2,ad,rd,ddD,ddV,ddH,vvH])=>{const L=Math.sqrt(g),A=f/L,B=Math.sqrt(e-A*A),Ld=f1/L,
  m=(b1/L-A*Ld/L)/B,n2=(m2-Ld*Ld)/g-m*m;
 if(n2< -1e-14)throw Error("native transverse variance");
 const Ad=ad/L+B*m,Bd=(rd-A*Ad)/B;const Ldd=(m2+ddD-Ld*Ld)/L,md=((vvH+ddV-Ad*Ld-A*Ldd)/L-B*m*Ld/L-Bd*m)/B,
  n2d=2*((ddH-Ld*Ldd)/g-Ld*(n2+m*m)/L-m*md);
 return {L,A,B,m,Ld,Ad,Bd,Ldd,md,n2d,n:Math.sqrt(Math.max(0,n2)),omega:Math.sqrt(Math.max(0,(m2-Ld*Ld)/g))};});
}
function darbouxfun(rows,ajet,a=.111){
const end=.420,dx=(end-a)/rows.length,N=rows.length;
const rr=rows.map((q,i)=>{const [aa,ap]=ajet(a+(i+.5)*dx),s=1-aa,cs=Array.from({length:7},(_,j)=>Math.cos((j+1)*Math.PI*s));return {...q,aa,ap,cs};});
function mul(a,b){const [w,x,y,z]=a,[k,l,m,n]=b;return [w*k-x*l-y*m-z*n,w*l+x*k+y*n-z*m,w*m-x*n+y*k+z*l,w*n+x*m-y*l+z*k];}
function cols(a){const [w,x,y,z]=a;return [[1-2*(y*y+z*z),2*(w*z+x*y),2*(x*z-w*y)],[2*(x*y-w*z),1-2*(x*x+z*z),2*(w*x+y*z)],[2*(w*y+x*z),2*(y*z-w*x),1-2*(x*x+y*y)]];}
function spin(w,d){const n=Math.hypot(...w),v=n*d*.5,f=n?Math.sin(v)/n:d*.5;return [Math.cos(v),f*w[0],f*w[1],f*w[2]];}
function path(c,par){let q=[1,0,0,0],p=[a,0,0],Kmax=0,hmax=0,price=[],intb=0;
for(let i=0;i<N;i++){const r=rr[i],{A,B,m,n,aa,ap,cs}=r;
 let beta=c,z=par[6];for(let j=0;j<6;j++){beta+=par[j]*cs[j];z+=par[7+j]*cs[j];}
 const b=.0406*ap*beta,ry=Math.tanh(-2*ap)*(.025+8.88/(1+Math.exp(-Math.max(-50,Math.min(50,z)))));
 const h=ry?((b-n)*(b+n)/ry-A*b)/B:0,ell=(B*h-A*b+A*A*ry)/(B*B),mixed=(b-A*ry)/B,
 k=Math.abs((ell+ry)/2)+Math.hypot((ell-ry)/2,mixed);
 if(k>Kmax){Kmax=k;price=[i,ry,ell,mixed,k];}hmax=Math.max(hmax,Math.abs(h));intb+=dx*b;
 const om=[b,-h,-m],qh=mul(q,spin(om,dx/2)),V=cols(qh);for(let j=0;j<3;j++)p[j]+=dx*(B*V[0][j]+A*V[1][j]);q=mul(q,spin(om,dx));}
const f=cols(q),center=p.map((x,j)=>x-end*f[0][j]),error=[1e4*f[0][1],1e4*f[0][2],1e8*(p[0]-end)];
return {error,score:Math.hypot(...error),Kmax,hmax,price,p,frame:f,center,intb,rotY:Math.atan2(f[1][2],f[1][1])};}
function solve(c,control,its=120){let p=control.slice(),v=path(c,p),mu=.05,steps=0;
for(let it=0;it<its&&v.score>1e-6;it++){const d=[];for(let k=0;k<p.length;k++){const h=3e-5*(1+Math.abs(p[k])),a=p.slice(),b=p.slice();a[k]+=h;b[k]-=h;const l=path(c,a).error,r=path(c,b).error;d.push(l.map((v,i)=>(v-r[i])/(2*h)));}
const mat=v.error.map((v,i)=>[...Array.from({length:3},(_,j)=>d.reduce((n,q)=>n+q[i]*q[j],i===j?mu:0)),-v]);for(let k=0;k<3;k++){let best=k;for(let j=k+1;j<3;j++)if(Math.abs(mat[j][k])>Math.abs(mat[best][k]))best=j;[mat[k],mat[best]]=[mat[best],mat[k]];const v=mat[k][k];for(let j=k;j<=3;j++)mat[k][j]/=v;for(let i=0;i<3;i++)if(i!==k){const f=mat[i][k];for(let j=k;j<=3;j++)mat[i][j]-=f*mat[k][j];}}
const ds=d.map(q=>q.reduce((s,v,j)=>s+v*mat[j][3],0)),n=Math.max(1,...ds.map(v=>Math.abs(v)/1.25));let accepted=false;
for(const a of [1,.5,.25,.1,.03]){const cs=p.map((v,i)=>v+a*ds[i]/n),s=path(c,cs);if(s.score<v.score&&s.Kmax<9.02){p=cs;v=s;steps++;accepted=true;mu=Math.max(1e-10,mu*.55);break;}}
if(!accepted){mu*=6;if(mu>1e9)break;}}
return {c,p,data:v,steps};}
return {path,solve};}
function polish(f,c,p,steps=3){
 let control=p.slice();
 for(let it=0;it<steps;it++){
 const error=f.path(c,control).error,cols=control.map((v,j)=>{const h=3e-5*(1+Math.abs(v)),l=control.slice(),r=control.slice();l[j]-=h;r[j]+=h;const x=f.path(c,l).error,y=f.path(c,r).error;return x.map((v,i)=>(y[i]-v)/(2*h));});
 const mat=error.map((v,i)=>[...error.map((_,j)=>cols.reduce((s,z)=>s+z[i]*z[j],i===j?1e-5:0)),-v]);
 for(let k=0;k<3;k++){const d=mat[k][k];for(let i=k;i<4;i++)mat[k][i]/=d;for(let j=0;j<3;j++)if(j!==k){let a=mat[j][k];for(let i=k;i<4;i++)mat[j][i]-=a*mat[k][i];}}
 const dp=control.map((_,j)=>cols[j].reduce((v,y,i)=>v+y*mat[i][3],0)),norm=Math.sqrt(dp.reduce((s,v)=>s+v*v,0));
 const t=1/Math.sqrt(1+(norm/1.5)**2);control=control.map((v,i)=>v+t*dp[i]);
 }return control;}
function helixXX(v,s){
 const j=(x,dx=0,dd=0)=>[x,dx,dd],sum=(a,b)=>a.map((v,i)=>v+b[i]),prod=(a,b)=>[a[0]*b[0],a[0]*b[1]+a[1]*b[0],a[0]*b[2]+2*a[1]*b[1]+a[2]*b[0]],scale=(a,b)=>a.map(v=>v*b),sq=a=>prod(a,a),neg=a=>scale(a,-1);
 const sig=j(s*v.L,s*v.Ld,s*v.Ldd),k=j(v.ky,v.kyx,v.kyxx),t=j(-v.b,-v.bx,-v.bxx),Z=prod(sq(sig),sum(sq(k),sq(t)));
 function cosineKernel(p){let v=1;for(let i=2;i<=p;i++)v/=i;let w=j(v),out=w;for(let i=1;i<=10;i++){w=scale(prod(w,Z),-1/((2*i+p)*(2*i+p-1)));out=sum(out,w);}return out;}
 const q=prod(sq(sig),cosineKernel(2)),r=prod(prod(sq(sig),sig),cosineKernel(3));return [prod(prod(k,t),r),sum(sig,neg(prod(sq(k),r))),prod(k,q)].map(a=>a[2]);}
function curvedStrip(rows,ajet,c,par,sy,helix=true,keepJets=false){
const a=.111,end=.420,Lx=end-a,Nx=rows.length,dx=Lx/Nx;
const add=(a,b)=>a.map((v,j)=>v+b[j]),sub=(a,b)=>a.map((v,j)=>v-b[j]),scale=(q,k)=>q.map(v=>v*k),dot=(a,b)=>a.reduce((n,v,j)=>n+v*b[j],0),norm=(a)=>Math.hypot(...a),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
function qmul(a,b){const [w,x,y,z]=a,[k,l,m,n]=b;return [w*k-x*l-y*m-z*n,w*l+x*k+y*n-z*m,w*m-x*n+y*k+z*l,w*n+x*m-y*l+z*k];}
function cols(a){const [w,x,y,z]=a;return [[1-2*(y*y+z*z),2*(w*z+x*y),2*(x*z-w*y)],[2*(x*y-w*z),1-2*(x*x+z*z),2*(w*x+y*z)],[2*(x*z+w*y),2*(y*z-w*x),1-2*(x*x+y*y)]];}
function spin(w,t){const n=norm(w),v=n*t/2,r=n?Math.sin(v)/n:t/2;return [Math.cos(v),...scale(w,r)];}
const world=(F,u)=>[0,1,2].map(j=>F[0][j]*u[0]+F[1][j]*u[1]+F[2][j]*u[2]),local=(F,u)=>F.map(row=>dot(row,u));
let F=[[1,0,0],[0,1,0],[0,0,1]],q=[1,0,0,0],r=[a,0,0],arr=[];
for(let i=0;i<Nx;i++){const x=a+(i+.5)*dx,row=rows[i],{A,B,L,Ld,m,n}=row,[aa,ap,app,appp]=ajet(x),u=1-aa;
 let b0=c,ba=0,baa=0,z=par[6],za=0,zaa=0;for(let j=0;j<6;j++){let fq=(j+1)*Math.PI,co=Math.cos(fq*u);b0+=par[j]*co;ba+=par[j]*fq*Math.sin(fq*u);baa-=par[j]*fq*fq*co;z+=par[7+j]*co;za+=par[7+j]*fq*Math.sin(fq*u);zaa-=par[7+j]*fq*fq*co;}
 const b=.0406*ap*b0,bx=.0406*(app*b0+ap*ap*ba),tan=Math.tanh(-2*ap),sig=1/(1+Math.exp(-z)),fac=.025+8.88*sig,ky=tan*fac,
 kyx=-2*app*(1-tan*tan)*fac+tan*8.88*sig*(1-sig)*za*ap,h=ky?((b-n)*(b+n)/ky-A*b)/B:0,om=[b,-h,-m],Fr=cols(qmul(q,spin(om,dx/2)));
 const tx=-2*app*(1-tan*tan),txx=-2*appp*(1-tan*tan)+4*app*tan*tx,fx=8.88*sig*(1-sig)*za*ap,
 fxx=8.88*sig*(1-sig)*((1-2*sig)*(za*ap)**2+zaa*ap*ap+za*app),kyxx=txx*fac+2*tx*fx+tan*fxx,bxx=.0406*(appp*b0+3*ap*app*ba+ap**3*baa),
 hx=ky?((2*b*bx-row.n2d)/ky-(b*b-n*n)*kyx/(ky*ky)-row.Ad*b-A*bx-row.Bd*h)/B:0,
 omx=[bx,-hx,-row.md];
 const velocity=world(Fr,[B,A,0]);arr.push({x,...row,ky,kyx,kyxx,b,bx,bxx,h,om,omx,F:Fr,r:add(r,scale(velocity,dx*.5))});
 r=add(r,scale(velocity,dx));q=qmul(q,spin(om,dx));}
F=cols(q);const beta=Math.atan2(F[1][2],F[1][1]),ey=[0,Math.cos(beta),Math.sin(beta)],ds=[end-r[0],0,0],dv=sub([1,0,0],F[0]),dw=sub(ey,F[1]);
const cap={beta,ds,dv,dw,center:[0,r[1],r[2]],grip_center_frame:[0,0,0]};
const out={maxGram:0,maxK:0,minJac:5,maxEntry:[0,0,0],gramSite:null,kSite:null,unfixedErrors:[norm(ds),norm(dv),norm(dw)],cap};
function smoother(s){return [[s**3*(10+s*(-15+6*s)),30*s*s*(1-s)**2/Lx,60*s*(1-s)*(1-2*s)/Lx**2],
 [Lx*s**3*(-4+s*(7-3*s)),s*s*(-12+s*(28-15*s)),s*(-24+s*(84-60*s))/Lx]];}
if(keepJets)out.position_jets=[];
for(const s of sy){const jetrow=[];const all=arr.map(v=>{
 const {L,Ld,b,h,m,ky,kyx,A,B}=v,om=v.om;
 const tors=helix?-b:0,tx=helix?-v.bx:0,ss=s*L,ssx=s*Ld,k2=ky*ky+tors*tors,k2x=2*(ky*kyx+tors*tx),Z=ss*ss*k2,Zx=2*ss*ssx*k2+ss*ss*k2x;
 const J1=1+Z*(-1/6+Z*(1/120-Z/5040)),J2=.5+Z*(-1/24+Z*(1/720-Z/40320)),J3=1/6+Z*(-1/120+Z*(1/5040-Z/362880)),J0=1+Z*(-.5+Z*(1/24-Z/720)),j1x=Zx*(-1/6+Z*(1/60-Z/1680)),j2x=Zx*(-1/24+Z*(1/360-Z/13440)),j3x=Zx*(-1/120+Z*(1/2520-Z/120960));
 const z3=ss**3*J3,z3x=3*ss*ss*ssx*J3+ss**3*j3x,z2=ss*ss*J2,z2x=2*ss*ssx*J2+ss*ss*j2x,kt=ky*tors,ktx=kyx*tors+ky*tx;
 const field=[kt*z3,ss-ky*ky*z3,ky*z2],gx=[ktx*z3+kt*z3x,ssx-2*ky*kyx*z3-ky*ky*z3x,kyx*z2+ky*z2x];
 const tangent=[kt*z2,1-ky*ky*z2,ky*ss*J1],tangentX=[ktx*z2+kt*z2x,-2*ky*kyx*z2-ky*ky*z2x,kyx*ss*J1+ky*ssx*J1+ky*ss*j1x];
 const fe=add(add([B,A,0],gx),cross(om,field)),du=scale(tangent,L),uy=scale([kt*ss*J1,-ky*ky*ss*J1,ky*J0],L*L),bu=add(add(scale(tangent,Ld),scale(tangentX,L)),cross(om,du));
 const [p,j]=smoother((v.x-a)/Lx),dpos=add(ds,scale(dw,s));
 const correction=(k)=>local(v.F,add(scale(dpos,p[k]),scale(dv,j[k])));
 const fex=add(add([v.Bd,v.Ad,0],helixXX(helix?v:{...v,b:0,bx:0,bxx:0},s)),add(cross(v.omx,field),cross(om,gx)));
 return {fex,location:add(add(v.r,world(v.F,field)),world(v.F,correction(0))),fe,V:add(fe,correction(1)),U:add(du,local(v.F,scale(dw,p[0]))),B:add(bu,local(v.F,scale(dw,p[1]))),C:uy,pc:correction(2)};});
 for(let i=0;i<Nx;i++){
 const v=arr[i],{V,U,B:mix,C,pc,fe,fex:d1}=all[i];
 const A=add(add(d1,cross(v.om,fe)),pc),nn=cross(V,U),den=norm(nn),ez=dot(V,V),fz=dot(V,U),gz=dot(U,U),normal=scale(nn,1/den),l=dot(normal,A),m=dot(normal,mix),n=dot(normal,C);
 const det=ez*gz-fz*fz,H=(gz*l-2*fz*m+ez*n)/(2*det),kg=(l*n-m*m)/det,K=Math.abs(H)+Math.sqrt(Math.max(0,H*H-kg));
 const g=v.L*v.L,f=v.A*v.L+s*v.L*v.Ld,e=v.B*v.B+v.A*v.A+2*s*(v.L*v.B*v.m+v.A*v.Ld)+s*s*(v.Ld*v.Ld+g*(v.m*v.m+v.n*v.n));
 const e0=(ez-e)/e,s0=g-f*f/e,fg=(fz-f-f*e0)/Math.sqrt(e*s0),gg=(gz-g-2*f/e*(fz-f)+f*f/e*e0)/s0,pk=.5*(Math.abs(e0+gg)+Math.hypot(e0-gg,2*fg));
 [e0,fg,gg].forEach((z,k)=>out.maxEntry[k]=Math.max(out.maxEntry[k],Math.abs(z)));
 if(pk>out.maxGram){out.maxGram=pk;out.gramSite=[v.x,s+.005];}if(K>out.maxK){out.maxK=K;out.kSite=[v.x,s+.005];}
 out.minJac=Math.min(out.minJac,den);
 if(keepJets)jetrow.push([all[i].location,...[V,U,A,mix,C].map(z=>world(v.F,z))]);
 }if(keepJets)out.position_jets.push(jetrow);}return out;}
function prepare(N=200){
 const S=reference.source(),old=.110999,trial=darbouxfun(metricLine(S,N,.005,old),ajet4,old),rows=metricLine(S,N),q=darbouxfun(rows,ajet4),first=[];
 for(const c of [0,.25,.5,.75,1,-.25,-.5,-.75,-1]){
  const p=c?first.reduce((a,z)=>Math.abs(z.c-c)<Math.abs(a.c-c)?z:a,first[0]).p:[0,.7,0,0,0,0,0,0,0,0,0,0,0];first.push(trial.solve(c,p,70));}
 first.sort((a,b)=>a.c-b.c);const all=[];for(let i=0;i<17;i++){if(i%2===0)all.push(first[i/2]);else{const lo=first[i>>1],hi=first[(i>>1)+1],c=(i-8)/8;all.push(q.solve(c,lo.p.map((v,j)=>(v+hi.p[j])/2),45));}}
 function control(c,n=3){const z=8*(1+c),k=Math.min(15,Math.max(0,Math.floor(z))),w=z-k;return polish(q,c,all[k].p.map((v,i)=>v+w*(all[k+1].p[i]-v)),n);}
 return {S,all,control,rows:N};}
function run(n=768,ny=25,nt=65,np=3){
 const solution=prepare(200),rows=metricLine(solution.S,n),ys=Array.from({length:ny},(_,i)=>.0097*(.476+.048*i/(ny-1))-.005),summary=[];
 for(let i=0;i<nt;i++){const t=i*Math.PI/(nt-1),c=Math.cos(t),p=solution.control(c,np),r=curvedStrip(rows,ajet4,c,p,ys,true);summary.push({t,c,...r});}
 const largest=f=>summary.reduce((a,b)=>f(a)>f(b)?a:b),pk=largest(v=>v.maxGram),kg=largest(v=>v.maxK),ed=largest(v=>v.unfixedErrors[1]),first=summary[0].cap,last=summary.at(-1).cap;
 const d=last.beta-first.beta,z=[0,-Math.sin(last.beta),Math.cos(last.beta)],held=(.70960-.005)*Math.sin(d)-2*.11402823674*(1-Math.cos(d))+dot(z,last.center.map((v,i)=>v-first.center[i]));
 return {scope:"two symmetric positive-width original transverse plateaus, common rigid shell at both x ports, complementary y bands open",train_x:200,test:[n,ny,nt],degree:4,quadrature:5,polish:np,
 metric_peak:pk.maxGram,metric_site:[...pk.gramSite,pk.t],principal_peak:kg.maxK,principal_site:[...kg.kSite,kg.t],max_endpoint_tangent_repair:ed.unfixedErrors[1],shell_end_angle:d,conditional_far_bottom_support:held,shape_ends:[first,last]};}
if(require.main===module){const [nx,ny,nt,np]=process.argv.slice(2);console.log(JSON.stringify(run(+(nx||768),+(ny||25),+(nt||65),np===undefined?3:+np)));}
module.exports={metricLine,darbouxfun,curvedStrip,polish,prepare,run};