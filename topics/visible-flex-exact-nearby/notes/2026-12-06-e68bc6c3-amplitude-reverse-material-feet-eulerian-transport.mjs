/** Backwards material feet construct the Eulerian transport on the selected scalar.
 * Numeric design. Scalar values and speeds at all stages use the original degree-seven
 * balanced radial field with its actual warp, metric, and material time. */
const PI=Math.PI,TAU=2*PI;
export function radixTransform(re,im,inverse=false){
 const n=re.length;for(let j=1,k=0;j<n;j++){let m=n>>1;while(k&m){k^=m;m>>=1;}k^=m;if(j<k){[re[j],re[k]]=[re[k],re[j]];[im[j],im[k]]=[im[k],im[j]];}}
 for(let k=2;k<=n;k*=2){const h=k>>1,c=Math.cos(TAU/k),s=Math.sin((inverse?1:-1)*TAU/k);
  for(let i=0;i<n;i+=k){let C=1,S=0;for(let j=i;j<i+h;j++){const l=j+h,x=C*re[l]-S*im[l],y=S*re[l]+C*im[l],a=re[j],b=im[j];
   re[j]=a+x;im[j]=b+y;re[l]=a-x;im[l]=b-y;const z=C*c-S*s;S=C*s+S*c;C=z;}}}
 if(inverse)for(let j=0;j<n;j++){re[j]/=n;im[j]/=n;}
}
function fieldKernel(trial,times,metric,roots,warp){
 const den=1-warp*warp,A=(1+warp*warp)/den,B=2*warp/den,mid=(roots[0]+roots[1])/2,span=roots[1]-roots[0];
 const sid=t=>Math.acos(Math.min(1,Math.max(-1,2*(mid-t)/span)));
 const tau=s=>mid-span*Math.cos(s)/2;
 function stage(s){
  const t=tau(s),dt=span*Math.sin(s)/2,r=metric.at(t),w2=r.w*r.w,g=Math.sqrt(Math.max(0,-r.k));
  let lo=0,hi=times.length-1;while(hi-lo>1){const j=(lo+hi)>>1;if(t>=times[j])lo=j;else hi=j;}
  const cf=trial.coefficients(lo,(t-times[lo])/(times[lo+1]-times[lo])),v=Float64Array.from(cf,x=>x[0]),p=Float64Array.from(cf,x=>x[1]),
   vy=Float64Array.from(v,(c,j)=>-j*c),vyy=Float64Array.from(vy,(c,j)=>j*c),py=Float64Array.from(p,(c,j)=>-j*c);
  function values(y,all=false){
   const c=Math.cos(y),sn=Math.sin(y),J=3*(A+B*c),JJ=-3*B*sn*J;let C0=1,S0=0,V=0,P=0,V1=0,V2=0,P1=0;
   for(let j=0;j<v.length;j++){V+=v[j]*C0;P+=p[j]*C0;V1+=vy[j]*S0;V2+=vyy[j]*C0;P1+=py[j]*S0;const z=C0*c-S0*sn;S0=C0*sn+S0*c;C0=z;}
   const va=J*V1,C=J*J*V2+JJ*V1+r.u*P-w2,M=J*P1-r.u*va,D=2*w2*V-P*P-va*va;
   if(!(C<0&&D>0))throw Error('lost true scalar optical chart');
   const R=Math.sqrt(D),b=dt*J*(g*R-M)/C;
   return all?{b,C,M,D,R,J,dt,g}:b;
  }return {values,t,dt,g};
 }return {sid,tau,stage};
}
function turnPair(metric){return [[.0395512,.0397515],[1.599059,1.599263]].map(r=>{let [l,h]=r.map(t=>t+metric.southJoin);
 const s=metric.at(l).k;if(s*metric.at(h).k>=0)throw Error('turn bracket');for(let k=0;k<53;k++){const m=(l+h)/2;if(s*metric.at(m).k>0)l=m;else h=m;}return(l+h)/2;});}
