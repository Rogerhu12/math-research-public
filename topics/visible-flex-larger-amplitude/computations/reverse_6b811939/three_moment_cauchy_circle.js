'use strict';

// Unscaled delta-q material derivatives; conformal meridian time from the waist.
// This is a numerical Cauchy probe through the first K=0, not a positive cap solve.
const {createMeridian,softChanges,defaultChanges,tauCut} = require('./three_moment_polar_metric.js');
function fourierPair(re,im){
  const n=re.length, nr=new Float64Array(re),ni=new Float64Array(im);
  for(let i=1,j=0;i<n;i++) {
    let bit=n>>1;for(;j&bit;bit>>=1)j^=bit;j^=bit;
    if(i<j){let tmp=nr[i];nr[i]=nr[j];nr[j]=tmp;tmp=ni[i];ni[i]=ni[j];ni[j]=tmp;}
  }
  for(let len=2;len<=n;len*=2){const c=Math.cos(2*Math.PI/len),si=-Math.sin(2*Math.PI/len),h=len/2;
    for(let i=0;i<n;i+=len){let cr=1,sr=0;for(let j=0;j<h;j++){
      let b=i+j+h,a=i+j, v=nr[b]*cr-ni[b]*sr,z=nr[b]*sr+ni[b]*cr;
      nr[b]=nr[a]-v;ni[b]=ni[a]-z;nr[a]+=v;ni[a]+=z;
      v=cr*c-sr*si;sr=sr*c+cr*si;cr=v;
    }}
  }
  return [nr,ni];
}
function spectrum(a) {
  const n=a.length, [re,im]=fourierPair(a,new Float64Array(n));
  let tailMax=0,tailL1=0,sq=0,linf=0;
  for(let k=0;k<n;k++){const omega=k<=n/2?k:k-n,m=Math.hypot(re[k],im[k])/n;
    if(Math.abs(omega)>=.4*n) {tailL1+=m;tailMax=Math.max(tailMax,m);}
    sq+=m*m*omega*omega;let t=re[k];re[k]=im[k]*(k===n/2?0:-omega)/n;im[k]=t*(k===n/2?0:-omega)/n;
  }
  const grad=fourierPair(re,im)[0];for(const v of grad)linf=Math.max(linf,Math.abs(v));
  return {tailMax,tailL1,slopeRms:Math.sqrt(sq),slopeMax:linf,grad};
}
function waist(Q,control=0) {
  const B=5.5, R=.88, scale=R/(1+B/4), d=.09, cut=3*Math.PI/8;
  const density=typeof control==='function'?control:phi=>{
    const u=(phi-cut)/d;
    const v=u<=-1?0:u>=1?1:1/(1+Math.exp(-2*u/(1-u*u)));
    const H=Math.PI/3,t=phi/H,w=1-t*t;
    let e=0;
    if(control && t>=0 && t<1 && Math.exp(-t*t/w)>0) {
      const gp=-2*t/(H*w*w), gpp=-(2/w**2+8*t*t/w**3)/H**2,
        gppp=-(24*t/w**3+48*t**3/w**4)/H**3;
      const a=3*phi,b=9*phi,sv=(3*Math.sin(a)-Math.sin(b))/4,
         sd=(9*Math.cos(a)-9*Math.cos(b))/4,
         sdd=(-27*Math.sin(a)+81*Math.sin(b))/4,
         sddd=(-81*Math.cos(a)+729*Math.cos(b))/4;
      e=control*Math.exp(-t*t/w)*(sddd+sd+(3*sdd+sv)*gp
        +3*sd*(gp*gp+gpp)+sv*(gp**3+3*gp*gpp+gppp));
    }
    return scale*(1+B*v+e);
  };
  const n=32768, h=Math.PI/(2*n);
  const q=new Float64Array(n+1),xs=new Float64Array(n+1),ys=new Float64Array(n+1);
  function integral(a,b) {
    const z=(a+b)/2, a0=density(a),m0=4*density(z),b0=density(b),w=(b-a)/6;
    return [w*(a0+m0+b0)/R,w*(a0*Math.sin(a)+m0*Math.sin(z)+b0*Math.sin(b)),
      w*(a0*Math.cos(a)+m0*Math.cos(z)+b0*Math.cos(b))];
  }
  const arrays=[q,xs,ys],carry=[0,0,0];
  for(let i=0;i<n;i++) {
    const v=integral(i*h,(i+1)*h);
    for(let k=0;k<3;k++){const arr=arrays[k],z=v[k]-carry[k],a=arr[i]+z;
      carry[k]=(a-arr[i])-z;arr[i+1]=a;}
  }
  const first=[];let ix=0;
  for(let j=0;j<=Q/4;j++) {
    if(j===Q/4){first.push([Math.PI/2,0,ys[n],density(Math.PI/2)]);continue;}
    const x=j*2*Math.PI/Q;
    while(ix+1<n && q[ix+1]<x)ix++;
    const a=ix*h;let phi=a+h*(x-q[ix])/(q[ix+1]-q[ix]);
    for(let k=0;k<2;k++) phi-=(q[ix]+integral(a,phi)[0]-x)*R/density(phi);
    const tail=integral(a,phi);
    first.push([phi,xs[n]-xs[ix]-tail[1],ys[ix]+tail[2],density(phi)]);
  }
  const z=new Float64Array(Q*14);
  for(let j=0;j<Q;j++) {
    const a=Math.floor(j/(Q/4)),b=j%(Q/4),i=(a%2)?Q/4-b:b;
    let [phi,X,Y,rho]=first[i];
    const cx=(a===0||a===3)?1:-1,cy=a<2?1:-1;
    const k=14*j;
    z[k]=1/rho; z[k+2]=cx*X; z[k+3]=cy*Y; z[k+7]=1;
    z[k+8]=-cy*Math.sin(phi); z[k+9]=cx*Math.cos(phi);
    z[k+11]=-cx*Math.cos(phi); z[k+12]=-cy*Math.sin(phi);
  }
  return z;
}
function run(Q=512,N=1536,fraction='cut',emitRim=0,wordName='soft',control=0) {
  if(Q%4 || Q<32 || !Number.isInteger(Q) || !Number.isInteger(N) || N<32)
    throw new Error('Use a multiple of four in angle and positive radial resolution.');
  const custom=wordName && typeof wordName==='object';
  if (!custom && !['soft','signed'].includes(wordName)) throw new Error('Use soft or signed.');
  const word=custom?wordName.changes:(wordName==='soft'?softChanges:defaultChanges); const model=createMeridian(word);let tr=model.summary(256).zeroK.tau;
  if(fraction==='cut') {
    if(!custom && wordName!=='soft')throw new Error('The fixed tau cut belongs to the soft word.');
    tr=custom?wordName.tauCut:tauCut;
  }
  else if(fraction<0){let left=tr,right=tr+.04; const target=-fraction;
    if(model.at(right).K<target)throw new Error('Positive rim is outside local bracket.');
    for(let i=0;i<55;i++){const a=(left+right)/2;if(model.at(a).K<target)left=a;else right=a;}
    tr=(left+right)/2;
  }else tr*=fraction;
  const last=[];
  if ((Q&(Q-1))!==0) throw new Error('Use a power of two for the independent FFT audit.');
  const P=Q/4+1, z=waist(Q,control).slice(0,P*14), half=new Float64Array(z.length);
  const k1=new Float64Array(z.length),k2=new Float64Array(z.length),
    k3=new Float64Array(z.length),k4=new Float64Array(z.length);
  const nn=new Float64Array(P),dq=2*Math.PI/Q,dt=tr/N, snapshots=[];
  const ix=new Int32Array(9*P), odd=new Int8Array(9*P);
  for(let j=0;j<P;j++)for(let k=-4;k<=4;k++){
    const a=j+k,n=9*j+k+4; ix[n]=a<0?-a:a>=P?2*P-2-a:a;odd[n]=(a<0||a>=P)?-1:1;
  }
  function slope(y,j,col,stride,anti) {
    let n=9*j,S=anti?odd:null;
    let a0=y[col+stride*ix[n]],a1=y[col+stride*ix[n+1]],a2=y[col+stride*ix[n+2]],a3=y[col+stride*ix[n+3]],
        a5=y[col+stride*ix[n+5]],a6=y[col+stride*ix[n+6]],a7=y[col+stride*ix[n+7]],a8=y[col+stride*ix[n+8]];
    if(anti){a0*=S[n];a1*=S[n+1];a2*=S[n+2];a3*=S[n+3];a5*=S[n+5];a6*=S[n+6];a7*=S[n+7];a8*=S[n+8];}
    return (.8*(a5-a3)-.2*(a6-a2)+(4/105)*(a7-a1)-(a8-a0)/280)/dq;
  }
  function expand(y){
   const out=new Float64Array(Q*14);
   for(let j=0;j<Q;j++){const a=Math.floor(j/(P-1)),b=j%(P-1), i=14*((a%2)?P-1-b:b),h=14*j;
    const sx=(a===0||a===3)?1:-1,sy=a<2?1:-1,sg=a%2?-1:1;
    out[h]=y[i];out[h+1]=sg*y[i+1];
    for(let col=2;col<14;col++){const dim=(col-2)%3;
      out[h+col]=y[i+col]*(dim===0?sx:dim===1?sy:1)*(col>=8&&col<11?sg:1);}
   }
   return out;
  }
  function fullD(y,j,col) {
    const at=k=>y[((j+k+Q)%Q)*14+col];
    return (.8*(at(1)-at(-1))-.2*(at(2)-at(-2))+(4/105)*(at(3)-at(-3))-(at(4)-at(-4))/280)/dq;
  }
  function fullDD(y,j,col) {
    const at=k=>y[((j+k+Q)%Q)*14+col],y0=at(0);
    return ((8/5)*((at(-1)-y0)+(at(1)-y0))-(1/5)*((at(-2)-y0)+(at(2)-y0))+
      (8/315)*((at(-3)-y0)+(at(3)-y0))-(1/560)*((at(-4)-y0)+(at(4)-y0)))/(dq*dq);
  }
  function rhs(y,f,out) {
    const {p,r,K}=f;
    for(let j=0;j<P;j++){
      const k=14*j;nn[j]=(K+y[k+1]**2)/y[k];
    }
    for(let j=0;j<P;j++){
      const i=14*j;
      const ma=slope(y,j,1,14,true), na=slope(nn,j,0,1,false);
      const m=y[i+1],ell=y[i],n=nn[j];
      out[i]=ma+p*(n-ell); out[i+1]=na-2*p*m;
      for(let k=0;k<3;k++) {
        out[i+2+k]=r*y[i+5+k];
        out[i+5+k]=r*n*y[i+11+k];
        out[i+8+k]=r*m*y[i+11+k];
        out[i+11+k]=-r*(n*y[i+5+k]+m*y[i+8+k]);
      }
    }
  }
  function stats(t,small) {
    const y=expand(small);
    const f=model.at(t), M=Math.min(Q/2-1,128);
    let minl=Infinity,C=0,actualC=0,GG=0,minSup=Infinity,rr=0,rr2=0,worst={},Dstar=0;
    const co=new Float64Array(M+1),si=new Float64Array(M+1);
    for(let j=0;j<Q;j++){
      const i=14*j,ell=y[i],m=y[i+1],n=(f.K+m*m)/ell;
      minl=Math.min(minl,ell);C=Math.max(C,Math.abs((ell+n)/2)+Math.hypot((ell-n)/2,m));
      let Fq2=0,FqU=0,normU=0,supp=0,rad=0;
      const Fqv=[],Fqqv=[],Uqv=[],Uv=y.subarray(i+5,i+8);
      for(let k=0;k<3;k++) {
        const Fq=fullD(y,j,2+k);
        Dstar=Math.max(Dstar,Math.abs(Fq/f.r-y[i+8+k])); Fqv.push(Fq);Fqqv.push(fullDD(y,j,2+k));Uqv.push(fullD(y,j,5+k));
        Fq2+=Fq*Fq;FqU+=Fq*y[i+5+k];normU+=y[i+5+k]**2;
        supp-=y[i+2+k]*y[i+11+k];rad+=y[i+2+k]**2;
      }
      const v=[Math.abs(Fq2/f.r**2-1),Math.abs(FqU/f.r),Math.abs(normU-1)];if(Math.max(...v)>GG){GG=Math.max(...v);worst={q:j*dq,v};}
      const cross=[Uv[1]*Fqv[2]-Uv[2]*Fqv[1],Uv[2]*Fqv[0]-Uv[0]*Fqv[2],Uv[0]*Fqv[1]-Uv[1]*Fqv[0]];
      const area=Math.hypot(...cross),normal=cross.map(w=>w/area);
      const e=n*(y[i+11]*normal[0]+y[i+12]*normal[1]+y[i+13]*normal[2]),
        fD=Uqv.reduce((a,w,k)=>a+w*normal[k],0), gD=Fqqv.reduce((a,w,k)=>a+w*normal[k],0);
      const H=(e*Fq2+gD*normU-2*FqU*fD)/(2*area**2), K=(e*gD-fD*fD)/(area*area);
      actualC=Math.max(actualC,Math.abs(H)+Math.sqrt(Math.max(0,H*H-K)));
      minSup=Math.min(minSup,supp);rr=Math.max(rr,Math.sqrt(rad));
      const q=j*dq;
      for(let k=2;k<=M;k+=2){co[k]+=2*ell*Math.cos(k*q)/Q;si[k]+=2*m*Math.sin(k*q)/Q;}
      rr2+=ell/Q;
    }
    let Bnorm=0,omega=Math.PI*(f.p*f.p+(f.r*rr2)**2),wk2=0;
    for(let k=2;k<=M;k+=2){
      const ww=f.r*(-k*co[k]-f.p*si[k]),den=k*k-1+f.E;
      Bnorm+=Math.PI*(ww/den)**2;
      omega+=Math.PI/2*(f.r*f.r*co[k]**2+ww*ww/(1-k*k));
      if(k===2)wk2=ww;
    }
    return {tau:t,s:f.s,r:f.r,p:f.p,E:f.E,K:f.K,minl,C,actualC,worldG:GG,frameMismatch:Dstar,worst,
      centerSupport:minSup,twoR:2*rr,Omega:omega,Bnorm,wk2,
      axis0:Array.from(y.slice(2,5)),axis90:Array.from(y.slice(14*(Q/4)+2,14*(Q/4)+5)),
      lEven:Array.from(co).filter((_,i)=>i>0&&i<=12&&i%2===0),
      mEven:Array.from(si).filter((_,i)=>i>0&&i<=12&&i%2===0)};
  }
  snapshots.push(stats(0,z));
  for(let i=0;i<N;i++){
    if(i>=N-4) last.push(new Float64Array(z));
    const t=i*dt, fm=model.at(t+dt/2);
    rhs(z,model.at(t),k1);
    for(let h=0;h<z.length;h++)half[h]=z[h]+dt*k1[h]/2;
    rhs(half,fm,k2);
    for(let h=0;h<z.length;h++)half[h]=z[h]+dt*k2[h]/2;
    rhs(half,fm,k3);
    for(let h=0;h<z.length;h++)half[h]=z[h]+dt*k3[h];
    rhs(half,model.at(t+dt),k4);
    for(let h=0;h<z.length;h++)z[h]+=dt*(k1[h]+2*k2[h]+2*k3[h]+k4[h])/6;
    if(!Number.isFinite(z[0]))throw new Error('Cauchy chart lost at tau='+t);
    if((i+1)%(N/8)===0||i===N-1)snapshots.push(stats(t+dt,z));
  }
  last.push(z);
  const result={Q,N,throughTau:tr,snapshots};
  {
    const y=expand(z),f=model.at(tr),le=new Float64Array(Q),mx=new Float64Array(Q),
      ne=new Float64Array(Q);
    for(let j=0;j<Q;j++){le[j]=y[14*j];mx[j]=y[14*j+1];ne[j]=(f.K+mx[j]**2)/le[j];}
    const L=spectrum(le),M=spectrum(mx),Nn=spectrum(ne);let a=0,b=0,qa=0,qb=0;
    for(let j=0;j<P;j++){let ls=0,ms=0;
      for(let h=0;h<5;h++){const coef=[3,-16,36,-48,25][h];
        ls+=coef*last[h][14*j];ms+=coef*last[h][14*j+1];}
      const cl=Math.abs(ls/(12*dt)-M.grad[j]-f.p*(ne[j]-le[j])),
        cm=Math.abs(ms/(12*dt)-Nn.grad[j]+2*f.p*mx[j]);
      if(cl>a){a=cl;qa=j*dq;}if(cm>b){b=cm;qb=j*dq;}
    }
    delete L.grad;delete M.grad;delete Nn.grad;
    result.independent={tailStartMode:Math.ceil(.4*Q),l:L,m:M,n:Nn,
       conformalCodazzi1:a,conformalCodazzi2:b,worstQ:[qa,qb]};
  }
  if(emitRim){const y=expand(z),f=model.at(tr);result.rim={r:f.r,p:f.p,K:f.K,
    columns:['q','l_angular','m_waist_to_pole','n_meridional','Xx','Xy','Xz','Ux','Uy','Uz','Tx','Ty','Tz','Nx','Ny','Nz'],
    rows:Array.from({length:Q},(_,j)=>{let i=14*j;return [j*dq,y[i],y[i+1],(f.K+y[i+1]**2)/y[i],...y.slice(i+2,i+14)];})};}
  return result;
}
module.exports={run,waist};
if(require.main===module) {
  const [q='512',n='1536',cut='cut',rim='0',word='soft',amp='0']=process.argv.slice(2);
    console.log(JSON.stringify(run(Number(q),Number(n),cut==='cut'?cut:Number(cut),Number(rim),word,Number(amp))));
}
