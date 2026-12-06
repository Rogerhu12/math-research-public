/* Floating full-angle backward Cauchy seed on the actual mixed-bridge metric.
   The time coordinate increases towards the reflecting waist. Output material
   arrays cover one quadrant periodically, and frames cover theta=0..pi/4. */
import {
  writeFileSync
}
from 'node:fs';
import {
  pathToFileURL
}
from 'node:url';

function metric86() {
  const T=.7094667116027731,w=1.7011657130000002,u=.5852378799098978,k=-.7177129862773177,goal=2.25,nw=[.8391706481449148,.45586708709581447,.08391912141247573,.011933304211893888,.014822641804302532,.007723602656491738,2.158740365999464,-113.03380855547117];
  const hb=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]],mul=(a,b)=> {
    let r=Array(a.length+b.length-1).fill(0);
    for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)r[i+j]+=a[i]*b[j];
    return r
  },add=(a,b,t=1)=> {
    let r=Array(Math.max(a.length,b.length)).fill(0);
    a.forEach((v,j)=>r[j]+=v);
    b.forEach((v,j)=>r[j]+=t*v);
    return r
  },sc=(a,v)=>a.map(z=>z*v),diff=a=>a.slice(1).map((v,j)=>v*(j+1)),at=(a,x)=>a.reduceRight((s,v)=>s*x+v,0);
  const H=[0,0,0,64,-192,192,-64],L=[[1],[-1,2]];
  for(let j=1;j<5;j++)L.push(add(sc(mul([-1,2],L[j]),(2*j+1)/(j+1)),L[j-1],-j/(j+1)));
  let W=[];
  [w*w,T*2*w*w*u,T*T*w*w*(4*u*u-2*k),goal*goal+nw[6],0,nw[7]].forEach((v,j)=>W=add(W,hb[j],v));
  for(let j=0;j<6;j++)W=add(W,mul(H,L[j]),nw[j]);
  const Wt=sc(diff(W),1/T),Wtt=sc(diff(Wt),1/T);
  return t=> {
    let x=t/T,y=at(W,x),dy=at(Wt,x),ddy=at(Wtt,x);
    return {
      w:Math.sqrt(y),u:dy/(2*y),k:.5*((dy/y)**2-ddy/y),T
    }
  };
}

