'use strict';
// Physical coordinates u,v on the same flat material patch for the full path.
const A=99/400,L=33/50,Z=-103/100,exponent=24;
const step=x=>x<=0?0:x>=1?1:1/(1+Math.exp(1/x-1/(1-x)));
function sinc(x){return Math.abs(x)<1e-5?1+x*x*(-1/6+x*x*(1/120-x*x/5040)):Math.sin(x)/x;}
function speeds(t,k){if(!(t>=0&&t<=1&&k>=0&&k<=5))throw Error('time or endpoint curvature out of range');return [k*(1-step(2*t)),k*step(2*t-1)];}
function point(t,u,v,k=5){const [c,d]=speeds(t,k),p=c*u,q=d*v,cs=Math.cos(p),sn=Math.sin(p),ct=Math.cos(q),st=Math.sin(q);
 const sag=(a,x)=>a*x*x*sinc(a*x/2)**2/2;
 const F=[u*sinc(p),v*sinc(q),Z+sag(c,u)-sag(d,v)],U=[cs,0,sn],V=[0,ct,-st],N=[sn*ct,-cs*st,-cs*ct];
 const UU=[-c*sn,0,c*cs],UV=[0,0,0],VV=[0,-d*st,-d*ct];
 return {F,U,V,N,UU,UV,VV,ambientShape:[c,-d],support:F.reduce((o,x,i)=>o+N[i]*(x+(i===2?.37:0)),0)};}
function rim(t,phi,offset=0,k=5){const x=Math.cos(phi),y=Math.sin(phi),n=exponent,v=x**n+y**n,v1=n*(-(x**(n-1))*y+y**(n-1)*x),v2=n*((n-1)*(x**(n-2)*y*y+y**(n-2)*x*x)-v),r=A*v**(-1/n),r1=-r*v1/(n*v),r2=r*((n+1)/(n*n)*(v1/v)**2-v2/(n*v)),R=r+offset;
 const s=[x,y],p=[r1*x-R*y,r1*y+R*x],sp=[-y,x],pp=[(r2-R)*x-2*r1*y,(r2-R)*y+2*r1*x];
 const zz=point(t,R*x,R*y,k),d=w=>zz.U.map((a,i)=>w[0]*a+w[1]*zz.V[i]),dd=(w,v,z)=>zz.U.map((a,i)=>a*z[0]+zz.V[i]*z[1]+w[0]*v[0]*zz.UU[i]+w[1]*v[1]*zz.VV[i]);
 return {phi,offset,material:[R*x,R*y],F:zz.F,N:zz.N,Fs:d(s),Fq:d(p),Fss:dd(s,s,[0,0]),Fsq:dd(s,p,sp),Fqq:dd(p,p,pp)};}
function capCharge(n=110){const E=require('./explicit_flexible_cap'),a=1.7,r0=13/30;let sum=0,nz=0;
 for(let i=0;i<n;i++)for(let j=0;j<n;j++){const r=(i+.5)*r0/n,q=(j+.5)*Math.PI/(2*n),f=E.point(a,r*Math.cos(q),r*Math.sin(q)),g=E.point(1/a,r*Math.cos(q),r*Math.sin(q)),b=f.shape.map((row,i)=>row.map((x,j)=>x-g.shape[i][j])),det=b[0][0]*b[1][1]-b[0][1]*b[1][0],w=4*(1-r*r)**2*r*(2*Math.PI/n)*r0/n,sg=p=>p.F.reduce((a,b,h)=>a+(b+(h===2?.37:0))*p.N[h],0);
 sum-=w*det*(sg(f)+sg(g));nz+=w*det*f.N[2];}return {positiveCharge:sum,normalMomentZ:nz};}
function charge(k,m=480){if(!k)return 0;let a=0;for(let i=0;i<m;i++){const t=(i+.5)/m,v=A*(1-t**3),width=A*(1-(v/A)**exponent)**(1/exponent);
 a+=8*L*k*Math.sin(k*width)*(3*A*t*t/m);}return a;}
function receipt(n=110,m=480){const z=capCharge(n),target=z.positiveCharge;let lo=0,hi=5;for(let i=0;i<54;i++){const mid=(lo+hi)/2;if(charge(mid,m)<target)lo=mid;else hi=mid;}
 const k=(lo+hi)/2;let minS=Infinity,maxR=0,maxG=0,maxBoundaryG=0;
 for(let i=0;i<=20;i++)for(let j=0;j<128;j++){let phi=j*Math.PI/64,edges=rim(i/20,phi,0,k),[u,v]=edges.material;for(let rr=0;rr<=8;rr++){let a=point(i/20,u*rr/8,v*rr/8,k);minS=Math.min(minS,a.support);maxR=Math.max(maxR,Math.hypot(a.F[0],a.F[1],a.F[2]+.37));let dot=(x,y)=>x.reduce((o,v,l)=>o+v*y[l],0);maxG=Math.max(maxG,Math.abs(dot(a.U,a.U)-1),Math.abs(dot(a.V,a.V)-1),Math.abs(dot(a.U,a.V)));}const b=rim(0,phi,0,k),dot=(x,y)=>x.reduce((o,v,l)=>o+v*y[l],0);maxBoundaryG=Math.max(maxBoundaryG,Math.abs(dot(edges.Fs,edges.Fs)-dot(b.Fs,b.Fs)),Math.abs(dot(edges.Fs,edges.Fq)-dot(b.Fs,b.Fq)),Math.abs(dot(edges.Fq,edges.Fq)-dot(b.Fq,b.Fq)));}
 return {n,m,north:z,kApprox:k,southCharge:charge(k,m),southNormalMomentZ:-charge(k,m)/(2*L),at5:charge(5,m),sampleMinSupport:minS,sampleOuterRadius:maxR,maxG,maxBoundaryG};}
module.exports={point,rim,capCharge,charge,receipt};if(require.main===module){const [n=110,m=480]=process.argv.slice(2).map(Number);console.log(JSON.stringify(receipt(n,m)));}