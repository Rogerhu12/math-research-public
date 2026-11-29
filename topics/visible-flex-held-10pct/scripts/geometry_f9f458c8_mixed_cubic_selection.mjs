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
function doubleDown(cfg,v,T=.24){const C=JSON.parse(JSON.stringify(cfg)),u=(.24/T-v)/2,vs=[0,-u,-v,-u,0];C.multistage_flat.down=vs.slice(1).map((z,i)=>[String(vs[i]),String(z),String(T/4)]);return C;}function twoPeakProfile(cfg,v){const c=JSON.parse(JSON.stringify(cfg)),sum=164160/227000,w=(sum-v)/2;const vs=[0,w,v,w,0];c.multistage_flat.up=vs.slice(1).map((z,i)=>[String(vs[i]),String(z),'227/2736']);return c;}function doubleResonance(cfg,cut,D,N,v0=.033){
  let v=v0,delta=.07318;const f=(x)=>{const conf=twoPeakProfile(cfg,x);const d=resonance(conf,cut,D[0],delta,N);return [backwardRay(conf,cut,D[2],d,9,N).Y[1],d];};
  for(let j=0;j<6;j++){const [val,d]=f(v);delta=d;if(Math.abs(val)<1e-13)break;const h=1e-6;v-=val/((f(v+h)[0]-f(v-h)[0])/(2*h));}
  return {v,delta,cfg:twoPeakProfile(cfg,v)};
}function fullSecond(cfg,cut,D,delta,N,c){
  const pieces=linearPhysicalPieces(delta,cfg,cut),steps=pieces.map(p=>Math.max(3,Math.ceil((p.hi-p.lo)*N)));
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
      return {m,A:[d*K*f,d*m*g],dA:[d*K*fl,d*m*gl],H:[d*fl,d*gl],T:d*fl/m,f:d*f,g:d*g};});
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
  const modesOut=[];
  for(const k of even.slice(1)){
    const front=line(k,false),back=line(k,true);
    let inlet=0;
    for(let i=0;i<2;i++)for(let j=0;j<2;j++){const m=modes[i],n=modes[j];inlet-=ss(m,n,k)*(m-1/m)*(n-1/n)*weights[i]*weights[j]/2;}
    let minD=1,maxR=0,maxT=0,maxZ=0,alpha=null,terminal=null;
    for(let j=0;j<pieces.length;j++)for(let i=0;i<=steps[j];i++){
      const [u,w,d]=front[j][i],[v,z,e]=back[j][i],det=u*z-w*v,R=(d*v-u*e)/det,J=(z*d-w*e)/det,{terms}=sample(j,2*i);
      if(!Number.isFinite(det)||Math.abs(det)<1e-10)throw new Error('Degenerate quadratic line, mode '+k);
      const T=(terms[k].P-R)/k;minD=Math.min(minD,Math.abs(det));maxR=Math.max(maxR,Math.abs(R));maxT=Math.max(maxT,Math.abs(T));maxZ=Math.max(maxZ,Math.abs(J));
      if(j===0&&i===0)alpha=R-inlet;if(j===pieces.length-1&&i===steps[j])terminal=[R,T,J];
    }
    modesOut.push({mode:k,alpha,inlet_from_material_arclength:inlet,minimum_nodal_affine_determinant:minD,maxR,maxT,maxZ,terminal});
  }
  let H=0,maxH=0,maxR0=0;
  for(let j=0;j<pieces.length;j++)for(let i=0;i<steps[j];i++){
    const h=(pieces[j].hi-pieces[j].lo)/steps[j],arr=[0,1,2].map(o=>sample(j,2*i+o));
    const d=arr.map(({v,b,terms:t})=>(-v*t[0].dP-t[0].S/2)/b);
    H+=h*(d[0]+4*d[1]+d[2])/6;maxH=Math.max(maxH,Math.abs(H));maxR0=Math.max(maxR0,...arr.map(z=>Math.abs(z.terms[0].P)));
  }
  const yh=modesOut.map(z=>z.alpha),G=.001,ph=Array(24).fill(0);ph[0]=(1-c)*G;ph[2]=c*G;
  modesOut.forEach(z=>ph[z.mode/3-1]=G*G*z.alpha);
  const rhoDef=ph.reduce((v,a,j)=>v+(9*(j+1)**2-1)*Math.abs(a),0);
  return {N,c,G,linear_inlet_height_ratios:rays.map(r=>r.inletError),mean:{maxR0,maxH,terminal_height:H},even_modes:modesOut,
    physical_support_24:ph,analytic_triangle_lower_upper_density:[1-rhoDef,1+rhoDef]};
}
function mixedCubicProjection(cfg,cut,D,delta,N,c){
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
  const angles=Array.from({length:64},(_,i)=>{const t=2*Math.PI*i/64,M=[3,6,9,12,18];return Object.fromEntries(M.map(k=>[k,[Math.cos(k*t),Math.sin(k*t)]]));});
  const curvature=[3,9],cubeSamples=pieces.map(()=>[]);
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
    const out={};for(const k of curvature){const [A,Ad,C,S]=fc[k],P=-A/a,dP=-Ad/a-v*P/a,fR=dP-v*P/a+k*C/a,fZ=(-v*fR-S/2)/b;out[k]={fR,fZ};}
    return cubeSamples[j][i]={a,v,b,out};
  }
  function backProjected(k){
    const j=pieces.length-1,n=steps[j],{a,v,b,out}=physicalCubic(j,n),lR=(k*k-1)*v*v/(a*b),lZ=k*k*v/a+D[k/3-1]/Math.sqrt(cut.E),lF=out[k].fZ,norm=Math.hypot(lR,lZ);
    let w=[lZ/norm,-lR/norm,-lF/norm];const plus=(w,u,h)=>w.map((z,i)=>z+h*u[i]); 
    const rhs=(j,i,q)=>{const {a,v,b,out}=physicalCubic(j,i),{fR,fZ}=out[k],ar=-(k*k-1)*v/a,az=-k*k*b/a,br=-v*ar/b,bz=-v*az/b;
      const len=Math.hypot(q[0],q[1]),u=q[0]/len,z=q[1]/len,g=ar*u+az*z,h=br*u+bz*z,rate=u*g+z*h;
      return [g-rate*u,h-rate*z,(ar+bz-rate)*q[2]+u*fZ-z*fR];};
    for(let j=pieces.length-1;j>=0;j--){const p=pieces[j],n=steps[j],h=-(p.hi-p.lo)*2/n;
      for(let i=n;i>0;i-=2){const A=rhs(j,i,w),B=rhs(j,i-1,plus(w,A,h/2)),C=rhs(j,i-1,plus(w,B,h/2)),E=rhs(j,i-2,plus(w,C,h));
        w=w.map((u,k)=>u+h*(A[k]+2*B[k]+2*C[k]+E[k])/6);const l=Math.hypot(w[0],w[1]);w[0]/=l;w[1]/=l;}}
    return {slope:w[1]/w[0],intercept:w[2]/w[0]};
  }
  const forces=curvature.map(backProjected),h=1e-7;
  const lD=curvature.map(k=>(backwardRay(cfg,cut,D[k/3-1],delta+h,k,2*N).ratio-backwardRay(cfg,cut,D[k/3-1],delta-h,k,2*N).ratio)/(2*h));
  const B3=forces[0].intercept,B9=forces[1].intercept,d3=weights[0]*lD[0],d9=weights[1]*lD[1];
  return {N,c,forces,linear_delta_derivatives:lD,delta2_from_primary:-B3/d3,delta2_from_secondary:c===0?null:-B9/d9,compatibility:B9*d3-B3*d9};
}
function mixedBranches(cfg,cut,D,delta,N){
 const tStep=.01;
 const roi=[0,1,2,3].map(i=>{const t=tStep*i,c=t/(1+t),z=mixedCubicProjection(cfg,cut,D,delta,N,c);return {c,t,B:z.forces.map(x=>x.intercept),H:z.compatibility/(1-c)**4};});
 const q=roi.map(z=>z.H),d=q[1]-q[0],dd=q[2]-2*q[1]+q[0],ddd=q[3]-3*q[2]+3*q[1]-q[0];
 const coef=[q[0],(d-dd/2+ddd/3)/tStep,(dd-ddd)/(2*tStep**2),ddd/(6*tStep**3)];
 const at=t=>coef[0]+t*(coef[1]+t*(coef[2]+t*coef[3]));
 let a=0,b=.02;for(let i=0;i<60;i++){const m=(a+b)/2;if(at(a)*at(m)>0)a=m;else b=m;}const t=(a+b)/2,c=t/(1+t);
 const natural=mixedCubicProjection(cfg,cut,D,delta,N,c),wanted=mixedCubicProjection(cfg,cut,D,delta,N,.15),lD=wanted.linear_delta_derivatives,h=1e-7;
 const v=.057822904,lV=[3,9].map(k=>(backwardRay(doubleDown(cfg,v+h,.23),cut,D[k/3-1],delta,k,2*N).ratio-backwardRay(doubleDown(cfg,v-h,.23),cut,D[k/3-1],delta,k,2*N).ratio)/(2*h));
 const right=wanted.forces.map((z,i)=>-z.intercept/[.85,.15][i]),det=lD[0]*lV[1]-lD[1]*lV[0];
 return {N,roi,compatibility_polynomial_ascending:coef,fixed_profile_positive_root_t:t,finite_positive_fraction:c,natural,wanted,
   independent_shape_derivative:lV,delta2:(right[0]*lV[1]-right[1]*lV[0])/det,v2:(lD[0]*right[1]-lD[1]*right[0])/det};
}
function skewedUp(cfg,L,v){const T=227/684,S=T/4,u=(.12-v*(S+S))/T,ls=[L,S,S,T-2*S-L],vx=[0,u,v,u,0],C=JSON.parse(JSON.stringify(cfg));C.multistage_flat.up=vx.slice(1).map((z,i)=>[String(vx[i]),String(z),String(ls[i])]);return C;}
function solveShape(cfg,cut,D,L,v0,d0,N){
  let v=v0,delta=d0;
  const eq=(v,d)=>[3,9].map(k=>backwardRay(skewedUp(cfg,L,v),cut,D[k/3-1],d,k,N).ratio);
  function jac(v,d){const h=1e-6,a=eq(v,d+h),b=eq(v,d-h),c=eq(v+h,d),e=eq(v-h,d);return {dd:a.map((z,k)=>(z-b[k])/(2*h)),dv:c.map((z,k)=>(z-e[k])/(2*h))};}
  for(let i=0;i<8;i++){const r=eq(v,delta);if(Math.max(...r.map(Math.abs))<1e-11)break;const {dd,dv}=jac(v,delta),det=dd[0]*dv[1]-dd[1]*dv[0];const pd=(r[0]*dv[1]-r[1]*dv[0])/det,pv=(dd[0]*r[1]-dd[1]*r[0])/det;delta-=pd;v-=pv;if(!(v>0&&v<.48&&delta>.04&&delta<.11))return null;}
  const sr=eq(v,delta);if(Math.max(...sr.map(Math.abs))>1e-7)return null;
  const loc=skewedUp(cfg,L,v),M=mixedCubicProjection(loc,cut,D,delta,N,.15),{dd,dv}=jac(v,delta),det=dd[0]*dv[1]-dd[1]*dv[0];
  const q=M.forces.map((z,i)=>-z.intercept/[.85,.15][i]);
  return {L,v,delta,N,v2:(dd[0]*q[1]-dd[1]*q[0])/det,d2:(q[0]*dv[1]-q[1]*dv[0])/det,at15:M.compatibility};
}
function tuneLength(cfg,cut,D,N,L0=.0722,v0=.03747,d0=.07298){
 let L=L0,v=v0,delta=d0,prev=null;for(let i=0;i<6;i++){
 const row=solveShape(cfg,cut,D,L,v,delta,N);if(!row)throw Error('Lost nearby double root');
 if(Math.abs(row.at15)<2e-8)return row;const slope=prev?(row.at15-prev.at15)/(L-prev.L):66;
 prev=row;L-=row.at15/slope;v=row.v;delta=row.delta;
 }return prev;
}function cubicSelectionOutputs(down,tuned,cut,D){
  const old=JSON.parse(JSON.stringify(down));old.multistage_flat.down=[['0','-1/2','2/25'],['-1/2','-1/2','1/25'],['-1/2','0','2/25']];
  const fixed_down=[1200,2400,4800].map(N=>mixedBranches(down,cut,D,.07381544581,N));
  const equal_up=[];
  for(const N of [1200,2400]){
    const root=doubleResonance(old,cut,D,N),v=root.v,delta=root.delta,cfg=root.cfg,w=mixedCubicProjection(cfg,cut,D,delta,N,.15);
    const h=1e-6,dd=w.linear_delta_derivatives,dv=[3,9].map(k=>(backwardRay(twoPeakProfile(old,v+h),cut,D[k/3-1],delta,k,2*N).ratio-backwardRay(twoPeakProfile(old,v-h),cut,D[k/3-1],delta,k,2*N).ratio)/(2*h)),det=dd[0]*dv[1]-dd[1]*dv[0];
    const B=w.forces.map((x,i)=>-x.intercept/[.85,.15][i]);
    equal_up.push({N,v,delta,delta2:(B[0]*dv[1]-B[1]*dv[0])/det,v2:(dd[0]*B[1]-dd[1]*B[0])/det,full_second:fullSecond(cfg,cut,D,delta,N,.15)});
  }
  const selected=[];
  for(const N of [1200,2400,4800,9600]){
    const last=selected.at(-1),known=N===9600?[.07218405752,.03747915659,.07297631340]:[last?.L,last?.v,last?.delta];
    selected.push(tuneLength(old,cut,D,N,...known));
  }
  const delta=.07297631341,c=.15,G=.001;
  const frozen=[2400,4800,9600].map(N=>{
    const local=mixedCubicProjection(tuned,cut,D,delta,N,c),second=fullSecond(tuned,cut,D,delta,N,c),
      corrected=local.forces.map((z,i)=>(-z.intercept/[1-c,c][i]-second.linear_inlet_height_ratios[i]/G**2)/local.linear_delta_derivatives[i]);
    const stages=meridianStages(tuned,delta);
    return {N,delta,c,G,local,full_second:second,delta2_including_linear_inlet_center_error:corrected,
      circular_seven_stage_meridian_curvature_upper:Math.max(...stages.rows.map(z=>Math.abs(z.v-z.u)/(.95*z.L*Math.sqrt(1-Math.max(z.u*z.u,z.v*z.v))))),
      circular_prefix_length:stages.end,circular_prefix_ball_h017:Math.hypot(1+delta,.17+stages.end)};
  });
  const old_check=mixedCubicProjection(old,cut,D,.0749125953185946,2400,0);
  return {scope:'Finite linear and cubic projections in the physical metric on the complete seven-stage prefix and original bridge; no nonlinear BVP assertion.',port_sha256:'55d3f070e91c0a4e3f61969a105c77f3a76b2c2941cde3f9671ce0b0090e4fa2',fixed_down,equal_up,selected,frozen,old_R120_primary_delta2:old_check.delta2_from_primary};
}
import fs from 'node:fs';
import {createHash} from 'node:crypto';
const [downName,tunedName,portName]=process.argv.slice(2);
if(!portName)throw Error('Usage: node geometry_f9f458c8_mixed_cubic_selection.mjs double-resonance-profile.json mixed15-profile.json actual-port.json');
const read=(p)=>JSON.parse(fs.readFileSync(p,'utf8')),raw=fs.readFileSync(portName);
if(createHash('sha256').update(raw).digest('hex')!=='55d3f070e91c0a4e3f61969a105c77f3a76b2c2941cde3f9671ce0b0090e4fa2')throw Error('Wrong physical port');
const down=read(downName),tuned=read(tunedName),port=JSON.parse(raw);
console.log(JSON.stringify(cubicSelectionOutputs(down,tuned,port.cut,port.linearSlope),null,2));
