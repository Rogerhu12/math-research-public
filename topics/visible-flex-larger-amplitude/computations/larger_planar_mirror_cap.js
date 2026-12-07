"use strict";
/** Planar-reflected caps on a prescribed radial metric. The cap solves the scalar Darboux equation, the collar solves all retained Gauss-Codazzi coefficients, and the rim imposes zero mixed second form. All diagnostics below are sampled. */
const core=require('./larger_s4_cap_lobatto.js');
const {bvpSolve,paraInspect}=core;
function linSolve(A,b){
  A=A.map((r,i)=>[...r,b[i]]);
  let n=b.length;
  for(let i=0;i<n;i++){
    let best=i;
    for(let k=i+1;k<n;k++)if(Math.abs(A[k][i])>Math.abs(A[best][i]))best=k;
    [A[best],A[i]]=[A[i],A[best]];
    if(Math.abs(A[i][i])<1e-17)throw Error('singular linearization');
    for(let k=i+1;k<n;k++){
      let z=A[k][i]/A[i][i];
      for(let j=i+1;j<=n;j++)A[k][j]-=z*A[i][j];
    }
  }
  let u=Array(n);
  for(let i=n-1;i>=0;i--){
    let v=A[i][n];
    for(let j=i+1;j<n;j++)v-=A[i][j]*u[j];
    u[i]=v/A[i][i];
  }
  return u;
}

/** On the intrinsic paraboloid g = (1+k²r²) dr² + r² dq², solve the scalar Darboux equation for axial height. The base height kr²/2 and cosine-polynomial perturbations have the prescribed Dirichlet rim coefficients. Derivatives are expressed in the orthonormal radial and hoop frame. */
function parabCap(j,nr,k){
  let n=j+1,S=nr*n;
  function packet(t){
    let r=Math.sqrt(t),{f2,d,K,base}=k.disk(t),f=Math.sqrt(f2);
    function col(j,v,vp,vpp){
      let m=2*j,first=j*v+t*vp,second=j*(j-1)*v+2*j*t*vp+t*t*vpp,rad=t**(j-1);
      return [rad*((2-2*d)*first+4*second)/f2,rad*m*(v-2*first)/f,rad*(2*first/f2-m*m*v),2*r*rad*first/f,-m*r*rad*v];
    }
    let basis=[],edge=[];
    for(let j0=0;j0<=j;j0++){
      if(j0)edge.push([j0,col(j0,1,0,0)]);
      for(let h=0;h<nr;h++){
        let v=t**h*(1-t),vp=(h?h*t**(h-1)*(1-t):0)-t**h,vpp=(h>=2?h*(h-1)*t**(h-2)*(1-t):0)-(h?2*h*t**(h-1):0);
        basis.push([j0,col(j0,v,vp,vpp)]);
      }
    }
    return {
      t,K,base,basis,edge
    };
  }
  const slots=Array.from({
    length:nr
  },(_,i)=>packet(.5*(1-Math.cos(Math.PI*(i+.5)/nr)))),end=packet(1);
  function field(pt,H,U,C,F){
    let [A,B,D,G,L]=pt.base;
    for(let which=0;which<2;which++){
      let ar=which?pt.edge:pt.basis, am=which?H:U;
      for(let ij=0;ij<ar.length;ij++){
        let [k,col]=ar[ij],z=am[ij];
        A+=z*col[0]*C[k];
        B+=z*col[1]*F[k];
        D+=z*col[2]*C[k];
        G+=z*col[3]*C[k];
        L+=z*col[4]*F[k];
      }
    }
    return [A,B,D,G,L];
  }
  
/** Compute angular Fourier coefficients of the quadratic Darboux residual and its Jacobian by exact mode convolution. This avoids subtracting the rotational degree-zero background before dividing by a small origin power in higher modes. */
function residual(H,U,der) {
    let f=Array(S).fill(0),J=der?Array.from({
      length:S
    },()=>Array(S).fill(0)):null;
    for(let h=0;h<nr;h++){
      let pt=slots[h],K=pt.K,fields=Array.from({
        length:n
      },(_,i)=>i?Array(5).fill(0):pt.base.slice());
      for(const [terms,amplitudes] of [[pt.basis,U],[pt.edge,H]]){
        for(let c=0;c<terms.length;c++){
          let [u,co]=terms[c],v=amplitudes[c];
          for(let i=0;i<5;i++)fields[u][i]+=v*co[i];
        }
      }
      for(let i=0;i<n;i++)for(let j=0;j<n;j++){
        let x=fields[i],y=fields[j],a=.5*(x[0]*y[2]+K*x[3]*y[3]),b=.5*(-x[1]*y[1]+K*x[4]*y[4]);
        f[h*n+Math.abs(i-j)]+=a+b;
        if(i+j<n)f[h*n+i+j]+=a-b;
      }
      f[h*n]-=K;
      if(der){
        for(let c=0;c<S;c++){
          let [i,dx]=pt.basis[c];
          for(let j=0;j<n;j++){
            let y=fields[j],a=.5*(dx[0]*y[2]+dx[2]*y[0]+2*K*dx[3]*y[3]),b=-dx[1]*y[1]+K*dx[4]*y[4];
            J[h*n+Math.abs(i-j)][c]+=a+b;
            if(i+j<n)J[h*n+i+j][c]+=a-b;
          }
        }
      }
      for(let i=0;i<n;i++){
        let scale=pt.t**Math.max(0,i-1),row=h*n+i;
        f[row]/=scale;
        if(der)for(let c=0;c<S;c++)J[row][c]/=scale;
      }
    }
    return [f,J];
  }
  function solve(H){
    let U=Array(S).fill(0);
    for(let i=0;i<10;i++){
      let [f,J]=residual(H,U,true),mx=Math.max(...f.map(Math.abs));
      if(mx<2e-15)break;
      let v=linSolve(J,f.map(z=>-z)),ok=false;
      for(let a=1;a>=.015625;a*=.5){
        let V=U.map((q,i)=>q+a*v[i]);
        if(Math.max(...residual(H,V,false)[0].map(Math.abs))<mx){
          U=V;
          ok=true;
          break;
        }
      }
      if(!ok)break;
    }
    let defect=Math.max(...residual(H,U,false)[0].map(Math.abs));
    if(defect>1.e-9)throw Error('cap residual '+defect);
    return {
      defect,trace(x,q){
        let pt=packet(Math.max(x*x,1.e-14)),C=Array.from({
          length:n
        },(_,i)=>Math.cos(2*i*q)),F=Array.from({
          length:n
        },(_,i)=>Math.sin(2*i*q)),[A,B,D,G,L]=field(pt,H,U,C,F),den=Math.sqrt(1-G*G-L*L);
        return [-A/den,B/den,-D/den,G,L];
      },meanHeight:U[0],U
    };
  }
  return solve;
}


