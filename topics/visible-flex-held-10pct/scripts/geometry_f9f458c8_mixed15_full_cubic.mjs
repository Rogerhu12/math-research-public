function turn(t,eta=.05){
  const z=Math.min(t,1-t);const p=z<=eta?(z**4/(4*eta**2)-z**5/(10*eta**3))/(1-eta):
      (z*z/2-eta*z/2+.15*eta*eta)/(1-eta);
  const f=z<=eta?(z**3/eta**2-z**4/(2*eta**3))/(1-eta):(z-eta/2)/(1-eta);
  return t<=.5?[f,p]:[1-f,t-.5+p];
}
function meridianStages(cfg,delta) {
  const ratio=s=>{const [n,d=1]=s.split('/').map(Number);return n/d;};
  let stages;if(cfg.ramp_law==='flat'){
    const ep=cfg.ramp,tu=delta/(cfg.vu*(1-ep)),td=delta/(cfg.vd*(1-ep));
    stages=[[0,cfg.vu,ep*tu],[cfg.vu,cfg.vu,(1-2*ep)*tu],[cfg.vu,0,ep*tu],
      [0,-cfg.vd,ep*td],[-cfg.vd,-cfg.vd,(1-2*ep)*td],[-cfg.vd,0,ep*td]];
  }else stages=[...cfg.multistage_flat.up,...cfg.multistage_flat.down].map(z=>[ratio(z[0]),ratio(z[1]),ratio(z[2])*delta/.06]);
  let s=0,a=1;const out=stages.map(([u,v,L])=>{const row={s,a,u,v,L};s+=L;a+=L*(u+v)/2;return row;});
  return {rows:out,end:s,finalRadius:a};
}
function profile(stage,t){const [W,P]=turn(Math.min(1,Math.max(0,t)));return [stage.a+stage.L*(stage.u*t+(stage.v-stage.u)*P),stage.u+(stage.v-stage.u)*W];}

function realBridge(cut,profiles=64){
  const w=cut.backgroundSlope,ps=cut.backgroundSecond/(1+w*w)**1.5,pt=Math.atan2(1,w),peak=pt+.2*(Math.PI/2-pt),eps=peak-pt,L1=1.5*peak/4,L3=2*eps/(-ps);
  const N=profiles,x=new Float64Array(N),weights=new Float64Array(N);
  for(let i=0;i<N/2;i++){let z=Math.cos(Math.PI*(i+.75)/(N+.5)),deriv=0;
    for(let k=0;k<10;k++){let p=1,p0=0;for(let n=1;n<=N;n++){const next=((2*n-1)*z*p-(n-1)*p0)/n;p0=p;p=next;}
      deriv=N*(z*p-p0)/(z*z-1);const dz=p/deriv;z-=dz;if(Math.abs(dz)<1e-16)break;}
    x[i]=(1-z)/2;x[N-1-i]=(1+z)/2;weights[i]=weights[N-1-i]=1/((1-z*z)*deriv*deriv);}
  function ang(t,j){return j===0?peak*(3*t*t-2*t**3):peak-eps*t*t;}
  function integral(t,j){let r=0;for(let i=0;i<N;i++)r+=weights[i]*Math.sin(ang(t*x[i],j));return t*r;}
  const d1=L1*integral(1,0),d3=L3*integral(1,2),L2=(1-cut.radius-d1-d3)/Math.sin(peak);
  const A=1-d1-L2*Math.sin(peak),L=L1+L2+L3;
  function at(s){if(s<=L1){const t=Math.max(0,s/L1);return [1-L1*integral(t,0),-Math.sin(ang(t,0))];}
    if(s<=L1+L2)return [1-d1-(s-L1)*Math.sin(peak),-Math.sin(peak)];
    const t=Math.max(0,Math.min(1,(s-L1-L2)/L3));return [A-L3*integral(t,2),-Math.sin(ang(t,2))];}
  return {at,L,L1,L2,L3,peak};
}

