'use strict';
/* Four disjoint smooth rolls of an intrinsically Euclidean circular disk.
 * A positive radial transition and the old it2 cap are inputs for a two-ended
 * solver. Only the central disk and the rotational comparison are exact worlds.
 * Node 18+. Run node four_roll_receiver.js [quarter-grid] [radial-grid].
 */
const INPUT=Object.freeze({
  R:1.1602048017001125,p:-.5272256742211793,K:.19013924404163388,
  weights:[1.336719679932487,1.5955390821368434,2.0852540485768185,
    1.8035940837917204,.8649277458647509,.34749915383046737,.2299757553036723],
  rho:.06,a:.72,kx:.62,ky:.60
});
function bern(t,v) {
  let b=v.slice();
  for(let n=b.length-1;n>0;n--)for(let j=0;j<n;j++)b[j]=(1-t)*b[j]+t*b[j+1];
  return b[0];
}
function oldPolar(input=INPUT) {
  const d=input.weights.length,last=input.K*input.R**2/2;
  const count=input.weights.reduce((a,b)=>a+b,0),sum=(d+1)*(1-input.p)-last;
  const beta=input.weights.map(c=>c*sum/count).concat(last),z=[],I=[0];
  let s=0;
  for(let i=0;i<=d;i++){
    s+=beta[i];z.push(s/(i+1));I.push(I[i]+z[i]/(d+1));
  }
  return x=>{
    const t=x*x,zt=bern(t,z),pt=1-t*zt,L=input.R*Math.exp((I[d+1]-bern(t,I))/2);
    return {x,r:x*L,L,p:pt,K:2*bern(t,beta)/L**2,
      sin:x*Math.sqrt(zt*(2-t*zt))};
  };
}
function collar(input=INPUT){
  const old=oldPolar(input),rho=input.rho,span=input.span||rho;
  function atRadius(r){
    let lo=0,hi=.2;
    if(r>old(hi).r)throw Error('Use near-pole ascending branch only');
    for(let i=0;i<60;i++){let mid=(hi+lo)/2;if(old(mid).r<r)lo=mid;else hi=mid;}
    return old((hi+lo)/2);
  }
  return r=>{
    if(r<=rho)return {E:1,Er:0,K:0,p:1,w:0,principal:[0,0]};
    let b=atRadius(r),v=b.sin/b.p,dv=r*b.K/b.p**3/b.sin;
    // K=r^{-1}w w'/(1+w^2)^2 for a rotational graph.
    let u=Math.min(1,(r-rho)/span);
    let h=u*u*u*(10+u*(-15+6*u)),dh=u<1?30*u*u*(1-u)**2/span:0;
    let w=h*v,wr=dh*v+h*dv,E=1+w*w,Er=2*w*wr,p=1/Math.sqrt(E);
    return {E,Er,K:Er/(2*r*E*E),p,w,principal:[wr*p**3,w*p/r]};
  };
}
const GLX=[.095012509837637440,.281603550779258913,.458016777657227386,
  .617876244402643748,.755404408355003034,.865631202387831744,
  .944575023073232576,.989400934991649933];
const GLW=[.189450610455068496,.182603415044923589,.169156519395002538,
  .149595988816576733,.124628971255533872,.095158511682492785,
  .062253523938647893,.027152459411754095];
