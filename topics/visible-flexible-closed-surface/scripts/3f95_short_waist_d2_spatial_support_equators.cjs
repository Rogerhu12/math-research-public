'use strict';

const rim=require('./3f95_short_waist_d2_analytic_equator_collar.cjs');
const coeff=[.29073,.2,-.01435,.00008];
const f=1.4946461230302153, K=-.6032701818743864;
const W=391/160,DW=5/2;
const dot=(a,b)=>a.reduce((s,x,j)=>s+x*b[j],0);
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const scale=(v,s)=>v.map(x=>x*s);
const nodes=[.09501250983763744,.2816035507792589,.4580167776572274,.6178762444026438,
  .755404408355003,.8656312023878318,.9445750230732326,.9894009349916499];
const weights=[.1894506104550685,.1826034150449236,.16915651939500254,.14959598881657673,
  .12462897125553388,.09515851168249278,.06225352393864789,.027152459411754095];
function tangent(u,a) {
  const z=rim.support(coeff,f,u), ang=z.theta, t=f/z.rho, tt=-f*f*z.rp/z.rho**3;
  const ell=a*Math.sin(3*u), l=3*a*Math.cos(3*u), ll=-9*ell;
  const c=Math.cos(ell),s=Math.sin(ell);
  const cart=(r,p,h)=>[r*Math.cos(ang)-p*Math.sin(ang),r*Math.sin(ang)+p*Math.cos(ang),h];
  const T=cart(0,c,s), Tp=cart(-c*t,-s*l,c*l);
  const Tpp=cart(2*s*l*t-c*tt,-c*(t*t+l*l)-s*ll,-s*l*l+c*ll);
  const speed=Math.hypot(...Tp), N=scale(Tp,1/speed), B=cross(T,N);
  const k=speed/f,tau=dot(cross(T,Tp),Tpp)/(f*speed**2);
  return {T,Tp,Tpp,N,B,k,tau,l:(K+tau*tau)/k};
}
function position(u,a,panels=8) {
  // The original support location is evaluated analytically. Integrate
  // only the genuinely nonplanar change; the induction constant fixes
  // the center of half-period antisymmetry.
  const P=rim.analytic(coeff,f,K,u)[0][0].slice(), half=Math.PI/(2*panels);
  for(let i=0;i<panels;i++){
    const center=u+(2*i+1)*half;
    for(let j=0;j<nodes.length;j++)for(const sign of [-1,1]){
      const w=center+sign*half*nodes[j],z=rim.support(coeff,f,w);
      const ell=a*Math.sin(3*w), c=-2*Math.sin(ell/2)**2,s=Math.sin(ell);
      const T=[-c*Math.sin(z.theta),c*Math.cos(z.theta),s];
      for(let d=0;d<3;d++)P[d]-=f*.5*half*weights[j]*T[d];
    }
  }
  return P;
}
function actual(u,a,panels=8) {
  const b=tangent(u,a), P=position(u,a,panels);
  const V=scale(b.B,W), U=scale(b.T,f), D=scale(b.Tp,f);
  const A=b.B.map((x,i)=>DW*x+W*W*b.l*b.N[i]), mixed=scale(b.N,-W*f*b.tau);
  return [P,V,U,A,mixed,D];
}
function frameState(n,a,metricState) {
  const y=new Float64Array(2+14*n);y[0]=metricState[0];y[1]=metricState[1];
  for(let j=0;j<n;j++){
    const u=2*Math.PI*j/n, b=tangent(u,a), p=position(u,a,8);
    [-b.tau,b.k,...p,...b.B,...b.T,...b.N].forEach((x,i)=>y[2+i*n+j]=x);
  }
  return y;
}
function check(angles=256,amplitude=.006) {
  let gram=0,gauss=0,seam=0,fd=0,qu=0, Kmax=0,tmax=0;
  for(const a of [0,amplitude/4,amplitude/2,amplitude])for(let j=0;j<angles;j++){
    const u=2*Math.PI*(j+.317)/angles,b=tangent(u,a),xx=actual(u,a,4),yy=actual(u+Math.PI,a,4);
    gram=Math.max(gram,Math.abs(dot(b.T,b.T)-1),Math.abs(dot(b.B,b.B)-1),Math.abs(dot(b.B,b.T)));
    gauss=Math.max(gauss,Math.abs(b.l*b.k-b.tau*b.tau-K));tmax=Math.max(tmax,Math.abs(b.tau));
    Kmax=Math.max(Kmax,(Math.abs(b.l+b.k)+Math.hypot(b.l-b.k,2*b.tau))/2);
    for(let i=0;i<6;i++){
      // Use the signed arclength q for the reflected second radial trace.
      const sign=[1,-1,1,1,-1,1][i];
      for(let d=0;d<3;d++){
        let x=xx[i][d]+sign*yy[i][d];if(i===3)x-=DW/W*(xx[1][d]+yy[1][d]);
        seam=Math.max(seam,Math.abs(x));
      }
    }
  }
  for(const j of [0,1,3,5,8,11,15]){
    const u=.319*j+.217,a=amplitude*j/15,h=1e-5,b=actual(u,a);
    const hi=actual(u+h,a), lo=actual(u-h,a),tight=position(u,a,16);
    for(const [i,k] of [[0,2],[1,4],[2,5]])for(let d=0;d<3;d++){
      fd=Math.max(fd,Math.abs((hi[i][d]-lo[i][d])/(2*h)-b[k][d]));
    }
    qu=Math.max(qu,...tight.map((x,i)=>Math.abs(x-b[0][i])));
  }
  const p0=position(0,0), p1=position(Math.PI/2,amplitude);
  const motion=Math.abs(Math.hypot(...p1)-Math.hypot(...p0));
  return {angles,amplitude,gram,gauss,seam,fd,quadratureAgreement:qu,Kmax,tmax,motion};
}

