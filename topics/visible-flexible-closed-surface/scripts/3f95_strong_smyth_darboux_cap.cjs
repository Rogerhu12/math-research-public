#!/usr/bin/env node
'use strict';

// Nonlinear radial-support Dirichlet problem on the exact early Smyth disk.
// All inputs are analytic parameters. The program solves the scalar equation
// then integrates an actual physical frame and position on every angular ray.
// The independent first-form measurement differentiates the POSITION in u.
// The radial direction is the derivative of the position ODE, so neither a
// scalar Monge–Ampere residual nor an independently transported angular frame
// is substituted for the measured Gram. No whole-domain certificate is issued.
//
// smyth integrates the anchor CMC frame used for the scalar equations.
// diskProfiles records the scalar conformal warp and its radial derivative.
// scalarDirections evaluates disk-regular trial functions with six components
// (value, orthonormal gradient pair, orthonormal covariant Hessian triple).
// darbouxGrid assembles those tests about the physical reference disk.
// darbouxMeasure evaluates the fully nonlinear determinant and its Jacobian.
// dsolve scales and solves the symmetric positive regularized normal system.
// physicalDarboux reconstructs both native and perturbed XYZ/PVA on all rays.
function smyth(eta,xi,nu=75,nr=96){
  const phase=Array.from({
    length:nu+1
  },(_,i)=>Math.PI*i/(3*nu));
  const lam=(t,l,p)=>t===0?-eta*eta/2:-p/t-eta*eta*Math.exp(2*l)+4*xi*xi*t*t*Math.exp(-2*l);
  const h=1/nr;
  let y=0,p=0;
  const met=[];
  for(let j=0;j<nr;j++){
    const t=j*h,a=lam(t,y,p),y2=y+h*p/2,p2=p+h*a/2,b=lam(t+h/2,y2,p2);
    const y3=y+h*p2/2,p3=p+h*b/2,c=lam(t+h/2,y3,p3),y4=y+h*p3,p4=p+h*c,d=lam(t+h,y4,p4);
    met.push([y,y2,y3,y4]);
    y+=h*(p+2*p2+2*p3+p4)/6;
    p+=h*(a+2*b+2*c+d)/6;
  }
  const raw=[],sz=12;
  function rhs(Y,t,v,c,s,out){
    const f=Math.exp(v),ell=eta*f+2*xi*t*c/f,m=-2*xi*t*s/f;
    for(let k=0;k<3;k++){
      const V=Y[3+k],U=Y[6+k],N=Y[9+k];
      out[k]=f*V;
      out[k+3]=ell*N;
      out[k+6]=m*N;
      out[k+9]=-ell*V-m*U;
    }
  }
  for(const u of phase){
    const c=Math.cos(3*u),s=Math.sin(3*u);
    const Y=new Float64Array([0,0,0,1,0,0,0,1,0,0,0,1]),[a,b,v,d,t]=Array.from({
      length:5
    },()=>new Float64Array(12));
    for(let j=0;j<nr;j++){
      const z=j*h,L=met[j];
      rhs(Y,z,L[0],c,s,a);
      for(let k=0;k<sz;k++)t[k]=Y[k]+h*a[k]/2;
      rhs(t,z+h/2,L[1],c,s,b);
      for(let k=0;k<sz;k++)t[k]=Y[k]+h*b[k]/2;
      rhs(t,z+h/2,L[2],c,s,v);
      for(let k=0;k<sz;k++)t[k]=Y[k]+h*v[k];
      rhs(t,z+h,L[3],c,s,d);
      for(let k=0;k<sz;k++)Y[k]+=h*(a[k]+2*b[k]+2*v[k]+d[k])/6;
    }
    raw.push(Array.from(Y));
  }
  return {
    raw
  };
}
function diskProfiles(n=2048){
  const e=-1.86,xi=.0645,h=1/n,rhs=(t,l,p)=>t===0?-e*e/2:-p/t-e*e*Math.exp(2*l)+4*xi*xi*t*t*Math.exp(-2*l);
  let l=0,p=0;
  const data=[[0,0]];
  for(let i=0;i<n;i++){
    const t=i*h,a=rhs(t,l,p),v1=p+h*a/2,b=rhs(t+h/2,l+h*p/2,v1),v2=p+h*b/2,c=rhs(t+h/2,l+h*v1/2,v2),v3=p+h*c,d=rhs(t+h,l+h*v2,v3);
    l+=h*(p+2*v1+2*v2+v3)/6;
    p+=h*(a+2*b+2*c+d)/6;
    data.push([l,p]);
  }
  return function(z){
    const i=Math.min(n-1,Math.floor(z*n)),v=z*n-i,t=data[i],u=data[i+1],l=(1-v)*t[0]+v*u[0]+h*v*(1-v)*((1-v)*(t[1]-(u[0]-t[0])/h)-v*(u[1]-(u[0]-t[0])/h)),p=(1-v)*t[1]+v*u[1];
    return [l,p];
  }
}
function scalarDirections(t,ma,bands,forcing,warp){
  const k=3*ma,x=2*t*t-1,dx=4*t,xx=2*t,eps=t===0;
  let T=1,T1=0,T2=0,Q=0,Q1=0,Q2=0;
  const [l,p]=warp(t),a=1.994*Math.exp(l),out=[];
  const deg=forcing?1:bands;
  for(let j=0;j<deg;j++){
    const b=forcing?1:1-t*t,b1=forcing?0:-2*t,b2=forcing?0:-2,tt=forcing?1:T,tt1=forcing?0:T1,tt2=forcing?0:T2;
    const t0=t**k,t1=k===0?0:k*t**(k-1),t2=k<2?0:k*(k-1)*t**(k-2);
    const y=t0*tt*b,dy=t1*tt*b+t0*(tt1*b+tt*b1),dd=t2*tt*b+2*t1*(tt1*b+tt*b1)+t0*(tt2*b+2*tt1*b1+tt*b2);
    const g1=dy/a,g2=t===0?0:-k*y/(a*t),h1=(dd-p*dy)/(a*a),h2=t===0?0:-k*(dy-(1/t+p)*y)/(a*a*t),h3=t===0?h1:((1/t+p)*dy-k*k*y/(t*t))/(a*a);
    out.push([y,g1,g2,h1,h2,h3]);
    let z=j?2*x*T-Q:x,v=j?2*(dx*T+x*T1)-Q1:dx,w=j?2*(4*T+2*dx*T1+x*T2)-Q2:4;
    Q=T;
    Q1=T1;
    Q2=T2;
    T=z;
    T1=v;
    T2=w;
  }
  return out;
}
function controls(amplitude, frequency) {
  if (Array.isArray(amplitude)) return amplitude.map((v,i)=>[i+1,v]).filter(([,v])=>v!==0);
  return [[frequency,amplitude]];
}
function darbouxGrid(ts,nu,M,J,m0,mag,step,warp){
  const rows=[],n=(M+1)*J,R=1.994,H=1.86,C=.65,e=-1.86,xi=.0645;
  for(const t of ts){
    const disk=smyth(e*t,xi*t*t,nu,step,0),[l,p]=warp(t),v=[];
    const prescribed=controls(mag,m0).map(([m,v])=>[m,v,scalarDirections(t,m,J,true,warp)[0]]);
    for(let m=0;m<=M;m++)v.push(...scalarDirections(t,m,J,false,warp));
    for(let i=0;i<=nu;i++){
      const u=i*Math.PI/(3*nu),O=disk.raw[i],Z=[R*t*O[0],R*t*O[1],R*t*O[2]+H-C],dot=(p)=>Z[0]*O[p]+Z[1]*O[p+1]+Z[2]*O[p+2],
      h=dot(9),gr=[dot(3),dot(6)],z=2*xi*t*Math.exp(-2*l)/R,co=Math.cos(3*u),si=Math.sin(3*u),B0=[h*(e/R+z*co),-h*z*si,h*(e/R-z*co)],K=(e/R)**2-z*z;
      const ang=[];
      for(let m=0;m<=M;m++)ang.push([Math.cos(3*m*u),Math.sin(3*m*u)]);
      const B=new Float64Array(6*n),base=new Float64Array(6);
      for(let k=0;k<6;k++){
        const typ=k===2||k===4?1:0;
        for(const [m,v,forcing] of prescribed) base[k]+=v*forcing[k]*ang[m][typ];
        for(let j=0;j<n;j++)B[k*n+j]=v[j][k]*ang[Math.floor(j/J)][typ];
      }
      rows.push({
        B,base,h,gr,B0,K,t,u
      });
    }
  }
  return rows;
}
function darbouxMeasure(rows,x,normal){
  const n=x.length,H=normal?new Float64Array(n*n):null,g=normal?new Float64Array(n):null,J=new Float64Array(n);
  let max=0,rms=0,mH=100,at=null;
  for(const q of rows){
    const a=new Float64Array(q.base),B=q.B;
    for(let k=0;k<6;k++){
      let z=a[k];
      for(let i=0;i<n;i++)z+=B[k*n+i]*x[i];
      a[k]=z;
    }
    const [w,p1,p2,aa,ab,cc]=a,[a0,b0,c0]=q.B0,K=q.K,[g1,g2]=q.gr;
    const r=c0*aa+a0*cc-2*b0*ab+aa*cc-ab*ab-K*(2*w-2*g1*p1-2*g2*p2-p1*p1-p2*p2);
    const hd=q.h*q.h+2*w-2*g1*p1-2*g2*p2-p1*p1-p2*p2;
    if(Math.abs(r)>max){
      max=Math.abs(r);
      at=[q.t,q.u];
    }
    rms+=r*r;
    mH=Math.min(mH,hd);
    if(normal){
      for(let i=0;i<n;i++)J[i]=(c0+cc)*B[3*n+i]-2*(b0+ab)*B[4*n+i]+(a0+aa)*B[5*n+i]-2*K*(B[i]-(g1+p1)*B[n+i]-(g2+p2)*B[2*n+i]);
      for(let i=0;i<n;i++){
        g[i]-=J[i]*r;
        for(let j=0;j<=i;j++)H[i*n+j]+=J[i]*J[j];
      }
    }
  }
  return {
    max,rms:Math.sqrt(rms/rows.length),mH,at,H,g
  };
}
function dsolve(H,g,damp){
  const n=g.length,sc=Float64Array.from(g,(_,i)=>1/Math.sqrt(Math.max(1e-30,H[i*n+i])));
  for(let i=0;i<n;i++){
    g[i]*=sc[i];
    for(let j=0;j<=i;j++)H[i*n+j]*=sc[i]*sc[j];
    H[i*n+i]+=damp;
  }
  for(let i=0;i<n;i++)for(let j=0;j<=i;j++){
    let v=H[i*n+j];
    for(let k=0;k<j;k++)v-=H[i*n+k]*H[j*n+k];
    if(i===j){
      if(v<=0)throw Error('nonpositive');
      H[i*n+j]=Math.sqrt(v);
    }
    else H[i*n+j]=v/H[j*n+j];
  }
  for(let i=0;i<n;i++){
    for(let j=0;j<i;j++)g[i]-=H[i*n+j]*g[j];
    g[i]/=H[i*n+i];
  }
  for(let i=n-1;i>=0;i--){
    for(let j=i+1;j<n;j++)g[i]-=H[j*n+i]*g[j];
    g[i]/=H[i*n+i];
  }
  return Array.from(g,(v,i)=>v*sc[i]);
}
function darbouxRun(M,J,mag,m0=1){
  const warp=diskProfiles(8192),ts=Array.from({
    length:3*J+17
  },(_,i)=>(i+.41)/(3*J+17)),vs=[0,1,...Array.from({
    length:5*J+9
  },(_,i)=>(i+.721)/(5*J+9))];
  const tr=darbouxGrid(ts,3*M+13,M,J,m0,mag,80,warp),ve=darbouxGrid(vs,4*M+17,M,J,m0,mag,128,warp),n=(M+1)*J;
  let x=Array(n).fill(0),trajectory=[];
  for(let it=0;it<5;it++){
    const a=darbouxMeasure(tr,x,true),dx=dsolve(a.H,a.g,5e-15),v=darbouxMeasure(ve,x,false);
    trajectory.push([a.max,v.max,v.rms]);
    x=x.map((v,i)=>v+dx[i]);
  }
  const v=darbouxMeasure(ve,x,false);
  return {
    M,J,frequency:m0,mag,x,trajectory,max:v.max,rms:v.rms,mH:v.mH,at:v.at,ve:ve.length
  };
}
function physicalGeometry(records,profile,nu,nring){
  let maxK=0,minW=Infinity,minArea=Infinity,maxNorm=0,maxMixed=0;
  function dot(a,b){
    return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
  }
  for(let j=1;j<=nring;j++){
    const t=j/nring,pts=records[j],f=t*profile(t).ae;
    const c=Array.from({
      length:6
    },()=>new Float64Array(nu+1));
    for(let m=0;m<=nu;m++)for(let i=0;i<=nu;i++){
      const u=i*Math.PI/(3*nu),w=(m===0||m===nu?1:2)*(i===0||i===nu?.5:1)/nu;
      for(let a=0;a<6;a++)c[a][m]+=w*pts[i][12+a]*(a%3===1?Math.sin(3*m*u):Math.cos(3*m*u));
    }
    for(let i=0;i<=nu;i++){
      const y=pts[i],u=i*Math.PI/(3*nu),P=y.slice(12,15),V=y.slice(15,18),U=[-P[1],P[0],0],
      B=[-V[1],V[0],0],D=[-P[0],-P[1],0];
      for(let m=1;m<=nu;m++){
        const k=3*m,cs=Math.cos(k*u),sn=Math.sin(k*u);
        for(let a=0;a<3;a++){
          U[a]+=k*c[a][m]*(a===1?cs:-sn);
          B[a]+=k*c[a+3][m]*(a===1?cs:-sn);
        }
        D[0]-=k*k*c[0][m]*cs+2*k*c[1][m]*cs;
        D[1]-=k*k*c[1][m]*sn+2*k*c[0][m]*sn;
        D[2]-=k*k*c[2][m]*cs;
      }
      for(let a=0;a<3;a++){
        U[a]/=f;
        B[a]/=f;
        D[a]/=f*f;
      }
      const N=[V[1]*U[2]-V[2]*U[1],V[2]*U[0]-V[0]*U[2],V[0]*U[1]-V[1]*U[0]];
      const A=Math.hypot(...N);
      for(let a=0;a<3;a++)N[a]/=A;
      const e=dot(V,V),b=dot(V,U),g=dot(U,U),l=y[25]*dot(y.slice(21,24),N),
      mm=dot(B,N),n=dot(D,N),tr=(g*l+e*n-2*b*mm)/(A*A);
      const kk=Math.abs(tr)/2+Math.sqrt(Math.max(0,tr*tr/4-(l*n-mm*mm)/(A*A)));
      const h=P[2]-.78,lam=h<=0?0:h<.02?h*h/.04:h-.01;
      maxK=Math.max(maxK,kk);
      minW=Math.min(minW,dot([P[0],P[1],lam],N));
      minArea=Math.min(minArea,A);
      maxNorm=Math.max(maxNorm,Math.hypot(...P));
      maxMixed=Math.max(maxMixed,Math.hypot(Math.hypot(P[0],P[1])+2.197,P[2]+.233));
    }
  }
  const pole=records[0][0][14];
  maxNorm=Math.max(maxNorm,pole);
  maxMixed=Math.max(maxMixed,Math.hypot(2.197,pole+.233));
  maxK=Math.max(maxK,Math.abs(records[0][0][25]));
  minW=Math.min(minW,pole-.79);
  minArea=Math.min(minArea,1);
  return {
    maxK,minW,minArea,maxNorm,maxMixed
  };
}
function physicalDarboux(solution,nu=84,nr=160,nring=16,native=null){
  const {
    M,J,mag,x
  }=solution,k0=solution.frequency||1,warp=diskProfiles(8192),R=1.994,eta=-1.86,xi=.0645,C=.65,hpole=1.86;
  const times=new Map(),prescribed=new Map(controls(mag,k0));
  function profile(t){
    if(times.has(t))return times.get(t);
    const [l,p]=warp(t),modes=[];
    for(let m=0;m<=M;m++){
      const cs=scalarDirections(t,m,J,false,warp),v=new Float64Array(6);
      for(let j=0;j<J;j++)for(let d=0;d<6;d++)v[d]+=cs[j][d]*x[m*J+j];
      if(prescribed.has(m)){
        const F=scalarDirections(t,m,J,true,warp)[0];
        for(let d=0;d<6;d++)v[d]+=prescribed.get(m)*F[d];
      }
      modes.push(v);
    }
    const out={
      ae:R*Math.exp(l),k2:2*xi*t*Math.exp(-2*l)/R,modes
    };
    times.set(t,out);
    return out;
  }
  const w0=profile(0).modes[0][0],pole=C+Math.sqrt((hpole-C)**2+2*w0),ds=1/nr,records=Array.from({
    length:nring+1
  },()=>[]);
  const rim=[];
  let maxMove=0,maxTilt=0,maxAcc=0,minh=3,minK=30;
  const e3=[0,0,1];
  for(let i=0;i<=nu;i++){
    const u=i*Math.PI/(3*nu),cc=Array.from({
      length:M+1
    },(_,j)=>Math.cos(3*j*u)),ss=Array.from({
      length:M+1
    },(_,j)=>Math.sin(3*j*u)),c=cc[1],sn=ss[1];
    const y=new Float64Array(24);
    for(const o of [0,12]){
      y[o+2]=o?pole:hpole;
      y[o+3]=1;
      y[o+7]=1;
      y[o+11]=1;
    }
    function shape(t,st){
      const {
        ae,k2,modes
      }=profile(t),a=new Float64Array(6);
      for(let m=0;m<=M;m++)for(let j=0;j<6;j++)a[j]+=modes[m][j]*(j===2||j===4?ss[m]:cc[m]);
      const [w,p1,p2,br,bm,ba]=a,z=[st[0],st[1],st[2]-C],dot=x=>z[0]*st[x]+z[1]*st[x+1]+z[2]*st[x+2],baseh=dot(9),g1=dot(3),g2=dot(6),h=Math.sqrt(baseh**2+2*w-2*g1*p1-2*g2*p2-p1*p1-p2*p2);
      const krr=eta/R+k2*c,krm=-k2*sn,kaa=eta/R-k2*c,pr=(baseh*krr+br)/h,pm=(baseh*krm+bm)/h,pa=(baseh*kaa+ba)/h;
      minh=Math.min(minh,h);
      minK=Math.min(minK,pr*pa-pm*pm);
      return {
        ae,krr,krm,pr,pm
      };
    }
    function rhs(t,st,q){
      const v=shape(t,st);
      for(const o of [0,12]){
        const ell=v.ae*(o?v.pr:v.krr),m=v.ae*(o?v.pm:v.krm);
        for(let j=0;j<3;j++){
          const V=st[o+3+j],U=st[o+6+j],N=st[o+9+j];
          q[o+j]=v.ae*V;
          q[o+3+j]=ell*N;
          q[o+6+j]=m*N;
          q[o+9+j]=-ell*V-m*U;
        }
      }
    }
    const [a,b,cj,d,z]=Array.from({
      length:5
    },()=>new Float64Array(24));
    const record=(t,y)=>{
      const v=shape(t,y);
      return [...y,v.krr,v.pr];
    };
    records[0].push(record(0,y));
    for(let n=0;n<nr;n++){
      const t=n/nr;
      rhs(t,y,a);
      for(let j=0;j<24;j++)z[j]=y[j]+ds*a[j]/2;
      rhs((n+.5)/nr,z,b);
      for(let j=0;j<24;j++)z[j]=y[j]+ds*b[j]/2;
      rhs((n+.5)/nr,z,cj);
      for(let j=0;j<24;j++)z[j]=y[j]+ds*cj[j];
      rhs((n+1)/nr,z,d);
      for(let j=0;j<24;j++)y[j]+=ds*(a[j]+2*b[j]+2*cj[j]+d[j])/6;
      if((n+1)*nring%nr===0)records[(n+1)*nring/nr].push(record((n+1)/nr,y));
    }
    maxMove=Math.max(maxMove,Math.hypot(y[0]-y[12],y[1]-y[13],y[2]-y[14]));
    maxTilt=Math.max(maxTilt,Math.hypot(y[3]-y[15],y[4]-y[16],y[5]-y[17]));
    const v=shape(1,y);
    rim.push([Array.from(y.slice(12,15)),Array.from(y.slice(15,18)),Array.from(y.slice(21),a=>v.pr*a)]);
    maxAcc=Math.max(maxAcc,Math.hypot(...[0,1,2].map(j=>v.krr*y[9+j]-v.pr*y[21+j])));
  }
  if(native) return native(records,profile,warp);
  let peak=0,where=null,oldpeak=0,maxNF=0;
  for(let q=1;q<=nring;q++){
    const t=q/nring,a=profile(t).ae*t;
    const pts=records[q];
    if(pts.length!==nu+1)throw Error('noncommensurate output radial count');
    for(const part of [0,12]){
      const coef=Array.from({
        length:3
      },()=>new Float64Array(nu+1));
      for(let m=0;m<=nu;m++)for(let i=0;i<=nu;i++){
        const u=i*Math.PI/(3*nu),w=(m===0||m===nu?1:2)*(i===0||i===nu?.5:1)/nu;
        for(let j=0;j<3;j++)coef[j][m]+=w*pts[i][part+j]*(j===1?Math.sin(3*m*u):Math.cos(3*m*u));
      }
      for(let i=0;i<=nu;i++){
        const u=i*Math.PI/(3*nu),st=pts[i],U=[-st[part+1],st[part],0];
        for(let m=1;m<=nu;m++){
          const k=3*m;
          U[0]-=k*coef[0][m]*Math.sin(k*u);
          U[1]+=k*coef[1][m]*Math.cos(k*u);
          U[2]-=k*coef[2][m]*Math.sin(k*u);
        }
        const V=st.slice(part+3,part+6),e=V.reduce((q,v)=>q+v*v,0)-1,g=U.reduce((q,v)=>q+v*v,0)/(a*a)-1,f=V.reduce((q,v,j)=>q+v*U[j],0)/a;
        const val=Math.abs(e+g)/2+Math.hypot((e-g)/2,f);
        if(part){
          if(val>peak){
            peak=val;
            where=[t,u];
          }
          maxNF=Math.max(maxNF,Math.abs(f));
        }
        else oldpeak=Math.max(oldpeak,val);
      }
    }
  }
  const co=Array.from({
    length:nu+1
  },()=>Array.from({
    length:3
  },()=>[0,0,0]));
  for(let m=0;m<=nu;m++)for(let i=0;i<=nu;i++){
    const u=i*Math.PI/(3*nu),w=(m===0||m===nu?1:2)*(i===0||i===nu?.5:1)/nu;
    for(let a=0;a<3;a++)for(let d=0;d<3;d++)co[m][a][d]+=w*rim[i][d][a]*(a===1?Math.sin(3*m*u):Math.cos(3*m*u));
  }
  const geometry=physicalGeometry(records,profile,nu,nring);
  return {
    geometry,co,peak,where,oldpeak,maxMove,maxTilt,maxAcc,minh,minK,pole,maxNF,nu,nr,nring
  };
}