function outputWaist(mu,w,h,k,hand,n=8192) {
  const A=Math.sqrt(1-mu*mu),pi=Math.PI,hth=pi/(4*n);
  function val(t,g) {
    let c=Math.cos(4*t),d=Math.sin(4*t),D=Math.sqrt(mu*mu-2*A*g-g*g*c*c),b=hand*mu*d,nz=hand*c*D,a=A+g*c*c,dh=Math.sqrt(1-b*b),Q=4*mu/D,P=-hand*8*g*d/D;
    return {
      a,b,nz,dh,Q,P,S:(k+P*P)/Q,rot:Q*a/(dh*dh),z:-hand*w*mu*c/4
    };
  }
  let lo=-A,hi=0;
  for(let j=0;j<52;j++) {
    let g=(lo+hi)/2,s=0;
    for(let i=0;i<n;i++)s+=val((i+.5)*hth,g).rot/n;
    if(s>1)hi=g;
    else lo=g
  }
  const g=(lo+hi)/2;
  let x=0,y=0,yaw=0,rows=[];
  for(let j=0;j<=n;j++) {
    let a=val(j*hth,g),si=Math.sin(yaw),co=Math.cos(yaw);
    let U=[(a.a*a.b*si+a.nz*co)/a.dh,(-a.a*a.b*co+a.nz*si)/a.dh,a.a],V=[-a.dh*si,a.dh*co,a.b],N=[(a.nz*a.b*si-a.a*co)/a.dh,(-a.nz*a.b*co-a.a*si)/a.dh,a.nz];
    rows.push([[x,y,a.z],U,V,N,a]);
    if(j===n)break;
    let mid=val((j+.5)*hth,g),end=val((j+1)*hth,g),t2=yaw+hth*a.rot/2,t3=yaw+hth*mid.rot/2,t4=yaw+hth*mid.rot;
    x-=w*hth*(a.dh*Math.sin(yaw)+2*mid.dh*(Math.sin(t2)+Math.sin(t3))+end.dh*Math.sin(t4))/6;
    y+=w*hth*(a.dh*Math.cos(yaw)+2*mid.dh*(Math.cos(t2)+Math.cos(t3))+end.dh*Math.cos(t4))/6;
    yaw+=hth*(a.rot+4*mid.rot+end.rot)/6;
  }
  const R=y*Math.SQRT2,Q=[],P=[],S=[],b=[],frames=[],ev=[],et=[],e2=[],Nout=1024;
  for(let j=0;j<Nout;j++) {
    let a=val(j*pi/(2*Nout),g);
    Q.push(a.Q);
    P.push(a.P);
    S.push(a.S);
    b.push(a.b);
  }
  for(let j=0;j<=n;j++) {
    let [X,U,V,N]=rows[j];
    X[0]+=R;
    ev.push((X[0]**2+X[1]**2+X[2]**2)/2);
    et.push(w*(X[0]*U[0]+X[1]*U[1]+X[2]*U[2]));
    e2.push(w*w+w*rows[j][4].S*(X[0]*N[0]+X[1]*N[1]+X[2]*N[2]));
    if(j%(n/256)===0)frames.push([X[0],X[1],X[2]+h,...U,...V,...N]);
  }
  const coeff=v=>Array.from( {
    length:25
  },(_,k)=>v.reduce((s,x,j)=>s+(j===0||j===n?.5:1)*x*Math.cos(pi*j*k/n),0)*(k?2:1)/n);
  return {
    w,h,u:0,k,Q,P,S,b,frames,v:coeff(ev),vTau:coeff(et),vTauTau:coeff(e2),gamma:g,mu,hand,yaw
  };
}