/** Integrate the Cartesian Darboux frame from the pole to the waist. Reflect in the horizontal waist plane and compare full angular frame, Gram and orbit samples. */
function paraWorld(cfg,sol,kk,sub=3,Q=64,fixedApex=sol.p[0]) {
  if(Q%4)throw Error("quadrature must be divisible by four");
  const pp=cfg.prep(sol.p),cap=pp.cap;
  const angles=Array.from({
    length:Q
  },(_,i)=>i*2*Math.PI/Q),rm=(i)=>((i%Q)+Q)%Q;
  let frm=angles.map(a=>[0,0,cap.meanHeight,Math.cos(a),Math.sin(a),0,-Math.sin(a),Math.cos(a),0,0,0,-1]);
  let gram=0,shoulderGram=0,capGram=0,anisotropy=0,cloud=[],last;
  function rate(F,dat){
    let [h,l,v]=dat,d=Array(12);
    for(let i=0;i<3;i++){
      d[i]=h*F[3+i];
      d[3+i]=h*l*F[9+i];
      d[6+i]=-h*v*F[9+i];
      d[9+i]=h*(-l*F[3+i]+v*F[6+i]);
    }
    return d;
  }
  function rk(F,d){
    let a=rate(F,d[0]),b=rate(F.map((v,i)=>v+a[i]/2),d[1]),c=rate(F.map((v,i)=>v+b[i]/2),d[1]),e=rate(F.map((v,i)=>v+c[i]),d[2]);
    return F.map((v,i)=>v+(a[i]+2*b[i]+2*c[i]+e[i])/6);
  }
  let diff=Array.from({
    length:Q
  },(_,i)=>i===0||2*i===Q?0:.5*((i%2)?-1:1)/Math.tan(Math.PI*i/Q));
  function probe(r){
    if(r<1e-7)return 0;
    let mx=0;
    for(let k=0;k<Q;k++){
      let a=frm[k],ray=Math.hypot(a[0],a[1]),other=frm[rm(k+Q/4)];
      anisotropy=Math.max(anisotropy,Math.abs(ray-Math.hypot(other[0],other[1])));
      let x=[0,0,0];
      for(let h=1;h<Q;h++){
        let f=frm[rm(k-h)],c=diff[h]/r;
        for(let i=0;i<3;i++)x[i]+=c*f[i];
      }
      let gg=x.reduce((s,v)=>s+v*v,-1),gf=x.reduce((s,v,i)=>s+v*a[3+i],0);
      mx=Math.max(mx,Math.abs(gg)/2+Math.hypot(gg/2,gf));
    }
    return mx;
  }
  let nd=60;
  for(let i=0;i<nd;i++){
    for(let q=0;q<Q;q++){
      let dat=[i,i+.5,i+1].map(s=>{
        let x=s/nd,[l,v,n]=cap.trace(x,angles[q]);
        return [Math.sqrt(kk.disk(x*x).f2)/nd,l,v];
      });
      frm[q]=rk(frm[q],dat);
    }
    if(i%4===3||i===nd-1){
      capGram=Math.max(capGram,probe((i+1)/nd));
      cloud.push(frm.map(r=>r.slice(0,3)));
    }
  }
  let nu=cfg.meridian(kk,fixedApex,cfg.N*sub).flatMap(s=>Array.from({
    length:(s.length-1)/2
  },(_,i)=>[s[2*i],s[2*i+1],s[2*i+2]]));
  for(let ii=0;ii<sol.Y.length-1;ii++){
    let y0=sol.Y[ii],y1=sol.Y[ii+1],k0=cfg.F(pp.data[ii][0],y0,pp).out,k1=cfg.F(pp.data[ii][2],y1,pp).out;
    function interp(t){
      return y0.map((z,i)=>(1+2*t)*(1-t)**2*z+t*(1-t)**2*k0[i]+t*t*(3-2*t)*y1[i]-t*t*(1-t)*k1[i]);
    }
    for(let jj=0;jj<sub;jj++){
      let dat=nu[ii*sub+jj],ys=[interp(jj/sub),interp((jj+.5)/sub),interp((jj+1)/sub)];
      for(let q=0;q<Q;q++){
        let a=angles[q],d=ys.map((y,i)=>{
          let n=y[0],v=0;
          for(let u=1;u<=cfg.j;u++){
            n+=y[u]*Math.cos(2*u*a);
            v+=y[cfg.j+u]*Math.sin(2*u*a);
          }
          return [dat[i][0],(dat[i][3]+v*v)/n,v];
        });
        frm[q]=rk(frm[q],d);
      }
      last=dat[2][1];
    }
    shoulderGram=Math.max(shoulderGram,probe(last));
    cloud.push(frm.map(r=>r.slice(0,3)));
  }
  let z0=frm.reduce((s,f)=>s+f[2]/Q,0),seam=0,frame=0,diskz=0;
  function R(v,i){
    return [v[i],v[i+1],-v[i+2]];
  }
  for(let q=0;q<Q;q++){
    let a=frm[q],b=frm[q],v=R(a,0);
    v[2]+=2*z0;
    seam=Math.max(seam,Math.hypot(...v.map((z,i)=>z-b[i])));
    for(let id=1;id<=3;id++){
      let d=R(a,3*id),sg=id===1?-1:1;
      frame=Math.max(frame,Math.hypot(...d.map((z,i)=>z-sg*b[3*id+i])));
    }
  }
  let Rmax=0,Dlow=0;
  for(let ri of cloud)for(let f of ri)Rmax=Math.max(Rmax,Math.hypot(f[0],f[1],f[2]-z0));
  for(let i=0;i<52;i++){
    let vz=(2*i+1)/52-1,ph=i*2.39996322972865,vr=Math.sqrt(1-vz*vz),vx=vr*Math.cos(ph),vy=vr*Math.sin(ph),lo=Infinity,hi=-Infinity;
    for(let ri of cloud)for(let f of ri){
      let z=f[2]-z0,x=vx*f[0]+vy*f[1]+vz*z,y=vx*f[0]+vy*f[1]-vz*z;
      lo=Math.min(lo,x,y);
      hi=Math.max(hi,x,y);
    }
    Dlow=Math.max(Dlow,hi-lo);
  }
  let orbitGap=0,orbitAt=null;for(let ir=0;ir<cloud.length;ir++){let ring=cloud[ir];for(let i=0;i<Q;i++){let a=ring[i],b=ring[(i+Q/4)%Q],xx=b[1],yy=-b[0],dot=a[0]*xx+a[1]*yy,ha=a[2]-z0,hb=b[2]-z0;let dist=Math.sqrt(Math.max(0,a[0]**2+a[1]**2+xx*xx+yy*yy-2*Math.abs(dot)+(Math.abs(ha)-Math.abs(hb))**2));if(dist>orbitGap){orbitGap=dist;orbitAt=[ir,i,ha,hb];}}}
  return {orbitGap,orbitAt,
    waistR:last,waistMeanHeight:z0,worldSeam:seam,frameSeam:frame,capGram,shoulderGram,materialRingGap:anisotropy,Dlow,Dcenter:2*Rmax
  };
}