// The public invocation writes only short scalar observations and identities.
// A caller may ask for one temporary physical donor PVA file for a bridge.
function controlBatch(specPath) {
  const fs=require('node:fs');
  const crypto=require('node:crypto');
  const spec=JSON.parse(fs.readFileSync(specPath,'utf8'));
  const {modes,bands,angles,steps,rings,cases}=spec;
  if (![modes,bands,angles,steps,rings].every(Number.isInteger) || modes<1 || bands<2 ||
      angles<3*modes || steps%rings!==0 || !Array.isArray(cases)) throw new Error('Bad control batch');
  for (const item of cases) {
    if (!Array.isArray(item.amplitudes) || item.amplitudes.length>modes
        || !item.amplitudes.every(Number.isFinite)) throw new Error('Bad fixed boundary controls');
    const state=darbouxRun(modes,bands,item.amplitudes);
    const observed=physicalDarboux(state,angles,steps,rings);
    const {co,...scalars}=observed;
    const array=Buffer.from(new Float64Array(state.x).buffer);
    fs.writeFileSync(item.output,JSON.stringify({
      controls:item.amplitudes,modes,bands,angles,steps,rings,scalarPeak:state.max,
      stateSHA:crypto.createHash('sha256').update(array).digest('hex'),
      ...scalars,cylindricalModes:co
    })+'\n');
  }
}

