'use strict';

// Numerical continuation of the periodic Cauchy data at the R433 inlet.
// The state contains real Cartesian positions and an orthonormal moving frame.
// The reference is the original R395 fixed metric; no angular mean is refitted.
const b = (-.3883029695-.3883029692)/2, d=.045, radius=1.12, amp=radius**4;
let origin=1; let coeff=[.30,-.07,0];
function basic(v) {
  const w=Math.sqrt(2-v*v),y=v*w,t=1-v*v;
  const yd=2*t/w,ydd=2*v*t/w**3-4*v/w;
  const r=radius+.75*y+b*y**6,ry=.75+6*b*y**5;
  const rv=ry*yd,rw=ry*ydd+30*b*y**4*yd**2;
  let F,Fv,Fw,beta,alpha;
  if (v<d) {
    const x=v/d,qa=1-x+2*x*x/7,qb=5-6*x+2*x*x,qc=20-30*x+12*x*x;
    F=d*d*x**5*qa;Fv=d*x**4*qb;Fw=x**3*qc;
    beta=v*qa/qb;alpha=qa*qc/(qb*qb);
  } else {
    F=v*v-d*v+2*d*d/7;Fv=2*v-d;Fw=2;
    beta=F/Fv;alpha=F*Fw/(Fv*Fv);
  }
  return {r,rv,rw,F,Fv,Fw,beta,A:8*(rv*alpha-rw*beta)/r};
}
function rk(v,state,h,rate) {
  const a=rate(v,state);
  const second=state.map((x,j)=>x+h*a[j]/2);
  const z=rate(v+h/2,second);
  const third=state.map((x,j)=>x+h*z[j]/2);
  const c=rate(v+h/2,third);
  const fourth=state.map((x,j)=>x+h*c[j]);
  const e=rate(v+h,fourth);
  return state.map((x,j)=>x+h*(a[j]+2*z[j]+2*c[j]+e[j])/6);
}
function inletShooting(radialOrder,end=origin) {
  const start=d*2**-22;
  const v0=basic(0), p=1+v0.A*start, avg=1+v0.A*start*5/6;
  let state=[p,basic(start).F*avg];
  const rate=(v,x)=>{const z=basic(v);return [z.A*x[1]/z.F,z.Fv*x[0]]};
  let v=start;
  while(v<end) {
    const target=v<d ? Math.min(d,end) : end;
    const h=Math.min(target-v,Math.max(v/8,1e-12),.56/radialOrder);
    state=rk(v,state,h,rate);v+=h;
  }
  return state;
}
function metric(v,p,s) {
  const z=basic(v), {r,rv,rw,F,Fv,Fw,beta}=z, avg=s/F,dp=z.A*avg;
  const B=-1.25*amp*s,Bv=-1.25*amp*Fv*p,Bw=-1.25*amp*(Fw*p+Fv*dp);
  const C=amp/3*(r*p+8*rv*beta*avg),Cv=3*amp*rv*p,Cw=3*amp*(rw*p+rv*dp);
  const zv=-1.25*Fv,zw=-1.25*Fw, ep=1/320000;
  const e=rv*rv+zv*zv+ep*(10*Bv*Bv+Cv*Cv), g=r*r+ep*(64*B*B+9*C*C);
  const ed=2*(rv*rw+zv*zw+ep*(10*Bv*Bw+Cv*Cw));
  const gd=2*(r*rv+ep*(64*B*Bv+9*C*Cv));
  const gdd=2*(rv*rv+r*rw+ep*(64*(Bv*Bv+B*Bw)+9*(Cv*Cv+C*Cw)));
  return {f:Math.sqrt(g),fp:gd/(2*Math.sqrt(e*g)),w:Math.sqrt(e),wv:ed/(2*Math.sqrt(e)),
    K:(gd*gd/(4*e*g)-gdd/(2*e)+gd*ed/(4*e*e))/g, dp, ds:Fv*p};
}
function derivative(n) {
  const w=new Float64Array(n);
  for(let j=1;j<n;j++)w[j]=.5*((j%2)?-1:1)/Math.tan(Math.PI*j/n);
  return function(values) {
    const out=new Float64Array(n);
    for(let i=0;i<n;i++)for(let j=0;j<n;j++)out[i]+=w[(i-j+n)%n]*values[j];
    return out;
  };
}
function initialize(n,p,s) {
  const g=metric(origin,p,s),k=origin===1 ? 0 : g.fp/g.f, y=new Float64Array(2+14*n);
  y[0]=p;y[1]=s;
  for(let j=0;j<n;j++){
    const u=2*Math.PI*j/n;
    const each=(t,f)=>coeff.reduce((z,x,i)=>z+f(2*(i+1),x,t),0);
    const rho=t=>g.f+each(t,(k,c,t)=>c*Math.cos(k*t));
    let t=u;
    for(let i=0;i<8;i++)t-=(g.f*(t-u)+each(t,(k,c,t)=>c*Math.sin(k*t)/k))/rho(t);
    const a=Math.cos(t),b=Math.sin(t),rh=rho(t);
    const rd=each(t,(k,c,t)=>-k*c*Math.sin(k*t));
    const h=g.f+each(t,(k,c,t)=>c*Math.cos(k*t)/(1-k*k));
    const hp=each(t,(k,c,t)=>-k*c*Math.sin(k*t)/(1-k*k));
    const c=-k*rh, z=Math.sqrt(1-c*c);
    const values=[-k*rd/(rh*z),z/rh, h*a-hp*b,h*b+hp*a,0, -c*a,-c*b,z, -b,a,0, -z*a,-z*b,-c];
    for(let i=0;i<14;i++)y[2+i*n+j]=values[i];
  }
  return y;
}
function field(n,du) {
  return function(v,state){
    const g=metric(v,state[0],state[1]), de=new Float64Array(state.length);
    const M=state.subarray(2,2+n),N=state.subarray(2+n,2+2*n);
    const L=M.map((x,i)=>(g.K+x*x)/N[i]), Lu=du(L),Mu=du(M);
    de[0]=g.dp;de[1]=g.ds;
    for(let j=0;j<n;j++){
      de[2+j]=g.w*(Lu[j]/g.f-2*g.fp/g.f*M[j]);
      de[2+n+j]=g.w*(Mu[j]/g.f+g.fp/g.f*(L[j]-N[j]));
      for(let a=0;a<3;a++){
        const pos=2+(2+a)*n+j,e1=pos+3*n,e2=pos+6*n,nor=pos+9*n;
        de[pos]=g.w*state[e1];
        de[e1]=g.w*L[j]*state[nor];de[e2]=g.w*M[j]*state[nor];
        de[nor]=-g.w*(L[j]*state[e1]+M[j]*state[e2]);
      }
    }
    return de;
  };
}
function observe(n,v,state,du) {
  const g=metric(v,state[0],state[1]);
  const U=[0,1,2].map(a=>du(state.subarray(2+(2+a)*n,2+(3+a)*n)));
  const D=U.map(du), mixed=[0,1,2].map(a=>du(state.subarray(2+(5+a)*n,2+(6+a)*n)));
  let gram=0,shape=0,lowestN=1e9,actualK=0;
  for(let j=0;j<n;j++){
    const m=state[2+j],nn=state[2+n+j],l=(g.K+m*m)/nn;
    lowestN=Math.min(lowestN,nn);
    shape=Math.max(shape,(l+nn+Math.hypot(l-nn,2*m))/2);
    const V=[0,1,2].map(a=>state[2+(5+a)*n+j]);
    const UU=U.map(col=>col[j]), C=V.map((_,a)=>V[(a+1)%3]*UU[(a+2)%3]-V[(a+2)%3]*UU[(a+1)%3]);
    const norm=Math.hypot(...C),normal=C.map(c=>c/norm);
    const dot=(v,w)=>v.reduce((r,s,i)=>r+s*w[i],0);
    const E=dot(V,V),F=dot(V,UU),G=dot(UU,UU), a=E-1,b=F/g.f,d=G/(g.f*g.f)-1;
    gram=Math.max(gram,(Math.abs(a+d)+Math.hypot(a-d,2*b))/2);
    const l0=l*dot(normal,V.map((_,a)=>state[2+(11+a)*n+j]));
    const m0=dot(normal,mixed.map(c=>c[j])),n0=dot(normal,D.map(c=>c[j]));
    const det=E*G-F*F,tr=(l0*G+n0*E-2*F*m0)/det,prod=(l0*n0-m0*m0)/det;
    actualK=Math.max(actualK,(Math.abs(tr)+Math.sqrt(Math.max(0,tr*tr-4*prod)))/2);
  }
  return {v,gram,frame_k:shape,position_k:actualK,normal_min:lowestN};
}
function continueSide(n,panels,delta) {
  if (!Number.isSafeInteger(n)||n<16||n%2 || !Number.isSafeInteger(panels)||panels<1)throw Error('grid');
  const p=inletShooting(4096),du=derivative(n),rate=field(n,du);
  let state=initialize(n,...p),v=origin;
  const output=[observe(n,v,state,du)];
  let maxNorm=0,maxR=0,maxHeight=0;
  for(let j=1;j<=panels;j++){
    const next=j===panels ? origin+delta : origin+delta*j/panels;
    state=rk(v,state,next-v,rate);v=next;
    for(let i=0;i<n;i++) {
      const r=Math.hypot(state[2+2*n+i],state[2+3*n+i]),h=Math.abs(state[2+4*n+i]);
      maxNorm=Math.max(maxNorm,Math.hypot(r,h));maxR=Math.max(maxR,r);maxHeight=Math.max(maxHeight,h);
    }
    if(j%Math.max(1,Math.floor(panels/32))===0 || j===panels)output.push(observe(n,v,state,du));
  }
  return {levels:output,maxNorm,maxR,maxHeight};
}
function solve({start=1,amplitudes=[.2805,.058,0],angles=96,panels=224,delta=-.46}) {
  origin=start;
  coeff=amplitudes.slice();
  if (!Number.isFinite(origin)||!Number.isFinite(delta)||origin<=d||origin>1||origin+delta<=d||origin+delta>1)
    throw Error('both radial ends must lie in the original outer chart above the germ');
  if (!coeff.length||!coeff.every(Number.isFinite)) throw Error('finite even-harmonic amplitudes required');
  const levels=continueSide(angles,panels,delta);
  const displacement=Math.abs(2*coeff.reduce((sum,c,i)=>sum+((i%2===0)?c/((2*i+2)**2-1):0),0));
  return {start,delta,angles,panels,amplitudes:coeff,material_pair_bound:displacement,...levels};
}
if(require.main===module) {
  const amplitudes=process.argv[2]?process.argv[2].split(',').map(Number):[.2805,.058,0];
  console.log(JSON.stringify(solve({amplitudes,angles:Number(process.argv[3]||96),
    panels:Number(process.argv[4]||224),delta:Number(process.argv[5]||-.46),start:Number(process.argv[6]||1)}),null,2));
}
module.exports={solve,metric,basic,inletShooting,derivative,observe,field,initialize,rk};