function trace(u,a) {
  const n=4, constP=x=>[x,0,0,0,0], add=(x,y)=>x.map((v,i)=>v+y[i]),
    sub=(x,y)=>x.map((v,i)=>v-y[i]),num=(x,c)=>x.map(v=>v*c);
  const mul=(x,y)=>x.map((_,i)=>x.slice(0,i+1).reduce((s,v,j)=>s+v*y[i-j],0));
  function div(x,y){const z=[];for(let i=0;i<=n;i++){
    let v=x[i];for(let j=1;j<=i;j++)v-=y[j]*z[i-j];z.push(v/y[0]);
  }return z;}
  function sqrt(x){const z=[Math.sqrt(x[0])];for(let i=1;i<=n;i++){
    let v=x[i];for(let j=1;j<i;j++)v-=z[j]*z[i-j];z.push(v/(2*z[0]));
  }return z;}
  function trig(x){const s=[Math.sin(x[0])],c=[Math.cos(x[0])];
    for(let i=1;i<=n;i++){let p=0,q=0;for(let j=1;j<=i;j++){
      p+=j*x[j]*c[i-j];q-=j*x[j]*s[i-j];
    }s.push(p/i);c.push(q/i);}return [s,c];}
  const sum=(x,y)=>x.map((v,i)=>add(v,y[i])), prod=(x,y)=>x.map(v=>mul(v,y)),
    inner=(x,y)=>x.reduce((s,v,i)=>add(s,mul(v,y[i])),constP(0)),
    wedge=(x,y)=>[0,1,2].map(i=>sub(mul(x[(i+1)%3],y[(i+2)%3]),mul(x[(i+2)%3],y[(i+1)%3]))),
    deriv=x=>[x[1],2*x[2],3*x[3],4*x[4],0];
  const angle=[u,1,0,0,0];let theta=constP(rim.support(coeff,f,u).theta);
  for(let j=0;j<4;j++){
    let r=num(sub(theta,angle),f),rho=constP(f);
    coeff.forEach((v,i)=>{const k=2*(i+1),[s,c]=trig(num(theta,k));
      r=add(r,num(s,v/k));rho=add(rho,num(c,v));});
    theta=sub(theta,div(r,rho));
  }
  const [st,ct]=trig(theta),[sz,cz]=trig(num(trig(num(angle,3))[0],a));
  const T=[num(mul(cz,st),-1),mul(cz,ct),sz],Tp=T.map(deriv),Tpp=Tp.map(deriv);
  const speed=sqrt(inner(Tp,Tp)),N=Tp.map(x=>div(x,speed)),B=wedge(T,N);
  const tau=div(inner(wedge(T,Tp),Tpp),num(mul(speed,speed),f));
  const L=div(add(constP(K),mul(tau,tau)),num(speed,1/f));
  const V=prod(B,constP(W)),A=sum(prod(B,constP(DW)),prod(N,num(L,W*W)));
  const derivatives=x=>[0,1,2].map(j=>x.map(v=>v[j]*(j===2?2:1)));
  return [[position(u,a),T.map(x=>f*x[0]),T.map(x=>f*x[1])],derivatives(V),derivatives(A)];
}

module.exports={coeff,f,K,tangent,position,actual,frameState,trace,check};
if(require.main===module)console.log(JSON.stringify(check(Number(process.argv[2]||256),Number(process.argv[3]||.006))));
