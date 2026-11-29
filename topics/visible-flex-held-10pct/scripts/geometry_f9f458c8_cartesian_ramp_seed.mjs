export function buildFirstRampCartesian(coeff,delta,upScale,N,stations,visit) {
  if(!Number.isInteger(N)||(N&(N-1))!==0||N<64||!(delta>0&&upScale>0&&upScale<=1))throw Error('Invalid first-ramp settings');
  const period=2*Math.PI/3,du=period/N,eta=.05,peak=.45*upScale;
  const span=(10/57)*delta/.06/upScale;
  if(!stations.length||stations[0]!==0||stations.some((x,i)=>!(x>=0&&x<=span*(1+1e-13))||(i&&x<=stations[i-1])))
    throw Error('Strictly increasing physical radial knots must stay in the first ramp');
  const modes=coeff.length,d=coeff.map((a,i)=>(1-9*(i+1)**2)*a);
  function profile(s) {
    const t=Math.min(1,s/span);
    let v,dv,P;
    if(t<=eta||t>=1-eta){
      const reflected=t>.5,z=reflected?1-t:t;
      v=(z**3/eta**2-z**4/(2*eta**3))/(1-eta);
      dv=(3*z**2/eta**2-2*z**3/eta**3)/(1-eta);
      P=(z**4/(4*eta**2)-z**5/(10*eta**3))/(1-eta);
      if(reflected){v=1-v;P=t-.5+P;}
    }else{v=(t-eta/2)/(1-eta);dv=1/(1-eta);P=(3*eta**2/20-eta*t/2+t*t/2)/(1-eta);}
    return [1+peak*span*P,peak*v,peak*dv/span];
  }
  function support(phi) {
    let u=phi,r=1,h=1,hp=0;
    for(let j=1;j<=modes;j++) {
      const m=3*j,c=Math.cos(m*phi),s=Math.sin(m*phi);
      u+=d[j-1]*s/m;r+=d[j-1]*c;h+=coeff[j-1]*c;hp-=m*coeff[j-1]*s;
    }
    return {u,r,h,hp};
  }
  const field=()=>Array.from({length:9},()=>new Float64Array(N));
  const w=field(),stage=field(),ks=Array.from({length:4},field),lss=new Float64Array(N);
  let initialArcResidual=0;
  for(let i=0;i<N;i++) {
    const u=i*du;let phi=u,lo=0,hi=period,g;
    for(let it=0;it<75;it++) {
      g=support(phi);const e=g.u-u;if(Math.abs(e)<3e-15)break;
      if(e>0)hi=phi;else lo=phi;
      const t=phi-e/g.r;phi=t>lo&&t<hi?t:(lo+hi)/2;
    }
    g=support(phi);initialArcResidual=Math.max(initialArcResidual,Math.abs(g.u-u));
    if(!(g.r>0)||Math.abs(g.u-u)>2e-12)throw Error('Initial physical support or inverse arc failed');
    const a=phi-u,c=Math.cos(a),s=Math.sin(a),cw=Math.cos(a/2)*Math.SQRT1_2,sw=Math.sin(a/2)*Math.SQRT1_2;
    w[0][i]=1/g.r;w[1][i]=0;
    w[2][i]=g.h*c-g.hp*s;w[3][i]=g.h*s+g.hp*c;
    w[5][i]=cw;w[6][i]=sw;w[7][i]=-cw;w[8][i]=sw;
  }
  function rhs(s,w,k) {
    const [a,v,acc]=profile(s),ia2=1/(a*a);
    const [C,U,X,Y,Z,W,I,J,K]=w;
    for(let i=0;i<N;i++) {
      const L=(U[i]**2*ia2-a*acc)/(a*C[i]),q=U[i]*ia2;
      lss[i]=L;
      // Relative quaternion maps the orthonormal abstract basis to (e_s,e_u,n)
      // after rotating the physical horizontal coordinates by -u.
      const h=W[i],x=I[i],y=J[i],z=K[i];
      k[2][i]=1-2*(y*y+z*z);k[3][i]=2*(x*y+h*z);k[4][i]=2*(x*z-h*y);
      k[5][i]=(-x*q+y*L)/2;k[6][i]=(h*q+z*L)/2;
      k[7][i]=(-h*L+z*q)/2;k[8][i]=(-x*L-y*q)/2;
    }
    for(let i=0;i<N;i++) {
      k[0][i]=ia2*angularDerivative(U,i)+v*lss[i];
      k[1][i]=a*angularDerivative(lss,i);
    }
  }
  function angularDerivative(x,i){
    let d=0;const weights=[.8,-.2,4/105,-1/280];
    for(let j=1;j<=4;j++)d+=weights[j-1]*(x[(i+j)%N]-x[(i+N-j)%N]);
    return d/du;
  }
  function fft(real,imag,invert){
    for(let i=1,j=0;i<N;i++){
      let step=N>>1;for(;j&step;step>>=1)j^=step;j^=step;
      if(i<j){[real[j],real[i]]=[real[i],real[j]];[imag[j],imag[i]]=[imag[i],imag[j]];}
    }
    for(let n=2;n<=N;n*=2){
      const angle=(invert?2:-2)*Math.PI/n,wr=Math.cos(angle),wi=Math.sin(angle);
      for(let i=0;i<N;i+=n){let cr=1,ci=0;const half=n/2;
        for(let j=0;j<half;j++){const a=i+j,b=a+half,x=real[b]*cr-imag[b]*ci,y=real[b]*ci+imag[b]*cr;
          real[b]=real[a]-x;imag[b]=imag[a]-y;real[a]+=x;imag[a]+=y;
          const next=cr*wr-ci*wi;ci=cr*wi+ci*wr;cr=next;}
      }
    }
    if(invert)for(let i=0;i<N;i++){real[i]/=N;imag[i]/=N;}
  }
  function horizontalPrimitive(X,Y) {
    const x=X.slice(),y=Y.slice();fft(x,y,false);
    for(let i=0;i<N;i++){
      const k=1+3*(i<N/2?i:i-N),newX=y[i]/k;
      y[i]=-x[i]/k;x[i]=newX;
    }
    fft(x,y,true);return [x,y];
  }
  function horizontalDerivative(X,Y) {
    const x=X.slice(),y=Y.slice();fft(x,y,false);
    for(let i=0;i<N;i++){
      const m=1+3*(i<N/2?i:i-N),next=-m*y[i];y[i]=m*x[i];x[i]=next;
    }
    fft(x,y,true);return [x,y];
  }
  function verticalPrimitive(z,mean) {
    const x=z.slice(),y=new Float64Array(N);fft(x,y,false);
    const zero=x[0]/N,nyquist=x[N/2]/N;
    x[0]=mean*N;y[0]=0;x[N/2]=0;y[N/2]=0;
    for(let i=1;i<N;i++){if(i===N/2)continue;
      const k=3*(i<N/2?i:i-N),newX=y[i]/k;
      y[i]=-x[i]/k;x[i]=newX;
    }
    fft(x,y,true);return {x,zero,nyquist};
  }
  function spectralDerivative(x){
    const a=x.slice(),b=new Float64Array(N);fft(a,b,false);
    for(let i=0;i<N;i++){const k=3*(i===N/2?0:i<N/2?i:i-N),r=-k*b[i];b[i]=k*a[i];a[i]=r;}
    fft(a,b,true);return a;
  }
  function station(s) {
    const [a,v,acc]=profile(s),[C,U,X,Y,Z,W,I,J,K]=w;
    const DX=spectralDerivative(X),DY=spectralDerivative(Y),DZ=spectralDerivative(Z);
    let gram=0,compatibility=0,frameError=0,minC=Infinity,zLo=Infinity,zHi=-Infinity;
    let Kmax=0,minMargin=1;
    for(let i=0;i<N;i++){
      const qw=W[i],x=I[i],y=J[i],z=K[i];
      const es=[1-2*(y*y+z*z),2*(x*y+qw*z),2*(x*z-qw*y)];
      const eu=[2*(x*y-qw*z),1-2*(x*x+z*z),2*(y*z+qw*x)];
      const fu=[DX[i]-Y[i],DY[i]+X[i],DZ[i]];
      const E=es[0]**2+es[1]**2+es[2]**2-1;
      const F=(es[0]*fu[0]+es[1]*fu[1]+es[2]*fu[2])/a;
      const G=(fu[0]**2+fu[1]**2+fu[2]**2)/(a*a)-1;
      gram=Math.max(gram,(Math.abs(E+G)+Math.hypot(E-G,2*F))/2);
      compatibility=Math.max(compatibility,Math.hypot(fu[0]-a*eu[0],fu[1]-a*eu[1],fu[2]-a*eu[2]));
      frameError=Math.max(frameError,Math.abs(qw*qw+x*x+y*y+z*z-1));
      zLo=Math.min(zLo,Z[i]);zHi=Math.max(zHi,Z[i]);minC=Math.min(minC,C[i]);
      const L=(U[i]**2/(a*a)-a*acc)/(a*C[i]),b=C[i]/a;
      Kmax=Math.max(Kmax,(Math.abs(L+b)+Math.hypot(L-b,2*U[i]/a**2))/2);
      minMargin=Math.min(minMargin,C[i]**2/(C[i]**2+v*v));
    }
    if(!(minC>.02&&Number.isFinite(gram+compatibility+Kmax)))throw Error('Unresolved Cauchy station '+s);
    const quantity=Array.from({length:6},()=>new Float64Array(N));
    const [tx,ty,tz,txs,tys,tzs]=quantity;
    let meanZ=0,meanZS=0;
    for(let i=0;i<N;i++){
      const h=W[i],x=I[i],y=J[i],z=K[i];
      const eu=[2*(x*y-h*z),1-2*(x*x+z*z),2*(y*z+h*x)];
      const normal=[2*(x*z+h*y),2*(y*z-h*x),1-2*(x*x+y*y)];
      tx[i]=a*eu[0];ty[i]=a*eu[1];tz[i]=a*eu[2];
      const coef=U[i]/a;
      txs[i]=v*eu[0]+coef*normal[0];tys[i]=v*eu[1]+coef*normal[1];tzs[i]=v*eu[2]+coef*normal[2];
      meanZ+=Z[i]/N;meanZS+=2*(x*z-h*y)/N;
    }
    const [px,py]=horizontalPrimitive(tx,ty),pz=verticalPrimitive(tz,meanZ);
    const [sx,sy]=horizontalPrimitive(txs,tys),sz=verticalPrimitive(tzs,meanZS);
    const [txu,tyu]=horizontalDerivative(tx,ty),tzu=spectralDerivative(tz);
    let frenetDefect=0,observedMargin=1,leastKappa=Infinity;
    let angularGram=0,radialFrameDifference=0,positionDifference=0;
    for(let i=0;i<N;i++){
      const h=W[i],x=I[i],y=J[i],z=K[i];
      const gs=[sx[i],sy[i],sz.x[i]];
      // The derivative of the reconstructed trigonometric vertical primitive
      // omits its exact sample mean and its unrepresentable real Nyquist sine.
      const gu=[tx[i],ty[i],tz[i]-pz.zero-(i%2?-1:1)*pz.nyquist];
      const guu=[txu[i],tyu[i],tzu[i]],speed=Math.hypot(...gu);
      const T=gu.map(q=>q/speed),parallel=guu.reduce((p,q,j)=>p+q*T[j],0);
      const perp=guu.map((q,j)=>q-parallel*T[j]),perpNorm=Math.hypot(...perp);
      const normal=perp.map(q=>q/perpNorm);
      const binormal=[T[1]*normal[2]-T[2]*normal[1],
        T[2]*normal[0]-T[0]*normal[2],T[0]*normal[1]-T[1]*normal[0]];
      const kappa=perpNorm/(speed*speed),alpha=-v/(a*kappa),margin=1-alpha*alpha;
      if(!(kappa>0&&margin>0))throw Error("Original Frenet physical velocity outside domain at "+s);
      leastKappa=Math.min(leastKappa,kappa);observedMargin=Math.min(observedMargin,margin);
      frenetDefect=Math.max(frenetDefect,Math.hypot(...gs.map((q,j)=>q-alpha*normal[j]-Math.sqrt(margin)*binormal[j])));
      const E=gs[0]**2+gs[1]**2+gs[2]**2-1,F=(gs[0]*gu[0]+gs[1]*gu[1]+gs[2]*gu[2])/a;
      const G=(gu[0]**2+gu[1]**2+gu[2]**2)/(a*a)-1;
      angularGram=Math.max(angularGram,(Math.abs(E+G)+Math.hypot(E-G,2*F))/2);
      radialFrameDifference=Math.max(radialFrameDifference,Math.hypot(gs[0]-(1-2*(y*y+z*z)),
        gs[1]-2*(x*y+h*z),gs[2]-2*(x*z-h*y)));
      positionDifference=Math.max(positionDifference,Math.hypot(px[i]-X[i],py[i]-Y[i],pz.x[i]-Z[i]));
    }

    const metrics={s,relative_metric_sample:gram,angular_primitive_gram:angularGram,
      observed_original_frenet_velocity_defect:frenetDefect,observed_original_frenet_margin:observedMargin,observed_minimum_latitude_curvature:leastKappa,
      angular_vs_radial_position_difference:positionDifference,angular_primitive_vs_radial_frame:radialFrameDifference,angular_frame_position_compatibility:compatibility,
      quaternion_norm_defect:frameError,z_range:[zLo,zHi],min_C:minC,min_frenet_margin:minMargin,
      sampled_max_principal_from_form:Kmax};
    if(visit)visit(s,a,du,{position:[px,py,pz.x],tangent:[tx,ty,tz],vertical_zero:pz.zero,vertical_nyquist:pz.nyquist,radial:{position:[sx,sy,sz.x],tangent:[txs,tys,tzs],vertical_zero:sz.zero,vertical_nyquist:sz.nyquist}},metrics);return metrics;
  }
  const records=[station(0)];let steps=0;
  for(let n=1;n<stations.length;n++){
    const base=stations[n-1],end=stations[n],count=Math.ceil((end-base)/(.02*du)),dt=(end-base)/count;
    for(let k=0;k<count;k++){
      const s=base+k*dt;rhs(s,w,ks[0]);
      for(let j=1;j<4;j++){
        const h=j===3?dt:.5*dt;
        for(let b=0;b<9;b++)for(let i=0;i<N;i++)stage[b][i]=w[b][i]+h*ks[j-1][b][i];
        rhs(s+h,stage,ks[j]);
      }
      for(let b=0;b<9;b++)for(let i=0;i<N;i++)
        w[b][i]+=dt*(ks[0][b][i]+2*ks[1][b][i]+2*ks[2][b][i]+ks[3][b][i])/6;
      steps++;
    }
    records.push(station(end));
  }
  return {N,delta,upScale,steps,initialArcResidual,records};
}

