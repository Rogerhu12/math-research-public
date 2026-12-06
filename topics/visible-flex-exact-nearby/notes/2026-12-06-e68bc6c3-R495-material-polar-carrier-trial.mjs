import {genuineEllipticCollar,meshPointSource} from './2026-12-06-e68bc6c3-R487-physical-elliptic-collar-impedance.mjs';
import {cubicPolarPort} from './2026-12-06-e68bc6c3-R498-cubic-full-polar-column.mjs';

/* The material map and the trial are explicit splines through finite data.
 * They are not assumed to be an exact characteristic map or a polar solution. */
function derivativeWeights(m,x){
 const w1=[],w2=[];
 for(let i=0;i<m;i++){
  let p=[1];for(let j=0;j<m;j++)if(j!==i){
   const a=(x-j)/(i-j),b=1/(i-j),q=Array(p.length+1).fill(0);
   for(let n=0;n<p.length;n++){q[n]+=a*p[n];q[n+1]+=b*p[n];}p=q;
  }w1.push(p[1]);w2.push(2*p[2]);
 }
 return [w1,w2];
}
const stencil=Array.from({length:11},(_,i)=>derivativeWeights(11,i));
function differentiate(rows,h){
 return rows.map((row,i)=>{
  const start=Math.min(Math.max(i-5,0),rows.length-11),q=stencil[i-start];
  return q.map((w,d)=>Float64Array.from(row,(_,j)=>{let s=0;for(let z=0;z<11;z++)s+=w[z]*(rows[start+z][j]-row[j]);return s/h**(d+1);}));
 });
}
export function quintic(a,A,B,c,C,D,h,t){
 const b=h*A,d=h*h*B/2,E=c-a-b-d,F=h*C-b-2*d,G=h*h*D-2*d,
   k=10*E-4*F+G/2,l=-15*E+7*F-G,m=6*E-3*F+G/2;
 return [a+t*(b+t*(d+t*(k+t*(l+t*m)))),(b+t*(2*d+t*(3*k+t*(4*l+5*m*t))))/h,(2*d+t*(6*k+t*(12*l+20*m*t)))/(h*h)];
}
function tracesAt(rows,d1,d2,i,h,t){return Array.from(rows[i],(a,j)=>quintic(a,d1[i][j],d2[i][j],rows[i+1][j],d1[i+1][j],d2[i+1][j],h,t));}
export function carrierWindow(t,L){
 const q=t/L;if(q<=.75)return [1,0,0];if(q>=1)return [0,0,0];
 const x=4*q-3,d=4/L;return [1-10*x**3+15*x**4-6*x**5,d*(-30*x*x+60*x**3-30*x**4),d*d*(-60*x+180*x*x-120*x**3)];
}
function sineDot(x,s){
 const out=new Float64Array(x.length);for(let j=1;j<s.length;j++){let a=0;for(let k=0;k<x.length;k++)a+=x[k]*s[j][k];out[j]=2*a/x.length;}return out.slice(0,s.length);
}

// DFT differentiation of the sampled demodulated envelope. This computes
// the derivatives of its trigonometric interpolant. A continuous use of
// the bound also requires the interpolation and radial errors.
export function carrierDft(re,im,inverse){
 const n=re.length,sign=inverse?1:-1;
 if(n<4||(n&(n-1)))throw Error('the angular sample count must be a power of two');
 for(let i=1,j=0;i<n;i++){
  let bit=n/2;
  for(;j>=bit;bit/=2)j-=bit;
  j+=bit;
  if(i<j){[re[i],re[j]]=[re[j],re[i]];[im[i],im[j]]=[im[j],im[i]];}
 }
 for(let step=2;step<=n;step*=2){
  const half=step/2;
  for(let k=0;k<half;k++){
   const angle=sign*2*Math.PI*k/step,c=Math.cos(angle),s=Math.sin(angle);
   for(let a=k;a<n;a+=step){
    const b=a+half,tr=c*re[b]-s*im[b],ti=s*re[b]+c*im[b];
    re[b]=re[a]-tr;im[b]=im[a]-ti;re[a]+=tr;im[a]+=ti;
   }
  }
 }
 if(inverse)for(let i=0;i<n;i++){re[i]/=n;im[i]/=n;}
}
function evaluateAngularFlux(samples,omega){
 const n=samples.length,ar=Float64Array.from(samples,v=>v[0]*v[2]),ai=Float64Array.from(samples,v=>v[1]*v[2]),r=ar.slice(),s=ai.slice();
 carrierDft(r,s,false);
 const a=new Float64Array(n),b=a.slice(),c=a.slice(),d=a.slice();
 for(let k=0;k<n;k++){
  const m=3*(k<n/2?k:k-n);a[k]=-m*s[k];b[k]=m*r[k];c[k]=-m*m*r[k];d[k]=-m*m*s[k];
 }
 carrierDft(a,b,true);carrierDft(c,d,true);
 let flux=0,radial=0;
 for(let k=0;k<n;k++){
  const pr=ai[k]/omega+a[k]/(omega*omega),pi=-ar[k]/omega+b[k]/(omega*omega),[, ,J,D,invE]=samples[k];
  flux+=J*invE*(pr*pr+pi*pi);
  radial+=(c[k]*c[k]+d[k]*d[k])/(omega**4*J*D);
 }
 return {flux:Math.sqrt(flux/n),radial:Math.sqrt(radial/n)};
}

