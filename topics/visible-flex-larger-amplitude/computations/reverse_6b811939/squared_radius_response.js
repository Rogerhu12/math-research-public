'use strict';

// Native material coordinates. X has [F,Fs,Fq,Fss,Fsq,Fqq], each an XYZ triple.
// v has the scalar jet in the same order for w-w0. Orient the supplied normal
// outwards via normalSign and choose the same fixed origin throughout a movie.
const dot=(a,b)=>a.reduce((sum,x,i)=>sum+x*b[i],0);
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const minus=(a,b)=>a.map((x,i)=>x-b[i]);
const det=a=>a[0]*a[2]-a[1]*a[1];
const polarDet=(a,b)=>a[0]*b[2]+a[2]*b[0]-2*a[1]*b[1];

function measure(X,origin,normalSign=1) {
  const [F,Fs,Fq,Fss,Fsq,Fqq]=X, d=minus(F,origin);
  const g=[dot(Fs,Fs),dot(Fs,Fq),dot(Fq,Fq)], n=cross(Fs,Fq);
  const area=Math.hypot(...n);
  if(!(area>0)) throw Error('singular chart; use the polar disk chart at a pole');
  const detg=area*area,N=n.map(x=>normalSign*x/area);
  const raise=y=>[(g[2]*y[0]-g[1]*y[1])/detg,(g[0]*y[1]-g[1]*y[0])/detg];
  const Xij=[Fss,Fsq,Fqq], gamma=Xij.map(Y=>raise([dot(Y,Fs),dot(Y,Fq)]));
  const II=Xij.map(Y=>dot(Y,N)),h0=dot(d,N),K=det(II)/detg;
  const w=[dot(d,d)/2,dot(d,Fs),dot(d,Fq),...Xij.map((Y,j)=>g[j]+dot(d,Y))];
  return {g,detg,N,II,h0,K,w,gamma,raise};
}

function residual(base,v) {
  const {g,detg,II,h0,K,w,gamma,raise}=base;
  if(!(h0>0)) throw Error('star chart requires positive base support');
  const dv=[v[1],v[2]],dw=[w[1],w[2]],vg=raise(dv);
  const Hess=gamma.map((G,j)=>v[3+j]-dot(G,dv)),B0=II.map(a=>h0*a);
  const B=Hess.map((a,j)=>B0[j]+a), gradient2=dot(dv,vg);
  const linear=polarDet(B0,Hess)/detg-2*K*(v[0]-dot(dw,vg));
  const quadratic=det(Hess)/detg+K*gradient2;
  const h2=h0*h0+2*v[0]-2*dot(dw,vg)-gradient2;
  const out={linear,quadratic,value:linear+quadratic,h2};
  if(!(h2>0)) return out;
  const h=Math.sqrt(h2), form=B.map(a=>a/h);
  const H=polarDet(g,form)/(2*detg),KG=det(form)/detg;
  const spread=Math.sqrt(Math.max(0,H*H-KG));
  return {...out,h,form,H,k1:H+spread,k2:H-spread,gaussDefect:(linear+quadratic)/h2};
}

// An associated Enneper patch is a local exact motion with phase-dependent
// second form and negative curvature. Compare the native reader at every point
// with independently formed XYZ two-jets; it is not a closed-surface example.
function enneper(u,v,phase) {
  const z=[u,v],z2=[u*u-v*v,2*u*v],z3=[u*(u*u-3*v*v),v*(3*u*u-v*v)];
  const I=a=>[-a[1],a[0]],scale=(a,c)=>a.map(x=>c*x);
  const plus=(a,b)=>a.map((x,i)=>x+b[i]);
  const G=[minus(z,scale(z3,1/3)),I(plus(z,scale(z3,1/3))),z2];
  const G1=[minus([1,0],z2),I(plus([1,0],z2)),scale(z,2)];
  const G2=[scale(z,-2),I(scale(z,2)),[2,0]];
  const v0=a=>a.map(x=>Math.cos(phase)*x[0]-Math.sin(phase)*x[1]);
  return [v0(G),v0(G1),v0(G1.map(I)),v0(G2),v0(G2.map(I)),v0(G2.map(x=>scale(x,-1)))];
}