export function sampleCartesian(record,theta,step,N) {
  const period=2*Math.PI/3;
  const local=theta-period*Math.floor(theta/period),u=local/step;
  const start=Math.min(N-1,Math.floor(u)),end=(start+1)%N,t=u-start;
  const [px,py,pz]=record.position,[tx,ty,tz]=record.tangent;
  const h00=(1+2*t)*(1-t)**2,h10=t*(1-t)**2,h01=t*t*(3-2*t),h11=t*t*(t-1);
  const interpolate=(v,p,q)=>h00*v[start]+h01*v[end]+step*(h10*p+h11*q);
  const x=interpolate(px,tx[start]+py[start],tx[end]+py[end]);
  const y=interpolate(py,ty[start]-px[start],ty[end]-px[end]);
  const dz=i=>tz[i]-record.vertical_zero-(i%2?-1:1)*record.vertical_nyquist;
  const z=interpolate(pz,dz(start),dz(end));
  const co=Math.cos(theta),si=Math.sin(theta);return [co*x-si*y,si*x+co*y,z];
}

function originalInletError(record,coeff,N,step) {
  let maximum=0;const material=3072,period=2*Math.PI/3;
  for(let j=0;j<material;j++){
    const psi=2*Math.PI*j/material,u=psi-.096*Math.sin(3*psi)/3;
    const base=period*Math.floor(u/period),local=u-base;let lo=0,hi=period;
    for(let l=0;l<58;l++){
      const phi=(lo+hi)/2;let arc=phi;
      for(let m=1;m<=coeff.length;m++)arc+=(1-9*m*m)*coeff[m-1]*Math.sin(3*m*phi)/(3*m);
      if(arc<local)lo=phi;else hi=phi;
    }
    const phi=base+(lo+hi)/2;let support=1,ds=0;
    for(let m=1;m<=coeff.length;m++){support+=coeff[m-1]*Math.cos(3*m*phi);ds-=3*m*coeff[m-1]*Math.sin(3*m*phi);}
    const x=support*Math.cos(phi)-ds*Math.sin(phi),y=support*Math.sin(phi)+ds*Math.cos(phi),point=sampleCartesian(record,u,step,N);
    maximum=Math.max(maximum,Math.hypot(point[0]-x,point[1]-y,point[2]));
  }
  return maximum;
}
function diagnoseFirstRamp(input,grids=[512,1024,2048,4096]){
  const core=input.exact_inputs.find(row=>row.name==='near_G_M24');
  const coefficients=core.integer_normal_support_numerators.map(s=>Number(s)/Number(core.common_denominator));
  const stations=[0,.005,.01,.02,.03,.04];
  const results=grids.map(N=>{
    let inletError;
    const r=buildFirstRampCartesian(coefficients,.0645,.8,N,stations,(s,a,step,record)=>{
      if(s===0)inletError=originalInletError(record,coefficients,N,step);
    });
    r.warped_inlet_position_error_3072=inletError;return r;
  });
  return {scope:"Finite Cartesian first-ramp candidate on the real R119 B/slow36 initial core. Six stations, all material grid angles at each station. No native collocation, exterior field, full closed geometry or interval certificate.",results};
}