function cardinal(order){
 const x=Array.from({length:order+1},(_,j)=>(1-Math.cos(PI*j/order))/2);x[0]=0;x[order]=1;
 const co=Array.from({length:order+1},(_,m)=>x.map((_,j)=>2/order*(m&&m<order?1:.5)*(j&&j<order?1:.5)*Math.cos(m*(PI-PI*j/order))));
 function weights(t){const T=[1,2*t-1];for(let m=2;m<=order+1;m++)T[m]=2*T[1]*T[m-1]-T[m-2];const Q=[t,(T[2]-1)/8];
  for(let m=2;m<=order;m++)Q[m]=((T[m+1]-(-1)**(m+1))/(m+1)-(T[m-1]-(-1)**(m-1))/(m-1))/4;
  return {interp:x.map((_,j)=>co.reduce((s,row,m)=>s+row[j]*T[m],0)),integral:x.map((_,j)=>co.reduce((s,row,m)=>s+row[j]*Q[m],0))};
 }return {x,weights};
}
function moments(y,b,K){
 const N=y.length,numer=new Float64Array(2*(K+1)),alt=new Float64Array(numer.length),map=new Float64Array(numer.length);
 for(let i=0;i<N;i++){const z=y[i],x=TAU*i/N,c=Math.cos(z),sn=Math.sin(z),neg=-b[i]/N,sign=i%2?-1:1;map[0]+=(x-z)/N;
  let C=1,S=0;for(let j=0;j<=K;j++){const k=2*j,f=neg*C,h=-neg*S;numer[k]+=f;numer[k+1]+=h;alt[k]+=sign*f;alt[k+1]+=sign*h;
   if(j){map[k]-=S/(j*N);map[k+1]-=C/(j*N);}const t=C*c-S*sn;S=C*sn+S*c;C=t;}}
 let odd=0,tail=0;for(let j=0;j<=K;j++){odd+=2*Math.hypot(alt[2*j],alt[2*j+1]);if(j>K-8)tail+=2*Math.hypot(numer[2*j],numer[2*j+1]);}
 return {coeff:numer,map,parity:odd,tail};
}
function wave(grid,coeff,derivative=false){
 const re=new Float64Array(grid),im=new Float64Array(grid),K=coeff.length/2-1;re[0]=derivative?0:coeff[0]*grid;
 for(let j=1;j<=K;j++){const a=derivative?-j*coeff[2*j+1]:coeff[2*j],b=derivative?j*coeff[2*j]:coeff[2*j+1];
  re[j]=re[grid-j]=a*grid;im[j]=b*grid;im[grid-j]=-b*grid;}
 radixTransform(re,im,true);return re;
}
function band(signal,modes){const re=Float64Array.from(signal),im=new Float64Array(re.length);radixTransform(re,im);
 const a=new Float64Array(2*(modes+1));for(let j=0;j<=modes;j++){a[2*j]=re[j]/re.length;a[2*j+1]=im[j]/re.length;}return a;}
function norm(signal,degree,widths){const re=Float64Array.from(signal),im=new Float64Array(re.length);radixTransform(re,im);
 return widths.map(s=>{let sum=0;for(let j=0;j<=degree;j++)sum+=(j?2:1)*Math.hypot(re[j],im[j])*Math.exp(s*j)/re.length;return sum;});}
