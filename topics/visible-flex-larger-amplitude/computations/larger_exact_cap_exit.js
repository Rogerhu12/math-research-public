"use strict";

/*
 * Exact one-harmonic polar cap and projected exit to a quarter rotoreflection.
 *
 * The arclength metric is ds²+r² dq². The normalized mixed curvature
 * v is the negative of the physical mixed second fundamental form. For
 * u=−(1−C r²)^(-1/2), n0=u and angular index 2 the exact second form is
 *   n=n0+a cos(2q), v=u a sin(2q), ell=u²(n0−a cos(2q)).
 * It satisfies the full Gauss and both Codazzi equations if
 *   r''=−r u²(n0²−a²),   r a'=a[−2u−r'(1+u²)].
 * The regular pole has r(0)=0, r'(0)=1, a(0)=a0. At the pole
 * the angular terms are the rotated frame of one Cartesian quadratic form.
 * C=0 gives constant mean curvature. For C≠0 the cos(2q) coefficient
 * of twice the mean curvature is a(1−u²).
 *
 * The exit uses a new smooth slope control. Its two Fourier modes
 * solve the retained Gauss–Codazzi evolution. The script selects the
 * two controls A,B for the N2=M4=0 endpoint conditions. Full Cartesian
 * Gram and rotoreflection errors are independent diagnostics.
 *
 * Usage with Node 18+ and no package dependencies:
 *   node larger_exact_cap_exit.js cap
 *   node larger_exact_cap_exit.js exit noncmc
 *   node larger_exact_cap_exit.js exit cmc
 */