function shootWaist(metric,mu,g,N,tkEnd,terminal,hand=1,step=.00032) {
  const l=2*N+1, base=metric(0),T=base.T,A=Math.sqrt(1-mu*mu),E=new Float64Array(l),V=new Float64Array(l);
  E[N]=(mu*mu-2*A*g-g*g/2)/(16*mu*mu);
  E[N+2]=E[N-2]=-g*g/(64*mu*mu);
  V[N+1]=-hand*g/mu;
  V[N-1]=-V[N+1];
  function field(t,E,V) {
    const {
      u,k
    }
    =metric(t),f=new Float64Array(l),h=new Float64Array(l),HH=new Float64Array(4*N+1);
    for(let i=0;i<l;i++)for(let j=0;j<l;j++)HH[i+j]-=V[i]*V[j];
    for(let j=0;j<l;j++)HH[j+N]+=k*E[j];
    for(let i=0;i<l;i++) {
      let p=i-N;
      h[i]-=2*k*p*E[i]+u*V[i];
      for(let j=0;j<l;j++) {
        let q=j-N,m=p+q;
        if(m < -N || m>N)continue;
        f[m+N]+=4*q*(V[i]*E[j]-2*E[i]*V[j]);
        h[m+N]+=4*q*V[i]*V[j];
      }
      for(let j=0;j<HH.length;j++) {
        let q=j-2*N,m=p+q;
        if(m< -N||m>N)continue;
        f[m+N]-=2*u*E[i]*HH[j];
        h[m+N]-=u*V[i]*HH[j];
      }
    }
    return [f,h];
  }
  const add=(a,b,k)=>a.map((x,i)=>x+b[i]*k);
  function sample(t) {
    const mt=metric(t);
    let Q=[],P=[],Sq=[],Sp=[],ns=1024,peak=0,eq=1e20,tail=0;
    const qr=Array(9).fill(0),pr=qr.slice();
    for(let m=0;m<ns;m++) {
      let th=2*Math.PI*m/ns,a=E[N],b=0;
      for(let j=1;j<=N;j++) {
        a+=2*E[N+j]*Math.cos(j*th);
        b+=2*V[N+j]*Math.sin(j*th)
      }
      eq=Math.min(eq,a);
      if(!(a>0))return null;
      let q=1/Math.sqrt(a),p=b*q,S=(p*p+mt.k)/q,K=(Math.abs(q+S)/2+Math.hypot((q-S)/2,p))/mt.w;
      Q.push(q);
      P.push(p);
      peak=Math.max(peak,K);
      for(let j=0;j<9;j++) {
        qr[j]+=(j?2:1)*q*Math.cos(j*th)/ns;
        pr[j]+=(j?2:1)*p*Math.sin(j*th)/ns;
      }
    }
    let err=0;
    for(let j=N-2;j<=N;j++)err=Math.max(err,Math.abs(E[N+j]),Math.abs(V[N+j]));
    return {
      t,...mt,qmin:Math.min(...Q),qmax:Math.max(...Q),peak,tail:err,q:qr,p:pr,I:qr[0]**2+mt.u**2,angularQ:Q,angularP:P
    };
  }
  let wafer=terminal,g0=wafer.frames[0],g1=wafer.frames[256],axes=[g0,g1].flatMap(r=>[Math.hypot(r[0],r[1]),r[2],Math.atan2(r[5],r[3]*((r===g0)?1:Math.SQRT2))]);
  function radial(t,es,xx) {
    let mt=metric(t),o=[];
    for(let j=0;j<2;j++) {
      let e=es[N];
      for(let l=1;l<=N;l++)e+=2*es[N+l]*(j&&l%2?-1:1);
      let b=xx[3*j+2];
      o.push(mt.w*Math.cos(b),mt.w*Math.sin(b),mt.k*Math.sqrt(e));
    }
    return o
  }
  let hist=[],keep=sample(T);
  keep.axes=axes.slice();
  hist.push(keep);
  let t=T;
  const targets=[.70,.69,.68,.67,.66,.65,.64,.63,.62,.61,.60,.59,.58,.57,tkEnd].filter(x=>x>=tkEnd&&x<T).sort((a,b)=>b-a);
  for(let tgt of targets) {
    let ns=Math.max(1,Math.ceil((t-tgt)/step)),dt=(tgt-t)/ns;
    for(let j=0;j<ns;j++) {
      let [a,b]=field(t,E,V),E2=add(E,a,dt/2),[c,d]=field(t+dt/2,E2,add(V,b,dt/2)),E3=add(E,c,dt/2),[e,f]=field(t+dt/2,E3,add(V,d,dt/2)),E4=add(E,e,dt),[h,i]=field(t+dt,E4,add(V,f,dt));
      let r1=radial(t,E,axes),r2=radial(t+dt/2,E2,add(axes,r1,dt/2)),r3=radial(t+dt/2,E3,add(axes,r2,dt/2)),r4=radial(t+dt,E4,add(axes,r3,dt));
      axes=axes.map((v,i)=>v+dt*(r1[i]+2*r2[i]+2*r3[i]+r4[i])/6);
      for(let z=0;z<l;z++) {
        E[z]+=dt*(a[z]+2*c[z]+2*e[z]+h[z])/6;
        V[z]+=dt*(b[z]+2*d[z]+2*f[z]+i[z])/6
      }
      t+=dt;
      if(!(Math.abs(E[N])<100&&Number.isFinite(V[N+1])))return hist;
    }
    keep=sample(tgt);
    if(!keep)return hist;
    keep.axes=axes.slice();
    keep.E=Array.from(E.slice(N));
    keep.V=Array.from(V.slice(N));
    hist.push(keep);
    t=tgt;
  }
  return hist;
}