export function materialPolarStrongTrial(runtime,trial,root,side,label,options={}){
 const n=options.harmonic??1120,width=options.width??16,cells=options.cells??384,L=options.length??.04,angles=options.angles??512,mapModes=options.mapModes??70,sampleAngles=options.sampleAngles??128,h=L/cells,sg=side?1:-1,
  ph=Float64Array.from({length:angles},(_,i)=>2*Math.PI*i/(3*angles)),sin=Array.from({length:mapModes+1},(_,j)=>ph.map(x=>Math.sin(3*j*x))),cos=Array.from({length:mapModes+1},(_,j)=>ph.map(x=>Math.cos(3*j*x))),X=[],Xt=[];let norm=null;
 const collar=genuineEllipticCollar(runtime,trial,root,side,label,{angles,cells,length:L,band:2*width+5,radialPower:1,faceSymbols:true,onMapFace(i,t,y,x,J,at,Ls){
   X.push(sineDot(x.map((v,k)=>v-y[k]),sin));Xt.push(sineDot(x.map(v=>sg*at(v).speed),sin));
   if(i===0)norm=Float64Array.from(cos,(cs,j)=>{let s=0;for(let k=0;k<angles;k++)s+=Math.exp(-Ls[k])*cs[k];return s*(j?2:1)/angles;});
 }});
 const Xtt=differentiate(Xt,h).map(v=>v[0]);let U;
 cubicPolarPort(collar,n,width,{columns:[width],cubicFaces:options.cubicFaces??false,trialOnly:true,onColumn(col){U=col.elements.map(e=>e.pol[0]);const last=col.elements.at(-1).pol;U.push(Float64Array.from(last[0],(_,j)=>last.reduce((s,a)=>s+a[j],0)));}});
 const Ud=differentiate(U,h),Ut=Ud.map(s=>s[0]),Utt=Ud.map(s=>s[1]),points=Array.from({length:sampleAngles},(_,i)=>{
  const phi=(i+.173)*2*Math.PI/(3*sampleAngles),cs=Float64Array.from({length:mapModes+1},(_,m)=>Math.cos(3*m*phi)),ss=Float64Array.from({length:mapModes+1},(_,m)=>Math.sin(3*m*phi));
  let g=0,gp=0,gpp=0;for(let m=0;m<norm.length;m++){g+=norm[m]*cs[m];gp-=3*m*norm[m]*ss[m];gpp-=9*m*m*norm[m]*cs[m];}
  return {phi,cs,ss,g,gp,gpp};
 }),report={side,harmonic:n,width,cells,length:L,mapModes,sampleAngles,peak:0,peakAt:null,innerPeak:0,outerPeak:0,minJ:Infinity,peakDriftMismatch:0,farWindowPeak:0};

 const costCore=side?[.000151820,.000327339,.000725634,.00167148,.00294087]:
 [.000151122,.000324348,.000712564,.00161317,.00277964];
 const costPrimitive=side?[1.69697,1.59785,1.53419,1.44607,1.36583]:
 [2.14898,2.13321,2.11743,2.10088,.99259];
 const splits=[.001,.002,.004,.008,.0125].map((delta,i)=>({delta,root:0,primitive:0,remainder:0,total:0,
    coreFactor:costCore[i],primitiveFactor:costPrimitive[i]}));

 if(mapModes<width)throw Error('envelope angular table too short');
 if(options.representationOnly)return {X,Xt,Xtt,U,Ut,Utt,norm,side,cells,angles,L,width,n,root,h,mapModes};
 const sample=options.fractions??[.1,.5,.9];
 for(let i=0;i<cells;i++)for(const tau of sample){
  const t=h*(i+tau),wm=carrierWindow(t,L),map=tracesAt(X,Xt,Xtt,i,h,tau),col=tracesAt(U,Ut,Utt,i,h,tau);
  for(const u of col){const [a,b,c]=u;u[0]=wm[0]*a;u[1]=wm[0]*b+wm[1]*a;u[2]=wm[0]*c+2*wm[1]*b+wm[2]*a;}
  const actual=meshPointSource(runtime,trial,root+sg*t,true);let ssq=0;const spatial=[];
  for(const pt of points){
   const {phi,cs,ss,g,gp,gpp}=pt;let x=phi,J=1,xpp=0,xt=0,xtp=0,xtt=0;
   for(let m=1;m<map.length;m++){const [v,dt,dd]=map[m],j=3*m;x+=v*ss[m];J+=j*v*cs[m];xpp-=j*j*v*ss[m];xt+=dt*ss[m];xtp+=j*dt*cs[m];xtt+=dd*ss[m];}
   const b=actual(x),speed=(sg*b.speed-xt)/J,k2=speed*speed+b.k*b.W/(b.w2*b.C*b.C*J*J),m1=-(xtt+2*speed*xtp+k2*xpp)/J,
    W3=b.W**1.5,at=-b.C/W3,ct=-b.u*(b.X-b.C)*sg/W3-b.V*b.p*sg,
    cx=at*m1+(b.u*(b.X-b.C)*sg*xt-2*b.u*b.Y)/(J*W3)+b.V*(b.p*sg*xt-b.va)/J+b.phiA/J,c0=b.w2*b.V;
   let re=0,im=0;
   for(let u=0;u<col.length;u++){const k=u-width,ang=3*(n+k),fc=cs[Math.abs(k)],fs=k<0?-ss[-k]:ss[k],[v,dt,dd]=col[u],
    Ar=at*(g*dd+2*speed*gp*dt+k2*(gpp-ang*ang*g)*v)+ct*g*dt+cx*gp*v+c0*g*v,
    Ai=at*(2*speed*ang*g*dt+2*k2*ang*gp*v)+cx*ang*g*v;re+=Ar*fc-Ai*fs;im+=Ar*fs+Ai*fc;}
   spatial.push([re,im,J,b.D,b.w2*(-b.C)*Math.sqrt(b.W)]);ssq+=J*(re*re+im*im)/b.D/sampleAngles;report.minJ=Math.min(report.minJ,J);report.peakDriftMismatch=Math.max(report.peakDriftMismatch,Math.abs(speed));
  }
  const v=Math.sqrt(ssq),pair=evaluateAngularFlux(spatial,3*n);
  for(const s of splits){if(t<s.delta){s.root=Math.max(s.root,v);}else{s.primitive=Math.max(s.primitive,pair.flux);s.remainder=Math.max(s.remainder,pair.radial);}}
  if(v>report.peak){report.peak=v;report.peakAt=t;}if(t<.008)report.innerPeak=Math.max(report.innerPeak,v);else report.outerPeak=Math.max(report.outerPeak,v);
  if(t>.75*L)report.farWindowPeak=Math.max(report.farWindowPeak,v);
 }
 if(L===.04 && options.physicalPrices===true){
  for(const s of splits)s.total=s.coreFactor*s.root+s.primitiveFactor*s.primitive+(side?.015098:.013408)*s.remainder;
  report.angularDerivatives='trigonometric interpolation of the complete sampled factored residual';report.angularFlux=splits;report.bestAngularPrice=Math.min(...splits.map(s=>s.total));
 }
 if(!(report.minJ>.1&&Number.isFinite(report.peak)))throw Error('material trial breakdown '+JSON.stringify(report));return report;
}