function combine(M,w,init,h){const out=Float64Array.from(init);for(let i=0;i<M.length;i++){const a=M[i].coeff,c=h*w[i];for(let j=0;j<a.length;j++)out[j]+=a[j]*c;}return out;}
function actualDefect(stage,U,Us,K,degree,grid,widths,sqrtModes){
 const f=Array.from({length:grid},(_,i)=>stage.values(TAU*i/grid,true)),S=wave(grid,band(f.map(q=>q.R),sqrtModes)),Y1=wave(grid,U,true),p=wave(grid,Us),
  R=new Float64Array(grid),rootDefect=new Float64Array(grid);let real=0,minD=Infinity,minC=Infinity,minY=Infinity;
 for(let i=0;i<grid;i++){const q=f[i],g=1+Y1[i];R[i]=q.C*p[i]+q.dt*q.J*(q.g*S[i]-q.M)*g;
  rootDefect[i]=S[i]*S[i]-q.D;real=Math.max(real,Math.abs(p[i]+q.b*g));minD=Math.min(minD,q.D);minC=Math.min(minC,-q.C);minY=Math.min(minY,g);}
 return {real,poly:norm(R,Math.max(degree+2+K,1+sqrtModes+K),widths),root:norm(rootDefect,Math.max(2*sqrtModes,2*(degree+1)),widths),minD,minC,minY};
}
export function reverseTransportDesign(state,times,runtime,{particles=1024,modes=96,radialOrder=6,stride=6,substeps=6,angularGrid=512,checkpoints=[.19,.46,.73],widths=[0,.004,.012],sqrtModes=96}={}){
 if(angularGrid&(angularGrid-1)||2*Math.max(state.degree+2+modes,1+sqrtModes+modes,2*sqrtModes,2*(state.degree+1))>=angularGrid)throw Error('full residual spectrum does not fit verification grid');
 const K=modes,N=particles,a=state.warp,trial=runtime.makeTrial(state),metric=runtime.K.mesh(state.gamma).metric,roots=turnPair(metric),clock=fieldKernel(trial,times,metric,roots,a),
  inner=times.filter(t=>t>roots[0]&&t<roots[1]),fine=[0,...inner.map(clock.sid),PI],data=cardinal(radialOrder);
 let coarse=[0,PI,...inner.filter((_,i)=>i%stride===0).map(clock.sid),...metric.pieceBreaks.map(t=>t+metric.southJoin).filter(t=>roots[0]<t&&t<roots[1]).map(clock.sid),...trial.balance.interval.filter(t=>roots[0]<t&&t<roots[1]).map(clock.sid)];
 coarse.sort((x,y)=>y-x);coarse=coarse.filter((v,j)=>!j||coarse[j-1]-v>1e-10);if(coarse.at(-1)!==0)coarse.push(0);
 const h0=new Float64Array(2*(K+1));for(let j=1;j<=K;j++)h0[2*j+1]=(-1)**(j+1)*a**j/j;
 let U=h0,y=Float64Array.from({length:N},(_,i)=>{const x=TAU*i/N;return x+2*Math.atan2(a*Math.sin(x),1-a*Math.cos(x));});
 let iFine=fine.length-1, maxMapDrift=0,parity=0,tail=0,steps=0,peak=0,peakRow=null,intReal=0,minD=Infinity,minC=Infinity,minY=Infinity;
 const poly=widths.map(()=>0),root=widths.map(()=>0),integral=widths.map(()=>0),worst=[];
 const advance=(x,end)=>{if(x===end)return;const h=end-x,q=clock.stage(x).values,m=clock.stage(x+h/2).values,r=clock.stage(end).values;
  for(let i=0;i<N;i++){const z=y[i],a=q(z),b=m(z+h*a/2),c=m(z+h*b/2),d=r(z+h*c);y[i]=z+h*(a+2*b+2*c+d)/6;}steps++;};
 for(let cell=0;cell+1<coarse.length;cell++){
  const hi=coarse[cell],lo=coarse[cell+1],h=lo-hi,marks=data.x.map(x=>hi+h*x);marks[0]=hi;marks[radialOrder]=lo;
  const cuts=[...marks];while(iFine>0&&fine[iFine]>hi+1e-13)iFine--;let j=iFine;
  while(j>0&&fine[j]>lo){for(let k=0;k<substeps;k++){const z=fine[j]+(fine[j-1]-fine[j])*k/substeps;if(z>lo&&z<hi)cuts.push(z);}j--;}
  if(iFine+1<fine.length){const r=fine[iFine+1],l=fine[iFine];for(let k=1;k<substeps;k++){const z=r+(l-r)*k/substeps;if(z>lo&&z<hi)cuts.push(z);}}
  const mesh=Array.from(new Set(cuts)).sort((a,b)=>b-a),samples=Array(marks.length);let last=hi;
  for(const t of mesh){advance(last,t);last=t;const n=marks.indexOf(t);if(n>=0){const f=clock.stage(t).values,b=Float64Array.from(y,z=>f(z)),s=moments(y,b,K);
   samples[n]=s;parity=Math.max(parity,s.parity);tail=Math.max(tail,s.tail);}}
  if(samples.some(x=>!x))throw Error('missing physical time moment');
  const full=data.weights(1);let panelReal=0;const panelPoly=widths.map(()=>0);
  for(const x of checkpoints){const w=data.weights(x),u=combine(samples,w.integral,U,h),us=combine(samples,w.interp,new Float64Array(U.length),1),s=hi+h*x,
   d=actualDefect(clock.stage(s),u,us,K,state.degree,angularGrid,widths,sqrtModes);
   panelReal=Math.max(panelReal,d.real);minD=Math.min(minD,d.minD);minC=Math.min(minC,d.minC);minY=Math.min(minY,d.minY);
   for(let k=0;k<widths.length;k++){poly[k]=Math.max(poly[k],d.poly[k]);panelPoly[k]=Math.max(panelPoly[k],d.poly[k]);root[k]=Math.max(root[k],d.root[k]);}
   if(d.real>peak){peak=d.real;peakRow={cell,s,tau:clock.tau(s),real:d.real,poly:d.poly};}}
  U=combine(samples,full.integral,U,h);const trace=samples.at(-1).map;let drift=0;for(let j=0;j<=K;j++)drift+=(j?2:1)*Math.hypot(U[2*j]-trace[2*j],U[2*j+1]-trace[2*j+1]);maxMapDrift=Math.max(maxMapDrift,drift);
  intReal+=-h*panelReal;for(let k=0;k<widths.length;k++)integral[k]+=-h*panelPoly[k];
  if(worst.length<8||panelReal>worst.at(-1).real){worst.push({cell,tau:clock.tau((lo+hi)/2),ds:-h,real:panelReal});worst.sort((a,b)=>b.real-a.real);if(worst.length>8)worst.pop();}
 }
 return {nodes:times.length,degree:state.degree,eta:state.gamma,physicalLambda:state.lambda_metric,roots,particles,modes,radialOrder,stride,substeps,
  angularGrid,checkpoints,widths,sqrtModes,radialCells:coarse.length-1,totalBackwardRK4Steps:steps,minD,minMinusC:minC,minLabelDerivative:minY,
  maxSampledTransportDefect:peak,integratedSampledTransportDefect:intReal,fullPolynomialResidualAtCheckpoints:poly,
  integratedPolynomialNormsAtCheckpoints:integral,squareRootSurrogateFullResidual:root,maxParityMomentDifference:parity,maxLastEightVelocityModes:tail,
  maxIntegratedVsDirectReturnCoefficients:maxMapDrift,peakRow,worst,materialReturnCoefficients:Array.from(U)};
}