function commandLine(argv) {
  const fs = require('node:fs');
  if(argv[0]==="--control-batch"){controlBatch(argv[1]);return;}
  const crypto = require('node:crypto');
  function option(name, fallback) {
    const i = argv.indexOf(name);
    return i < 0 ? fallback : argv[i+1];
  }
  const amplitude = Number(option('--amplitude', '.004'));
  const frequency = Number(option('--frequency', '1'));
  const output = option('--port', '');
  const mode = Number(option('--modes', '0'));
  const degree = Number(option('--bands', '0'));
  const levels = mode ? [[mode,degree,Math.max(384,64*Math.ceil((mode+degree)/5))]]
                      : [[3,4,128],[5,6,192],[7,8,256],[9,10,320],[11,12,384]];
  if (!Number.isFinite(amplitude) || !Number.isInteger(frequency) || frequency < 1 ||
      levels.some(([m,j]) => !Number.isInteger(m) || !Number.isInteger(j) || m < frequency || j < 2)) {
    throw new Error('Invalid positive harmonic or degree');
  }
  for (const [harmonics,radial,steps] of levels) {
    const state = darbouxRun(harmonics,radial,amplitude,frequency);
    const observed = physicalDarboux(state,192,steps,64);
    const { co, ...scalars } = observed;
    const header = {
      G: 'R^2 exp(2lambda) (dt^2+t^2 du^2)', eta: -1.86, xi: .0645,
      R: 1.994, referencePole: 1.86, perspectiveCenter: .65,
      amplitude, frequency, harmonics, radial, thetaHalfSector: 192, radialRK4: steps
    };
    const stateSHA = crypto.createHash('sha256').update(Buffer.from(new Float64Array(state.x).buffer)).digest('hex');
    const content = JSON.stringify({...header,stateSHA,cylindricalModes:co})+'\n';
    const portSHA = crypto.createHash('sha256').update(content).digest('hex');
    if(output && harmonics === levels[levels.length-1][0]) fs.writeFileSync(output,content);
    console.log(JSON.stringify({
      ...header,stateSHA,portSHA,scalarPeak:state.max,scalarRMS:state.rms,scalarCells:state.ve,
      scalarMinSquaredSupport:state.mH, ...scalars
    }));
  }
}

module.exports = {darbouxRun,physicalDarboux,darbouxMeasure,dsolve};
if(require.main === module) commandLine(process.argv.slice(2));