function physicalFrames(row,nn=4096) {
  const q=row.angularQ,p=row.angularP,N=q.length,w=row.w,u=row.u,ax=row.axes,h=Math.PI/(4*nn),out=[],sample=(a,t)=> {
    let x=t*2*N/Math.PI,j=Math.floor(x),d=x-j;
    let z=k=>a[(j+k+N)%N];
    return z(0)+.5*d*(z(1)-z(-1)+d*(2*z(-1)-5*z(0)+4*z(1)-z(2)+d*(3*z(0)-3*z(1)+z(2)-z(-1))))
  };
  let y=[ax[0],0,ax[1],Math.cos(ax[2]),0,Math.sin(ax[2]),0,1,0,-Math.sin(ax[2]),0,Math.cos(ax[2])];
  function rhs(t,v) {
    let Q=sample(q,t),P=sample(p,t),o=Array(12);
    for(let i=0;i<3;i++) {
      o[i]=w*v[6+i];
      o[i+3]=u*v[i+6]+P*v[i+9];
      o[i+6]=-u*v[i+3]+Q*v[i+9];
      o[i+9]=-P*v[i+3]-Q*v[i+6]
    }
    return o
  }
  let add=(x,k,t)=>x.map((v,i)=>v+t*k[i]);
  for(let j=0;j<=nn;j++) {
    if(j%(nn/256)===0)out.push(y);
    if(j===nn)break;
    let t=j*h,a=rhs(t,y),b=rhs(t+h/2,add(y,a,h/2)),c=rhs(t+h/2,add(y,b,h/2)),e=rhs(t+h,add(y,c,h));
    y=y.map((v,i)=>v+h*(a[i]+2*b[i]+2*c[i]+e[i])/6)
  }
  return {
    f:out,wideError:[Math.hypot(y[0],y[1])-ax[3],y[2]-ax[4],y[0]-y[1],Math.hypot(y[3]-Math.cos(ax[5])/Math.SQRT2,y[4]-Math.cos(ax[5])/Math.SQRT2,y[5]-Math.sin(ax[5]))]
  };
}

export function positiveTail(modes=32, step=.0002) {
  const metric=metric86(), T=metric(0).T;
  let lo=.5321,hi=.620783;
  for (let i=0;i<53;i++) {
    const mid=(lo+hi)/2;
    if (metric(mid).k<0) lo=mid;
    else hi=mid;
  }
  const cut=(lo+hi)/2, mu=.04;
  const terminal=outputWaist(mu,metric(T).w,2.135,metric(T).k,1,8192);
  const stages=shootWaist(metric,mu,terminal.gamma,modes,cut,terminal,1,step);
  if (Math.abs(stages.at(-1).t-cut)>1e-9) throw Error('requested curvature zero was not reached');
  for (const row of stages) {
    const geometry=physicalFrames(row);
    row.f=geometry.f;
    row.wideError=geometry.wideError;
  }
  const row=stages.at(-1), q=row.angularQ, p=row.angularP;
  const port= {
    q,p,sTrace:q.map((v,j)=>(p[j]**2+row.k)/v), w0:row.w,u0:row.u,k0:row.k,f:row.f, info: {
      ax:[row.axes.slice(0,3),row.axes.slice(3)],wideError:row.wideError
    }
  };
  return {
    terminal,stages,port
  };
}

if (process.argv[1] && import.meta.url===pathToFileURL(process.argv[1]).href) {
  const [filename,n='32',dt='.0002']=process.argv.slice(2);
  const result=positiveTail(Number(n),Number(dt)),end=result.stages.at(-1);
  if (filename && filename!=='-') writeFileSync(filename,JSON.stringify(result));
  console.log(JSON.stringify( {
    tau:end.t,w:end.w,u:end.u,k:end.k, qmin:end.qmin,qmax:end.qmax,shape:end.peak,I:end.I,q:end.q,p:end.p, axes:end.axes,frameCheck:end.wideError,terminalGamma:result.terminal.gamma
  }));
}