/** Integrate the exact radial donor and interpolate its polar metric. The disk solver uses the scaled circumference radius, with the inner boundary at radius one. */
function macroDisk(a0,C,S,inner=.48,samples=512){
  const f=y=>{
    let [r,p,a]=y,u=-1/Math.sqrt(1-C*r*r),K=u*u*(u*u-a*a);
    return [p,-r*K,r>1e-8?a*(-2*u-p*(1+u*u))/r:0];
  };
  let yh=[[0,1,a0]],dy=[f(yh[0])],ds=S/samples;
  for(let i=0;i<samples;i++){
    let y=yh[i],A=dy[i],B=f(y.map((v,k)=>v+ds*A[k]/2)),D=f(y.map((v,k)=>v+ds*B[k]/2)),E=f(y.map((v,k)=>v+ds*D[k]));
    yh.push(y.map((v,k)=>v+ds*(A[k]+2*B[k]+2*D[k]+E[k])/6));
    dy.push(f(yh.at(-1)));
  }
  function state(s){
    let z=Math.min(samples,Math.max(0,s/ds)),i=Math.min(samples-1,Math.floor(z)),t=z-i;
    return yh[i].map((v,k)=>(1+2*t)*(1-t)**2*v+t*(1-t)**2*ds*dy[i][k]+t*t*(3-2*t)*yh[i+1][k]+t*t*(t-1)*ds*dy[i+1][k]);
  }
  const R=state(inner)[0], cached=new Map();
  function disk(t){
    let key=t.toPrecision(15);
    if(cached.has(key))return cached.get(key);
    let r=R*Math.sqrt(t),s=inner*Math.sqrt(t);
    for(let i=0;i<5;i++){
      let y=state(s);
      s+=(r-y[0])/y[1];
    }
    let [rr,p,a]=state(s),u=-1/Math.sqrt(1-C*rr*rr),K=u*u*(u*u-a*a),G=Math.sqrt(Math.max(0,1-p*p)),gr=r>1e-5?G/r:Math.sqrt(1-a0*a0);
    let ret={f2:1/(p*p),d:r*r*K/(p*p),K:K*R*R,base:[p*K*R/gr,0,p*R*gr,G,0]};
    cached.set(key,ret);
    return ret;
  }
  function data(s,h){
    let [r,p,a]=state(s),u=-1/Math.sqrt(1-C*r*r),K=u*u*(u*u-a*a);
    return [h/R,r/R,-p,K*R*R,Math.acos(p)];
  }
  return {a0,C,S,inner,R,state,f,disk,data};
}
/** Use the exact donor between the inner disk and the cut. The return has a prescribed radial derivative and ends at a geodesic rim. Each geometry row is [cell arclength, radius, negative radial derivative, intrinsic curvature, meridian angle]. */
function macroMetric(m,design,N){
  const {S,inner,R}=m,[W,A,B,E,F=0,G=0,H=0]=design,first=[],last=[],cut=m.state(S),startK=m.data(S,1)[3]/(R*R),pd=-cut[0]*startK,p0=cut[1];
  let r=cut[0];
  for(let i=0;i<=2*N;i++)first.push(m.data(inner+(S-inner)*i/(2*N),(S-inner)/N));
  function command(t){
    let c=Math.cos(Math.PI*t),z=Math.sin(Math.PI*t),U=1-t,amp=A+B*c+F*Math.cos(2*Math.PI*t)+G*Math.cos(3*Math.PI*t)+H*Math.cos(4*Math.PI*t),v=-Math.PI*(B*z+2*F*Math.sin(2*Math.PI*t)+3*G*Math.sin(3*Math.PI*t)+4*H*Math.sin(4*Math.PI*t));
    return [p0*(1+2*t)*U*U+W*pd*t*U*U+W*E*t*t*(t-1)+amp*z*z,
 -6*p0*t*U/W+pd*U*(1-3*t)+E*t*(3*t-2)+(v*z*z+2*Math.PI*amp*z*c)/W];
  }
  for(let i=0;i<=2*N;i++){
    let t=i/(2*N),[p,pd]=command(t);
    if(Math.abs(p)>.997)throw Error('radial slope');
    if(i)r+=W/(12*N)*(command(t-.5/N)[0]+4*command(t-.25/N)[0]+p);
    if(r<.19)throw Error('null radius');
    last.push([W/(N*R),r/R,-p,-pd/r*R*R,Math.acos(p)]);
  }
  return [first,last];
}
/** Propagate a regular infinitesimal Fourier mode through the rotational reference. The second returned coefficient is the reflected-rim mixed-curvature row. */
function linearRim(m,design,N=68,mode=1){
  let [a,c]=macroMetric(m,design,N),p=[1,-1];
  function step(d,Y){
    let [h,r,P,K,al]=d,n=-Math.sin(al)/r,h0=K/(n*n);
    return [h/r*(P*(1+h0)*Y[0]-2*mode*Y[1]),h/r*(-2*mode*h0*Y[0]+2*P*Y[1])];
  }
  function advance(T){
    for(let i=0;i<T.length-1;i+=2){
      let A=step(T[i],p),B=step(T[i+1],p.map((v,k)=>v+A[k]/2)),D=step(T[i+1],p.map((v,k)=>v+B[k]/2)),E=step(T[i+2],p.map((v,k)=>v+D[k]));
      p=p.map((v,k)=>v+(A[k]+2*B[k]+2*D[k]+E[k])/6);
    }
  }
  let init=[];
  for(let i=0;i<=2*N;i++)init.push(m.data(.002+(m.inner-.002)*i/(2*N),(m.inner-.002)/N));
  advance(init);
  advance(a);
  advance(c);
  return p;
}
/** Tune two radial coefficients until the regular rotational Fourier modes of orders two and four both have zero terminal mixed curvature. */
function doubleScreen(m,des,n=24,ids=[1,2]){
  const ok=D=>{
    try{
      let s2=linearRim(m,D,n,1),s4=linearRim(m,D,n,2),f=[s2[1]/Math.hypot(...s2),s4[1]/Math.hypot(...s4)];
      return f.every(Number.isFinite)?f:null;
    }catch(e){
      return null;
    }
  };
  let v=des.slice(),f=ok(v);
  if(!f)return null;
  for(let i=0;i<16;i++){
    let q=Math.hypot(...f);
    if(q<1e-7){
      let g=macroMetric(m,v,n).flat(),cd=0;
      for(let y of g){
        let nk=-Math.sin(y[4])/y[1],lk=y[3]/nk;
        cd=Math.max(cd,Math.abs(nk),Math.abs(lk));
      }
      return {v,f,cd:cd/m.R};
    }
    let h=3e-5,a=[],b=[];
    for(let k of ids){
      let y=v.slice(),z=v.slice();
      y[k]+=h;
      z[k]-=h;
      let pp=ok(y),mm=ok(z);
      if(!pp||!mm)return null;
      a.push((pp[0]-mm[0])/(2*h));
      b.push((pp[1]-mm[1])/(2*h));
    }
    let det=a[0]*b[1]-a[1]*b[0];
    if(Math.abs(det)<1e-10)return null;
    let dx=[(-f[0]*b[1]+f[1]*a[1])/det,(f[0]*b[0]-f[1]*a[0])/det],accept=false;
    for(let s=Math.min(1,.3/Math.max(...dx.map(Math.abs)));s>.00025;s/=2){
      let y=v.slice();
      ids.forEach((k,j)=>y[k]+=s*dx[j]);
      let p=ok(y);
      if(p&&Math.hypot(...p)<q){
        v=y;
        f=p;
        accept=true;
        break;
      }
    }
    if(!accept)return null;
  }
  return null;
}
/** Reuse the published block collocation and projected Gauss-Codazzi kernels. In the two-control system, the second radial control is a state with zero derivative and its own polar boundary value. */
function mirrorStatic(j,nr,N,m,h,fixed,meridian) {
  const both=Array.isArray(h),n0=2*j+1,Nq=10*j+16;
  const generic=core.paraStatic(j,1,N,.1,0,false);
  const capSolve=parabCap(j,nr,m),cache=new Map();
  const ph=Array.from({length:Nq},(_,i)=>2*Math.PI*i/Nq);
  const split=d=>d.flatMap(st=>Array.from({length:(st.length-1)/2},(_,i)=>[st[i*2],st[i*2+1],st[i*2+2]]));
  function prep(p) {
    const heads=both?[...h,...p.slice(2)]:[h,...p.slice(1)],key=heads.join(',');
    let cap=cache.get(key);
    if(!cap){
      cap=capSolve(heads);
      cache.set(key,cap);
    }
    const y0=Array(n0).fill(0);
    for(let a of ph){
      const [l,v,n]=cap.trace(1,a);
      for(let k=0;k<=j;k++){
        y0[k]+=(k?2:1)*Math.cos(2*k*a)*n/Nq;
        if(k)y0[j+k]+=2*Math.sin(2*k*a)*v/Nq;
      }
    }
    const design=both?p.slice(0,2):p[0],data=split(meridian(m,design,N));
    if(both){
      y0.push(p[1]);
      let step=1e-5,d2=split(meridian(m,[p[0],p[1]+step],N));
      for(let k=0;k<data.length;k++)for(let a=0;a<3;a++){
        let d=data[k][a],b=d2[k][a];
        let rates=[(b[1]-d[1])/step,(b[2]-d[2])/step,(b[3]*b[1]-d[3]*d[1])/step];
        data[k][a]=[...d,rates];
      }
    }
    return {p,y0,data,cap,wts:ph.map(()=>[1,0])};
  }
  function F(dat,y,pp,der=false){
    if(!both)return generic.F(dat,y,pp,der);
    const b=y[n0],base=pp.p[1],rate=dat[5];
    const physical=k=>{
      let off=k-base,r=dat[1]+off*rate[0];
      return [dat[0],r,dat[2]+off*rate[1],(dat[1]*dat[3]+off*rate[2])/r,dat[4]];
    };
    let result=generic.F(physical(b),y,pp,der);
    result.out.push(0);
    if(der){
      let z=1e-5,pr=generic.F(physical(b+z),y,pp).out,mr=generic.F(physical(b-z),y,pp).out;
      for(let i=0;i<n0;i++)result.V[i].push((pr[i]-mr[i])/(2*z));
      result.V.push(Array(n0+1).fill(0));
    }
    return result;
  }
  return {prep,F,n:n0+(both?1:0),k:j,N,j,nr,mask:Array.from({length:j},(_,i)=>j+i+1),fixed:false,meridian};
}

