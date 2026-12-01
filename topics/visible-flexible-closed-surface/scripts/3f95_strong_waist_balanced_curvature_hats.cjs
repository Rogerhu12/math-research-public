'use strict';
// Parameter units are material meridian and lifted material angle. A coefficient
// vector is a fixed world direction on one angular image, independent of s,u.
function window(x,inner,outer) {
  if(!(0<=inner&&inner<outer))throw Error('window radii');
  const r=Math.abs(x);
  if(r<=inner)return [1,0,0];
  if(r>=outer)return [0,0,0];
  const d=outer-inner, t=(r-inner)/d, a=1-t;
  return [a*a*a*(1+3*t+6*t*t),-Math.sign(x)*30*t*t*a*a/d,
          -60*t*a*(1-2*t)/(d*d)];
}
function secondPrimitive(t,w) {
  if(t<=-w)return [0,0,0];
  if(t>=w)return [w*t,w,0];
  if(t<=0){const z=t+w;return [z*z*z/(6*w),z*z/(2*w),z/w];}
  const z=w-t;return [w*t+z*z*z/(6*w),w-z*z/(2*w),z/w];
}
// Let h_b be the triangular hat with half-width b. On either half-line
// H'' has the center half-hat, plus alpha*h_b(|x|-d)+beta*h_b(|x|-e).
// Its zeroth and first moments are w/2+b*(alpha+beta) and
// w*w/6+b*(d*alpha+e*beta), exactly zero. Starting at H=H'=0
// at the center therefore also gives zero position, slope and curvature
// beyond each endpoint. For fixed b,d,e the return accelerations and
// the suprema of position and slope are O(w) as the center width shrinks.
// The center acceleration stays exactly one.
function hat(x,weights) {
  const {w,b,d,e}=weights;
  if(!(0<w&&w+b<d&&2*b<e-d))throw Error('overlapping shoulder hats');
  // Symmetry and the two half-line moments make H(0)=H'(0)=0.
  // Integrate only on x>=0 for a literal, cancellation-free central branch.
  const t=Math.abs(x);
  if(t>=e+b)return [0,0,0];
  if(t<=w)return [t*t*(.5-t/(6*w)),x*(1-t/(2*w)),1-t/w];
  const beta=(w*d/2-w*w/6)/(b*(e-d));
  const alpha=-w/(2*b)-beta;
  if(t>=e-b){
    const z=secondPrimitive(e-t,b);
    return [beta*z[0],-Math.sign(x)*beta*z[1],beta*z[2]];
  }
  const z=secondPrimitive(t-d,b);
  return [w*t/2-w*w/6+alpha*z[0],Math.sign(x)*(w/2+alpha*z[1]),alpha*z[2]];
}
function six(s,u,h,patch) {
  const {s0,u0,h0,p,q,k,l,angleInner,angleOuter,timeInner,timeOuter,normal,amplitude}=patch;
  const ds=s-s0, du=u-u0, z=p*ds+q*du, a=k*ds+l*du;
  if(!Number.isFinite(p*l-q*k)||p*l===q*k)throw Error('singular spatial coframe');
  const X=hat(z,patch),Y=window(a,angleInner,angleOuter);
  const T=window(h-h0,timeInner,timeOuter)[0]*amplitude,[x,dx,ddx]=X,[y,dy,ddy]=Y;
  const Q=[x*y,dx*p*y+x*dy*k,dx*q*y+x*dy*l,
    ddx*p*p*y+2*dx*p*dy*k+x*ddy*k*k,
    ddx*p*q*y+dx*(p*l+q*k)*dy+x*ddy*k*l,
    ddx*q*q*y+2*dx*q*dy*l+x*ddy*l*l];
  return Q.map(c=>normal.map(v=>v*T*c));
}
function cap(E,F,G,L,M,N,K){
 const det=E*G-F*F;
 if(!(det>0&&G>0&&K>0))throw Error('rank');
 const b=(M-F*N/G)/Math.sqrt(det),c=N/G;
 if(Math.abs(c)>=K)return {feasible:false,b,c};
 const lower=-K*E+(K*F+M)**2/(K*G+N),upper=K*E-(K*F-M)**2/(K*G-N);
 return {feasible:lower<upper,b,c,lower,upper};
}
function gauss(E,F,G,L,M,N,K,Kg,side) {
 if(!(side===1||side===-1)||!(Kg>0&&K>0))throw Error('signs');
 const {b,c}=cap(E,F,G,side*L,side*M,side*N,K);
 const margin=(K-c)*(c-Kg/K)-b*b;
 const Lstar=N===0?null:(Kg*(E*G-F*F)+M*M)/N;
 return {feasible:Kg/K<c&&c<K&&margin>0,Lstar,b,c,margin};
}

