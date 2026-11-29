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
function completeThirdProvider(slow,cut,D,delta,N=1600,G=.012){
  const pieces=linearPhysicalPieces(delta,slow,cut),Q=3,K=8/3,n=6,steps=pieces.map(p=>Math.max(3,Math.ceil((p.hi-p.lo)*N)));
  const nodes=[];let fw=[-cut.backgroundSlope*(cut.radius*D[0]-9)/8,1];
  const fp=(p,s,w)=>{const [a,v]=p.at(s),b=Math.sqrt(1-v*v),df=(-8*v*w[0]-9*b*w[1])/a;return [df,-v*df/b];};
  const plus=(w,u,t)=>w.map((x,i)=>x+t*u[i]);
  function rk(p,s,h,w,fun){const a=fun(p,s,w),b=fun(p,s+h/2,plus(w,a,h/2)),c=fun(p,s+h/2,plus(w,b,h/2)),d=fun(p,s+h,plus(w,c,h));return w.map((v,k)=>v+h*(a[k]+2*b[k]+2*c[k]+d[k])/6);}
  for(let j=pieces.length-1;j>=0;j--){const row=pieces[j],h=(row.hi-row.lo)/steps[j],states=Array(steps[j]+1);states[steps[j]]=fw;
    for(let i=steps[j]-1;i>=0;i--){fw=rk(row,row.lo+(i+1)*h,-h,fw,fp);states[i]=fw;}nodes[j]=states;}
  const scaling=fw[0];
  function atFG(j,s){
    const p=pieces[j],stepsJ=steps[j],h=(p.hi-p.lo)/stepsJ,xi=Math.max(0,Math.min(stepsJ,(s-p.lo)/h)),i=Math.min(stepsJ-1,Math.floor(xi)),t=xi-i;
    const A=nodes[j][i],B=nodes[j][i+1],a=fp(p,p.lo+h*i,A),b=fp(p,p.lo+h*(i+1),B);
    return A.map((v,k)=>(v*(1+2*t)*(1-t)**2+B[k]*t*t*(3-2*t)+h*t*(1-t)*((1-t)*a[k]-t*b[k]))/scaling);
  }
  function forcing(j,s){
    const q=pieces[j],[a,v]=q.at(s),b=Math.sqrt(1-v*v),[f,g]=atFG(j,s),[df,dg]=fp(q,s,[f,g]);
    const A=K*f,B=3*g,P=(A*A+B*B)/(4*a),dP=(A*K*df+B*3*dg)/(2*a)-v*P/a;
    const SS=(df*df*(1-1/9)+dg*dg)/2,S0=(df*df*(1+1/9)+dg*dg)/2;
    return {a,v,b,f,g,df,dg,P,dP,SS,S:dP-(v*P+3*(A*df+B*dg))/a,dH:(v*dP-S0/2)/b};
  }
  let w=[K*K/4,0,1,0,0],storage=[];
  function quad(j,s,w){const b=forcing(j,s),{a,v}=b;const dr=(-35*v*w[0]-36*b.b*w[1])/a+b.S,hr=(-35*v*w[2]-36*b.b*w[3])/a;
    return [dr,(-v*dr-b.SS/2)/b.b,hr,-v*hr/b.b,b.dH];}
  for(let j=0;j<pieces.length;j++){const p=pieces[j],h=(p.hi-p.lo)/steps[j],arr=[w];
    for(let i=0;i<steps[j];i++){w=rk(j,p.lo+i*h,h,w,quad);arr.push(w);}storage.push(arr);}
  const jf=pieces.length-1,end=pieces[jf].hi,dw=quad(jf,end,w),rconst=-D[1]/Math.sqrt(cut.E);
  const alpha=-(dw[1]-rconst*w[1])/(dw[3]-rconst*w[3]);
  function second(j,s){
    const p=pieces[j],size=steps[j],h=(p.hi-p.lo)/size,x=Math.max(0,Math.min(size,(s-p.lo)/h)),i=Math.min(size-1,Math.floor(x)),t=x-i;
    const left=storage[j][i],right=storage[j][i+1],dl=quad(j,p.lo+i*h,left),dr=quad(j,p.lo+(i+1)*h,right);
    const k0=(1+2*t)*(1-t)**2,k1=t*t*(3-2*t),ld=h*t*(1-t)*(1-t),rd=-h*t*t*(1-t);
    const hold=left.map((v,k)=>k0*v+k1*right[k]+ld*dl[k]+rd*dr[k]);
    const d=quad(j,s,hold);
    return [hold[0]+alpha*hold[2],hold[1]+alpha*hold[3],d[0]+alpha*d[2],d[1]+alpha*d[3],d[4]];
  }
  function force3(j,s){
    const b=forcing(j,s),[R,J,r,z,h]=second(j,s),T=(b.P-R)/6,t=(b.dP-r)/6;
    const A=K*b.f,B=3*b.g,Ad=K*b.df,Bd=3*b.dg,Z=6*R+T;
    const X=A*Z+B*6*J,dX=Ad*Z+A*(6*r+t)+Bd*6*J+B*6*z;
    const P=-X/(2*b.a),pd=-dX/(2*b.a)-P*b.v/b.a;
    const C=-b.df*Z-b.dg*6*J,E=-b.df*(R+6*T)/3-A*r-B*z,F=b.df*b.P/3+A*b.dP-B*h;
    const V=b.df*r+b.dg*z,WT=b.df*t/3;
    return {b,p:[P,-P],pd:[pd,-pd],su:[(C-E)/2+F,(C+E)/2],ss:[2*(-b.df*b.dP+b.dg*h)+V-WT,V+WT]};
  }
  const Ccore=K*K+(6-1/6)*K*alpha/2,cache=pieces.map(()=>new Map());
  function info(j,s){
    let key=(s-pieces[j].lo)/(pieces[j].hi-pieces[j].lo)*steps[j]*2,kk=Math.round(key),ci=cache[j];
    if(Math.abs(key-kk)<1e-7&&ci.has(kk))return ci.get(kk);
    const q=force3(j,s);
    if(Math.abs(key-kk)<1e-7)ci.set(kk,q);return q;
  }
  function fields(k){
    const l=k===3?0:1;
    function equation(j,s,y){
      const q=info(j,s),a=q.b.a,v=q.b.v,b=q.b.b,a11=-(k*k-1)*v/a,a12=-k*k*b/a,a21=-v*a11/b,a22=-v*a12/b,
        fr=q.pd[l]-v*q.p[l]/a+k*q.su[l]/a,fz=(-v*fr-q.ss[l]/2)/b,n=Math.hypot(y[0],y[1]),e=y[0]/n,f=y[1]/n,
        g=a11*e+a12*f,h=a21*e+a22*f,rate=e*g+f*h;
      return [g-rate*e,h-rate*f,(a11+a22-rate)*y[2]+e*fz-f*fr];
    }
    function traverse(start,back){
      let state=start;const records=[];
      for(let jj=0;jj<pieces.length;jj++){
        const j=back?pieces.length-1-jj:jj,p=pieces[j],n=steps[j],h=(p.hi-p.lo)/n,seq=Array(n+1);
        seq[back?n:0]=state;
        for(let ii=0;ii<n;ii++){
          const i=back?n-ii:ii,sg=back?-1:1;
          state=rk(j,p.lo+i*h,sg*h,state,equation);
          const len=Math.hypot(state[0],state[1]);state[0]/=len;state[1]/=len;seq[i+sg]=state;
        }records[j]=seq;
      }return records;
    }
    const qq=info(jf,end),v=qq.b.v,b=qq.b.b,a=qq.b.a,ld=-D[k/3-1]/Math.sqrt(cut.E),
      fr=qq.pd[l]-v*qq.p[l]/a+k*qq.su[l]/a,lf=(-v*fr-qq.ss[l]/2)/b,
      lr=(k*k-1)*v*v/(a*b),lz=k*k*v/a-ld,ln=Math.hypot(lr,lz);
    const back=traverse([lz/ln,-lr/ln,-lf/ln],true);
    return {back,front:null,equation,traverse};
  }
  const f9=fields(9),lastB=f9.back[0][0],beta=-lastB[2]/lastB[1]-Ccore;
  f9.front=f9.traverse([1,0,0],false);
  const f3=fields(3);f3.front=f3.traverse([0,1,Ccore+beta],false);
  const minDet={3:1,9:1};
  function reconstruct(j,s,k,system){
    const p=pieces[j],n=steps[j],h=(p.hi-p.lo)/n,u=Math.min(n,Math.max(0,(s-p.lo)/h)),i=Math.min(n-1,Math.floor(u)),t=u-i;
    function value(table){
      const left=table[j][i],right=table[j][i+1],ld=system.equation(j,p.lo+i*h,left),rd=system.equation(j,p.lo+(i+1)*h,right);
      const y=left.map((v,l)=>v*(1+2*t)*(1-t)**2+right[l]*t*t*(3-2*t)+h*t*(1-t)*((1-t)*ld[l]-t*rd[l]));
      const b=Math.hypot(y[0],y[1]);y[0]/=b;y[1]/=b;return y;
    }
    const [f,g,d]=value(system.front),[v,w,e]=value(system.back),det=f*w-g*v;
    minDet[k]=Math.min(minDet[k],Math.abs(det));if(Math.abs(det)<1e-9)throw Error('Ninth/third affine-line intersection unresolved');
    return [(d*v-f*e)/det,(w*d-g*e)/det];
  }
  function at(s){
    let j=pieces.findIndex(p=>s<=p.hi+5e-14);if(j<0)j=pieces.length-1;
    const p=pieces[j],n=steps[j],h=(p.hi-p.lo)/n,u=Math.min(n,Math.max(0,(s-p.lo)/h)),i=Math.min(n-1,Math.floor(u)),t=u-i;
    const [R,J]=second(j,s),left=storage[j][i],right=storage[j][i+1],ld=quad(j,p.lo+i*h,left),rd=quad(j,p.lo+(i+1)*h,right),
      H=left[4]*(1+2*t)*(1-t)**2+right[4]*t*t*(3-2*t)+h*t*(1-t)*((1-t)*ld[4]-t*rd[4]),
      q=info(j,s),va=reconstruct(j,s,3,f3),vb=reconstruct(j,s,9,f9);
    return {f:q.b.f,g:q.b.g,P:q.b.P,R,J,H,R3:va[0],J3:va[1],T3:(q.p[0]-va[0])/3,R9:vb[0],J9:vb[1],T9:(q.p[1]-vb[0])/9};
  }
  for(let j=0;j<pieces.length;j++)for(let i=0;i<=steps[j];i++){const ef=f3.front[j][i],eb=f3.back[j][i],hf=f9.front[j][i],hb=f9.back[j][i];minDet[3]=Math.min(minDet[3],Math.abs(ef[0]*eb[1]-ef[1]*eb[0]));minDet[9]=Math.min(minDet[9],Math.abs(hf[0]*hb[1]-hf[1]*hb[0]));}
  return {at,alpha,beta,minDet,cut:at(end),inlet:at(0),pieces,end};
}
function verifyCompleteThird(config,rec,chart,nominal=3200,G=.012,radialTarget=null){
 const q=.012,M=24,n=73,cut=rec.actual_port_cut,deltaStar=.0749125953185946,delta2=.013722317822239278,delta=deltaStar+delta2*G*G,
   br=realBridge(cut),provider=completeThirdProvider(config,cut,rec.linear_slopes_24,delta,nominal,G),alpha=provider.alpha,beta=provider.beta,
   curve=meridianStages(config,delta),prefix=curve.end,end=prefix+br.L,nt=768,steps=3072,sp=prefix/(.5717616959064328/1.5024539658400866),
   cutoff=curve.rows.slice(0,3).reduce((s,v)=>s+v.L,0)/2,ar=A=>new Float64Array(A),a2=alpha*G**2,a3=beta*G**3,
   H=[G-a3,a2,a3],mat=u=>u+H.reduce((s,a,k)=>s+(1-9*(k+1)**2)*a*Math.sin(3*(k+1)*u)/(3*(k+1)),0),
   rad=u=>1+H.reduce((s,a,k)=>s+(1-9*(k+1)**2)*a*Math.cos(3*(k+1)*u),0);
 const cs=chart.values,dl=new Float64Array(65).fill(4),rhs=new Float64Array(65);dl[0]=dl[64]=2;
 rhs[0]=6*64**2*(cs[1]-cs[0]);rhs[64]=6*(64*chart.final_derivative-64**2*(cs[64]-cs[63]));
 for(let j=1;j<64;j++)rhs[j]=6*64**2*(cs[j-1]-2*cs[j]+cs[j+1]);
 for(let j=1;j<65;j++){const k=1/dl[j-1];dl[j]-=k;rhs[j]-=k*rhs[j-1];}rhs[64]/=dl[64];for(let j=63;j>=0;j--)rhs[j]=(rhs[j]-rhs[j+1])/dl[j];
 function at(s){if(s>=prefix)return br.at(s-prefix);
  const stage=curve.rows.find(row=>s<=row.s+row.L+1e-15)||curve.rows.at(-1);return profile(stage,(s-stage.s)/stage.L);}
 function material(x){const join=.5717616959064328/1.5024539658400866,a=prefix/.5717616959064328;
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
 function shapes(s){const y=ar(n),b=provider.at(s),T=(b.P-b.R)/6,ep=eJet(s)[0],g2=G*G,g3=g2*G;
   for(const z of cache){const td=-ep*z.s3/3,t=z.u+td,C3=Math.cos(3*t),S3=Math.sin(3*t),C6=Math.cos(6*t),S6=Math.sin(6*t),C9=Math.cos(9*t),S9=Math.sin(9*t),
      k=cy(G*b.f*C3+g2*(-b.P+b.R*C6)+g3*(b.R3*C3+b.R9*C9),-G*b.f*S3/3+g2*T*S6+g3*(b.T3*S3+b.T9*S9),td);
      k[2]+=G*b.g*C3+g2*(b.H+b.J*C6)+g3*(b.J3*C3+b.J9*C9);add(y,z,k,steps);}return y;}
 const minimum={m:1,at:null};
 function fun(x,y){const [s,ds]=material(x),[a,v]=at(s),e=eJet(s),out=ar(n),tw=Math.max(0,Math.min(1,(s/prefix-.5)/.4)),chi=1-tw**3*(10+tw*(-15+6*tw)),chp=-30*tw*tw*(1-tw)**2/(.4*prefix),h=a*chi,hp=v*chi+a*chp;
   for(let j=0;j<nt;j++){const A=cache[j*steps/nt],td=-e[0]*A.s3/3,w=1-e[0]*A.c3,wp=3*e[0]*A.s3,ud=-e[1]*A.s3/3,
      C1=cy(0,a*w,td),C2=cy(-a*w*w,a*wp,td),gs=cy(v,a*ud,td),b=jets(y,A),D=b[1].map((z,k)=>z+C1[k]+h*A.H[1][k]),dd=b[2].map((z,k)=>z+C2[k]+h*A.H[2][k]),
      len=Math.hypot(...D),T=D.map(z=>z/len),dp=dot(dd,T),nv=dd.map((z,k)=>z-dp*T[k]),nn=Math.hypot(...nv),N=nv.map(z=>z/nn),Bin=cross(T,N),
      ac=-v*len*len/(a*nn),bt=Math.sqrt(1-ac*ac),V=N.map((z,k)=>ds*(ac*z+bt*Bin[k]+ud/w*D[k]-gs[k]-hp*A.H[0][k]));
     if(1-ac*ac<minimum.m){minimum.m=1-ac*ac;minimum.at=[s,j];}
     add(out,A,V,nt);}return out;}
 const ref=meridianStages(config,config.delta),rlen=1.5024539658400866,knots=[0,1];
 for(const r of ref.rows){knots.push(r.s/rlen,(r.s+r.L)/rlen);if(r.u!==r.v)knots.push((r.s+.05*r.L)/rlen,(r.s+.95*r.L)/rlen);}
 const base=Array.from({length:401},(_,i)=>i/400).filter(x=>!knots.some(k=>Math.abs(k-x)<=2e-11));
 const sorted=base.concat(knots).sort((a,b)=>a-b),mesh=sorted.filter((v,i)=>i===0||v-sorted[i-1]>2e-12);
 if(mesh.length!==415)throw Error('Original physical chart mesh was not reproduced: '+mesh.length);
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
 return {G,nominal,delta,alpha,beta,native_scale:q,material_warp:.012,original_mesh:mesh.length,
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
 return {label:'three_c2',physical_rk_density:nominal,native_newton_accepted:false,physical_G:G,alpha,beta,a1:G-a3,a2,a3,deltaStar,delta2,physical_delta:delta,additive_delta:delta-.0645,physical_prefix_end:prefix,physical_end:end,first_chart_ds_dt:sp,closest_line_determinants:provider.minDet,inlet_uncorrected_m3_height:G*provider.inlet.g+G**3*provider.inlet.J3,cutoff,mesh_nodes:mesh.length,full_cells:all.length,original_projection:steps,original_rhs_angular:nt,
   min_evaluated_margin:minimum,coefficient_inlet_discrepancy:Math.max(...diff.map(Math.abs)),physical_terminal_inf:Math.max(...terminal.map(Math.abs)),physical_terminal_rows:terminal,original_weighted_boundary_97:[...state(0).y.map((v,i)=>(v-P[i])/q),...terminal.map(v=>v/.02)],
   affected_cells:touched,affected_max:affectedMax,other_cells_max:otherMax,full_max:Math.max(affectedMax,otherMax),first:all[0],worst:all.sort((a,b)=>b.rms-a.rms).slice(0,6)};
}

function fullThirdOrderLevels(config,port,chart) {
  const rec={actual_port_cut:port.cut,linear_slopes_24:port.linearSlope.slice(0,24)};
  return {
    scope:"Finite original M24 radial mesh and original 97 boundary rows, evaluated on new third-order fields; neither a Newton acceptance nor a continuous interval or metric certificate.",
    original_first_order_job:141409831471,
    original_first_order_raw_sha256:"88935ac060391bc5dbb9ef52dae6d5b8dc27e6a6bb66378e421e06db46fed135",
    original_input_blobs:{profile:"4a09fe12cb6dbfd080d65b6bc8ff21d48067d717",port_sha256:"55d3f070e91c0a4e3f61969a105c77f3a76b2c2941cde3f9671ce0b0090e4fa2",chart_sha256:"dc85dda524e03896b4afa552bd1f859b73cf96f88033565ff910e227034f2f93"},
    native_q_scale:.012,native_warp_q:.012,
    levels:[.012,.001].flatMap(G=>[1600,3200].map(nominal=>verifyCompleteThird(config,rec,chart,nominal,G)))
  };
}
import fs from 'node:fs';
import {createHash} from 'node:crypto';
const [profilePath,portPath,chartPath,mode]=process.argv.slice(2);
if(!chartPath)throw Error('Usage: node geometry_f9f458c8_original_full_third_order.mjs R120-profile.json original-port.json original-chart.json [--refine-small-g]');
const raw=[profilePath,portPath,chartPath].map(p=>fs.readFileSync(p));
if(createHash('sha1').update('blob '+raw[0].length+'\0').update(raw[0]).digest('hex')!=='4a09fe12cb6dbfd080d65b6bc8ff21d48067d717'||
   createHash('sha256').update(raw[1]).digest('hex')!=='55d3f070e91c0a4e3f61969a105c77f3a76b2c2941cde3f9671ce0b0090e4fa2'||
   createHash('sha256').update(raw[2]).digest('hex')!=='dc85dda524e03896b4afa552bd1f859b73cf96f88033565ff910e227034f2f93')throw Error('Native physical inputs differ');
const [cfg,port,chart]=raw.map(b=>JSON.parse(b));
if(mode!==undefined && mode!=='--refine-small-g')throw Error('Unrecognized calculation');
const out=mode==='--refine-small-g'
  ? verifyCompleteThird(cfg,{actual_port_cut:port.cut,linear_slopes_24:port.linearSlope.slice(0,24)},chart,3200,.001,1.85e-7)
  : fullThirdOrderLevels(cfg,port,chart);
console.log(JSON.stringify(out,null,2));
