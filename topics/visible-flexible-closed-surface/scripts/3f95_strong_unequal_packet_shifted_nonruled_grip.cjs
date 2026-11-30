"use strict";
// The moving shell and the positive-width grip have separate physical poses.
const previous=require("./3f95_strong_unequal_packet_analytic_grip_plateau.cjs");
const reference=require("./3f95_strong_unequal_packet_cooriented_first_moment.cjs");
const {ajet4}=require("./3f95_strong_unequal_packet_cooriented_polynomial.cjs");
function darbouxfun(rows,ajet){
const a=.111,end=.420,dx=(end-a)/rows.length,N=rows.length;
const rr=rows.map((q,i)=>{const [aa,ap]=ajet(a+(i+.5)*dx),s=1-aa,cs=Array.from({length:7},(_,j)=>Math.cos((j+1)*Math.PI*s));const ps=Array.from({length:6},(_,j)=>{let f=2*Math.PI*(2+j),W=16*aa*aa*(1-aa)*(1-aa),Wd=32*aa*(1-aa)*(1-2*aa);return W*Math.cos(f*aa)+Wd/f*Math.sin(f*aa);});return {...q,aa,ap,cs,ps};});
function mul(a,b){const [w,x,y,z]=a,[k,l,m,n]=b;return [w*k-x*l-y*m-z*n,w*l+x*k+y*n-z*m,w*m-x*n+y*k+z*l,w*n+x*m-y*l+z*k];}
function cols(a){const [w,x,y,z]=a;return [[1-2*(y*y+z*z),2*(w*z+x*y),2*(x*z-w*y)],[2*(x*y-w*z),1-2*(x*x+z*z),2*(w*x+y*z)],[2*(w*y+x*z),2*(y*z-w*x),1-2*(x*x+y*y)]];}
function spin(w,d){const n=Math.hypot(...w),v=n*d*.5,f=n?Math.sin(v)/n:d*.5;return [Math.cos(v),f*w[0],f*w[1],f*w[2]];}
function path(c,par){let q=[1,0,0,0],p=[a,0,0],Kmax=0,hmax=0,grip2=0,price=[],intb=0,nmin=999;
for(let i=0;i<N;i++){const r=rr[i],{A,B,m,n,aa,ap,cs}=r;
 let beta=c,z=par[6];for(let j=0;j<6;j++){beta+=par[j]*r.ps[j];z+=par[7+j]*cs[j];}
 const b=.0406*ap*beta,ry=Math.sqrt(Math.max(0,aa))*Math.tanh(-2*ap)*(.025+8.88/(1+Math.exp(-Math.max(-50,Math.min(50,z)))));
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
 const W=16*aa*aa*(1-aa)**2,W1=32*aa*(1-aa)*(1-2*aa),W2=32-192*aa+192*aa*aa,W3=-192+384*aa;let b0=c,ba=0,baa=0,z=par[6],za=0,zaa=0;for(let j=0;j<6;j++){let fq=(j+1)*Math.PI,co=Math.cos(fq*u);const f=2*Math.PI*(2+j),si=Math.sin(f*aa),cc=Math.cos(f*aa);b0+=par[j]*(W1*si/f+W*cc);ba+=par[j]*(W2*si/f+2*W1*cc-f*W*si);baa+=par[j]*(W3*si/f+3*W2*cc-3*f*W1*si-f*f*W*cc);z+=par[7+j]*co;za+=par[7+j]*fq*Math.sin(fq*u);zaa-=par[7+j]*fq*fq*co;}
 const b=.0406*ap*b0,bx=.0406*(app*b0+ap*ap*ba),tan=Math.tanh(-2*ap),sig=1/(1+Math.exp(-z)),fac=.025+8.88*sig,sa=Math.sqrt(Math.max(1e-27,aa)),sx=ap/(2*sa),sxx=app/(2*sa)-ap*ap/(4*sa**3),ky=tan*fac*sa,
 kyx=sa*(-2*app*(1-tan*tan)*fac+tan*8.88*sig*(1-sig)*za*ap)+sx*tan*fac,h=ky?((b-n)*(b+n)/ky-A*b)/B:0,om=[b,-h,-m],Fr=cols(qmul(q,spin(om,dx/2)));
 const tx=-2*app*(1-tan*tan),txx=-2*appp*(1-tan*tan)+4*app*tan*tx,fx=8.88*sig*(1-sig)*za*ap,
 fxx=8.88*sig*(1-sig)*((1-2*sig)*(za*ap)**2+zaa*ap*ap+za*app),kyxx=sa*(txx*fac+2*tx*fx+tan*fxx)+2*sx*(tx*fac+tan*fx)+sxx*tan*fac,bxx=.0406*(appp*b0+3*ap*app*ba+ap**3*baa),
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

function shift(c){return [0,1.065e-6*c*c+1.215e-6*c,-8.15e-5*c*c-5.65e-5*c];}
function make(nFit=200,nEval=192){
 const S=reference.source(),old=previous.prepare(nFit),training=previous.metricLine(S,nFit),
 grid=previous.metricLine(S,nEval),D=darbouxfun(training,ajet4);
 const anchors=Array.from({length:5},(_,k)=>{const t=k*Math.PI/4,c=Math.cos(t),p=old.control(c,3).map((v,j)=>j<6?0:v);return D.solve(c,p,100);});
 const x=Array.from({length:nEval},(_,k)=>.111+(.420-.111)*(k+.5)/nEval);
 function controls(t){if(t<0||t>Math.PI)throw Error("phase range");const k=Math.min(3,Math.floor(4*t/Math.PI)),v=4*t/Math.PI-k,h=v**3*(10+v*(-15+6*v));
  return anchors[k].p.map((q,j)=>q+h*(anchors[k+1].p[j]-q));}
 function section(t,ys,steps=0){
  if(ys.some(y=>y<.0046172-1e-14||y>.0050828+1e-14))throw Error("outside nonruled central plateau");
  const c=Math.cos(t),p=previous.polish(D,c,controls(t),steps),Dpose=shift(c),r=curvedStrip(grid,ajet4,c,p,ys.map(y=>y-.005),true,true),
  co=Math.cos(r.cap.beta),si=Math.sin(r.cap.beta),O=r.cap.center,toShell=v=>[v[0],co*v[1]+si*v[2],-si*v[1]+co*v[2]];
  for(const row of r.position_jets)for(let i=0;i<x.length;i++){const J=row[i],a=ajet4(x[i]),sc=[a[0]**2,2*a[0]*a[1],0,2*(a[1]**2+a[0]*a[2]),0,0];
   for(let j=0;j<6;j++){const v=toShell(J[j].map((v,k)=>v-(j===0?O[k]:0)));J[j]=v.map((z,k)=>z+sc[j]*Dpose[k]+(j===0&&k===1?.005:0));}}
  const H=toShell(O.map(z=>-z)).map((z,k)=>z+Dpose[k]+(k===1?.005:0));
  return {x,y:ys,t,c,control:p,original_cap:r.cap,grip_center_in_static_shell:H,relative_grip_shift_in_shell:Dpose,
          grip_basis:[[1,0,0],[0,co,-si],[0,si,co]],jets:r.position_jets};}
 return {section,controls,x,anchors};
}
module.exports={make,shift,darbouxfun,curvedStrip};
if(require.main===module){const n=+(process.argv[2]||64),p=make(200,n);
 for(let k=0;k<5;k++){const r=p.section(k*Math.PI/4,[.0046172,.005,.0050828]);console.log(JSON.stringify({t:r.t,N:n,
  grip:r.grip_center_in_static_shell,angle:r.original_cap.beta,delta:r.relative_grip_shift_in_shell,relative_pose_equations:p.anchors[k].data.error}));}}
