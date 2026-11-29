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
function originalFieldProvider(slow,cut,D,delta,N=1600,G=.012){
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
 return function(s){
   const j=Math.max(0,pieces.findIndex(p=>s<=p.hi+5e-14)),p=pieces[j],m=steps[j],h=(p.hi-p.lo)/m,xi=Math.max(0,Math.min(m,(s-p.lo)/h)),i=Math.min(m-1,Math.floor(xi)),t=xi-i,A=storage[j][i],B=storage[j][i+1],a=quad(j,p.lo+i*h,A),b=quad(j,p.lo+(i+1)*h,B);
   const W=A.map((v,k)=>v*(1+2*t)*(1-t)**2+B[k]*t*t*(3-2*t)+h*t*(1-t)*((1-t)*a[k]-t*b[k])),fg=atFG(j,s);
   return [fg[0],fg[1],W[0]+alpha*W[2],W[1]+alpha*W[3],W[4],alpha];
 };}
function actualFullSeed(config,rec,chart,second=false,smooth=false,nominal=3200){
 const delta0=.07491260457701587,br=realBridge(rec.actual_port_cut),provider=originalFieldProvider(config,rec.actual_port_cut,rec.linear_slopes_24,delta0,nominal),alpha=second?provider(0)[5]:0;
 const G=.012,q=.012,M=24,n=73,cut=rec.actual_port_cut,delta=.07491260457701587,
   curve=meridianStages(config,delta),prefix=curve.end,end=prefix+realBridge(cut).L,nt=768,steps=3072,cells=.0025,sp=1.7450037184208946,
   cutoff=curve.rows.slice(0,3).reduce((s,v)=>s+v.L,0)/2,ar=A=>new Float64Array(A),a2=alpha*G**2,
   H=[G,a2],mat=u=>u+H.reduce((s,a,k)=>s+(1-9*(k+1)**2)*a*Math.sin(3*(k+1)*u)/(3*(k+1)),0),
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
 function shapes(s){const y=ar(n),[fe,g,R,J,h]=provider(s),[a]=at(s),P=((8*fe/3)**2+9*g*g)/(4*a),
    T=(P-R)/6,ep=eJet(s)[0],g2=second?G*G:0;
   for(const z of cache){const td=-ep*z.s3/3,t=z.u+td,k=cy(G*fe*Math.cos(3*t)+g2*(-P+R*Math.cos(6*t)),-G*fe*Math.sin(3*t)/3+g2*T*Math.sin(6*t),td);k[2]+=G*g*Math.cos(3*t)+g2*(h+J*Math.cos(6*t));add(y,z,k,steps);}return y;}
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
 const y=mesh.map((x,j)=>{if(j===0)return P;const [s]=material(x),t=Math.min(1,s/cutoff),fall=smooth?1-t**3*(10+t*(-15+6*t)):(1-t)**3;
   return shapes(s).map((v,i)=>v+fall*diff[i]);});
 const nodalRhs=mesh.map((x,j)=>fun(x,y[j])),all=[],energy=ar(n);const peaks=Array.from({length:25},()=>({rms:0,cell:null}));let touched=0,affectedMax=0,otherMax=0;
 for(let i=0;i<mesh.length-1;i++){
   const x=mesh[i],step=mesh[i+1]-x,v0=y[i],v1=y[i+1],f0=nodalRhs[i],f1=nodalRhs[i+1];
   function herm(t){const w=1-t;const y=v0.map((v,i)=>v*(1+2*t)*w*w+v1[i]*t*t*(3-2*t)+step*t*w*(w*f0[i]-t*f1[i]));
    const yd=v0.map((v,i)=>6*t*w*(v1[i]-v)/step+(1-4*t+3*t*t)*f0[i]+(3*t*t-2*t)*f1[i]);return [y,yd];}
   const cc=herm(.5),fm=fun(x+step/2,cc[0]),coll=v0.map((v,j)=>(v1[j]-v-step*(f0[j]+4*fm[j]+f1[j])/6)/q);
   const squareComponents=(res,f)=>res.map((x,i)=>(x/(1+Math.abs(f[i]/q)))**2);
   const gauss=[.5-Math.sqrt(3/7)/2,.5+Math.sqrt(3/7)/2].map(t=>{const [y,d]=herm(t),f=fun(x+step*t,y);return squareComponents(d.map((v,j)=>(v-f[j])/q),f);});
   const mid=squareComponents(coll.map(z=>1.5*z/step),fm),parts=mid.map((x,j)=>.5*((32/45)*x+(49/90)*(gauss[0][j]+gauss[1][j]))),rms=Math.sqrt(parts.reduce((s,x)=>s+x,0)),s0=material(x)[0],groups=ar(25);
   for(let j=0;j<n;j++){energy[j]+=step*parts[j];const k=j===0?0:1+(j-1)%24;groups[k]+=parts[j];}for(let k=0;k<25;k++){const r=Math.sqrt(groups[k]);if(r>peaks[k].rms)peaks[k]={rms:r,cell:i};}
   if(s0<cutoff){touched++;affectedMax=Math.max(affectedMax,rms);}else otherMax=Math.max(otherMax,rms);
   all.push({i,s0,s1:material(mesh[i+1])[0],rms,coll:Math.max(...coll.map(Math.abs)),group_rms:Array.from(groups,Math.sqrt),top_components:Array.from(parts,(e,j)=>({j,rms:Math.sqrt(e)})).sort((a,b)=>b.rms-a.rms).slice(0,8)});
 }
 const [_,ds]=material(1),last=y.at(-1),rr=nodalRhs.at(-1),terminal=rec.linear_slopes_24.map((v,i)=>rr[49+i]/ds+v*last[49+i]/Math.sqrt(cut.E));
 return {second,smooth,physical_G:G,alpha,a2,physical_delta:delta,cutoff,mesh_nodes:mesh.length,full_cells:all.length,original_projection:steps,original_rhs_angular:nt,peaks,integrated_error_by_group:Array.from(peaks,(_,k)=>Math.sqrt(k===0?energy[0]:energy[k]+energy[24+k]+energy[48+k])),
   min_evaluated_margin:minimum,coefficient_inlet_discrepancy:Math.max(...diff.map(Math.abs)),physical_terminal_inf:Math.max(...terminal.map(Math.abs)),physical_terminal_rows:terminal,original_weighted_boundary_97:[...y[0].map((v,i)=>(v-P[i])/q),...terminal.map(v=>v/.02)],
   affected_cells:touched,affected_max:affectedMax,other_cells_max:otherMax,full_max:Math.max(affectedMax,otherMax),first:all[0],worst:all.sort((a,b)=>b.rms-a.rms).slice(0,6)};
}
function completeOriginalComparison(config,port,chart,emit=()=>{}){
 const rec={actual_port_cut:port.cut,linear_slopes_24:port.linearSlope.slice(0,24)};
 if(rec.linear_slopes_24.length!==24||chart.knots.length!==65)throw Error('Invalid physical port or chart');
 const labels=[['one_native',false,false],['one_c2',false,true],['two_native',true,false],['two_c2',true,true]];
 let modal;
 const compact=x=>({i:x.i,s0:x.s0,s1:x.s1,rms:x.rms,coll:x.coll});
 const cases=labels.map(([label,second,smooth])=>{
   const raw=actualFullSeed(config,rec,chart,second,smooth,3200),{peaks,integrated_error_by_group,first,worst,...rest}=raw;
   if(second&&smooth)modal={label,peak_cell:worst[0].i,peak_cell_rms:worst[0].rms,peak_cell_ordered_group_rms:worst[0].group_rms,peak_cell_top_original_73_indices:worst[0].top_components,peak_each_psi_harmonic:peaks,integrated_norm_each_psi_harmonic:integrated_error_by_group};
   const row={label,...rest,first:compact(first),worst:worst.map(compact)};emit(row);return row;
 });
 return {scope:'Independent original-equation 73-state/24-control M24 numerical reconstruction of four complete unaccepted 415-node fields. Five-point RMS on every original cell, all 97 boundary rows; no Newton solve.',
  native_source_job:141409831471,native_original_field_sha256:'88935ac060391bc5dbb9ef52dae6d5b8dc27e6a6bb66378e421e06db46fed135',
  source_chart_sha256:'dc85dda524e03896b4afa552bd1f859b73cf96f88033565ff910e227034f2f93',source_port_sha256:'55d3f070e91c0a4e3f61969a105c77f3a76b2c2941cde3f9671ce0b0090e4fa2',
  true_original_native_baseline:{full_max:.8132412498980202,first_collocation_infinity:.001315989931671426,physical_terminal_infinity:.0000021583943442958718,minimum_sampled_margin:.0037934442305317174},
  exact_low_g_source_coordinates:{physical_gauge:.012,original_q:.012,warp_source:.012,reference_delta:.0645,physical_delta:.07491260457701587,
    base_prefix_end:.5717616959064328,base_end:1.5024539658400866,first_chart_ds_dt:1.7450037184208946,raw_bc_weight:.02},cases,modal};
}

import fs from 'node:fs';
import {createHash} from 'node:crypto';
const [profilePath,portPath,chartPath]=process.argv.slice(2);
if(!chartPath)throw Error('Usage: node geometry_f9f458c8_complete_resonant_inlet.mjs R120-profile.json original-port.json original-chart.json');
const raw=[profilePath,portPath,chartPath].map(p=>fs.readFileSync(p));
if(createHash('sha1').update('blob '+raw[0].length+'\0').update(raw[0]).digest('hex')!=='4a09fe12cb6dbfd080d65b6bc8ff21d48067d717'||
   createHash('sha256').update(raw[1]).digest('hex')!=='55d3f070e91c0a4e3f61969a105c77f3a76b2c2941cde3f9671ce0b0090e4fa2'||
   createHash('sha256').update(raw[2]).digest('hex')!=='dc85dda524e03896b4afa552bd1f859b73cf96f88033565ff910e227034f2f93')throw Error('Native physical inputs differ');
console.log(JSON.stringify(completeOriginalComparison(...raw.map(b=>JSON.parse(b))),null,2));