// The normalized odd label is x + 3 sum h_j sin(j*x), x = 3 theta.
// The input of the material map is the odd Mobius angle y, for which -y is the reflected input.
export function testFrozenLabel(coeff,label,{angles=2048,strips=[0,.0005,.002,.012]}={}){
 function material(y,imag){
  let re=y+coeff[0],im=imag;
  const c=Math.cos(y),sn=Math.sin(y);let C=c,S=sn;
  for(let j=1;j<coeff.length/2;j++){
   const a=coeff[2*j],b=coeff[2*j+1];
   re+=2*Math.cosh(j*imag)*(a*C-b*S);im-=2*Math.sinh(j*imag)*(a*S+b*C);
   const next=C*c-S*sn;S=C*sn+S*c;C=next;
  }
  return [re+3*label.beta,im];
 }
 function odd(y,imag){
  const [x,d]=material(y,imag),c=Math.cos(x),sn=Math.sin(x);let C=c,S=sn,re=x,im=d;
  for(let i=0;i<label.coefficients.length;i++){
   const j=i+1,a=3*label.coefficients[i];
   re+=a*S*Math.cosh(j*d);im+=a*C*Math.sinh(j*d);const next=C*c-S*sn;S=C*sn+S*c;C=next;
  }return [re,im];
 }
 return strips.map(strip=>{let worst=0,where=0,mean=0;for(let i=0;i<angles;i++){
  const y=TAU*(i+.375)/angles,[p,q]=odd(y,strip),[r,s]=odd(-y,-strip);
  const real=(p+r)/2-PI*label.target,imag=(q+s)/2,err=Math.hypot(real,imag);
  mean+=real/angles;if(err>worst){worst=err;where=y;}}
  return {stripY:strip,materialSamples:angles,maxEvenDefect:worst,where,mean};});
}

export function transportBasis(){return {cardinal,turnPair};}
