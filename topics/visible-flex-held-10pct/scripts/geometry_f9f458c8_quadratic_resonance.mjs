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
function correctedQuadraticShapes(slow,cut,D,delta,N=1600,G=.012){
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
  const compare=order=>({order,metric:0,velocity:0,margin:1,metric_s:0,velocity_s:0});
  const levels=[compare(1),compare(2)];
  for(let j=0;j<pieces.length;j++){
    const p=pieces[j],h=(p.hi-p.lo)/steps[j];
    for(let i=0;i<=steps[j];i+=Math.max(1,Math.floor(steps[j]/72))){
      const s=p.lo+h*i,bb=forcing(j,s),ww=storage[j][i],dq=quad(j,s,ww),
        R=ww[0]+alpha*ww[2],Z=ww[1]+alpha*ww[3],dR=dq[0]+alpha*dq[2],dZ=dq[1]+alpha*dq[3],
        T=(bb.P-R)/6,dT=(bb.dP-dR)/6;
      for(const obs of levels){const g2=obs.order===2?G*G:0;
        for(let l=0;l<128;l++){const u=2*Math.PI*l/128,C=Math.cos(u),S=Math.sin(u),c=Math.cos(2*u),z=Math.sin(2*u);
          const r=bb.a+G*bb.f*C+g2*(-bb.P+R*c),t=-G*bb.f*S/3+g2*T*z;
          const ru=-3*G*bb.f*S-6*g2*R*z,tu=-G*bb.f*C+6*g2*T*c;
          const d=[ru-t,r+tu,-3*G*bb.g*S-6*g2*Z*z],
                dd=[-9*G*bb.f*C-36*g2*R*c-2*tu-r,3*G*bb.f*S-36*g2*T*z+2*ru-t,-9*G*bb.g*C-36*g2*Z*c],
                ds=[bb.v+G*bb.df*C+g2*(-bb.dP+dR*c),-G*bb.df*S/3+g2*dT*z,bb.b+G*bb.dg*C+g2*(bb.dH+dZ*c)];
          const dot=(a,b)=>a.reduce((p,x,k)=>p+x*b[k],0),len=Math.hypot(...d),tang=d.map(x=>x/len),par=dot(tang,dd),perp=dd.map((x,k)=>x-par*tang[k]),pn=Math.hypot(...perp),normal=perp.map(x=>x/pn),bin=[tang[1]*normal[2]-tang[2]*normal[1],tang[2]*normal[0]-tang[0]*normal[2],tang[0]*normal[1]-tang[1]*normal[0]];
          const aa=-bb.v*len*len/(bb.a*pn),m=1-aa*aa;
          if(!(m>0))throw Error('Quadratic proposal left geometric domain');
          const E=dot(ds,ds)-1,F=dot(ds,d)/bb.a,A=(len/bb.a)**2-1,metric=(Math.abs(E+A)+Math.hypot(E-A,2*F))/2,vel=Math.hypot(...ds.map((x,k)=>x-aa*normal[k]-Math.sqrt(m)*bin[k]));
          if(metric>obs.metric){obs.metric=metric;obs.metric_s=s;}if(vel>obs.velocity){obs.velocity=vel;obs.velocity_s=s;}obs.margin=Math.min(obs.margin,m);
        }
      }
    }
  }
  const actualTerminal=[];
  {
    const j=pieces.length-1,s=pieces[j].hi,bb=forcing(j,s),ww=storage[j].at(-1);
    const R=ww[0]+alpha*ww[2],Z=ww[1]+alpha*ww[3],T=(bb.P-R)/6,N=768;
    for(const order of [1,2]){
      const g2=order===2?G*G:0,rows=new Float64Array(24);
      for(let k=0;k<N;k++){
        const u=2*Math.PI*k/N,C=Math.cos(3*u),S=Math.sin(3*u),c=Math.cos(6*u),z=Math.sin(6*u);
        const r=bb.a+G*bb.f*C+g2*(-bb.P+R*c),t=-G*bb.f*S/3+g2*T*z,
          ru=-3*G*bb.f*S-6*g2*R*z,tu=-G*bb.f*C+6*g2*T*c,
          d=[ru-t,r+tu,-3*G*bb.g*S-6*g2*Z*z],
          dd=[-9*G*bb.f*C-36*g2*R*c-2*tu-r,3*G*bb.f*S-36*g2*T*z+2*ru-t,-9*G*bb.g*C-36*g2*Z*c];
        const len=Math.hypot(...d),tang=d.map(x=>x/len),q=tang.reduce((p,x,i)=>p+x*dd[i],0),perp=dd.map((x,i)=>x-q*tang[i]),pn=Math.hypot(...perp),normal=perp.map(x=>x/pn),bZ=tang[0]*normal[1]-tang[1]*normal[0],a=-bb.v*len*len/(bb.a*pn),velZ=a*normal[2]+Math.sqrt(1-a*a)*bZ;
        for(let l=0;l<rows.length;l++)rows[l]+=2*velZ*Math.cos(3*(l+1)*u)/N;
      }
      rows[0]+=D[0]/Math.sqrt(cut.E)*G*bb.g;
      rows[1]+=D[1]/Math.sqrt(cut.E)*g2*Z;
      actualTerminal.push({order,original_native_angular:N,physical_rows:Array.from(rows),infinity_norm:Math.max(...rows.map(Math.abs))});
    }
  }
  return {terminal_boundary_rows:actualTerminal,steps_per_physical_length:N,delta,G,actual_D3:D[0],actual_D6:D[1],first_mode_inlet_g:fw[1]/fw[0],first_mode_cut:nodes.at(-1).at(-1).map(x=>x/scaling),
    cut_homogeneous_determinant:dw[3]-rconst*w[3],actual_a2_over_G2:alpha,actual_physical_a2:alpha*G*G,
    cut_estimated_defect:dw[1]+alpha*dw[3]-rconst*(w[1]+alpha*w[3]),geometric_sample_comparison:levels};
}
function allQuadraticTrials(profile,cut,slopes){
  if(!Array.isArray(slopes)||slopes.length<24||!slopes.slice(0,24).every(Number.isFinite))throw Error('Missing 24 physical slopes');
  if(profile.multistage_flat?.up?.length!==3||profile.multistage_flat?.down?.length!==3)throw Error('Expected the slow36 R120 input');
  const delta=.07491260457701587;
  const cases=[[1600,.012],[3200,.012],[6400,.012],[1600,.006],[1600,.024]];
  return {kind:'physical_forced_second_order_resonant_seed',native_prepare_job:141409831471,
    measured_port_sha256:'55d3f070e91c0a4e3f61969a105c77f3a76b2c2941cde3f9671ce0b0090e4fa2',
    baseline_raw_sha256:'88935ac060391bc5dbb9ef52dae6d5b8dc27e6a6bb66378e421e06db46fed135',
    true_cut:cut,source_slopes_3_to_72:slopes.slice(0,24),central_delta:delta,
    native_full_field_checked:false,cases:cases.map(([steps,G])=>correctedQuadraticShapes(profile,cut,slopes,delta,steps,G))};
}

import fs from 'node:fs';
import crypto from 'node:crypto';
const [profileFile,portFile]=process.argv.slice(2);
if(!profileFile||!portFile)throw Error('Usage: node geometry_f9f458c8_quadratic_resonance.mjs R120-profile.json original-port.json');
const portBytes=fs.readFileSync(portFile),sha=crypto.createHash('sha256').update(portBytes).digest('hex');
if(sha!=='55d3f070e91c0a4e3f61969a105c77f3a76b2c2941cde3f9671ce0b0090e4fa2')throw Error('Expected actual slow36 native port');
const expectedProfile='4a09fe12cb6dbfd080d65b6bc8ff21d48067d717';
const cfgBytes=fs.readFileSync(profileFile);
if(crypto.createHash('sha1').update('blob '+cfgBytes.length+'\0').update(cfgBytes).digest('hex')!==expectedProfile)throw Error('Expected exact R120 slow36 profile');
const profile=JSON.parse(cfgBytes),port=JSON.parse(portBytes);
console.log(JSON.stringify(allQuadraticTrials(profile,port.cut,port.linearSlope),null,2));
