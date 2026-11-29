const PI=3.141592653589793, P2=1.5707963267948966, trigError=2e-12;
const down=x=>x-1.5e-14*Math.max(1,Math.abs(x)),up=x=>x+1.5e-14*Math.max(1,Math.abs(x));
const iv=(lo,hi=lo)=>[down(lo),up(hi)], plus=(a,b)=>[down(a[0]+b[0]),up(a[1]+b[1])],minus=(a,b)=>[down(a[0]-b[1]),up(a[1]-b[0])];
const real=x=>[x,x], times=(a,b)=>{const t=a[0]*b[0],u=a[0]*b[1],v=a[1]*b[0],w=a[1]*b[1];return [down(Math.min(t,u,v,w)),up(Math.max(t,u,v,w))];};
const scale=(a,k)=>k>=0?[down(a[0]*k),up(a[1]*k)]:[down(a[1]*k),up(a[0]*k)];
const square=a=>[down(a[0]<=0&&a[1]>=0?0:Math.min(a[0]*a[0],a[1]*a[1])),up(Math.max(a[0]*a[0],a[1]*a[1]))];
const reciprocal=a=>{if(a[0]<=0)throw Error('Denominator crosses zero');return [down(1/a[1]),up(1/a[0])];};
const haus=a=>Math.max(Math.abs(a[0]),Math.abs(a[1])), neg=a=>[-a[1],-a[0]], mid=a=>(a[0]+a[1])/2;
function sineCosine(x){
  if(!(Math.abs(x)<=512))throw Error('Outside the proved trigonometric reduction range');
  const q=Math.round(x/P2),t=x-q*P2,z=-t*t;
  let si=t,co=1,sv=t,cv=1;
  for(let j=1;j<=8;j++){sv*=z/((2*j)*(2*j+1));cv*=z/((2*j-1)*(2*j));si+=sv;co+=cv;}
  const k=(q%4+4)%4;return k===0?[si,co]:k===1?[co,-si]:k===2?[-si,-co]:[-co,si];
}
function sc(a){
  const m=mid(a),w=up(Math.max(m-a[0],a[1]-m)+trigError),p=sineCosine(m);
  return p.map(v=>[Math.max(-1,down(v-w)),Math.min(1,up(v+w))]);
}
const widen=(x,d)=>[down(x-d),up(x+d)];
function rotate(c,s,x,y){return [minus(times(c,x),times(s,y)),plus(times(s,x),times(c,y))];}
function smooth(q) {
  if(q<=0)return real(1);if(q>=1)return real(0);
  const t=iv(q),z=plus(real(10),times(t,plus(real(-15),scale(t,6))));
  return minus(real(1),times(times(square(t),t),z));
}
function fall(S,lo,hi){const t=times(minus(S,lo),reciprocal(minus(hi,lo)));return [smooth(t[1])[0],smooth(t[0])[1]];}
function chartProvider(chart,end) {
  const n=chart.values.length,h=1/64,ys=chart.values;
  if(n!==65||chart.knots.some((x,i)=>x!==i/64))throw Error("A uniform 65-node original chart is required");
  const lhs=new Float64Array(n).fill(4),rhs=new Float64Array(n);lhs[0]=lhs[n-1]=2;
  const exact=[];
  for(let i=0;i<n;i++){
    const r=i===0?scale(minus(real(ys[1]),real(ys[0])),6/h**2):
      i===n-1?scale(minus(real(chart.final_derivative/h),scale(minus(real(ys[i]),real(ys[i-1])),1/h**2)),6):
      scale(plus(minus(real(ys[i-1]),real(2*ys[i])),real(ys[i+1])),6/h**2);
    exact.push(r);rhs[i]=mid(r);
  }
  for(let i=1;i<n;i++){const w=1/lhs[i-1];lhs[i]-=w;rhs[i]-=w*rhs[i-1];}
  rhs[n-1]/=lhs[n-1];for(let i=n-2;i>=0;i--)rhs[i]=(rhs[i]-rhs[i+1])/lhs[i];
  let error=0;
  for(let i=0;i<n;i++){const endRow=i===0||i===n-1;
    let v=real((endRow?2:4)*rhs[i]);if(i>0)v=plus(v,real(rhs[i-1]));if(i<n-1)v=plus(v,real(rhs[i+1]));
    error=Math.max(error,up(haus(minus(exact[i],v))/(endRow?1:2)));
  }
  function evalSpline(S){
    const xx=scale(times(S,reciprocal(iv(end))),64);
    let lo=Infinity,hi=-Infinity;
    for(let j=Math.max(0,Math.floor(xx[0]));j<=Math.min(63,Math.floor(xx[1]));j++){
      const z=[Math.max(0,down(xx[0]-j)),Math.min(1,up(xx[1]-j))],w=minus(real(1),z);
      const c1=times(w,minus(square(w),real(1))),c2=times(z,minus(square(z),real(1)));
      const correction=scale(plus(times(c1,widen(rhs[j],error)),times(c2,widen(rhs[j+1],error))),h*h/6);
      const value=plus(plus(real(ys[j]),times(z,minus(real(ys[j+1]),real(ys[j])))),correction);
      lo=Math.min(lo,value[0]);hi=Math.max(hi,value[1]);
    }return plus(times(iv(.096),[lo,hi]),[-1e-10,1e-10]);
  }
  return {evalSpline,error};
}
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
function allSeedCurvature(cfg,core,receipt,chart,angN,stations,endFall=.18){
 const AA=core.exact_inputs.find(z=>z.name==='near_G_M24').integer_normal_support_numerators.map(x=>Number(x)/1e12);
 const inletModes=receipt.physical_inlet_modes,cr=inletModes.slice(0,25),ct=[0,...inletModes.slice(25,49)],H=[1+AA.reduce((s,a)=>s+a,0),1+AA.reduce((s,a,j)=>s+(-1)**(j+1)*a,0)],
   PL=[cr.reduce((s,a)=>s+a,0),cr.reduce((s,a,j)=>s+(-1)**j*a,0)],raw=meridianStages(cfg,cfg.delta),pre=raw.end,cd=chartProvider(chart,1.5024539658400866);
 function circle(e,s3,c3){const u=-e*s3/3,c=Math.cos(u),s=Math.sin(u),a=1-e*c3,r=3*e*s3;return [-s*a,c*a,-c*a*a-s*r,-s*a*a+c*r];}
 const alpha=AA.map((a,j)=>a*(1-9*(j+1)**2));function material(x){return x+alpha.reduce((s,a,j)=>s+a*Math.sin(3*(j+1)*x)/(3*(j+1)),0);}
 const pa=[];for(let j=0;j<=angN;j++){
   const psi=Math.PI*j/(3*angN),s3=Math.sin(3*psi),c3=Math.cos(3*psi),u=psi-.096*s3/3;let lo=0,hi=Math.PI/3;
   for(let l=0;l<50;l++){const v=(lo+hi)/2;if(material(v)<u)lo=v;else hi=v;}
   const phi=(lo+hi)/2,rho=1+alpha.reduce((s,v,l)=>s+v*Math.cos(3*(l+1)*phi),0),w=1-.096*c3,wp=.288*s3,
     ss=Math.sin(phi-psi),cc=Math.cos(phi-psi),zz=circle(.096,s3,c3),g=[-ss*w,cc*w,-cc*w*w/rho-ss*wp,-ss*w*w/rho+cc*wp];
   let rv=cr[0],t=0,dr=0,dt=0,drr=0,dtt=0;
   for(let l=1;l<=24;l++){const m=3*l,C=Math.cos(m*psi),S=Math.sin(m*psi);rv+=cr[l]*C;t+=ct[l]*S;dr-=m*cr[l]*S;dt+=m*ct[l]*C;drr-=m*m*cr[l]*C;dtt-=m*m*ct[l]*S;}
   const angle=phi-psi,hh=1+AA.reduce((s,a,l)=>s+a*Math.cos(3*(l+1)*phi),0),hp=AA.reduce((s,a,l)=>s-3*(l+1)*a*Math.sin(3*(l+1)*phi),0),gg=[hh*Math.cos(angle)-hp*Math.sin(angle),hh*Math.sin(angle)+hp*Math.cos(angle)],uu=-.096*s3/3;
   pa.push([s3,c3,g.map((x,k)=>x-zz[k]),[dr-t,rv+dt,drr-rv-2*dt,dtt-t+2*dr],[gg[0]-Math.cos(uu),gg[1]-Math.sin(uu)],[rv,t]]);
 }
 function fc(s,a,b){const t=Math.min(1,Math.max(0,(s-a)/(b-a)));return 1-t*t*t*(10+t*(-15+6*t));}
 const bridge=realBridge({radius:.3,backgroundSlope:.08000000000000027,backgroundSecond:-1.866666666666673});
 function angular(s){
   const row=raw.rows.find(r=>s<=r.s+r.L+1e-14)||raw.rows.at(-1),[a,v]=s<=pre?profile(row,(s-row.s)/row.L):bridge.at(s-pre),
     ie=cd.evalSpline([s,s]),e=(ie[0]+ie[1])/2,chi=fc(s,.5*pre,.9*pre),diff=(Array.isArray(endFall)?(.6+.4*fc(s,0,endFall[0]))*fc(s,endFall[1],endFall[2])-chi:-.4*chi*(1-fc(s,.01,endFall))),R=H.map((z,k)=>a*(1+chi*(z-1)+diff*PL[k])),
     curve=[],positions=new Float64Array(6*pa.length);let V=0,minM=1;
   for(let j=0;j<pa.length;j++){const [si,co,g,pp,pos,modes]=pa[j],d=circle(e,si,co).map((t,k)=>t+chi*g[k]+diff*pp[k]),
       det=d[0]*d[3]-d[1]*d[2],len=Math.hypot(d[0],d[1]),kap=det/(len**3),m=1-(v/kap)**2;
     if(!(m>0))throw Error('Outside Frenet margin at s='+s);const W=j===0||j===angN?.5:1;V+=W*Math.sqrt(m);minM=Math.min(m,minM);
     positions[6*j]=a*(Math.cos(-e*si/3)+chi*pos[0]+diff*modes[0]);positions[6*j+1]=a*(Math.sin(-e*si/3)+chi*pos[1]+diff*modes[1]);for(let l=0;l<4;l++)positions[6*j+2+l]=a*d[l];if(j===0||j===angN)curve.push(kap/a);
   }
   return {R,V:V/angN,curve,minM,positions,e};
 }
 let peak={k:0},metric={err:0},minM=1,maxFrenetVelocity=0,maxBend=null;
 const end=Math.max(pre,.58)+.005,h=end/stations;let p=angular(0),q=angular(h);
 for(let t=1;t<stations;t++){const r=angular((t+1)*h),s=t*h,z1=q.V,z2=(r.V-p.V)/(2*h);minM=Math.min(minM,q.minM);
   const row=raw.rows.find(x=>s<=x.s+x.L+1e-14)||raw.rows.at(-1);
   const [radius,v]=s<=pre?profile(row,(s-row.s)/row.L):bridge.at(s-pre);
   for(let j=0;j<pa.length;j++){const i=6*j,Q=q.positions,R=r.positions,P=p.positions,d=[(R[i]-P[i])/(2*h),(R[i+1]-P[i+1])/(2*h),z1],
       dss=[(R[i]-2*Q[i]+P[i])/(h*h),(R[i+1]-2*Q[i+1]+P[i+1])/(h*h),z2],dt=[Q[i+2],Q[i+3]],
       dtt=[Q[i+4],Q[i+5]],dst=[(R[i+2]-P[i+2])/(2*h),(R[i+3]-P[i+3])/(2*h)],
       E=d[0]*d[0]+d[1]*d[1]+d[2]*d[2],F=d[0]*dt[0]+d[1]*dt[1],A=dt[0]*dt[0]+dt[1]*dt[1],det=E*A-F*F,
       norm=[-z1*dt[1],z1*dt[0],d[0]*dt[1]-d[1]*dt[0]].map(x=>x/Math.sqrt(det)),
       L=dss[0]*norm[0]+dss[1]*norm[1]+dss[2]*norm[2],M=dst[0]*norm[0]+dst[1]*norm[1],NN=dtt[0]*norm[0]+dtt[1]*norm[1],
       tr=(A*L+E*NN-2*F*M)/det,di=(L*NN-M*M)/det,k=(Math.abs(tr)+Math.sqrt(Math.max(0,tr*tr-4*di)))/2,
       pp=pa[j],tmetric=1-q.e*pp[1],ut=-(r.e-p.e)*pp[0]/(6*h*tmetric),Es=E-2*ut*F+ut*ut*A,Fs=F-ut*A,Et=Es-1,Ft=Fs/(radius*tmetric),Gt=A/(radius*tmetric)**2-1,
       me=(Math.abs(Et+Gt)+Math.hypot(Et-Gt,2*Ft))/2;
     const mag=Math.sqrt(A),kap=(dt[0]*dtt[1]-dt[1]*dtt[0])/(mag**3),coef=-v/(radius*kap),vtarget=[coef*(-dt[1]/mag),coef*dt[0]/mag,Math.sqrt(1-coef**2)],vel=Math.hypot(d[0]-ut*dt[0]-vtarget[0],d[1]-ut*dt[1]-vtarget[1],d[2]-vtarget[2]);
     if(vel>maxFrenetVelocity){maxFrenetVelocity=vel;maxBend={s,psi:Math.PI*j/(3*angN),vel};}
     if(k>peak.k)peak={k,s,psi:Math.PI*j/(3*angN),E,F,A,tr,di};if(me>metric.err)metric={err:me,s,psi:Math.PI*j/(3*angN)};
    }p=q;q=r;
 }return {endFall,angN,stations,peak,metric,minM,maxBend};}