/** Form the starting array for the simultaneous two-mode branch. The last state carries the second, constant radial control. */
function twoSeed(cfg,p,m){
  let pp=cfg.prep(p),j=cfg.j,one=pp.data[0][0],Y=[],U=pp.y0.slice(),ref=d=>-Math.sin(d[4])/d[1];
  U[0]-=ref(one);
  Y.push(pp.y0.slice());
  for(let cell of pp.data){
    function fld(d,y){
      let [h,r,P,K]=d,al=K/ref(d)**2,v=Array(2*j+1).fill(0);
      v[0]=h/r*P*(1+al)*y[0];
      for(let i=1;i<=j;i++){
        v[i]=h/r*(P*(1+al)*y[i]-2*i*y[j+i]);
        v[j+i]=h/r*(-2*i*al*y[i]+2*P*y[j+i]);
      }
      return v;
    }
    let A=fld(cell[0],U),B=fld(cell[1],U.map((v,k)=>v+A[k]/2)),D=fld(cell[1],U.map((v,k)=>v+B[k]/2)),E=fld(cell[2],U.map((v,k)=>v+D[k]));
    U=U.map((v,k)=>v+(A[k]+2*B[k]+2*D[k]+E[k])/6);
    let z=U.slice();
    z[0]+=ref(cell[2]);
    Y.push(z);
  }
  return Y.map(row=>[...row.slice(0,2*j+1),p[1]]);
}
/** Fix both polar Dirichlet amplitudes, solve both radial controls and all remaining polar modes, then reconstruct the physical rays. */
function twoRun(polar,base,ratio,Hs,j=3,N=20,nr=4){
  let m=macroDisk(...polar,.45,300),z=doubleScreen(m,base,66);
  if(!z)throw Error('refined resonance');
  let D=z.v,mer=(k,s,n)=>{
    let d=D.slice();
    d[1]=s[0];
    d[2]=s[1];
    return macroMetric(m,d,n);
  },p=[D[1],D[2],...Array(j-2).fill(0)],Y;
  const test=[0,1].map(w=>{
    let cfg=mirrorStatic(j,nr,N,m,[w?0:1e-7,w?1e-7:0],false,mer);
    return twoSeed(cfg,p,m).at(-1)[w+1]/1e-7;
  });
  let factor=ratio*test[0]/test[1],out=[];
  for(let h1 of Hs){
    let h=[h1,factor*h1],cfg=mirrorStatic(j,nr,N,m,h,false,mer);
    if(!Y)Y=twoSeed(cfg,p,m);
    try{
      let sol=bvpSolve(cfg,Y,p,1.5e-10);
      Y=sol.Y;
      p=sol.p;
      let geo=paraInspect(cfg,sol),physical=paraWorld(cfg,sol,m,3,48,p.slice(0,2));
      out.push({h,p,geo,physical,max:sol.max});
    }catch(e){
      out.push({h,err:e.message});
      break;
    }
  }
  return {out,Y,p,factor,D};
}
function personalRun(a,C,S,design,Hs,j=3,N=14,nr=4,mdata=null){
  let m=macroDisk(a,C,S);
  const [W,initial,B,E,F=0,G=0,L=0]=design,mer=(k,A,n)=>macroMetric(m,[W,A,B,E,F,G,L],n);
  let lo=initial-.12,hi=initial+.12;
  const fn=p=>linearRim(m,[W,p,B,E,F,G,L])[1];
  while(fn(lo)*fn(hi)>0){
    lo-=.035;
    hi+=.035;
    if(hi-lo>1.2)throw Error('no bracketing');
  }
  for(let i=0;i<36;i++){
    let c=(hi+lo)/2;
    if(fn(c)*fn(lo)<=0)hi=c;else lo=c;
  }
  let A=(lo+hi)/2,Y,p,out=[];
  for(let h of Hs){
    let cfg=mirrorStatic(j,nr,N,m,h,false,mer);
    if(!Y){
      let z=core.paraSeed(cfg,m,A);
      Y=z.Y;
      p=z.p;
    }
    try{
      let sol=bvpSolve(cfg,Y,p,3e-10);
      Y=sol.Y;
      p=sol.p;
      let geo=paraInspect(cfg,sol),physical=paraWorld(cfg,sol,m,3,48,p[0]);
      out.push({h,A:p[0],max:sol.max,geo,physical,p:p.slice()});
    }catch(e){
      out.push({h,error:e.message});
      break;
    }
  }
  return {out,Y,p};
}
/** Continue the first polar Dirichlet amplitude using secant prediction and step reduction after an unsuccessful Newton solve. Each entry records a newly selected radial profile. */
function goMirror(polar,D,last,j=3,N=22,nr=4,keep=null,hStart=.009){
  const m=macroDisk(...polar),[W,A,B,E,F=0,G=0,H=0]=D,mer=(k,a,n)=>macroMetric(m,[W,a,B,E,F,G,H],n);
  let Y=keep?.Y,p=keep?.p,h=keep?hStart:.00025,d=.0012,old=null,records=[];
  let cfg=mirrorStatic(j,nr,N,m,h,false,mer);
  if(!Y){
    let seed=core.paraSeed(cfg,m,A);
    Y=seed.Y;
    p=seed.p;
  }
  for(let it=0;it<125;it++){
    let cur=mirrorStatic(j,nr,N,m,h,false,mer);
    let YY=Y,pp=p;
    if(old){
      let f=(h-old.at)/(old.at-old.prev);
      YY=Y.map((r,i)=>r.map((v,k)=>v+f*(v-old.Y[i][k])));
      pp=p.map((v,k)=>v+f*(v-old.p[k]));
    }
    try{
      let z=bvpSolve(cur,YY,pp,2e-10);
      let g=paraInspect(cur,z),s=paraWorld(cur,z,m,2,40,z.p[0]);
      records.push({h,a:z.p[0],p:z.p.slice(),ratio:s.orbitGap/s.Dcenter,CD:Math.max(g.shoulderC,g.capC)*s.Dcenter,gram:s.shoulderGram,seam:s.worldSeam,frame:s.frameSeam,small:g.small});
      let before=old?.at??h,prior=Y,priorp=p;
      Y=z.Y;
      p=z.p;
      old={Y:prior,p:priorp,prev:before,at:h};
      if(before===h)old=null;
      if(!old&&records.length===2){
        old={Y:prior,p:priorp,prev:records[0].h,at:h};
      }
      if(h>=last-1e-9)break;
      d=Math.min(.002,d*1.24);
      h=Math.min(last,h+d);
    }catch(e){
      let at=records.at(-1)?.h;
      if(at===undefined||d<.000025){
        records.push({h,error:e.message});
        break;
      }
      d*=.45;
      h=at+d;
    }
  }
  return {records,Y,p};
}
function liftMirrorY(Y,prior,j){
  return Y.map(y=>[...y.slice(0,prior+1),...Array(j-prior).fill(0),...y.slice(prior+1),...Array(j-prior).fill(0)]);
}
function solveLift(a,C,S,design,h,Y,p,start,last,N){
  let m=macroDisk(a,C,S),[W,A,B,E,F=0,G=0,H=0]=design,mer=(k,A,n)=>macroMetric(m,[W,A,B,E,F,G,H],n),logs=[];
  for(let j=start+1;j<=last;j++){
    let cfg=mirrorStatic(j,Math.min(6,Math.max(4,Math.floor(j*.6))),N,m,h,false,mer);
    Y=liftMirrorY(Y,j-1,j);
    p=[...p,0];
    try{
      let s=bvpSolve(cfg,Y,p,3e-10);
      Y=s.Y;
      p=s.p;
      let geo=paraInspect(cfg,s),physical=paraWorld(cfg,s,m,3,64,p[0]);
      logs.push({j,p,geo,physical});
    }catch(e){
      logs.push({j,err:e.message});
      break;
    }
  }
  return {logs,Y,p};
}
/** Replay representative selected-profile constructions. These are finite-order numerical results, with physical error separate from the projected equations. */
function replay(mode='single',j=3){
  if(mode==='double'){
    let a=[.155,.681,1.376],d=[1.073,-.252,.176,-.736,-.082,-.127,0];
    return twoRun(a,d,.22,[.00025,.0008,.0017,.003,.005,.0075],3,16,4).out;
  }
  if(mode!=='single'||![3,5].includes(j))throw Error('use single 3, single 5 or double');
  const a=[.37256759609307555,-.8985302001249214,.754360323071471],design=[1.189303297413202,-.6835006713867188,-.24571393970597696,.3050078352745011,.06803397045986456,-.0006352891634307644,-.044579783781867714];
  const init=personalRun(...a,design,[.0005,.002,.005,.009],3,18,4);
  let z=init;
  if(j>3){
    z=solveLift(...a,design,.009,init.Y,init.p,3,j,18);
    if(z.logs.at(-1).err)throw Error(z.logs.at(-1).err);
  }
  return goMirror(a,design,j===3?.02633312:.01833312,j,18,4,z,.009).records;
}
if(require.main===module){
  let [mode,level]=process.argv.slice(2);
  for(let row of replay(mode||'single',Number(level||3)))console.log(JSON.stringify(row));
}
module.exports={replay,macroDisk,macroMetric,mirrorStatic,paraWorld,linearRim,doubleScreen,goMirror};