function benchmark() {
  let gauss=0,formGap=0,supportGap=0,minH=Infinity,maxNonlinear=0,Kmax=-Infinity;
  const origin=[.08,-.12,2];
  for(let i=0;i<=24;i++) for(let j=0;j<=24;j++){
    const u=(i-12)/45,v=(j-12)/45;
    const base=measure(enneper(u,v,0),origin);
    for(const phase of [.11,.54,1.04]){
      const actual=measure(enneper(u,v,phase),origin);
      const calc=residual(base,actual.w.map((x,k)=>x-base.w[k]));
      gauss=Math.max(gauss,Math.abs(calc.gaussDefect));
      formGap=Math.max(formGap,...minus(calc.form,actual.II).map(Math.abs));
      supportGap=Math.max(supportGap,Math.abs(calc.h-actual.h0));
      minH=Math.min(minH,calc.h); Kmax=Math.max(Kmax,base.K);
      maxNonlinear=Math.max(maxNonlinear,Math.abs(calc.quadratic));
    }
  }
  return {points:3*25*25,gauss,formGap,supportGap,minH,Kmax,maxNonlinear};
}

// Independently differentiate the metric gamma=(g-dr^2)/r^2 twice by polynomial
// jet arithmetic and compute its Riemann curvature. This uses off-equation w.
function offEquation() {
  const K=a=>[a,0,0,0,0,0], sum=(a,b)=>a.map((x,i)=>x+b[i]), mul=(a,b)=>[
    a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],
    a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],
    a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5]];
  const scale=(a,x)=>a.map(v=>v*x), neg=a=>scale(a,-1);
  const inv=a=>{const t=1/a[0],t1=-t*t,t2=2*t*t*t;
    return [t,t1*a[1],t1*a[2],t1*a[3]+t2*a[1]*a[1],t1*a[4]+t2*a[1]*a[2],t1*a[5]+t2*a[2]*a[2]];};
  const dotj=(a,b)=>a.reduce((v,x,i)=>sum(v,mul(x,b[i])),K(0));
  const origin=[.08,-.12,2];
  let err=0,change=0,signCheck=0,minD=Infinity;
  for(const u of [-.21,-.08,.07,.19]) for(const v of [-.16,.04,.22]){
    const x=[u,1,0,0,0,0],y=[v,0,1,0,0,0],xx=mul(x,x),xy=mul(x,y),yy=mul(y,y);
    const a=minus(xx,yy),b=scale(xy,2);
    const c=minus(mul(x,a),mul(y,b)),d=sum(mul(y,a),mul(x,b));
    const F=[minus(x,scale(c,1/3)),neg(sum(y,scale(d,1/3))),a];
    const Fu=[minus(K(1),a),neg(b),scale(x,2)];
    const Fv=[b,neg(sum(K(1),a)),scale(y,-2)];
    const Y=F.map((z,i)=>minus(z,K(origin[i]))),w0=scale(dotj(Y,Y),.5);
    const p=sum(sum(sum(sum(K(.03),scale(xx,.1)),scale(xy,.07)),scale(yy,-.06)),scale(x,.015));
    const pu=sum(sum(scale(x,.2),scale(y,.07)),K(.015)),pv=minus(scale(x,.07),scale(y,.12));
    const W=scale(sum(w0,p),2),iw=inv(W),wu=sum(dotj(Y,Fu),pu),wv=sum(dotj(Y,Fv),pv);
    const A=mul(minus(dotj(Fu,Fu),mul(mul(wu,wu),iw)),iw);
    const B=mul(minus(dotj(Fu,Fv),mul(mul(wu,wv),iw)),iw);
    const C=mul(minus(dotj(Fv,Fv),mul(mul(wv,wv),iw)),iw);
    const detG=A[0]*C[0]-B[0]*B[0],raise=(a,b)=>[(C[0]*a-B[0]*b)/detG,(A[0]*b-B[0]*a)/detG];
    const suu=raise(A[1]/2,B[1]-A[2]/2),suv=raise(A[2]/2,C[1]/2),svv=raise(B[2]-C[1]/2,C[2]/2);
    const inner=(a,b)=>a[0]*(A[0]*b[0]+B[0]*b[1])+a[1]*(B[0]*b[0]+C[0]*b[1]);
    const Ktrue=(B[4]-(A[5]+C[3])/2+inner(suv,suv)-inner(suu,svv))/detG;
    const base=measure(enneper(u,v,0),origin),out=residual(base,p),d0=out.h2/W[0];
    const predicted=1-out.value/(d0*d0);
    err=Math.max(err,Math.abs(predicted-Ktrue)); change=Math.max(change,Math.abs(Ktrue-1));
    signCheck=Math.max(signCheck,Math.abs(Ktrue-(2-predicted))); minD=Math.min(minD,d0);
  }
  return {points:12,maxCurvatureIdentityError:err,maxAbsCurvatureDefect:change,wrongSignError:signCheck,minD};
}

module.exports={measure,residual,enneper,benchmark,offEquation};
if(require.main===module) console.log(JSON.stringify({associated:benchmark(),offEquation:offEquation()}));
