/* W585 physical long-port reconstruction. This finite-difference diagnostic uses
 * the fixed numerical coefficients of the R341 radius moments. The exact theorem
 * uses the true R341 moments. See the long-transmission note for those bounds.
 */
"use strict";
const lowCurvature = .63;
const sectorHalfAngle = Math.PI / 3;
const sector = 2 * sectorHalfAngle;
const endS = .781;

function smoothstep(v, low, high) {
  const t = (v-low)/(high-low);
  if(t<=0)return 0;
  if(t>=1)return 1;
  return t**3*(10+t*(-15+6*t));
}

function inletRadius(v) {
  return .16+(1/lowCurvature-.16)*(1-smoothstep(v,.585,.593))
    + .017218290312541493*smoothstep(v,.593,.608)*(1-smoothstep(v,.750,.765))
    + .2743018775855482*smoothstep(v,.900,.930);
}

const a=.4, width=.006, c0=.0192, p0=.00256, f0=1.000256;
const third=(1.44-c0)/width;
const f1=f0+p0*width+c0*width**2/2+third*width**3/6;
const p1=p0+c0*width+third*width**2/2;
const mu=Math.sqrt(1.44/f1);

function profile(s) {
  if(s<=a){
    const f=1+.01*s**4;
    return [f,.04*s**3/f,.12*s*s/f];
  }
  const y=s-a;
  if(y<=width){
    const f=f0+p0*y+c0*y*y/2+third*y**3/6;
    return [f,(p0+c0*y+third*y*y/2)/f,(c0+third*y)/f];
  }
  const t=mu*(y-width);
  const f=f1*Math.cosh(t)+p1*Math.sinh(t)/mu;
  return [f,(f1*mu*Math.sinh(t)+p1*Math.cosh(t))/f,mu*mu];
}

function inletTable(n) {
  const cells=131072, dv=sectorHalfAngle/cells, length=new Float64Array(cells+1);
  for(let i=0;i<cells;i++){
    length[i+1]=length[i]+dv*(inletRadius(i*dv)+4*inletRadius((i+.5)*dv)+inletRadius((i+1)*dv))/6;
  }
  const r=new Float64Array(n);
  for(let i=0;i<n;i++){
    const u=Math.min(i,n-i)*sector/n;
    let left=0,right=cells;
    while(right-left>1){
      const mid=(left+right)>>1;
      if(length[mid]<u)left=mid;
      else right=mid;
    }
    const v=dv*(left+(u-length[left])/(length[right]-length[left]));
    r[i]=inletRadius(v);
  }
  return r;
}

function solve(fullAngleNodes=6144,dissipation=.2,stepFactor=1.75,outputRows=192){
  if(!Number.isInteger(fullAngleNodes)||fullAngleNodes%6||fullAngleNodes<96)throw Error("Use a multiple of six >= 96.");
  const n=fullAngleNodes/3, du=sector/n, size=2*n+3;
  const z=new Float64Array(size), tmp=new Float64Array(size);
  const stages=Array.from({length:4},()=>new Float64Array(size));
  const neighbors=[-3,-2,-1,1,2,3].map(offset=>Int32Array.from({length:n},(_,i)=>(i+n+offset)%n));
  z.set(inletTable(n),n);
  z[2*n+1]=.9029504732703;
  // State is [b(u),q(u),meridian tilt on the symmetry axis,axis X,axis Z].
  function rhs(s,state,out) {
    const [f,logDerivative,mu2]=profile(s), scale=1/(60*du);
    const viscosity=dissipation*Math.sqrt(Math.max(mu2,0))*1.7/(64*du*f);
    for(let i=0;i<n;i++){
      const l3=neighbors[0][i], l2=neighbors[1][i], l1=neighbors[2][i];
      const r1=neighbors[3][i], r2=neighbors[4][i], r3=neighbors[5][i];
      const b=state[i],q=state[n+i];
      const bu=scale*(-state[l3]+9*state[l2]-45*state[l1]+45*state[r1]-9*state[r2]+state[r3]);
      const qu=scale*(-state[n+l3]+9*state[n+l2]-45*state[n+l1]+45*state[n+r1]-9*state[n+r2]+state[n+r3]);
      const db6=state[l3]-6*state[l2]+15*state[l1]-20*b+15*state[r1]-6*state[r2]+state[r3];
      const dq6=state[n+l3]-6*state[n+l2]+15*state[n+l1]-20*q+15*state[n+r1]-6*state[n+r2]+state[n+r3];
      out[i]=(b*bu-mu2*q*qu)/f-logDerivative*b*(1+b*b-mu2*q*q)+viscosity*db6;
      out[n+i]=(b*qu-q*bu)/f+logDerivative*q*(1-b*b+mu2*q*q)+viscosity*dq6;
    }
    const tilt=state[2*n];
    out[2*n]=mu2*state[n]-state[0]**2/state[n];
    out[2*n+1]=Math.sin(tilt);
    out[2*n+2]=Math.cos(tilt);
  }
  for(const [start,end,speed] of [[0,a,.225],[a,a+width,2],[a+width,endS,4.9]]){
    const steps=Math.max(1,Math.ceil((end-start)*speed*stepFactor/du)), dt=(end-start)/steps;
    for(let i=0;i<steps;i++){
      const s=start+i*dt;
      rhs(s,z,stages[0]);
      for(let j=0;j<size;j++)tmp[j]=z[j]+dt*stages[0][j]/2;
      rhs(s+dt/2,tmp,stages[1]);
      for(let j=0;j<size;j++)tmp[j]=z[j]+dt*stages[1][j]/2;
      rhs(s+dt/2,tmp,stages[2]);
      for(let j=0;j<size;j++)tmp[j]=z[j]+dt*stages[2][j];
      rhs(s+dt,tmp,stages[3]);
      for(let j=0;j<size;j++)z[j]+=dt*(stages[0][j]+2*stages[1][j]+2*stages[2][j]+stages[3][j])/6;
    }
  }
  return rebuildRing(n,du,z,fullAngleNodes,dissipation,stepFactor,outputRows);
}