function exactEnd(a0,C,cut,N=360,Q=0){
  let y=[0,1,a0],h=cut/N,H=-1;
  function data(y,c=0){
    let [r,p,a]=y,u=-1/Math.sqrt(1-C*r*r),n0=u,dk=u*u*(n0*n0-a*a);
    return {
      r,p,a,u,n0,dk
    };
  }
  function rate(y){
    let {
      r,p,a,u,n0,dk
    }
    =data(y);
    return [p,-r*dk,r>1e-8?a*(-2*u-p*(1+u*u))/r:0];
  }
  for(let i=0;i<N;i++){
    let A=rate(y),B=rate(y.map((v,k)=>v+h*A[k]/2)),D=rate(y.map((v,k)=>v+h*B[k]/2)),E=rate(y.map((v,k)=>v+h*D[k]));
    y=y.map((v,k)=>v+h*(A[k]+2*B[k]+2*D[k]+E[k])/6);
  }
  return {
    ...data(y),a0,C,cut
  };
}
function radialCollar(t,v,N,port){
  const [w,A,B,C]=v,rows=[];
  let r=port.r,p0=port.p,g0=-port.dk*r;
  function jet(x){
    let c=Math.cos(Math.PI*x),s=Math.sin(Math.PI*x),h=A+B*c+C*Math.cos(2*Math.PI*x),hx=-Math.PI*(B*s+2*C*Math.sin(2*Math.PI*x)),u=1-x,p=p0*(1-x*x*(3-2*x))+w*g0*x*u*u+h*s*s,dp=(-6*p0*x*u+w*g0*u*(1-3*x)+hx*s*s+2*Math.PI*h*s*c)/w;
    return [p,dp];
  }
  for(let i=0;i<=2*N;i++){
    let x=i/(2*N),[p,dp]=jet(x);
    if(i)r+=w/(12*N)*(jet(x-1/(2*N))[0]+4*jet(x-1/(4*N))[0]+p);
    if(r<.24||Math.abs(dp/r)>18)return null;
    rows.push([w/N,r,-p,-dp/r,Math.acos(Math.max(-1,Math.min(1,p)))]);
  }
  return rows;
}
function exitShot(j,port,v,N=42,Q=18){
  let geo=radialCollar(0,v,N,port);
  if(!geo)return null;
  let n=2*j+1,coef=Array.from({
    length:Q
  },(_,i)=>Array.from({
    length:j+1
  },(_,m)=>[Math.cos(2*Math.PI*i*m/Q),Math.sin(2*Math.PI*i*m/Q)])),y=Array(n).fill(0);
  y[0]=port.n0;
  y[1]=port.a;
  y[j+1]=port.u*port.a;
  let C=0,small=1e6,mr=1e6;
  function F(d,y){
    let [h,r,P,K]=d,ell=Array(j+1).fill(0);
    for(let t of coef){
      let u=y[0],mix=0;
      for(let m=1;m<=j;m++){
        u+=t[m][0]*y[m];
        mix+=t[m][1]*y[j+m];
      }
      if(!(u<-.025))return null;
      small=Math.min(small,-u);
      let l=(K+mix*mix)/u;
      C=Math.max(C,.5*Math.abs(u+l)+Math.hypot(.5*(u-l),mix));
      if(C>17)return null;
      for(let m=0;m<=j;m++)ell[m]+=(m?2:1)*t[m][0]*l/Q;
    }
    let res=Array(n);
    for(let m=0;m<=j;m++){
      res[m]=-h*((m?2*m*y[j+m]:0)+P*(ell[m]-y[m]))/r;
      if(m)res[j+m]=h*(2*m*ell[m]+2*P*y[j+m])/r;
    }
    return res;
  }
  for(let i=0;i<geo.length-1;i+=2){
    let a=F(geo[i],y);
    if(!a)return null;
    let b=F(geo[i+1],y.map((v,k)=>v+a[k]/2));
    if(!b)return null;
    let c=F(geo[i+1],y.map((v,k)=>v+b[k]/2));
    if(!c)return null;
    let e=F(geo[i+2],y.map((v,k)=>v+c[k]));
    if(!e)return null;
    y=y.map((v,k)=>v+(a[k]+2*b[k]+2*c[k]+e[k])/6);
    mr=Math.min(mr,geo[i][1]);
  }
  let res=Array.from({
    length:j
  },(_,i)=>y[i%2?j+i+1:i+1]/port.a**(i+1));
  return {
    res,y,v,C,small,mr
  };
}
function frameStep(F,dat){
  function rate(F,d){
    let [h,l,v]=d,z=Array(12);
    for(let i=0;i<3;i++){
      z[i]=h*F[i+3];
      z[i+3]=h*l*F[9+i];
      z[i+6]=-h*v*F[9+i];
      z[i+9]=h*(-l*F[i+3]+v*F[i+6]);
    }
    return z;
  }
  const add=(r,k,s)=>r.map((v,i)=>v+k*s[i]);
  let A=rate(F,dat[0]),B=rate(add(F,.5,A),dat[1]),C=rate(add(F,.5,B),dat[2]),D=rate(add(F,1,C),dat[3]||dat[2]);
  return F.map((v,i)=>v+(A[i]+2*B[i]+2*C[i]+D[i])/6);
}
function trueCap(a0,C,cut,N,Q){
  let y=[0,1,a0],h=cut/N,qq=Array.from({
    length:Q
  },(_,i)=>2*Math.PI*i/Q),T=qq.map(q=>[Math.cos(2*q),Math.sin(2*q)]),F=qq.map(q=>[0,0,0,Math.cos(q),Math.sin(q),0,-Math.sin(q),Math.cos(q),0,0,0,-1]),cloud=[[...F].map(z=>z.slice(0,3))],crop=0,gram=0;
  const angularDiff=qq.map((_,i)=>i===0||i*2===Q?0:.5*(i%2?-1:1)/Math.tan(Math.PI*i/Q));
  function capGram(frames,r){
    let mx=0;
    for(let q=0;q<Q;q++){
      let dx=[0,0,0];
      for(let k=1;k<Q;k++){
        let v=frames[(q+Q-k)%Q];
        for(let a=0;a<3;a++)dx[a]+=angularDiff[k]*v[a]/r;
      }
      let a=dx.reduce((z,v)=>z+v*v,-1),b=dx.reduce((z,v,i)=>z+v*frames[q][i+3],0);
      mx=Math.max(mx,Math.abs(a)/2+Math.hypot(a/2,b));
    }
    return mx;
  }
  function Y(v){
    let [r,p,a]=v,u=-1/Math.sqrt(1-C*r*r),dk=u*u*(u*u-a*a);
    return [p,-r*dk,r>1e-8?a*(-2*u-p*(1+u*u))/r:0];
  }
  function form(v,j){
    let [r,p,a]=v,u=-1/Math.sqrt(1-C*r*r),l=u*u*(u-a*T[j][0]),mix=u*a*T[j][1],n=u+a*T[j][0];
    crop=Math.max(crop,.5*Math.abs(l+n)+Math.hypot(.5*(l-n),mix));
    return [h,l,mix];
  }
  for(let i=0;i<N;i++){
    let A=Y(y),yb=y.map((v,k)=>v+h*A[k]/2),B=Y(yb),yc=y.map((v,k)=>v+h*B[k]/2),D=Y(yc),yd=y.map((v,k)=>v+h*D[k]),E=Y(yd);
    for(let j=0;j<Q;j++)F[j]=frameStep(F[j],[form(y,j),form(yb,j),form(yc,j),form(yd,j)]);
    y=y.map((v,k)=>v+h*(A[k]+2*B[k]+2*D[k]+E[k])/6);
    if(i%5===4||i===N-1){
      cloud.push(F.map(v=>v.slice(0,3)));
      gram=Math.max(gram,capGram(F,y[0]));
    }
  }
  return {
    port:exactEnd(a0,C,cut,N),F,cloud,crop,Q,gram
  };
}
function worldExit(j,cc,pars,N=200,control=false){
  const Q=cc.Q,port=cc.port,geo=control?null:radialCollar(0,pars,N,port),  q=Array.from({
    length:Q
  },(_,i)=>2*Math.PI*i/Q),  T=q.map(v=>Array.from({
    length:j+1
  },(_,m)=>[Math.cos(2*m*v),Math.sin(2*m*v)]));
  let F=cc.F.map(v=>v.slice()),bank=cc.cloud.slice(),small=1e9,C=cc.crop,gram=0,poleGram=0,shoulderGram=0;
  let y=[port.r,port.p,...Array(2*j+1).fill(0)];
  y[2]=port.n0;
  y[3]=port.a;
  y[3+j]=port.u*port.a;
  const w=pars[0],controls=[port.u*port.u*(port.n0-port.a),...pars.slice(1),0];
  function command(t){
    let z=t*(controls.length-1),i=Math.min(Math.floor(z),controls.length-2),x=z-i;
    return controls[i]+(controls[i+1]-controls[i])*x*x*(3-2*x);
  }
  function data(t,pos,Y){
    if(!control)return geo[pos];
    let n=Y.slice(2,j+3).reduce((s,v)=>s+v,0);
    return [w/N,Y[0],-Y[1],command(t)*n];
  }
  function rate(d,Y){
    let [h,r,P,K]=d,ell=Array(j+1).fill(0),forms=[];
    for(let k=0;k<Q;k++){
      let tab=T[k],n=Y[2],v=0;
      for(let m=1;m<=j;m++){
        n+=Y[2+m]*tab[m][0];
        v+=Y[2+j+m]*tab[m][1];
      }
      let l=(K+v*v)/n;
      C=Math.max(C,Math.abs(l+n)/2+Math.hypot((l-n)/2,v));
      small=Math.min(small,-n);
      for(let m=0;m<=j;m++)ell[m]+=(m?2:1)*tab[m][0]*l/Q;
      forms.push([h,l,v]);
    }
    let R=[-h*P,-h*r*K];
    for(let m=0;m<=j;m++){
      R[2+m]=-h*((m?2*m*Y[2+j+m]:0)+P*(ell[m]-Y[2+m]))/r;
      if(m)R[2+j+m]=h*(2*m*ell[m]+2*P*Y[2+j+m])/r;
    }
    return {
      R,forms
    };
  }
  const coeff=q.map((_,i)=>i===0||i*2===Q?0:.5*(i%2?-1:1)/Math.tan(Math.PI*i/Q));
  function checkFrame(F,r){
    let max=0;
    for(let k=0;k<Q;k++){
      let a=F[k],D=[0,0,0];
      for(let u=1;u<Q;u++){
        let b=F[(Q+k-u)%Q],c=coeff[u]/r;
        for(let i=0;i<3;i++)D[i]+=c*b[i];
      }
      let E=D.reduce((s,v)=>s+v*v,-1),B=D.reduce((s,v,i)=>s+v*a[3+i],0);
      max=Math.max(max,Math.abs(E)/2+Math.hypot(E/2,B));
    }
    return max;
  }
  for(let i=0;i<N;i++){
    let d0=data(i/N,2*i,y),A=rate(d0,y),yb=y.map((v,k)=>v+A.R[k]/2),d1=data((i+.5)/N,2*i+1,yb),B=rate(d1,yb),yc=y.map((v,k)=>v+B.R[k]/2),d2=data((i+.5)/N,2*i+1,yc),D=rate(d2,yc),yd=y.map((v,k)=>v+D.R[k]),d3=data((i+1)/N,2*i+2,yd),E=rate(d3,yd);
    for(let k=0;k<Q;k++)F[k]=frameStep(F[k],[A.forms[k],B.forms[k],D.forms[k],E.forms[k]]);
    y=y.map((v,k)=>v+(A.R[k]+2*B.R[k]+2*D.R[k]+E.R[k])/6);
    let r=control?y[0]:d3[1];
    if(i%3===2||i===N-1){
      bank.push(F.map(v=>v.slice(0,3)));
      shoulderGram=Math.max(shoulderGram,checkFrame(F,r));
    }
  }
  let z0=F.reduce((s,f)=>s+f[2]/Q,0),seam=0,fs=0,diam=0,radiusGap=0,orbgap=0,capgap=0;
  let loc;
  for(let k=0;k<Q;k++){
    let a=F[k],b=F[(k+Q/4)%Q];
    seam=Math.max(seam,Math.hypot(-a[1]-b[0],a[0]-b[1],2*z0-a[2]-b[2]));
    for(let id=1;id<=3;id++){
      let h=3*id,f=id===1?-1:1;
      fs=Math.max(fs,Math.hypot(-a[h+1]-f*b[h],a[h]-f*b[h+1],-a[h+2]-f*b[h+2]));
    }
  }
  for(let p=0;p<bank.length;p++){
    let ring=bank[p];
    for(let k=0;k<Q;k++){
      let a=ring[k],b=ring[(k+Q/4)%Q],z=a[2]-z0,zz=b[2]-z0,cz=z*zz,xy=a[0]*b[1]-a[1]*b[0],U=a[0]**2+a[1]**2+b[0]**2+b[1]**2-2*Math.abs(xy),f=cz<0?z0*z0/(z0*z0-cz):1;
      let gap=Math.sqrt(Math.max(0,U+(Math.abs(z)-Math.abs(zz))**2,f*(U+(z-zz)**2)));
      if(gap>orbgap){
        orbgap=gap;
        loc=[p,k,f];
      }
      if(p<cc.cloud.length)capgap=Math.max(capgap,gap);
      diam=Math.max(diam,2*Math.hypot(a[0],a[1],z));
      radiusGap=Math.max(radiusGap,Math.abs(Math.hypot(a[0],a[1])-Math.hypot(b[0],b[1])));
    }
  }
  return {
    endpointY:y,parity:Array.from({
      length:j
    },(_,i)=>y[2+(i%2?j+i+1:i+1)]),seam,frameSeam:fs,D:diam,C,CD:diam*C,orbgap,capgap,frac:orbgap/diam,capfrac:capgap/diam,small,radiusGap,z0,shoulderGram,orbitSample:loc
  };
}
function solveExit(port,v,j=2,N=240,Q=64,indices=[1,2]){
  const vec=v.slice();
  for(let it=0;it<12;it++){
    let r=exitShot(j,port,vec,N,Q);
    if(!r)throw Error('lost shooting graph');
    let mx=Math.max(...r.res.map(Math.abs));
    if(mx<2e-10)return {
      ...r,it
    };
    let eps=1.e-6,der=[];
    for(let ix of indices){
      let a=vec.slice(),b=vec.slice();
      a[ix]+=eps;
      b[ix]-=eps;
      let l=exitShot(j,port,a,N,Q),rr=exitShot(j,port,b,N,Q);
      if(!l||!rr)throw Error('left valid shooting chart');
      der.push(l.res.map((x,k)=>(x-rr.res[k])/(2*eps)));
    }
    let M=r.res.map((x,k)=>[...der.map(d=>d[k]),-x]);
    for(let a=0;a<j;a++){
      let l=a;
      for(let i=a+1;i<j;i++)if(Math.abs(M[i][a])>Math.abs(M[l][a]))l=i;
      [M[l],M[a]]=[M[a],M[l]];
      if(Math.abs(M[a][a])<1.e-10)throw Error('singular design Jacobian');
      for(let i=a+1;i<j;i++){
        let f=M[i][a]/M[a][a];
        for(let k=a+1;k<=j;k++)M[i][k]-=f*M[a][k];
      }
    }
    let dp=Array(j);
    for(let i=j-1;i>=0;i--){
      let z=M[i][j];
      for(let h=i+1;h<j;h++)z-=M[i][h]*dp[h];
      dp[i]=z/M[i][i];
    }
    let ok=false;
    for(let b=1;b>=1/512;b*=.5){
      let u=vec.slice();
      indices.forEach((i,k)=>u[i]+=b*dp[k]);
      let z=exitShot(j,port,u,N,Q);
      if(z&&Math.max(...z.res.map(Math.abs))<mx){
        for(let i=0;i<vec.length;i++)vec[i]=u[i];
        ok=true;
        break;
      }
    }
    if(!ok)throw Error('design Newton stalled');
  }
  throw Error('design iterations');
}