function quad(f,lo,hi,n=2){
  let v=0;for(let k=0;k<n;k++){const h=(hi-lo)/(2*n),c=lo+(2*k+1)*h;
    for(let j=0;j<8;j++)v+=h*GLW[j]*(f(c-h*GLX[j])+f(c+h*GLX[j]));}
  return v;
}
function rolledAxis(x,k,input,n){
  const s=Math.sign(x),a=input.a*input.rho,b=input.rho-a;
  if(Math.abs(x)<=a)return {u:x,v:0,c:1,s:0,k:0};
  const t=(Math.abs(x)-a)/b;
  function theta(u){return k*b*Math.exp(1-1/u);}
  const h=theta(t),cs=Math.cos(h),sn=Math.sin(h);
  return {u:s*(a+b*quad(u=>Math.cos(theta(u)),0,t,n)),
    v:b*quad(u=>Math.sin(theta(u)),0,t,n),c:cs,s:s*sn,k:k*Math.exp(1-1/t)/(t*t)};
}
function add(a,b){return a.map((v,i)=>v+b[i]);}
function scale(a,s){return a.map(v=>s*v);}
function dot(a,b){return a.reduce((z,v,i)=>z+v*b[i],0);}
function cross(a,b){return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];}
function core(r,q,input=INPUT,n=2){
  if(r<0||r>input.rho*(1+1e-14)||!(input.a>=Math.SQRT1_2&&input.a<1))throw Error('core domain');
  const c=Math.cos(q),s=Math.sin(q),x=rolledAxis(r*c,input.kx,input,n),
    y=rolledAxis(r*s,input.ky,input,n),X=[x.u,y.u,x.v+y.v],ex=[x.c,0,x.s],ey=[0,y.c,y.s];
  const N=cross(ex,ey),T=add(scale(ex,c),scale(ey,s)),B=add(scale(ex,-s),scale(ey,c));
  const lx=x.k,ly=y.k,l=lx*c*c+ly*s*s,m=(ly-lx)*s*c,C=lx*s*s+ly*c*c;
  return {X,T,B,N,l,m,n:C,Xr:T,Xq:scale(B,r),Xrr:scale(N,l),
    Xrq:add(B,scale(N,r*m)),Xqq:add(scale(T,-r),scale(N,r*r*C))};
}
/* For the exterior annular graph z(r,q). At r=rho the four-roll core has
 * z0=X[2], zr=T[2]. Fixed C2 welding also uses zrr=Xrr[2].
 * The mixed and angular traces follow by differentiating z0,zr. */
function darbouxd(r,G,F){
  const {E,Er,K}=G,{zr,zq,zrr,zrq,zqq}=F;
  const nz2=1-zr*zr/E-zq*zq/(r*r);
  const hrr=zrr-Er*zr/(2*E),hrq=zrq-zq/r,hqq=zqq+r*zr/E;
  const det=(hrr*hqq-hrq*hrq)/(E*r*r);
  const N=Math.sqrt(nz2);
  return {det,nz2,residual:det-K*nz2,
    II:[hrr/(E*N),hrq/(r*Math.sqrt(E)*N),hqq/(r*r*N)]};
}
function audit(nq=1024,nr=256,input=INPUT){
  const g=collar(input),ids=[0,1,2,3,4,5,6,7,8];
  let n=ids.map(()=>0),m=ids.map(()=>0),l=ids.map(()=>0),curv=0,
    gram=0,gauss=0,ff=0,height=0,refC=0,minK=Infinity,maxK=0;
  for(let i=0;i<nq;i++){
    let q=2*Math.PI*i/nq,F=core(input.rho,q,input);
    const M=F.l*F.n-F.m*F.m;
    gram=Math.max(gram,Math.abs(dot(F.T,F.T)-1),Math.abs(dot(F.B,F.B)-1),Math.abs(dot(F.T,F.B)));
    gauss=Math.max(gauss,Math.abs(M));curv=Math.max(curv,F.l+F.n);height=Math.max(height,F.X[2]);
    const a=darbouxd(input.rho,g(input.rho),{zr:F.T[2],zq:F.Xq[2],zrr:F.Xrr[2],zrq:F.Xrq[2],zqq:F.Xqq[2]});
    ff=Math.max(ff,...a.II.map((v,j)=>Math.abs(v-[F.l,F.m,F.n][j])));
    for(let j=0;j<ids.length;j++){
      let c=(j?2:1)*Math.cos(2*j*q)/nq,s=2*Math.sin(2*j*q)/nq;
      n[j]+=c*F.n;m[j]+=s*F.m;l[j]+=c*F.l;
    }
  }
  for(let i=0;i<=nr;i++){
    let u=1+i/nr,G=g(input.rho*u);minK=Math.min(minK,G.K);maxK=Math.max(maxK,G.K);
    refC=Math.max(refC,...G.principal.map(Math.abs));}
  let edge=g(2*input.rho),pole=oldPolar(input)(0);
  return {nq,nr,input,freeDiskRadius:input.a*input.rho,maxCorePrincipal:curv,
    coreMaxHeight:height,poleK:pole.K,oldLambda0:pole.L,coreGram:gram,coreGauss:gauss,
    IIHeightCrosscheck:ff,coreRimFourier:{l,m,n},positiveCollarRotationalReference:
      {maxPrincipal:refC,minK,maxK,edge}};
}
if(typeof module!=='undefined')module.exports={INPUT,oldPolar,collar,core,darbouxd,audit};
if(typeof require!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(...process.argv.slice(2).map(Number))));