function rebuildRing(n,du,z,fullAngleNodes,dissipation,stepFactor,outputRows) {
  const [f,h,mu2]=profile(endS), p=h*f, tilt=z[2*n];
  const w=[z[2*n+1],0,z[2*n+2],Math.sin(tilt),0,Math.cos(tilt),
           0,1,0,-Math.cos(tilt),0,Math.sin(tilt)];
  const initial=w.slice(), temporary=new Float64Array(12);
  const stages=Array.from({length:4},()=>new Float64Array(12));
  function angular(frame,b,q,out){
    const nn=1/q,mm=b*nn;
    for(let j=0;j<3;j++){
      out[j]=f*frame[6+j];
      out[3+j]=p*frame[6+j]+f*mm*frame[9+j];
      out[6+j]=-p*frame[3+j]+f*nn*frame[9+j];
      out[9+j]=-f*mm*frame[3+j]-f*nn*frame[6+j];
    }
  }
  const rows=[];
  let derivativeBmin=Infinity,derivativeBmax=-Infinity,qmin=Infinity,qmax=0,absB=0;
  let kmax=0, zmin=Infinity,zmax=-Infinity,rmin=Infinity,rmax=0,support=Infinity;
  const stride=outputRows<0?1:Math.max(1,Math.floor(n/Math.max(1,outputRows)));
  for(let i=0;i<n;i++){
    const i1=(i+1)%n,i2=(i+2)%n,im=(i+n-1)%n;
    const b=z[i],q=z[n+i],b1=z[i1],q1=z[n+i1];
    const bm=(9*(b+b1)-z[im]-z[i2])/16, qm=(9*(q+q1)-z[n+im]-z[n+i2])/16;
    const bp=(b1-z[im])/(2*du),H=((1+b*b)/q-mu2*q)/2,r=Math.hypot(w[0],w[1]);
    qmin=Math.min(qmin,q);qmax=Math.max(qmax,q);absB=Math.max(absB,Math.abs(b));
    derivativeBmin=Math.min(derivativeBmin,bp);derivativeBmax=Math.max(derivativeBmax,bp);
    kmax=Math.max(kmax,Math.abs(H)+Math.sqrt(H*H+mu2));
    zmin=Math.min(zmin,w[2]);zmax=Math.max(zmax,w[2]);rmin=Math.min(rmin,r);rmax=Math.max(rmax,r);
    support=Math.min(support,-w[0]*w[9]-w[1]*w[10]-w[2]*w[11]);
    if(outputRows!==0&&(i%stride===0||i===n/2))rows.push([i*du,...w,b,q]);
    angular(w,b,q,stages[0]);
    for(let j=0;j<12;j++)temporary[j]=w[j]+du*stages[0][j]/2;
    angular(temporary,bm,qm,stages[1]);
    for(let j=0;j<12;j++)temporary[j]=w[j]+du*stages[1][j]/2;
    angular(temporary,bm,qm,stages[2]);
    for(let j=0;j<12;j++)temporary[j]=w[j]+du*stages[2][j];
    angular(temporary,b1,q1,stages[3]);
    for(let j=0;j<12;j++)w[j]+=du*(stages[0][j]+2*stages[1][j]+2*stages[2][j]+stages[3][j])/6;
  }
  let closure=0;
  const co=Math.cos(sector),si=Math.sin(sector);
  for(let j=0;j<12;j+=3){
    closure=Math.max(closure,Math.abs(w[j]-co*initial[j]+si*initial[j+1]),
      Math.abs(w[j+1]-si*initial[j]-co*initial[j+1]),Math.abs(w[j+2]-initial[j+2]));
  }
  return {fullAngleNodes,dissipation,stepFactor,endS,f,p,mu2,axisTilt:tilt,axisXYZ:initial.slice(0,3),
    qAxis:z[n],circularQ:f/Math.sqrt(lowCurvature**2-p*p),qmin,qmax,absB,
    derivativeBmin,derivativeBmax,kmax,zmin,zmax,rmin,rmax,support,sectorClosure:closure,
    rowColumns:["u","Xx","Xy","Xz","e1x","e1y","e1z","e2x","e2y","e2z","Nx","Ny","Nz","b","q"],rows};
}
if(typeof module!=="undefined")module.exports={solve,profile};
if(typeof require!=="undefined"&&require.main===module){
  const [count,ko,dt,output]=process.argv.slice(2);
  const report=solve(Number(count||6144),Number(ko||.2),Number(dt||1.75),output?-1:0);
  if(output)require("fs").writeFileSync(output,JSON.stringify(report)+"\n",{flag:"wx"});
  const {rows,...summary}=report;
  process.stdout.write(JSON.stringify(summary,null,2)+"\n");
}