function checkCandidateGeometry(profile,cores,receipt,chart){
 if(receipt.job!==141402470040||receipt.physical_inlet_modes.length!==73||chart.values.length!==65||profile.delta!==.0645)throw Error('Wrong numerical source');
 return {scope:'Sampled Cartesian geometry of two analytic radial generators on the original physical S18 metric. No nonlinear solve or continuous reach certificate.',
  actual_field:'e62cf967d85d70106995ce3f20604ab1b380d4f3277ae0bf4ecba8c88eda981c',native_job:141402470040,
  levels:[[160,1000],[256,2000],[384,3200]].map(([angles,stations])=>[.18,[.21,.275,.58]].map(arg=>allSeedCurvature(profile,cores,receipt,chart,angles,stations,arg)))};
}
import fs from 'node:fs';
import {createHash} from 'node:crypto';
const [chartPath,corePath,profilePath,receiptPath]=process.argv.slice(2);
if(!receiptPath)throw Error('Usage: node geometry_f9f458c8_real_planar_meridian_curvature.mjs original-chart.json R119.json slow36-profile.json native-leaves.json');
const ch=fs.readFileSync(chartPath);
if(createHash('sha256').update(ch).digest('hex')!=='dc85dda524e03896b4afa552bd1f859b73cf96f88033565ff910e227034f2f93')throw Error('Wrong native chart');
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
console.log(JSON.stringify(checkCandidateGeometry(read(profilePath),read(corePath),read(receiptPath),JSON.parse(ch)),null,2));