function linearPhysicalPieces(delta,slow,cut){
  const curve=meridianStages(slow,delta),bridge=realBridge(cut),F=[];
  for(const row of curve.rows){
    function stageAt(s){const t=Math.max(0,Math.min(1,(s-row.s)/row.L)),[a,v]=profile(row,t),z=Math.min(t,1-t),t0=.05,xx=z/t0;
      const d=z<=t0?(3*xx*xx-2*xx**3)/(1-t0):1/(1-t0);
      return [a,v,(row.v-row.u)*d/row.L];}
    const breaks=[0,.05,.95,1].map(x=>row.s+row.L*x);
    for(let i=0;i<3;i++)F.push({lo:breaks[i],hi:breaks[i+1],at:stageAt});
  }
  function bridgeAt(s){const t=Math.min(bridge.L,Math.max(0,s-curve.end)),[a,v]=bridge.at(t);
    const p=bridge.peak,pt=Math.atan2(1,cut.backgroundSlope),eps=p-pt;let dp=0;
    if(t<=bridge.L1){const u=t/bridge.L1;dp=6*p*u*(1-u)/bridge.L1;}
    else if(t>bridge.L1+bridge.L2){const u=(t-bridge.L1-bridge.L2)/bridge.L3;dp=-2*eps*u/bridge.L3;}
    const b=Math.sqrt(1-v*v);return [a,v,-b*dp];}
  const old=curve.end;for(const [x,y] of [[0,bridge.L1],[bridge.L1,bridge.L1+bridge.L2],[bridge.L1+bridge.L2,bridge.L]])F.push({lo:old+x,hi:old+y,at:bridgeAt});
  return F;
}
function backwardRay(cfg,cut,D,delta,m,N=800) {
 const pieces=linearPhysicalPieces(delta,cfg,cut);let Y=[cut.backgroundSlope*(m*m-cut.radius*D)/(m*m-1),1],minscale=0;
 function f(p,t,q){const [a,v]=p.at(t),b=Math.sqrt(1-v*v),df=(-(m*m-1)*v*q[0]-m*m*b*q[1])/a;return [df,-v*df/b];}
 const plus=(y,k,h)=>[y[0]+h*k[0],y[1]+h*k[1]];
 for(let j=pieces.length-1;j>=0;j--){const p=pieces[j],n=Math.max(3,Math.ceil((p.hi-p.lo)*N)),h=-(p.hi-p.lo)/n;
   for(let i=0;i<n;i++){const t=p.hi+i*h,a=f(p,t,Y),b=f(p,t+h/2,plus(Y,a,h/2)),c=f(p,t+h/2,plus(Y,b,h/2)),d=f(p,t+h,plus(Y,c,h));Y=Y.map((q,k)=>q+h*(a[k]+2*b[k]+2*c[k]+d[k])/6);}
   const norm=Math.hypot(...Y);minscale+=Math.log(norm);Y=Y.map(x=>x/norm);
 }
 return {Y,logscale:minscale,ratio:Y[1]/Y[0]};
}
function resonance(cfg,cut,D,r0=.0749125953,N=800){
 let x=r0;for(let i=0;i<7;i++){const v=backwardRay(cfg,cut,D,x,3,N).ratio;if(Math.abs(v)<1e-12)break;
 const dt=1e-5,g=(backwardRay(cfg,cut,D,x+dt,3,N).ratio-backwardRay(cfg,cut,D,x-dt,3,N).ratio)/(2*dt);x-=v/g;
 if(!(x>.04&&x<.14))throw Error('Outside the nearby primary branch');
 }return x;
}
function fullMixedField(cfg,cut,D,delta,N,c,G=.001,through=3,asProvider=false){
  const pieces=linearPhysicalPieces(delta,cfg,cut),steps=pieces.map(p=>2*Math.max(3,Math.ceil((p.hi-p.lo)*N)));
  function rk(p,s,h,y,fun){
    const plus=(w,u,t)=>w.map((x,i)=>x+t*u[i]);
    const a=fun(p,s,y),b=fun(p,s+h/2,plus(y,a,h/2)),cc=fun(p,s+h/2,plus(y,b,h/2)),d=fun(p,s+h,plus(y,cc,h));
    return y.map((q,i)=>q+h*(a[i]+2*b[i]+2*cc[i]+d[i])/6);
  }
  function linear(p,s,w,m){const [a,v]=p.at(s),b=Math.sqrt(1-v*v),df=(-(m*m-1)*v*w[0]-m*m*b*w[1])/a;return [df,-v*df/b];}
  function normalized(m){
    let y=[cut.backgroundSlope*(m*m-cut.radius*D[m/3-1])/(m*m-1),1],nodes=[];
    for(let j=pieces.length-1;j>=0;j--){const p=pieces[j],h=(p.hi-p.lo)/steps[j],arr=[];arr[steps[j]]=y;
      for(let i=steps[j]-1;i>=0;i--){y=rk(p,p.lo+(i+1)*h,-h,y,(pp,s,z)=>linear(pp,s,z,m));arr[i]=y;}
      nodes[j]=arr;}
    const scale=y[0],inletError=y[1]/y[0];
    function at(j,s){const p=pieces[j],n=steps[j],h=(p.hi-p.lo)/n,z=Math.min(n,Math.max(0,(s-p.lo)/h)),i=Math.min(n-1,Math.floor(z)),t=z-i;
      const A=nodes[j][i],B=nodes[j][i+1],dA=linear(p,p.lo+i*h,A,m),dB=linear(p,p.lo+(i+1)*h,B,m);
      const w=A.map((q,k)=>(q*(1+2*t)*(1-t)**2+B[k]*t*t*(3-2*t)+h*t*(1-t)*((1-t)*dA[k]-t*dB[k]))/scale);
      return [w,linear(p,s,w,m)];}
    return {at,inletError};
  }
  const rays=[normalized(3),normalized(9)],weights=[1-c,c],modes=[3,9],even=[0,6,12,18],dot=(x,y)=>x[0]*y[0]+x[1]*y[1];
  const cc=(i,j,k)=>.5*((k===Math.abs(i-j))+(k===i+j));
  const ss=(i,j,k)=>.5*((k===Math.abs(i-j))-(k===i+j));
  const cs=(i,j,k)=>.5*((k===i+j)+Math.sign(j-i)*(k===Math.abs(j-i)));
  const samples=pieces.map((p,j)=>new Array(2*steps[j]+1));
  function sample(j,idx){
    if(samples[j][idx])return samples[j][idx];
    const p=pieces[j],h=(p.hi-p.lo)/steps[j],s=p.lo+idx*h/2,[a,v]=p.at(s),b=Math.sqrt(1-v*v),terms={};
    const vals=rays.map((r,l)=>{const m=modes[l],d=weights[l],K=m-1/m,[[f,g],[fl,gl]]=r.at(j,s);
      return {m,A:[d*K*f,d*m*g],dA:[d*K*fl,d*m*gl],H:[d*fl,d*gl],T:d*fl/m,f:d*f,g:d*g,fl:d*fl,gl:d*gl};});
    for(const k of even){
      let P=0,dP=0,C=0,S=0;
      for(const x of vals)for(const y of vals){
        const s2=ss(x.m,y.m,k);
        P-=s2*dot(x.A,y.A)/(2*a);dP-=s2*(dot(x.A,y.dA)+dot(x.dA,y.A))/(2*a);
        C-=cs(x.m,y.m,k)*dot(x.H,y.A);S+=cc(x.m,y.m,k)*dot(x.H,y.H)+s2*x.T*y.T;
      }
      dP-=v*P/a;
      const fR=dP-v*P/a+k*C/a,fZ=(-v*fR-S/2)/b;
      terms[k]={P,dP,S,fR,fZ};
    }
    return samples[j][idx]={a,v,b,vals,terms};
  }
  function line(k,rev){
    const j=pieces.length-1,i=2*steps[j],{a,v,b,terms}=sample(j,i),lR=(k*k-1)*v*v/(a*b),lZ=k*k*v/a+D[k/3-1]/Math.sqrt(cut.E),lF=terms[k].fZ;
    const norm=Math.hypot(lR,lZ);let w=rev?[lZ/norm,-lR/norm,-lF/norm]:[1,0,0];const store=[];
    function rhs(j,i,q){
      const {a,v,b,terms}=sample(j,i),{fR,fZ}=terms[k],ar=-(k*k-1)*v/a,az=-k*k*b/a,br=-v*ar/b,bz=-v*az/b;
      const len=Math.hypot(q[0],q[1]),u=q[0]/len,z=q[1]/len,g=ar*u+az*z,h=br*u+bz*z,rate=u*g+z*h;
      return [g-rate*u,h-rate*z,(ar+bz-rate)*q[2]+u*fZ-z*fR];
    }
    const plus=(w,q,h)=>w.map((x,i)=>x+h*q[i]);
    for(let t=0;t<pieces.length;t++){const j=rev?pieces.length-1-t:t,p=pieces[j],n=steps[j],sign=rev?-1:1,h=sign*(p.hi-p.lo)/n,rows=[];rows[rev?n:0]=w;
      for(let l=0;l<n;l++){const i=rev?n-l:l,idx=2*i,a=rhs(j,idx,w),b=rhs(j,idx+sign,plus(w,a,h/2)),c=rhs(j,idx+sign,plus(w,b,h/2)),d=rhs(j,idx+2*sign,plus(w,c,h));
        w=w.map((u,k)=>u+h*(a[k]+2*b[k]+2*c[k]+d[k])/6);const length=Math.hypot(w[0],w[1]);w[0]/=length;w[1]/=length;rows[i+sign]=w;
      }store[j]=rows;
    }
    return store;
  }
  const second={};for(const k of even.slice(1))second[k]=[line(k,false),line(k,true)];
  const angles=Array.from({length:64},(_,i)=>{const t=2*Math.PI*i/64,M=[3,6,9,12,15,18,21,27];return Object.fromEntries(M.map(k=>[k,[Math.cos(k*t),Math.sin(k*t)]]));});
  const curvature=[3,9,15,21,27],cubeSamples=pieces.map(()=>[]);
  function physicalCubic(j,i){
    if(cubeSamples[j][i])return cubeSamples[j][i];
    const {a,v,b,terms,vals}=sample(j,2*i),sec=[];const fc=Object.fromEntries(curvature.map(k=>[k,[0,0,0,0]]));
    for(const k of even.slice(1)){
      const [fo,ba]=second[k],[u,w,d]=fo[j][i],[v0,z,e]=ba[j][i],det=u*z-w*v0,R=(d*v0-u*e)/det,J=(z*d-w*e)/det,{P,dP,S,fR}=terms[k];
      const dR=(-(k*k-1)*v*R-k*k*b*J)/a+fR, dJ=(-v*dR-S/2)/b, T=(P-R)/k,dT=(dP-dR)/k;
      sec.push({k,R,J,dR,dJ,T,dT,P,dP});
    }
    for(const cs of angles){
      let Vr=0,Vz=0,Vdr=0,Vdz=0,Hr=0,Ht=0,Hz=0,Wr=0,Wt=terms[0].P,Wz=0,Wdr=0,Wdt=terms[0].dP,Wdz=0,
        Qr=terms[0].dP,Qt=0,Qz=(-v*terms[0].dP-terms[0].S/2)/b;
      for(const E of vals){const m=E.m,[cc,ss]=cs[m];Vr-=E.A[0]*ss;Vz-=E.A[1]*ss;Vdr-=E.dA[0]*ss;Vdz-=E.dA[1]*ss;
        Hr+=E.fl*cc;Ht-=E.T*ss;Hz+=E.gl*cc;}
      for(const E of sec){const {k,R,J,dR,dJ,T,dT,P,dP}=E,[cc,ss]=cs[k];
        Wr-=(k*R+T)*ss;Wt+=P*cc;Wz-=k*J*ss;Wdr-=(k*dR+dT)*ss;Wdt+=dP*cc;Wdz-=k*dJ*ss;
        Qr+=dR*cc;Qt+=dT*ss;Qz+=dJ*cc;}
      const force=[Vr*Wr+Vz*Wz,Vdr*Wr+Vdz*Wz+Vr*Wdr+Vz*Wdz,Hr*Wr+Ht*Wt+Hz*Wz+Qr*Vr+Qz*Vz,2*(Hr*Qr+Ht*Qt+Hz*Qz)];
      for(const k of curvature){const [cc,ss]=cs[k],f=fc[k];for(let l=0;l<4;l++)f[l]+=2*force[l]*(l===2?ss:cc)/angles.length;}
    }
    const out={};for(const k of curvature){const [A,Ad,C,S]=fc[k],P=-A/a,dP=-Ad/a-v*P/a,fR=dP-v*P/a+k*C/a,fZ=(-v*fR-S/2)/b;out[k]={P,dP,S,fR,fZ};}
    return cubeSamples[j][i]={a,v,b,out};
  }
  function thirdLine(k,reverse,startRadial=null){
    const j=pieces.length-1,n=steps[j],{a,v,b,out}=physicalCubic(j,n),lR=(k*k-1)*v*v/(a*b),lZ=k*k*v/a+D[k/3-1]/Math.sqrt(cut.E),lF=out[k].fZ,norm=Math.hypot(lR,lZ);
    let w=reverse?[lZ/norm,-lR/norm,-lF/norm]:startRadial===null?[1,0,0]:[0,1,-startRadial];
    const all=[],plus=(w,u,h)=>w.map((z,i)=>z+h*u[i]); 
    const rhs=(j,i,q)=>{const {a,v,b,out}=physicalCubic(j,i),{fR,fZ}=out[k],ar=-(k*k-1)*v/a,az=-k*k*b/a,br=-v*ar/b,bz=-v*az/b;
      const len=Math.hypot(q[0],q[1]),u=q[0]/len,z=q[1]/len,g=ar*u+az*z,h=br*u+bz*z,rate=u*g+z*h;
      return [g-rate*u,h-rate*z,(ar+bz-rate)*q[2]+u*fZ-z*fR];};
    for(let pass=0;pass<pieces.length;pass++){const j=reverse?pieces.length-1-pass:pass,p=pieces[j],n=steps[j],sgn=reverse?-1:1,h=sgn*(p.hi-p.lo)*2/n,rows=[];
      rows[reverse?n:0]=w;
      for(let r=0;r<n;r+=2){const i=reverse?n-r:r,A=rhs(j,i,w),B=rhs(j,i+sgn,plus(w,A,h/2)),C=rhs(j,i+sgn,plus(w,B,h/2)),E=rhs(j,i+2*sgn,plus(w,C,h));
        w=w.map((u,k)=>u+h*(A[k]+2*B[k]+2*C[k]+E[k])/6);const l=Math.hypot(w[0],w[1]);w[0]/=l;w[1]/=l;rows[i+2*sgn]=w;}
      all[j]=rows;
    }return all;
  }
  const trigN=128,allK=[3,6,9,12,15,18,21,27],trig=Array.from({length:trigN},(_,i)=>Object.fromEntries(allK.map(k=>[k,[Math.cos(2*Math.PI*i*k/trigN),Math.sin(2*Math.PI*i*k/trigN)]])));
  const intersect=(fs,bs)=>{const [u,w,d]=fs,[v,z,e]=bs,det=u*z-w*v;if(!Number.isFinite(det)||Math.abs(det)<1e-10)throw Error('Unresolved physical state line');return [(d*v-u*e)/det,(z*d-w*e)/det,Math.abs(det)];};
  const alpha={},beta={},core={},third={},relative={};
  for(const k of even.slice(1)){let ci=0;for(let i=0;i<2;i++)for(let j=0;j<2;j++){const m=modes[i],n=modes[j];ci-=ss(m,n,k)*(m-1/m)*(n-1/n)*weights[i]*weights[j]/2;}
    const [f,b]=second[k];alpha[k]=intersect(f[0][0],b[0][0])[0]-ci;}
  if(through>=3){for(const k of curvature){
      let C=0;for(const t of trig){const L=modes.reduce((z,m,i)=>z+(m-1/m)*weights[i]*t[m][1],0),Lp=modes.reduce((z,m,i)=>z+(m*m-1)*weights[i]*t[m][0],0),M=even.slice(1).reduce((z,m)=>z+(m-1/m)*alpha[m]*t[m][1],0);
        C+=2*(-.5*L*L*Lp-L*M)*t[k][0]/trigN;}
      core[k]=C;third[k]=[null,thirdLine(k,true)];const [u,w,d]=third[k][1][0][0];
      beta[k]=k===3||k===9?0:-d/w-C;
    }
    beta[3]=-(beta[15]+beta[21]+beta[27]);
    for(const k of curvature)third[k][0]=thirdLine(k,false,k===3||k===9?core[k]+beta[k]:null);
  }
  function coeffs(j,i,order){
    const src=sample(j,2*i),{a,v,b,terms,vals}=src,terms3=order>=3?physicalCubic(j,i).out:null,C=[];
    let R0=a,dR0=v,dZ0=b;
    if(order>=2){R0+=G**2*terms[0].P;dR0+=G**2*terms[0].dP;dZ0+=G**2*(-v*terms[0].dP-terms[0].S/2)/b;}
    for(const x of vals)C.push([x.m,G*x.f,-G*x.f/x.m,G*x.g,G*x.fl,-G*x.fl/x.m,G*x.gl]);
    if(order>=2)for(const k of even.slice(1)){
      const [R,J]=intersect(second[k][0][j][i],second[k][1][j][i]),{P,dP,S,fR}=terms[k],dR=(-(k*k-1)*v*R-k*k*b*J)/a+fR,dJ=(-v*dR-S/2)/b;
      C.push([k,G*G*R,G*G*(P-R)/k,G*G*J,G*G*dR,G*G*(dP-dR)/k,G*G*dJ]);}
    if(order>=3)for(const k of curvature){
      const [R,J,det]=intersect(third[k][0][j][i],third[k][1][j][i]),{P,dP,S,fR}=terms3[k],dR=(-(k*k-1)*v*R-k*k*b*J)/a+fR,dJ=(-v*dR-S/2)/b;
      if(!relative[k])relative[k]={min_det:1,max_R:0,max_T:0,max_J:0,inlet_height:0};
      relative[k].min_det=Math.min(relative[k].min_det,det);relative[k].max_R=Math.max(relative[k].max_R,Math.abs(R));relative[k].max_T=Math.max(relative[k].max_T,Math.abs((P-R)/k));relative[k].max_J=Math.max(relative[k].max_J,Math.abs(J));
      if(j===0&&i===0)relative[k].inlet_height=J;
      C.push([k,G**3*R,G**3*(P-R)/k,G**3*J,G**3*dR,G**3*(dP-dR)/k,G**3*dJ]);}
    return {a,v,b,R0,dR0,dZ0,C};
  }
  if(asProvider){
  const physical=Array(24).fill(0);physical[0]=weights[0]*G;physical[2]=weights[1]*G;
  for(const k of even.slice(1))physical[k/3-1]=G*G*alpha[k];
  if(through>=3)for(const k of curvature)physical[k/3-1]+=G**3*beta[k];
  const cached=pieces.map(()=>new Map());
  function stateAt(j,i){const a=cached[j];if(!a.has(i))a.set(i,coeffs(j,i,through));return a.get(i);}
  function at(s){let j=pieces.findIndex(p=>s<=p.hi+1e-14);if(j<0)j=pieces.length-1;const p=pieces[j],n=steps[j]/2,h=(p.hi-p.lo)/n,
    a=Math.min(n,Math.max(0,(s-p.lo)/h)),i=Math.min(n-1,Math.floor(a)),t=a-i,e=1-t,f=stateAt(j,2*i),g=stateAt(j,2*i+2);
    const H=(y,z,dy,dz)=>y*(1+2*t)*e*e+z*t*t*(3-2*t)+h*t*e*(e*dy-t*dz);
    const r=H(f.R0-f.a,g.R0-g.a,f.dR0-f.v,g.dR0-g.v),m=[];
    for(let l=0;l<f.C.length;l++){const x=f.C[l],y=g.C[l];m.push([x[0],H(x[1],y[1],x[4],y[4]),H(x[2],y[2],x[5],y[5]),H(x[3],y[3],x[6],y[6])]);}
    return {r,m};
  }
  return {alpha,beta,physical,at};  }
  function defect(rows){
    const {a,v,R0,dR0,dZ0,C}=rows;let minM=1,maxErr=0,maxGram=0,maxArclength=0,maxK=0,square=0,meanZ=0;
    for(const th of trig){let x1=0,x2=R0,x3=0,y1=-R0,y2=0,y3=0,h1=dR0,h2=0,h3=dZ0;
      for(const [k,R,T,Z,dR,dT,dZ] of C){const [co,si]=th[k];
        x1-=(k*R+T)*si;x2+=(R+k*T)*co;x3-=k*Z*si;
        y1-=((k*k+1)*R+2*k*T)*co;y2-=((k*k+1)*T+2*k*R)*si;y3-=k*k*Z*co;
        h1+=dR*co;h2+=dT*si;h3+=dZ*co;}
      const speed=Math.hypot(x1,x2,x3),T=[x1/speed,x2/speed,x3/speed],tang=T[0]*y1+T[1]*y2+T[2]*y3,n=[y1-tang*T[0],y2-tang*T[1],y3-tang*T[2]],mag=Math.hypot(...n),kap=mag/speed**2,n0=n.map(z=>z/mag),bin=[T[1]*n0[2]-T[2]*n0[1],T[2]*n0[0]-T[0]*n0[2],T[0]*n0[1]-T[1]*n0[0]],L=-v/(a*kap),margin=1-L*L;
      minM=Math.min(margin,minM);maxK=Math.max(maxK,kap);if(margin<=0)continue;
      const residual=n0.map((z,k)=>[h1,h2,h3][k]-L*z-Math.sqrt(margin)*bin[k]),err=Math.hypot(...residual);
      maxErr=Math.max(maxErr,err);square+=err**2/trigN;meanZ+=residual[2]/trigN;
      maxGram=Math.max(maxGram,Math.abs(h1*h1+h2*h2+h3*h3-1),Math.abs((x1*h1+x2*h2+x3*h3)/a),Math.abs((speed/a)**2-1));maxArclength=Math.max(maxArclength,Math.abs(speed/a-1));}
    return {minM,maxErr,maxGram,maxArclength,maxK,rms:Math.sqrt(square),meanZ};
  }
  const limits=[];for(let order=1;order<=through;order++){let worst={maxErr:0},atCell={maxErr:0},minM=1,maxGram=0,maxK=0;
    for(let j=0;j<pieces.length;j++){const p=pieces[j],n=steps[j],Nsample=Math.max(4,Math.ceil(190*(p.hi-p.lo)));for(let l=0;l<=Nsample;l++){const i=2*Math.min(n/2,Math.round((n/2)*l/Nsample)),t=p.lo+(p.hi-p.lo)*i/n,stat=defect(coeffs(j,i,order));
      if(stat.maxErr>worst.maxErr)worst={s:t,...stat};if(t>=.48299745413700446&&t<=.48738834008370446&&stat.maxErr>atCell.maxErr)atCell={s:t,...stat};
      minM=Math.min(minM,stat.minM);maxGram=Math.max(maxGram,stat.maxGram);maxK=Math.max(maxK,stat.maxK);
    }if(.485>=p.lo&&.485<=p.hi){const i=2*Math.round((.485-p.lo)/(p.hi-p.lo)*n/2),s=p.lo+(p.hi-p.lo)*i/n,stat=defect(coeffs(j,i,order));if(stat.maxErr>atCell.maxErr)atCell={s,...stat};}}
    limits.push({order,physical_cauchy_worst:worst,down_original_cell121_window:atCell,minimum_frenet_margin:minM,maximum_gram_error:maxGram,maximum_section_curvature:maxK});
  }
  const physical=Array(24).fill(0);physical[0]=weights[0]*G;physical[2]=weights[1]*G;for(const k of even.slice(1))physical[k/3-1]=G*G*alpha[k];if(through>=3)for(const k of curvature)physical[k/3-1]+=G**3*beta[k];
  return {N,c,G,delta,alpha,beta,core,third_fields:relative,limits,physical_support_24:physical,linear_inlet_mismatch:rays.map(z=>z.inletError)};
}
function originalMixedCompare(config,rec,chart,nominal,G,order,kind,radialTarget=null,onlyCell=null){
 const q=.012,M=24,n=73,cut=rec.actual_port_cut,delta=kind==='down'?.07381544581:.07297631341-.04519621*G**2,
  br=realBridge(cut),provider=fullMixedField(config,cut,rec.linear_slopes_24,delta,nominal,.15,G,order,true),
  curve=meridianStages(config,delta),baseref=meridianStages(config,config.delta),pr0=baseref.end,er0=pr0+br.L,
  prefix=curve.end,end=prefix+br.L,nt=768,steps=3072,sp=prefix/(pr0/er0),
  cutoff=curve.rows.slice(0,config.multistage_flat.up.length).reduce((s,v)=>s+v.L,0)/2,ar=A=>new Float64Array(A),
  H=provider.physical,mat=u=>u+H.reduce((s,a,k)=>s+(1-9*(k+1)**2)*a*Math.sin(3*(k+1)*u)/(3*(k+1)),0),
  rad=u=>1+H.reduce((s,a,k)=>s+(1-9*(k+1)**2)*a*Math.cos(3*(k+1)*u),0);
 const cs=chart.values,dl=new Float64Array(65).fill(4),rhs=new Float64Array(65);dl[0]=dl[64]=2;
 rhs[0]=6*64**2*(cs[1]-cs[0]);rhs[64]=6*(64*chart.final_derivative-64**2*(cs[64]-cs[63]));
 for(let j=1;j<64;j++)rhs[j]=6*64**2*(cs[j-1]-2*cs[j]+cs[j+1]);
 for(let j=1;j<65;j++){const k=1/dl[j-1];dl[j]-=k;rhs[j]-=k*rhs[j-1];}rhs[64]/=dl[64];for(let j=63;j>=0;j--)rhs[j]=(rhs[j]-rhs[j+1])/dl[j];
 function at(s){if(s>=prefix)return br.at(s-prefix);
  const stage=curve.rows.find(row=>s<=row.s+row.L+1e-15)||curve.rows.at(-1);return profile(stage,(s-stage.s)/stage.L);}
 function material(x){const join=pr0/er0,a=prefix/pr0;
   if(x<=join)return [x*sp,sp];
   const t=(x-join)/(1-join),smooth=t**3*(10+t*(-15+6*t)),d=30*t*t*(1-t)**2;
   return [prefix+br.L*(a*t+(1-a)*smooth),br.L/(1-join)*(a+(1-a)*d)];}
 function eJet(s){const x=s/end*64,i=Math.min(63,Math.max(0,Math.floor(x))),t=x-i,w=1-t;
   const e=.096*(w*cs[i]+t*cs[i+1]+((w**3-w)*rhs[i]+(t**3-t)*rhs[i+1])/(6*64**2)),de=.096*64/end*(cs[i+1]-cs[i]+((1-3*w*w)*rhs[i]+(3*t*t-1)*rhs[i+1])/(6*64**2));
 const u=Math.max(0,Math.min(1,(s/end-.75)/.25)),c=1-u**3*(10+u*(-15+6*u)),cp=-30*u*u*(1-u)**2/(.25*end);return [e*c,de*c+e*cp];}
 const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
 function cy(r,t,angle){return [r*Math.cos(angle)-t*Math.sin(angle),r*Math.sin(angle)+t*Math.cos(angle),0];}
 function add(v,A,x,psiN){v[0]+=x[0]/psiN;for(let k=1;k<=M;k++){v[k]+=2*x[0]*A.cos[k]/psiN;v[M+k]+=2*x[1]*A.sin[k]/psiN;v[2*M+k]+=2*x[2]*A.cos[k]/psiN;}}
 const P=ar(n),cache=[];
 for(let j=0;j<steps;j++){const u=2*Math.PI*j/steps,c3=Math.cos(3*u),s3=Math.sin(3*u),td=-.096*s3/3,theta=u+td,cos=ar(M+1),sin=ar(M+1);
   for(let k=1;k<=M;k++){cos[k]=Math.cos(3*k*u);sin[k]=Math.sin(3*k*u);}
   let phi=theta,lo=theta-1,hi=theta+1;for(let p=0;p<22;p++){const r=mat(phi)-theta;if(Math.abs(r)<3e-15)break;if(r>0)hi=phi;else lo=phi;const v=phi-r/rad(phi);phi=v>=lo&&v<=hi?v:(lo+hi)/2;}
   const h=1+H.reduce((z,v,k)=>z+v*Math.cos(3*(k+1)*phi),0),hp=H.reduce((z,v,k)=>z-3*(k+1)*v*Math.sin(3*(k+1)*phi),0),
    ww=1-.096*c3,wp=.288*s3,norm=phi-u,A={u,c3,s3,cos,sin,td,theta};
   A.g=cy(h,hp,norm);A.g1=cy(0,ww,norm);A.g2=cy(-ww*ww/rad(phi),wp,norm);
   const C=cy(1,0,td);add(P,A,A.g.map((x,k)=>x-C[k]),steps);cache.push(A);
 }
 function jets(y,A){
   let r=y[0],t=0,z=0,rs=0,ts=0,zs=0,r2=0,t2=0,z2=0;
   for(let k=1;k<=M;k++){const m=3*k,co=A.cos[k],sn=A.sin[k],R=y[k],T=y[M+k],Z=y[2*M+k];
      r+=R*co;t+=T*sn;z+=Z*co;rs-=m*R*sn;ts+=m*T*co;zs-=m*Z*sn;r2-=m*m*R*co;t2-=m*m*T*sn;z2-=m*m*Z*co;}
   return [[r,t,z],[rs-t,ts+r,zs],[r2-r-2*ts,t2-t+2*rs,z2]];
 }
 for(const A of cache){const B=jets(P,A),ww=1-.096*A.c3,wp=.288*A.s3,C0=cy(1,0,A.td),C1=cy(0,ww,A.td),C2=cy(-ww*ww,wp,A.td);
   A.H=[A.g,A.g1,A.g2].map((v,i)=>v.map((x,j)=>x-[C0,C1,C2][i][j]-B[i][j]));}
 function shapes(s){const y=ar(n),{r,m}=provider.at(s),ep=eJet(s)[0];
   for(const z of cache){const td=-ep*z.s3/3,t=z.u+td;let R=r,T=0,Z=0;
     for(const [k,rk,tk,jk] of m){const c=Math.cos(k*t),d=Math.sin(k*t);R+=rk*c;T+=tk*d;Z+=jk*c;}
     const vec=cy(R,T,td);vec[2]=Z;add(y,z,vec,steps);}return y;}
 const minimum={m:1,at:null};
 function fun(x,y){const [s,ds]=material(x),[a,v]=at(s),e=eJet(s),out=ar(n),tw=Math.max(0,Math.min(1,(s/prefix-.5)/.4)),chi=1-tw**3*(10+tw*(-15+6*tw)),chp=-30*tw*tw*(1-tw)**2/(.4*prefix),h=a*chi,hp=v*chi+a*chp;
   for(let j=0;j<nt;j++){const A=cache[j*steps/nt],td=-e[0]*A.s3/3,w=1-e[0]*A.c3,wp=3*e[0]*A.s3,ud=-e[1]*A.s3/3,
      C1=cy(0,a*w,td),C2=cy(-a*w*w,a*wp,td),gs=cy(v,a*ud,td),b=jets(y,A),D=b[1].map((z,k)=>z+C1[k]+h*A.H[1][k]),dd=b[2].map((z,k)=>z+C2[k]+h*A.H[2][k]),
      len=Math.hypot(...D),T=D.map(z=>z/len),dp=dot(dd,T),nv=dd.map((z,k)=>z-dp*T[k]),nn=Math.hypot(...nv),N=nv.map(z=>z/nn),Bin=cross(T,N),
      ac=-v*len*len/(a*nn),bt=Math.sqrt(1-ac*ac),V=N.map((z,k)=>ds*(ac*z+bt*Bin[k]+ud/w*D[k]-gs[k]-hp*A.H[0][k]));
     if(1-ac*ac<minimum.m){minimum.m=1-ac*ac;minimum.at=[s,j];}
     add(out,A,V,nt);}return out;}
 const ref=meridianStages(config,config.delta),rlen=er0,knots=[0,1];
 for(const r of ref.rows){knots.push(r.s/rlen,(r.s+r.L)/rlen);if(r.u!==r.v)knots.push((r.s+.05*r.L)/rlen,(r.s+.95*r.L)/rlen);}
 const base=Array.from({length:401},(_,i)=>i/400).filter(x=>!knots.some(k=>Math.abs(k-x)<=2e-11));
 const sorted=base.concat(knots).sort((a,b)=>a-b),mesh=sorted.filter((v,i)=>i===0||v-sorted[i-1]>2e-12);

 const first=shapes(0),diff=P.map((v,i)=>v-first[i]);
 const cacheRad=new Map();
 function state(x){
   if(!cacheRad.has(x)){const [s]=material(x),t=Math.min(1,s/cutoff),fall=1-t**3*(10+t*(-15+6*t));
     const y=x===0?P:shapes(s).map((v,i)=>v+fall*diff[i]);cacheRad.set(x,{y,rhs:fun(x,y)});}
   return cacheRad.get(x);
 }
 function cell(x,r){const step=r-x,A=state(x),B=state(r),v0=A.y,v1=B.y,f0=A.rhs,f1=B.rhs;
   function herm(t){const w=1-t;const y=v0.map((v,i)=>v*(1+2*t)*w*w+v1[i]*t*t*(3-2*t)+step*t*w*(w*f0[i]-t*f1[i]));
    const yd=v0.map((v,i)=>6*t*w*(v1[i]-v)/step+(1-4*t+3*t*t)*f0[i]+(3*t*t-2*t)*f1[i]);return [y,yd];}
   const cc=herm(.5),fm=fun(x+step/2,cc[0]),coll=v0.map((v,j)=>(v1[j]-v-step*(f0[j]+4*fm[j]+f1[j])/6)/q);
   const scale=(res,f)=>res.reduce((s,x,i)=>s+(x/(1+Math.abs(f[i]/q)))**2,0);
   const gauss=[.5-Math.sqrt(3/7)/2,.5+Math.sqrt(3/7)/2].map(t=>{const [y,d]=herm(t),f=fun(x+step*t,y);return scale(d.map((v,j)=>(v-f[j])/q),f);});
   const rms=Math.sqrt(.5*((32/45)*scale(coll.map(z=>1.5*z/step),fm)+(49/90)*(gauss[0]+gauss[1]))),s0=material(x)[0];
   return {rms,at:[s0,material(r)[0]],coll:Math.max(...coll.map(Math.abs))};
 }
 if(onlyCell!==null)return {kind,G,order,mesh_nodes:mesh.length,index:onlyCell,row:cell(mesh[onlyCell],mesh[onlyCell+1])};
 const cells=mesh.slice(0,-1).map((x,i)=>({i,...cell(x,mesh[i+1])}));
 if(radialTarget!==null){
 const leaves=[],byParent=new Map();
 const target=radialTarget, depthLimit=5;
 function refine(x,hi,row,parent,depth){
   if(row.rms<=target||depth===depthLimit){leaves.push({original:parent,depth,rms:row.rms,lo:row.at[0],hi:row.at[1]});return;}
   const mid=.5*(x+hi);
   refine(x,mid,cell(x,mid),parent,depth+1);
   refine(mid,hi,cell(mid,hi),parent,depth+1);
 }
 for(let i=0;i<cells.length;i++)refine(mesh[i],mesh[i+1],cells[i],i,0);
 for(const v of leaves){const b=byParent.get(v.original)||[0,0];b[0]++;b[1]=Math.max(b[1],v.rms);byParent.set(v.original,b);}
 const [_,ds]=material(1),{y:last,rhs:rr}=state(1);
 const weighted=rec.linear_slopes_24.map((v,i)=>(rr[49+i]/ds+v*last[49+i]/Math.sqrt(cut.E))/.02);
 return {G,nominal,delta,native_scale:q,material_warp:.012,original_mesh:mesh.length,
   original_max:Math.max(...cells.map(c=>c.rms)),target,depth_limit:depthLimit,
   refined_nodes:leaves.length+1,original_cells_refined:Array.from(byParent.values()).filter(v=>v[0]>1).length,
   boundary97_inf:Math.max(...weighted.map(Math.abs)),min_original_and_refinement_probes:minimum,
   depth_histogram:Array.from({length:depthLimit+1},(_,j)=>[j,leaves.filter(v=>v.depth===j).length]),
   failing:leaves.filter(r=>r.rms>target).length,
   worst:leaves.sort((a,b)=>b.rms-a.rms).slice(0,6)};
 }
 const all=cells.map(v=>({i:v.i,s0:v.at[0],s1:v.at[1],rms:v.rms,coll:v.coll}));
 const touched=all.filter(v=>v.s0<cutoff).length,
   affectedMax=Math.max(...all.filter(v=>v.s0<cutoff).map(v=>v.rms)),
   otherMax=Math.max(...all.filter(v=>v.s0>=cutoff).map(v=>v.rms));
 const [_,ds]=material(1),{y:last,rhs:rr}=state(1),terminal=rec.linear_slopes_24.map((v,i)=>rr[49+i]/ds+v*last[49+i]/Math.sqrt(cut.E));
 return {kind,G,order,nominal,delta,physical_support_24:H,profile_mesh_nodes:mesh.length,total_cells:all.length,
 original_projection:steps,original_rhs_angular:nt,minimum_margin:minimum,max_rms:Math.max(affectedMax,otherMax),
 physical_terminal_max:Math.max(...terminal.map(Math.abs)),boundary97_inf:Math.max(...terminal.map(x=>Math.abs(x)/.02)),
 physical_inlet_correction:Math.max(...diff.map(Math.abs)),worst:all.sort((a,b)=>b.rms-a.rms).slice(0,6)};
}
function mixed15Comparison(down,up,port,chart,mode){
 const rec={actual_port_cut:port.cut,linear_slopes_24:port.linearSlope},c=.15;
 if(mode==='small-refinement'){
   return originalMixedCompare(up,rec,chart,4800,.0002,3,'mixed15',1.85e-7);
 }
 if(mode==='native'){
   return {down_check:originalMixedCompare(down,rec,chart,4800,.001,2,'down',null,121),
      mixed15:[[.001,2],[.001,3],[.0002,3]].map(([G,k])=>originalMixedCompare(up,rec,chart,4800,G,k,'mixed15'))};
 }
 if(mode==='field'){
   const full=fullMixedField(up,port.cut,port.linearSlope,.07297631341-.04519621e-6,4800,c,.001,3),levels=[];
   for(const [C,L,dd,k] of [[down,'fixed_down',.07381544581,2],[up,'mixed15',.07297631341,3]]){
     for(const G of [.001,.0005,.0002]){
       const delta=L==='mixed15'?dd-.04519621*G**2:dd,z=L==='mixed15'&&G===.001?full:fullMixedField(C,port.cut,port.linearSlope,delta,L==='mixed15'?4800:2400,c,G,k);
       levels.push({profile:L,G,actual_delta:delta,rates:z.limits.map(x=>[x.order,x.physical_cauchy_worst.maxErr,x.maximum_gram_error,x.down_original_cell121_window.maxErr]),beta:z.beta});
     }
   }
   return {full_mixed15:full,amplitude_levels:levels};
 }
 throw Error('Expected field, native or small-refinement');
}
import fs from 'node:fs';
import {createHash} from 'node:crypto';
const [mode,downName,upName,portName,chartName]=process.argv.slice(2);
if(!chartName)throw Error('Usage: node geometry_f9f458c8_mixed15_full_cubic.mjs field|native|small-refinement OLD-DOWN.json MIXED15.json actual-port.json actual-chart.json');
const bytes=[downName,upName,portName,chartName].map(p=>fs.readFileSync(p));
const blob=b=>createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');
if(blob(bytes[0])!=='ff89eaeac780e73bf205769bc83e10ef2bb72bff'||blob(bytes[1])!=='8b9f4a68784a4ef1e6ec56a9686453a02eda9ebe'||
 createHash('sha256').update(bytes[2]).digest('hex')!=='55d3f070e91c0a4e3f61969a105c77f3a76b2c2941cde3f9671ce0b0090e4fa2'||
 createHash('sha256').update(bytes[3]).digest('hex')!=='dc85dda524e03896b4afa552bd1f859b73cf96f88033565ff910e227034f2f93')throw Error('The physical input, port or chart differs');
const [down,up,port,chart]=bytes.map(b=>JSON.parse(b));
console.log(JSON.stringify(mixed15Comparison(down,up,port,chart,mode),null,2));