import fs from 'node:fs';
import { pathToFileURL } from 'node:url';
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
const [input,out]=process.argv.slice(2);
if(input==='--diagnose'){
  console.log(JSON.stringify(diagnoseFirstRamp(JSON.parse(fs.readFileSync(out))),null,2));
}else{
if(!input||!out)throw Error("Usage: node geometry_f9f458c8_cartesian_ramp_seed.mjs request.json positions-le.bin");
const request=JSON.parse(fs.readFileSync(input));
const {material_nodes:N,physical_delta:delta,stations,physical_coefficients:coeff,queries_per_station:angular}=request;
if(request.up_velocity_scale!==.8 || !Number.isInteger(angular) || angular<1 || !coeff.every(Number.isFinite))
  throw Error("Expected the slower positive-speed material data");
const theta=fs.readFileSync(request.theta_le_f64);
if(theta.length!==stations.length*angular*8)throw Error("Material query shape disagrees");
const dst=Buffer.alloc(theta.length*3);
let row=0;
const result=buildFirstRampCartesian(coeff,delta,.8,N,stations,(s,a,step,data)=>{
  if(s!==stations[row])throw Error("The radial output sequence changed");
  for(let j=0;j<angular;j++){
    const p=(row*angular+j)*8;
    const v=sampleCartesian(data,theta.readDoubleLE(p),step,N);
    for(let k=0;k<3;k++)dst.writeDoubleLE(v[k],3*p+8*k);
  }
  row++;
});
if(row!==stations.length)throw Error("Missing physical stations");
fs.writeFileSync(out,dst,{flag:"wx"});
console.log(JSON.stringify(result));
}
}