const inputs = {
  noncmc:{a:.1,c:.35,cut:1.26,v:[1.8800509825930933,1.4544016544434664,-.10856890981085598,.5996719627206396]},
  cmc:{a:.08,c:0,cut:1.55,v:[2.457091930960512,1.2855215254697525,-.1831029939930886,.528369626228232]}
};
function capSummary(cap){
  let width=0,raw=0,where;
  for(let i=0;i<cap.cloud.length;i++){const ring=cap.cloud[i];
    for(let j=0;j<cap.Q/4;j++){const a=ring[j],b=ring[j+cap.Q/4];
      const w=Math.abs(Math.hypot(a[0],a[1])-Math.hypot(b[0],b[1]));
      if(w>width){width=w;where=[i,j];}
      raw=Math.max(raw,Math.hypot(a[0]-b[1],a[1]+b[0],a[2]-b[2]));
    }
  }
  return {polarPort:cap.port,sampledCapC:cap.crop,sampledCapGram:cap.gram,
    oppositeChordHalfDifference:width,materialOrbitSample:where,rawQuarterDifference:raw};
}
function run(mode,name,nodes=240,rays=64){
  if(!Number.isInteger(nodes)||nodes<60||nodes>2000||!Number.isInteger(rays)||rays<32||rays%4!==0)
    throw Error("invalid resolution");
  if(mode==="cap")return capSummary(trueCap(.55,.25,1.1795,2*nodes,rays));
  if(mode!=="exit"||!Object.hasOwn(inputs,name))throw Error("expected cap or exit cmc|noncmc");
  const v=inputs[name], cc=trueCap(v.a,v.c,v.cut,2*nodes,2*rays);
  const matched=solveExit(cc.port,v.v,2,nodes,rays);
  const world=worldExit(2,cc,matched.v,nodes);
  return {case:name,angularModes:2,shoulderCells:nodes,projectionAnglesPerHalfPeriod:rays,worldAngles:2*rays,
    selectedControls:matched.v,normalizedSolvedParity:matched.res,
    cap:capSummary(cc),world};
}
if(require.main===module){
  const [mode="exit",name="noncmc",nodes="240",rays="64"]=process.argv.slice(2);
  console.log(JSON.stringify(run(mode,name,Number(nodes),Number(rays))));
}
module.exports={run,exactEnd,radialCollar,trueCap,worldExit,exitShot,solveExit};