const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
function shape(jets,side) {
  const [,V,U,A,B,D]=jets,n=cross(V,U),len=Math.hypot(...n),normal=n.map(v=>v/len);
  if(!(len>0)||Math.abs(side)!==1)throw Error('degenerate tangent or sign');
  const e=Math.hypot(...V),f=dot(U,V)/e,g=len/e;
  const L=side*dot(normal,A),M=side*dot(normal,B),N=side*dot(normal,D);
  const a=L/(e*e),b=(M/e-f*a)/g,c=(N-2*f*(M/e)+f*f*a)/(g*g);
  const h=Math.atan2(2*b,a-c)/2,hi=[Math.cos(h),Math.sin(h)],lo=[-hi[1],hi[0]];
  const eig=r=>a*r[0]*r[0]+2*b*r[0]*r[1]+c*r[1]*r[1];
  const cov=r=>[e*r[0],f*r[0]+g*r[1]];
  return {roots:[eig(lo),eig(hi)],coframe:[cov(lo),cov(hi)],normal};
}
function plan(jets,Kg,side,K,profile) {
  if(!(Kg>0&&K>Math.sqrt(Kg)))throw Error('incompatible pointwise Gauss and cap');
  const {roots,coframe,normal}=shape(jets,side);
  const hi=Math.min(K,Math.max(Math.sqrt(Kg),roots[1])),target=[Kg/hi,hi];
  const patches=roots.map((v,j)=>({...profile,p:coframe[j][0],q:coframe[j][1],
     k:coframe[1-j][0],l:coframe[1-j][1],amplitude:side*(target[j]-v),normal}));
  return {roots,target,patches};
}
function value(jets,s,u,h,patches){
  const z=jets.map(v=>v.slice());
  for(const patch of patches){const a=six(s,u,h,patch);for(let i=0;i<6;i++)
    for(let j=0;j<3;j++)z[i][j]+=a[i][j];}
  return z;
}
function fixture(){
  const V=[1.1,-.23,.34],U=[.26,1.16,-.415],P=[.2,.3,-.4];
  const profile={w:.0004,b:.002,d:.009,e:.021,s0:.895996,u0:.384,h0:.846,
                 angleInner:.016,angleOuter:.023,timeInner:.032,timeOuter:.08};
  let maxResidual=0,maxJetDifference=0,count=0;
  for(let a of [-3.2,-.01,2.4])for(let m of [-1,.46])for(let c of [-3.5,.013,1.2])
   for(let side of [-1,1])for(let kg of [.08,.29,1.22]){
    const z=[P,V,U,[.23,.14,a],[.43,-.5,m],[-.72,.68,c]],sol=plan(z,kg,side,2.68,profile);
    const w=value(z,profile.s0,profile.u0,profile.h0,sol.patches),cur=shape(w,side);
    const clamped=value(z,profile.s0+.23,profile.u0,profile.h0,sol.patches);
    for(let k=0;k<6;k++)for(let j=0;j<3;j++){
     maxJetDifference=Math.max(maxJetDifference,Math.abs(clamped[k][j]-z[k][j]));
     if(k<3)maxJetDifference=Math.max(maxJetDifference,Math.abs(w[k][j]-z[k][j]));
    }
    maxResidual=Math.max(maxResidual,Math.abs(cur.roots[0]-sol.target[0]),
                         Math.abs(cur.roots[1]-sol.target[1]),Math.abs(kg-cur.roots[0]*cur.roots[1]));count++;
   }
  let fd=0;
  for(const x of [.0002,.001,.0081,.0102,.0196,.0213,.0231])for(const s of [-1,1]){
    const t=x*s,delta=1e-7,p=hat(t+delta,profile),c=hat(t,profile),m=hat(t-delta,profile);
    for(let k=0;k<2;k++)fd=Math.max(fd,Math.abs((p[k]-m[k])/(2*delta)-c[k+1]));
  }
  if(maxResidual>2e-14||maxJetDifference!==0||fd>1e-10)throw Error('physical curvature fixture failed');
  return {cases:count,maxTargetResidual:maxResidual,poseAndTangentDifference:maxJetDifference,hatDerivativeDifference:fd};
}
module.exports={window,secondPrimitive,hat,six,cap,gauss,shape,plan,value,fixture};
if(require.main===module)console.log(JSON.stringify(fixture()));
