import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
function checked(file,expected){const buf=readFileSync(file);let h=createHash('sha256').update(buf).digest('hex');if(expected&&expected!==h)throw new Error('input SHA '+h);return JSON.parse(buf)}
function fft(re,im,inv=false) {
 const n=re.length;
 for(let i=1,j=0;i<n;i++){let k=n>>1;for(;j&k;k>>=1)j^=k;j^=k;if(i<j){[re[i],re[j]]=[re[j],re[i]];[im[i],im[j]]=[im[j],im[i]]}}
 for(let len=2;len<=n;len*=2){
  const t=(inv?2:-2)*Math.PI/len,wr=Math.cos(t),wi=Math.sin(t);
  for(let i=0;i<n;i+=len){let ar=1,ai=0;for(let j=0;j<len/2;j++){
   let k=i+j,h=k+len/2,x=re[h]*ar-im[h]*ai,y=re[h]*ai+im[h]*ar;
   re[h]=re[k]-x;im[h]=im[k]-y;re[k]+=x;im[k]+=y;
   [ar,ai]=[ar*wr-ai*wi,ar*wi+ai*wr];
  }}
 }
}
function readHex(s){let [p,e]=s.split('p'),sign=p.startsWith('-')?-1:1;p=p.replace(/^[+-]?0x/,'');const [a,b='']=p.split('.');return sign*Number(BigInt('0x'+a+b))*2**(Number(e)-4*b.length)}
function floatHex(x){if(!Number.isFinite(x))throw new Error('finite coefficient required');if(x===0)return '0x0.0p+0';let buf=new ArrayBuffer(8),v=new DataView(buf);v.setFloat64(0,x,false);let u=v.getBigUint64(0,false),e=Number((u>>52n)&2047n),m=u&((1n<<52n)-1n);return ((u>>63n)?'-':'')+'0x'+(e?'1':'0')+'.'+m.toString(16).padStart(13,'0')+'p'+(e>=1023?'+':'')+(e?e-1023:-1022);}
function makeMetric(ann,hex) {
 const R=ann.R,W=ann.W,a=ann.coefficients_hex.map(hex);
 const windows=[[50,250],[100,280],[100,280],[18,100],[150,285],[200,285],[30,160],[65,220],[45,120],[120,200],[200,250],[30,70],[240,285]];
 return r=>{const u=r/R,g=u*u,w0=15/8*W*u*(1-2*g/3+g*g/5),wp0=15*W/(8*R)*(1-g)**2;let w=w0,wp=wp0;
  for(let j=0;j<13;j++){const l=windows[j][0]/1000,h=windows[j][1]/1000;if(!(l<r&&r<h))continue;const x=(r-l)/(h-l),p=x*(1-x),bb=64*p**3,bd=192*p*p*(1-2*x)/(h-l);if(j===1){w-=a[j]*w0*bb;wp-=a[j]*(wp0*bb+w0*bd)}else{w+=a[j]*bb;wp+=a[j]*bd}}
  const E=1+w*w;return [w,wp,E,r*w*wp/E];
 };
}
function incoming(raw,hex,N,s) {
 const vecs=[raw.x_odd_cos_hex,raw.y_odd_sin_hex,[raw.z_mean_hex,...raw.z_even_cos_hex]].map(v=>v.map(hex));
 const R=hex(raw.R_hex),W=hex(raw.W_hex),E=1+W*W;
 function derivatives(order,shift){
  return vecs.map((v,j)=>{let re=new Float64Array(N),im=new Float64Array(N);
   for(let i=0;i<v.length;i++){let k=j===2?2*i:2*i+1;if(k===0){if(!order)re[0]=v[i];continue}
    for(let sg of [-1,1]){let kk=k*sg,ix=(kk+N)%N,ar=j===1?0:v[i]/2,ai=j===1?-sg*v[i]/2:0;
     for(let l=0;l<order;l++)[ar,ai]=[-kk*ai,kk*ar];let e=Math.exp(shift*kk);re[ix]+=ar*e;im[ix]+=ai*e}
   }fft(re,im,true);return [re,im]});
 }
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],con=(a,b)=>[a[0]*b,a[1]*b],div=(a,b)=>{let q=b[0]*b[0]+b[1]*b[1];return[(a[0]*b[0]+a[1]*b[1])/q,(a[1]*b[0]-a[0]*b[1])/q]},sq=a=>{let re=Math.sqrt((Math.hypot(...a)+a[0])/2);return[re,a[1]/(2*re)]};
 const dot=(a,b)=>a.reduce((s,v,i)=>add(s,mul(v,b[i])),[0,0]),cross=(a,b)=>[0,1,2].map(i=>sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3]))),at=(v,i)=>v.map(c=>[c[0][i],c[1][i]]);
 let realD=derivatives(1,0),speed0=new Float64Array(N);for(let j=0;j<N;j++)speed0[j]=Math.hypot(...realD.map(o=>o[0][j]));
 const mu=speed0.reduce((a,b)=>a+b,0)/N;
 let dg=derivatives(1,s),dd=derivatives(2,s),ddd=derivatives(3,s),Z=new Float64Array(N),Zi=new Float64Array(N),V=new Float64Array(N),Vi=new Float64Array(N);
 let speedRR=new Float64Array(N),speedII=new Float64Array(N);
 for(let j=0;j<N;j++){const w=at(dg,j);const z=div([mu,0],sq(dot(w,w)));speedRR[j]=z[0];speedII[j]=z[1]}
 fft(speedRR,speedII);
 let trueC0=Array.from({length:N/4},(_,n)=>speedRR[2*n]*Math.exp(-2*n*s)/N);
 let pos=derivatives(0,0),d2real=derivatives(2,0),frame=new Float64Array(4*N),center=vecs[2][0];
 for(let j=0;j<N;j++){
  let D=at(dg,j),B=at(dd,j),T=at(ddd,j),P=dot(D,D),hc=cross(D,B),H=dot(hc,hc),J=dot(hc,T),pp=mul(P,sq(P)),p1=con(dot(D,B),2),h1=con(dot(hc,cross(D,T)),2),A=sub(con(mul(p1,H),3),mul(P,h1)),delta=sub(con(H,E*mu*mu),mul(pp,pp)),de=sq(delta);
  let bv=con(div(pp,de),Math.sqrt(E)/16),vv=con(mul(div(pp,H),sub(div(J,de),div(A,con(delta,2)))),E*mu);[Z[j],Zi[j]]=bv;[V[j],Vi[j]]=vv;
  let u=at(realD,j),w=at(d2real,j),h=cross(u,w),hn=Math.sqrt(dot(h,h)[0]),sp=speed0[j],TT=u.map(t=>t[0]/sp),BB=h.map(t=>t[0]/hn),NN=[BB[1]*TT[2]-BB[2]*TT[1],BB[2]*TT[0]-BB[0]*TT[2],BB[0]*TT[1]-BB[1]*TT[0]],kap=hn/sp**3,a=-1/(mu*kap),bf=-Math.sqrt(E-a*a);
  frame[4*j]=(a*NN[2]+bf*BB[2])/Math.sqrt(E);frame[4*j+1]=TT[2];frame[4*j+2]=(bf*NN[2]-a*BB[2])/Math.sqrt(E);frame[4*j+3]=center+(pos[2][0][j]-center)*R/mu;
 }
 fft(Z,Zi);fft(V,Vi);
 // Integrate the true arclength parameter by FFT on the raw real circle.
 const m=new Float64Array(N),f=speed0.slice();fft(f,m);f[0]=m[0]=0;
 for(let j=1;j<N;j++){let k=j<=N/2?j:j-N;[f[j],m[j]]=[m[j]/(N*mu*k),-f[j]/(N*mu*k)]}fft(f,m,true);
 const theta=Array.from(f,(v,j)=>2*Math.PI*j/N+v-f[0]);return {mu,trueC0,yr:Z,yi:Zi,vr:V,vi:Vi,frame,theta};
}
function outerTrace(raw,cert,ann,hex,opts){
 const {m,N,inner,step}=opts,R=ann.R,rate=(.063-.006)/(R-.243),shift=r=>.063+rate*(r-R),H=m+1,
       recv=incoming(raw,hex,N,shift(R)),metric=makeMetric(ann,hex),cw=opts.rebuildSpeed?recv.trueC0:cert.signed_nonnegative_numerators.map(v=>Number(BigInt(v))/Number(BigInt(cert.coefficient_denominator)));
 let state=new Float64Array(2*H+4*N);for(let j=0;j<H;j++){state[j]=recv.yr[2*j]/N;state[H+j]=recv.vi[2*j]/N}state.set(recv.frame,2*H);
 function angular(r,y){
  let s=shift(r),M=Array.from({length:14},()=>new Float64Array(N));
  const [br,bi,vr,vi,dbr,dbi,dvr,dvi,cr,ci,b0r,b0i,v0r,v0i]=M;
  cr[0]=cw[0];
  for(let j=1;j<cw.length&&2*j<N/2;j++){const k=2*j,ep=Math.exp(s*k);cr[k]=cw[j]*ep;cr[N-k]=cw[j]/ep}
  br[0]=b0r[0]=y[0];
  for(let j=1;j<H;j++){let k=2*j,mag=Math.exp(-k*s),qb=y[j],qv=y[H+j];br[k]=qb;vi[k]=qv;br[N-k]=qb*mag**2;vi[N-k]=-qv*mag**2;
    dbi[k]=k*br[k];dbi[N-k]=-k*br[N-k];dvr[k]=-k*vi[k];dvr[N-k]=k*vi[N-k];
    b0r[k]=b0r[N-k]=qb*mag;v0i[k]=qv*mag;v0i[N-k]=-qv*mag;
  }for(let j=0;j<14;j+=2)fft(M[j],M[j+1],true);
  return M;
 }
 function rhs(r,y){
  const [br,bi,vr,vi,dbr,dbi,dvr,dvi,cr,ci,b0,skip,v0]=angular(r,y);const [w,wp,E,q]=metric(r),wq=256*q,ee=Math.sqrt(E),o=new Float64Array(y.length);
  for(let j=0;j<N;j++){
   let b=br[j],B=bi[j],v=vr[j],V=vi[j],d=dbr[j],D=dbi[j],f=dvr[j],F=dvi[j],c=cr[j],C=ci[j];
   let ell=(v*v-V*V+wq*(b*b-B*B))/E,ellI=2*(v*V+wq*b*B)/E;
   let first=v*d-V*D-b*f+B*F,firstI=v*D+V*d-b*F-B*f,
       second=v*f-V*F+wq*(b*d-B*D),secondI=v*F+V*f+wq*(b*D+B*d);
   br[j]=(c*first-C*firstI-b*ell+B*ellI)/r;
   bi[j]=(c*firstI+C*first-b*ellI-B*ell)/r;
   vr[j]=(c*second-C*secondI+(q-1)*v-v*ell+V*ellI)/r;
   vi[j]=(c*secondI+C*second+(q-1)*V-v*ellI-V*ell)/r;
   let n=-1/(16*b0[j]),mm=n*v0[j],l=(mm*mm+q)/n,g=l/(r*ee),h=mm/r,k=2*H+4*j;
   o[k]=g*y[k+2];o[k+1]=h*y[k+2];o[k+2]=-g*y[k]-h*y[k+1];o[k+3]=ee*y[k];
  }
  fft(br,bi);fft(vr,vi);
  for(let j=0;j<H;j++){o[j]=br[2*j]/N+2*j*rate*y[j];o[H+j]=(j===0?0:vi[2*j]/N+2*j*rate*y[H+j])}
  return o;
 }
 let r=R,knots=[.285,.28,.27,.266,.265,.26,.255,inner].filter(a=>a>=inner&&a<R);
 let ax=(y,h,k)=>{let a=new Float64Array(y.length);for(let n=0;n<y.length;n++)a[n]=y[n]+h*k[n];return a};
 for(let lo of knots){const it=Math.ceil((r-lo)/step),h=(lo-r)/it;
  for(let j=0;j<it;j++){let k1=rhs(r,state),k2=rhs(r+h/2,ax(state,h/2,k1)),k3=rhs(r+h/2,ax(state,h/2,k2)),k4=rhs(r+h,ax(state,h,k3));
   for(let k=0;k<state.length;k++)state[k]+=h*(k1[k]+2*k2[k]+2*k3[k]+k4[k])/6;r+=h}
  r=lo;
 }
 let Z=[],Zr=[],Nf=[],Tf=[],theta=recv.theta,met=metric(inner);
 for(let j=0;j<N;j++){const k=2*H+4*j;Z.push(state[k+3]);Zr.push(Math.sqrt(met[2])*state[k]);Nf.push(state[k+2]);Tf.push(state[k+1]);}
 return {mode:m,grid:N,r:inner,step,meanSpeed:recv.mu,z:Z,zr:Zr,theta,nuZ:Nf,Tz:Tf,physical_shape:Array.from(state.slice(0,2*H),(v,i)=>v*Math.exp(-2*(i%H)*shift(inner)))};
}
function radialMesh(baseCount,a,b){
 const cuts=[a,.03,.045,.05,.065,.07,.1,.12,.15,.16,.2,.22,.24,.25,b].filter((v,j,s)=>v>=a&&v<=b&&s.indexOf(v)===j).sort((x,y)=>x-y),r=[a];const len=b-a,loglen=Math.log(b/a),alpha=.26;
 for(let j=1;j<cuts.length;j++){let l=cuts[j-1],h=cuts[j],n=Math.ceil(baseCount*(alpha*Math.log(h/l)/loglen+(1-alpha)*(h-l)/len));
  for(let i=1;i<=n;i++)r.push(i===n?h:l+(h-l)*i/n)}
 return r;
}
function lagrangeWeights(x,center,windowSize){
 const ids=Array.from({length:windowSize},(_,k)=>Math.min(Math.max(0,center-Math.floor(windowSize/2)),x.length-windowSize)+k),scale=x[ids[windowSize-1]]-x[ids[0]],p=ids.map(i=>(x[i]-x[center])/scale),w1=[],w2=[],w3=[];
 for(let j=0;j<windowSize;j++){let q=[1];
  for(let h=0;h<windowSize;h++)if(h!==j){const den=p[j]-p[h],t=Array(q.length+1).fill(0);for(let k=0;k<q.length;k++){t[k]-=p[h]*q[k]/den;t[k+1]+=q[k]/den}q=t}
  w1[j]=q[1]/scale;w2[j]=2*q[2]/(scale*scale);w3[j]=6*(q[3]||0)/(scale**3);
 }
 return [ids,w1,w2,w3];
}
function solveDirichlet(trace,metric,options) {
 const {nt,centerOffset=0}=options,a=.018,b=trace.r,rs=radialMesh(options.nr,a,b),nr=rs.length-1, n=(nr-1)*nt,dt=2*Math.PI/nt,xx=rs.map(r=>Math.log(r/a)),met=rs.map(metric),ww=xx.map((v,i)=>lagrangeWeights(xx,i,options.stencil||5)),ww3=xx.map((v,i)=>lagrangeWeights(xx,i,3));
 const rawN=trace.grid;
 function sample(g,theta) {
  let p=Math.floor(theta*rawN/(2*Math.PI))%rawN;
  while(trace.theta[p]>theta && p>0)p--;while(p<rawN-1&&trace.theta[p+1]<theta)p++;
  let q=(p+1)%rawN,end=q?trace.theta[q]:2*Math.PI;
  let x=(theta-trace.theta[p])/(end-trace.theta[p]),v0=g[(p+rawN-1)%rawN],v1=g[p],v2=g[q],v3=g[(q+1)%rawN];
  return ((-.5*x*x*x+x*x-.5*x)*v0+(1.5*x*x*x-2.5*x*x+1)*v1+(-1.5*x*x*x+2*x*x+.5*x)*v2+(.5*x*x*x-.5*x*x)*v3);
 }
 const theta=Array.from({length:nt},(_,j)=>j*dt),outer=theta.map(t=>sample(trace.z,t)),outerR=theta.map(t=>sample(trace.zr,t));
 const [innCo,innR]=options.innerJet;
 const synth=(v,t)=>v.reduce((s,c,j)=>s+c*Math.cos(2*j*t),0),inner=theta.map(t=>synth(innCo,t)),innerR=theta.map(t=>synth(innR,t));
 const mean=v=>v.reduce((s,t)=>s+t,0)/v.length;
 let primitive=[0];for(let i=1;i<=nr;i++){let h=rs[i]-rs[i-1],md=(rs[i]+rs[i-1])/2;primitive.push(primitive[i-1]+h*(met[i][0]+4*metric(md)[0]+met[i-1][0])/6)}
 let poleWord=options.poleAbsolute??(mean(outer)+primitive[nr]-mean(inner)+centerOffset), outerRel=outer.map(z=>z-poleWord),level=new Float64Array(n+2*nt);
 let ir=Float64Array.from(inner),ii=new Float64Array(nt),er=Float64Array.from(outerRel),ei=new Float64Array(nt);fft(ir,ii);fft(er,ei);
 for(let i=0;i<=nr;i++){let R=rs[i],sig=xx[i]/xx[nr],fr=new Float64Array(nt),fi=new Float64Array(nt);fr[0]=nt*(mean(inner)-primitive[i]+sig*(mean(outerRel)-mean(inner)+primitive[nr]));
  for(let k=1;k<nt;k++){let K=Math.min(k,nt-k),t=Math.sinh(K*Math.log(b/R))/Math.sinh(K*Math.log(b/a)),u=Math.sinh(K*Math.log(R/a))/Math.sinh(K*Math.log(b/a));fr[k]=t*ir[k]+u*er[k];fi[k]=t*ii[k]+u*ei[k]}
  fft(fr,fi,true);for(let j=0;j<nt;j++)level[i*nt+j]=fr[j]/(nt*R*R)
 }
 if(options.warm) {
  const w=options.warm;if(w.nr!==nr||w.nt!==nt||w.values.length!==level.length)throw new Error('warm mesh mismatch');
  level.set(w.values);
  for(let i=1;i<nr;i++){let t=xx[i]/xx[nr];for(let j=0;j<nt;j++){
    let dv=(1-t)*(inner[j] - a*a*level[j])+t*(outerRel[j]-b*b*level[nr*nt+j]);level[i*nt+j]+=dv/(rs[i]**2);
  }}
 }
 for(let j=0;j<nt;j++){level[j]=inner[j]/(a*a);level[nr*nt+j]=outerRel[j]/(b*b)}
 function evaluate(y) {
  const res=new Float64Array(n),cs=Array.from({length:6},()=>new Float64Array(n));let maxF=0,sum=0,minD=1,maxEig=-Infinity,minEig=Infinity;
  for(let i=1;i<nr;i++){const [w,wp,E,q]=met[i],r=rs[i],ai=(i-1)*nt;
   for(let j=0;j<nt;j++){let k=i*nt+j,jm=(j+nt-1)%nt,jp=(j+1)%nt,jm2=(j+nt-2)%nt,jp2=(j+2)%nt;
    const theta1=id=>(-y[id*nt+jp2]+8*y[id*nt+jp]-8*y[id*nt+jm]+y[id*nt+jm2])/(12*dt);
    const [ids,wx,wxx]=ww[i];let fx=0,fxx=0,fxt=0; for(let h=0;h<ids.length;h++){fx+=wx[h]*y[ids[h]*nt+j];fxx+=wxx[h]*y[ids[h]*nt+j];fxt+=wx[h]*theta1(ids[h])}let f=y[k],ft=theta1(i),
        ftt=(-y[i*nt+jp2]+16*y[i*nt+jp]-30*f+16*y[i*nt+jm]-y[i*nt+jm2])/(12*dt*dt),
        U=2*f+fx,A=fxx+(3-q)*fx+2*(1-q)*f,B=ftt+U/E,C=fxt+ft,D=1-r*r*(U*U/E+ft*ft),F=A*B-C*C-q/(r*r)*D,m=(A+B)/2,p=Math.hypot((A-B)/2,C);
    const v=ai+j;res[v]=F;sum+=F*F;maxF=Math.max(maxF,Math.abs(F));minD=Math.min(minD,D);maxEig=Math.max(maxEig,m+p);minEig=Math.min(minEig,m-p);
    cs[0][v]=B;cs[1][v]=B*(3-q)+A/E+2*q*U/E;cs[2][v]=A;cs[3][v]=-2*C;cs[4][v]=-2*C+2*q*ft;cs[5][v]=2*(1-q)*B+2*A/E+4*q*U/E;
   }
  }
  return {res,cs,peak:maxF,rms:Math.sqrt(sum/n),minD,maxEig,minEig};
 }
 function linear(cs,v) {
  const y=new Float64Array(n+2*nt),out=new Float64Array(n);y.set(v,nt);
  for(let i=1;i<nr;i++)for(let j=0;j<nt;j++){const l=(i-1)*nt+j,k=i*nt+j,jm=(j+nt-1)%nt,jp=(j+1)%nt,jm2=(j+nt-2)%nt,jp2=(j+2)%nt,
      theta1=id=>(-y[id*nt+jp2]+8*y[id*nt+jp]-8*y[id*nt+jm]+y[id*nt+jm2])/(12*dt);
   const [ids,wx,wxx]=ww[i];let fx=0,fxx=0,fxt=0;for(let h=0;h<ids.length;h++){fx+=wx[h]*y[ids[h]*nt+j];fxx+=wxx[h]*y[ids[h]*nt+j];fxt+=wx[h]*theta1(ids[h])}
   out[l]=cs[0][l]*fxx+cs[1][l]*fx
         +cs[2][l]*(-y[i*nt+jp2]+16*y[i*nt+jp]-30*y[k]+16*y[i*nt+jm]-y[i*nt+jm2])/(12*dt*dt)
         +cs[3][l]*fxt+cs[4][l]*theta1(i)+cs[5][l]*y[k];
  }return out;
 }
 function precondition(cs){
  const av=cs.map(v=>Array.from({length:nr-1},(_,i)=>mean(v.subarray(i*nt,(i+1)*nt)))),lower=new Float64Array(n),pivot=new Float64Array(n),upper=new Float64Array(n);
  for(let k=0;k<nt;k++){const si=Math.sin(Math.PI*k/nt)**2,kt=-4*si*(1+si/3)/(dt*dt);
   for(let i=0;i<nr-1;i++){let j=i*nt+k,lo=av[0][i]*ww3[i+1][2][0]+av[1][i]*ww3[i+1][1][0],hi=av[0][i]*ww3[i+1][2][2]+av[1][i]*ww3[i+1][1][2],diag=av[0][i]*ww3[i+1][2][1]+av[1][i]*ww3[i+1][1][1]+kt*av[2][i]+av[5][i];upper[j]=hi;
    if(i){lower[j]=lo/pivot[j-nt];diag-=lower[j]*upper[j-nt]}pivot[j]=diag;
   }
  }
  return v=>{let re=Float64Array.from(v),im=new Float64Array(n);
   for(let i=0;i<nr-1;i++)fft(re.subarray(i*nt,(i+1)*nt),im.subarray(i*nt,(i+1)*nt));
   for(let k=0;k<nt;k++){for(let i=1;i<nr-1;i++){let j=i*nt+k;re[j]-=lower[j]*re[j-nt];im[j]-=lower[j]*im[j-nt]}
    for(let i=nr-2;i>=0;i--){let j=i*nt+k;if(i<nr-2){re[j]-=upper[j]*re[j+nt];im[j]-=upper[j]*im[j+nt]}re[j]/=pivot[j];im[j]/=pivot[j]}
   }
   for(let i=0;i<nr-1;i++)fft(re.subarray(i*nt,(i+1)*nt),im.subarray(i*nt,(i+1)*nt),true);return re.map(u=>u/nt)
  };
 }
 const dot=(v,w)=>{let s=0;for(let k=0;k<n;k++)s+=v[k]*w[k];return s};
 function gmres(J,P,b){
  const norm=Math.sqrt(dot(b,b)),v=[b.map(t=>t/norm)],dirs=[],h=[],c=[],s=[],g=[norm];let m=0;
  for(;m<52;m++){let z=P(v[m]),w=J(z);dirs.push(z);h[m]=[];
   for(let j=0;j<=m;j++){const a=dot(w,v[j]);h[m][j]=a;for(let k=0;k<n;k++)w[k]-=a*v[j][k]}
   h[m][m+1]=Math.sqrt(dot(w,w));v.push(w.map(t=>t/h[m][m+1]));
   for(let j=0;j<m;j++){let a=h[m][j],b=h[m][j+1];h[m][j]=c[j]*a+s[j]*b;h[m][j+1]=-s[j]*a+c[j]*b}
   let d=Math.hypot(h[m][m],h[m][m+1]);c[m]=h[m][m]/d;s[m]=h[m][m+1]/d;h[m][m]=d;g[m+1]=-s[m]*g[m];g[m]=c[m]*g[m];
   if(Math.abs(g[m+1])<norm*1e-9){m++;break}
  }
  let out=new Float64Array(n),yy=[];for(let i=m-1;i>=0;i--){let t=g[i];for(let j=i+1;j<m;j++)t-=h[j][i]*yy[j];yy[i]=t/h[i][i];for(let k=0;k<n;k++)out[k]+=yy[i]*dirs[i][k]}
  return [out,m,Math.abs(g[m])/norm];
 }
 let hist=[];
 for(let it=0;it<15;it++){
  const st=evaluate(level);hist.push([it,st.peak,st.rms,st.minD,st.maxEig,st.minEig]);
  if(st.peak<2e-11)break;
  let [d,m,rr]=gmres(v=>linear(st.cs,v),precondition(st.cs),st.res.map(v=>-v));let ok=false;
  for(let s=1;s>=1/16384;s/=2){let trial=level.slice();for(let k=0;k<n;k++)trial[nt+k]+=s*d[k];
   let vv=evaluate(trial);if(vv.minD>.5&&vv.rms<st.rms*(1-s*1e-3)){level=trial;ok=true;hist[hist.length-1].push(s,m,rr);break}
  }
  if(!ok)break;
 }
 let val=evaluate(level),facts={peak:val.peak,rms:val.rms,minD:val.minD,maxEig:val.maxEig,minEig:val.minEig},slopes=(i,sign)=>{
  return theta.map((t,j)=>{let k=i*nt+j,fx=ww[i][0].reduce((s,q,h)=>s+ww[i][1][h]*level[q*nt+j],0);return rs[i]*(2*level[k]+fx)});
 };
 return {nr,nt,a,b,radial:rs,poleWord,centerOffset,hist,facts,innerSlope:slopes(0,1),outerSlope:slopes(nr,-1),targetInner:innerR,targetOuter:outerR,outerHeight:outer,innerHeight:inner.map(v=>v+poleWord),values:Array.from(level)};
}
function recoverCartan(z,metric,angularFactor=2){
 const {nr,nt,a,b,values,poleWord}=z,nt2=nt*angularFactor,dt=2*Math.PI/nt2,xx=z.radial.map(v=>Math.log(v/a));
 const y=Float64Array.from(values),der=[y,...Array.from({length:3},()=>new Float64Array(y.length))];
 for(let i=0;i<=nr;i++){const wx=lagrangeWeights(xx,i,7);for(let d=1;d<=3;d++)for(let j=0;j<nt;j++)der[d][i*nt+j]=wx[0].reduce((s,k,h)=>s+wx[d][h]*y[k*nt+j],0)}
 const choose=(u,t)=>{let p=1;for(let j=1;j<=t;j++)p*= (u-j+1)/j;return p};
 const mat=Array.from({length:4},(_,j)=>Array.from({length:8},(_,i)=>i<4?choose(i+4,j):Number(i-4===j)));
 for(let i=0;i<4;i++){let p=mat[i][i];for(let j=0;j<8;j++)mat[i][j]/=p;for(let k=0;k<4;k++)if(k!==i){let v=mat[k][i];for(let j=0;j<8;j++)mat[k][j]-=v*mat[i][j]}}
 const fact=[1,1,2,6],high=mat.map(row=>row.slice(4));
 function septic(i,frac,j){const h=xx[i+1]-xx[i],v=[],target=[];
  for(let d=0;d<4;d++){v.push((h**d)*der[d][i*nt+j]/fact[d]);target.push((h**d)*der[d][(i+1)*nt+j]/fact[d])}
  for(let k=0;k<4;k++)for(let d=k;d<4;d++)target[k]-=choose(d,k)*v[d];
  for(let k=0;k<4;k++)v.push(high[k].reduce((s,p,j)=>s+p*target[j],0));
  let yy=v[7],yx=0,yxx=0;for(let k=6;k>=0;k--){yxx=yxx*frac+2*yx;yx=yx*frac+yy;yy=yy*frac+v[k]}return [yy,yx/h,yxx/h**2]
 }
 function samples(row,deriv){let r=Float64Array.from(row),v=new Float64Array(nt);fft(r,v);let re=new Float64Array(nt2),im=new Float64Array(nt2);
  for(let j=0;j<nt;j++){let k=j<=nt/2?j:j-nt,ix=(k+nt2)%nt2,aa=k%2===0?r[j]/nt:0,bb=0;
   for(let d=0;d<deriv;d++)[aa,bb]=[-k*bb,k*aa];if(j===nt/2){re[ix]=aa/2;im[ix]=bb/2;re[nt2-ix]=aa/2;im[nt2-ix]=-bb/2}else{re[ix]=aa;im[ix]=bb}}
  fft(re,im,true);return re}
 function periods(L,omega){
  let wr=Float64Array.from(omega),wi=new Float64Array(nt2);fft(wr,wi);let mean=wr[0]/nt2;wr[0]=wi[0]=0;
  for(let j=1;j<nt2;j++){let k=j<=nt2/2?j:j-nt2;[wr[j],wi[j]]=[wi[j]/(nt2*k),-wr[j]/(nt2*k)]}fft(wr,wi,true);
  let ar=new Float64Array(nt2),ai=new Float64Array(nt2);
  for(let j=0;j<nt2;j++){let h=Math.PI/2+wr[j]-wr[0];ar[j]=L[j]*Math.cos(h);ai[j]=L[j]*Math.sin(h)}fft(ar,ai);
  let x=0,y0=0;for(let j=0;j<nt2;j++){let k=j<=nt2/2?j:j-nt2;let p=mean+k,eps=mean-Math.round(mean),aa,bb;
   if(Math.abs(p)<1e-7){aa=2*Math.PI*(1-(2*Math.PI*p)**2/6);bb=2*Math.PI**2*p}else{aa=Math.sin(2*Math.PI*eps)/p;bb=2*Math.sin(Math.PI*eps)**2/p}
   x+=(ar[j]*aa-ai[j]*bb)/nt2;y0+=(ai[j]*aa+ar[j]*bb)/nt2}
  return [2*Math.PI*(mean-1),x,y0]
 }
 const pick=(u)=>Math.max(...u.map(Math.abs));function trig(v){let re=Float64Array.from(v),im=new Float64Array(nt2);fft(re,im);return Array.from({length:17},(_,j)=>(j?2:1)*re[2*j]/nt2)}
 function periodicPrimitive(x) {
  const re=Float64Array.from(x),im=new Float64Array(nt2);
  fft(re,im);const mean=re[0]/nt2;re[0]=im[0]=0;
  for(let k=1;k<nt2;k++){let n=k<nt2/2?k:k-nt2;if(k===nt2/2){re[k]=im[k]=0;continue}let a=re[k],b=im[k];re[k]=b/(n*nt2);im[k]=-a/(n*nt2)}
  fft(re,im,true);const shift=re[0];for(let k=0;k<nt2;k++)re[k]-=shift;
  return [re,mean];
 }
 let gramRR=0,gramRT=0,gramRRscaled=0,gramRTscaled=0,developE=0,closureSample=0,radialAngles=0,gramPeak={};
 function closedGram(rr,E,zr,ft,L,om,dens){
  let [phase,mu]=periodicPrimitive(om),[flux]=periodicPrimitive(dens);
  let ux=new Float64Array(nt2),uy=new Float64Array(nt2),tt=new Float64Array(nt2),cc=new Float64Array(nt2),aa=new Float64Array(nt2),dd=new Float64Array(nt2);
  let sx=0,sy=0,def=mu-1;
  for(let j=0;j<nt2;j++){
   const theta=j*dt,t=theta+Math.PI/2+phase[j],cs=Math.cos(t),sn=Math.sin(t);
   cc[j]=cs;tt[j]=sn;aa[j]=-zr[j]*rr*rr*ft[j]/L[j];
   dd[j]=-Math.sqrt(E*(1-rr*rr*ft[j]*ft[j])-zr[j]*zr[j])/Math.sqrt(1-rr*rr*ft[j]*ft[j]);
   const p=-dd[j]*def,q=L[j]*flux[j]+aa[j]*def;
   ux[j]=p*cs-q*sn;uy[j]=p*sn+q*cs;sx+=L[j]*cs;sy+=L[j]*sn;
  }
  const [ex]=periodicPrimitive(ux),[ey]=periodicPrimitive(uy);closureSample=Math.max(closureSample,Math.hypot(sx,sy)*dt);
  for(let j=0;j<nt2;j++){let e1=ex[j],e2=ey[j],ct=cc[j],st=tt[j],et=e1*ct+e2*st,ej=-e1*st+e2*ct;
    let rx=Math.abs(2*(aa[j]*et+dd[j]*ej)+et*et+ej*ej),rt=L[j]*Math.abs(et);
    gramRR=Math.max(gramRR,rx);gramRT=Math.max(gramRT,rt);if(rx/E>gramRRscaled){gramRRscaled=rx/E;gramPeak.rr=[rr,j*dt]}
    if(rt/(rr*Math.sqrt(E))>gramRTscaled){gramRTscaled=rt/(rr*Math.sqrt(E));gramPeak.rt=[rr,j*dt]}
    developE=Math.max(developE,Math.hypot(e1,e2));radialAngles++;
  }
 }
 let cert={},where=null,Fmax=0,Fsum=0,n=0,Hmax=-1e8,Hmin=1e8,Dmin=1,Zsum=0,Zx=0;
 let rows=[];
 for(let i=0;i<nr;i++)for(let frac of (i===nr-1?[0,.25,.5,.75,1]:[0,.25,.5,.75])){
   const q0=1-frac,r=a*Math.exp((1-frac)*xx[i]+frac*xx[i+1]),[w,wp,E,q]=metric(r),yy=new Float64Array(nt),yx=new Float64Array(nt),yxx=new Float64Array(nt);
   for(let j=0;j<nt;j++){[yy[j],yx[j],yxx[j]]=septic(i,frac,j)}
   const f=samples(yy,0),ft=samples(yy,1),ftt=samples(yy,2),fx=samples(yx,0),fxt=samples(yx,1),fxx=samples(yxx,0),L=new Float64Array(nt2),om=new Float64Array(nt2),zr=new Float64Array(nt2),dens=new Float64Array(nt2);let fr=0;
   for(let j=0;j<nt2;j++){
    let U=2*f[j]+fx[j],A=fxx[j]+(3-q)*fx[j]+2*(1-q)*f[j],B=ftt[j]+U/E,C=fxt[j]+ft[j],D=1-r*r*(U*U/E+ft[j]**2),F=A*B-C*C-q/(r*r)*D,mean=(A+B)/2,dif=Math.hypot((A-B)/2,C);
    if(Math.abs(F)>Fmax){Fmax=Math.abs(F);where=[i,frac,j,r,j*dt,F]}fr=Math.max(fr,Math.abs(F));Fsum+=F*F;n++;Hmax=Math.max(Hmax,mean+dif);Hmin=Math.min(Hmin,mean-dif);Dmin=Math.min(Dmin,D);zr[j]=r*U;
    L[j]=r*Math.sqrt(1-r*r*ft[j]*ft[j]);om[j]=(1+r*zr[j]*(r*r*ftt[j])/(L[j]**2))/Math.sqrt(E*D);dens[j]=r*F/Math.sqrt(E)/D**1.5;
   }
   closedGram(r,E,zr,ft,L,om,dens);
   if((i===0&&frac===0)||(i===nr-1&&frac===1)){
    let side=i===0?'inner':'outer',tgt=samples(side==='inner'?z.targetInner:z.targetOuter,0),gap=zr.map((v,j)=>v-tgt[j]);
    cert[side]={r,periods:periods(L,om),slopeGap:pick(gap),slopeModes:trig(gap),heightMean:poleWord+r*r*f.reduce((s,v)=>s+v,0)/nt2};
   }
   const radD=dens.reduce((a,b)=>a+b,0)*dt*r;let coord=(1-frac)*xx[i]+frac*xx[i+1];if(rows.length){let [lastx,lastd]=rows[rows.length-1];Zsum+=(coord-lastx)*(lastd+radD)/2}
   rows.push([coord,radD]);
 }
 return {closed_cartesian:{rr:gramRR,rTheta:gramRT,normalizedRR:gramRRscaled,normalizedRTheta:gramRTscaled,thetaTheta:0,maximum_radial_development_error:developE,maximum_periodic_slice_sampled_integral:closureSample,where:gramPeak,points:radialAngles},nr,nt,angular_points:nt2,radial_evaluations:rows.length,sampled_F:Fmax,sampled_F_RMS:Math.sqrt(Fsum/n),maximum_at:where,Hessian_minmax:[Hmin,Hmax],Dmin,...cert,integral_turn_density:Zsum,turn_identity_sample_defect:cert.outer.periods[0]-cert.inner.periods[0]-Zsum}
}
const [rawFile,annFile,c3File,axisFile,optsFile,outFile]=process.argv.slice(2);
const opts=checked(optsFile),raw=checked(rawFile,opts.rawSha),ann=checked(annFile,'acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5'),c3=checked(c3File,'547de1aabaf8c332e9d3fb306a989948924135254bda860f63773b01b049dc99'),axis=checked(axisFile,opts.axisSha);
if(opts.zEvenPerturb)for(const [k,v] of opts.zEvenPerturb){if(k<=0||k%2)throw new Error('even positive mode required');const j=k/2-1;raw.z_even_cos_hex[j]=floatHex(readHex(raw.z_even_cos_hex[j])+v)}
if(opts.zEvenPerturb&&!opts.rebuildSpeed)throw new Error('changed Cauchy rim needs its own multiplier');
if(!opts.rebuildSpeed&&opts.rawSha!=='ddd20b9ffa6c0ee9a266bb3f171a96097f0959af451ee129bf86ade1a553b0c3')throw new Error('R231 binds only its original rim');
const trace=outerTrace(raw,c3,ann,readHex,{...opts.trace,rebuildSpeed:opts.rebuildSpeed}),metric=makeMetric(ann,readHex);
const z= solveDirichlet(trace,metric,{...opts.solve,innerJet:axis.jets}),d=recoverCartan(z,metric);
writeFileSync(outFile,JSON.stringify({options:opts,trace,field:z,diagnostic:d}));
