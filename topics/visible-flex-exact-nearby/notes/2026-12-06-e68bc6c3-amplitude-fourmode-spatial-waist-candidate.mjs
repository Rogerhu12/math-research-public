/* Floating approximate bridge. Both material angle and real second radial jet are retained. It does not have an exact rotational metric. */
import {readFileSync} from "node:fs";
const rgen=readFileSync(new URL("./2026-12-06-e68bc6c3-amplitude-fourmode-riemann-certificate.mjs",import.meta.url),"utf8").split("const rgen=String.raw`")[1].split("`;")[0];
function seedData(){return new Function(rgen+'const T=.029802354237958587;let y=initial(),nt=450;for(let j=0;j<nt;j++)step(j*T/nt,y,T/nt);let q=[],p=[];for(let j=0;j<N;j++){let a=y[j],b=-y[(N-j)%N];q.push(2*kap/(a-b));p.push(kap*(a+b)/(a-b));}let dr=Float64Array.from(p),im=new Float64Array(N),ir=new Float64Array(N),ii=new Float64Array(N);fft(dr,im);for(let j=0;j<N;j++){let k=4*(j<=N/2?j:j-N),v=dr[j],x=im[j];dr[j]=-k*x;im[j]=k*v;if(k){ir[j]=x/k;ii[j]=-v/k;}}fft(dr,im,true);fft(ir,ii,true);return {A:Array.from(y),q,p,dp:Array.from(dr),ip:Array.from(ir),w:w0*Math.exp(u0*T+kap*kap*T*T/2),u:u0+kap*kap*T,ar:{xx:[1.389172684077327],zz:[1.5987344737590021],A:[1.0877350871237292]}}')();}
function initialFrame(d,nfr=2048){
 const ar=d.ar,nn=d.A.length,ff=new Function('a',rgen.replace('K=144,J=12,N=1024','K=144,J=12,N='+nn)+'let r=Float64Array.from(a),i=new Float64Array(N);fft(r,i);return [r,i]')(d.A),[re,im]=ff;
 function A(t){let s=re[0]/nn;for(let j=1;j<=Math.min(200,nn/2-1);j++)s+=2*(re[j]*Math.cos(j*t)-im[j]*Math.sin(j*t))/nn;return s;}
 let y=[ar.xx[0],0,ar.zz[0],Math.cos(ar.A[0]),0,Math.sin(ar.A[0]),0,1,0,-Math.sin(ar.A[0]),0,Math.cos(ar.A[0])],out=[],dt=2*Math.PI/nfr;
 function der(theta,y){let a=A(4*theta),b=-A(-4*theta),q=.78/(a-b),p=.39*(a+b)/(a-b),z=[];for(let i=0;i<3;i++){z[i]=d.w*y[i+6];z[i+3]=d.u*y[i+6]+p*y[i+9];z[i+6]=-d.u*y[i+3]+q*y[i+9];z[i+9]=-p*y[i+3]-q*y[i+6];}return z;}
 for(let j=0;j<nfr;j++){out.push(y);let t=j*dt,a=der(t,y),b=der(t+dt/2,y.map((v,i)=>v+dt*a[i]/2)),c=der(t+dt/2,y.map((v,i)=>v+dt*b[i]/2)),e=der(t+dt,y.map((v,i)=>v+dt*c[i]));y=y.map((v,i)=>v+dt*(a[i]+2*b[i]+2*c[i]+e[i])/6);}return out;
}
function direct(fr,pdata,L,Q,nt,nd,hooks={}){
 const nfr=fr.length,iters=Array.from({length:nt},(_,i)=>i/(nt-1)),ths=Array.from({length:nd+1},(_,i)=>Math.PI*i/(4*nd)),nc=3*L+2,ng=4+L,m=ng+Q*nc,step=Math.PI/(4*nd);
 const pow=(t,n)=>{let a=1,b=2*t-1;if(!n)return [1,0];let ad=0,bd=2;for(let j=2;j<=n;j++){let c=((2*j-1)*(2*t-1)*b-(j-1)*a)/j,cd=((2*j-1)*(2*b+(2*t-1)*bd)-(j-1)*ad)/j;a=b;b=c;ad=bd;bd=cd;}return [b,bd];};
 const linear=(a,b,x)=>a.map((v,j)=>v+x*b[j]);const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
 let F=[],Fs=[],Fth=[],Fsth=[],basis=[],bt=[],trueSS=[],trueSSth=[];
 for(let l=0;l<=nd;l++){let th=ths[l],j=Math.round((nfr/8)*l/nd),r=fr[j],P=pdata[Math.round(4*j*pdata.length/nfr)%pdata.length],R=[Math.cos(th),Math.sin(th),0],T=[-R[1],R[0],0],Z=[0,0,1];
 F.push(r.slice(0,3));Fs.push(r.slice(3,6));Fth.push(r.slice(6,9).map(t=>t*1.57536197759623));Fsth.push(r.slice(6,9).map((v,j)=>.546859082626234*v+P*r[9+j]));
 if(hooks.port){let k0=(Math.round(4*j*pdata.length/nfr)%pdata.length),q=hooks.port.q[k0],p=pdata[k0],L0=(p*p-.1521)/(1.57536197759623*q),N=r.slice(9),ld=hooks.Ld[k0];trueSS.push(N.map(v=>L0*v));trueSSth.push(N.map((v,k)=>ld*v+L0*(-p*Fs.at(-1)[k]-q*r[k+6])));}let B=[],D=[];for(let h=0;h<=L;h++){let cm=Math.cos(4*h*th),sm=Math.sin(4*h*th);B.push(R.map(x=>x*cm));D.push(R.map((v,j)=>-4*h*sm*v+cm*T[j]));if(h){B.push(T.map(x=>x*sm));D.push(T.map((v,j)=>4*h*cm*v-sm*R[j]));}B.push(Z.map(x=>x*cm));D.push(Z.map(x=>-4*h*sm*x));}basis.push(B);bt.push(D);}
 function init(){let x=new Float64Array(m);x[0]=1.05;x[1]=2.0;x[2]=2.35;x[3]=.03;x[4]=.12;return x;}
 function run(x,opt={},jac=false){let [S,we,hh,,...thetaCtrl]=x;const ca=x.slice(3,ng);
 function tangent(theta){let psi=theta;for(let j=0;j<ca.length;j++)psi+=ca[j]*Math.sin(4*(j+1)*theta);return [-we*Math.sin(psi),we*Math.cos(psi),0];}
 let gg=[[0,0,hh]],gt=ths.map(tangent),sub=4;for(let i=0;i<nd;i++){let v=gg[i].slice();for(let k=0;k<sub;k++){let ta=ths[i]+k*step/sub,h=step/sub,a=tangent(ta),b=tangent(ta+h/2),c=tangent(ta+h);for(let j=0;j<2;j++)v[j]+=h*(a[j]+4*b[j]+c[j])/6;}gg.push(v);}let cx=gg[nd][1]-gg[nd][0];for(let v of gg)v[0]+=cx;
 let grid=[],all=[],diag=[],pk=0,aver=0,mU=1,loR=100,hiR=0,Zmin=100,Zmax=-100,jbad=0;
 for(let ti=0;ti<nt;ti++){let t=iters[ti],q=t*t,cb=3*q-2*q*t,db=6*t-6*q,ib=t-2*q+q*t,id=1-4*t+3*q,ob=-q+q*t,od=-2*t+3*q;
 let cv=[],cd=[];for(let k=0;k<Q;k++){const [p,pd]=pow(t,k),v=16*t*t*(1-t)**2,d=32*t*(1-t)*(1-2*t);cv[k]=p*v;cd[k]=p*d+pd*v;}
 let gRow=[];let row=[],mean=0;for(let l=0;l<=nd;l++){let U=[],V=[],P=[];for(let j=0;j<3;j++){U[j]=(gg[l][j]-F[l][j])*db/S+id*Fs[l][j]+(j===2?od:0);V[j]=(1-cb)*Fth[l][j]+S*ib*Fsth[l][j]+cb*gt[l][j];P[j]=(1-cb)*F[l][j]+S*ib*Fs[l][j]+cb*gg[l][j]+(j===2?S*ob:0);}
 for(let a=0;a<nc;a++){let z=0,y=0;for(let k=0;k<Q;k++){z+=cv[k]*x[ng+k*nc+a];y+=cd[k]*x[ng+k*nc+a];}for(let j=0;j<3;j++){U[j]+=y*basis[l][a][j]/S;V[j]+=z*bt[l][a][j];P[j]+=z*basis[l][a][j];}}
 if(hooks.port){let sc=hooks.layer||.07,ex=Math.exp(-t/sc),rj=.5*S*S*t*t*(1-t)**3*ex,dj=.5*S*ex*(2*t*(1-t)**3-3*t*t*(1-t)**2-t*t*(1-t)**3/sc);for(let j=0;j<3;j++){let a=6*(gg[l][j]-F[l][j])/(S*S)-4*Fs[l][j]/S-(j===2?2/S:0),b=6*(gt[l][j]-Fth[l][j])/(S*S)-4*Fsth[l][j]/S;for(let k=0;k<Q;k++)for(let z=0;z<nc;z++){const d=32*(k%2?-1:1)*x[ng+k*nc+z]/(S*S);a+=d*basis[l][z][j];b+=d*bt[l][z][j];}const da=trueSS[l][j]-a;P[j]+=rj*da;U[j]+=dj*da;V[j]+=rj*(trueSSth[l][j]-b);}}let E=dot(U,U),H=dot(U,V),G=dot(V,V);mean+=(l===0||l===nd?.5:1)*G/nd;
 mU=Math.min(mU,U[2]);loR=Math.min(loR,Math.hypot(P[0],P[1]));hiR=Math.max(hiR,Math.hypot(P[0],P[1]));Zmin=Math.min(Zmin,P[2]);Zmax=Math.max(Zmax,P[2]);row.push([E,H,G]);gRow.push([P,U,V]);}
 for(let l=0;l<=nd;l++){const [E,H,G]=row[l],a=E-1,b=H/Math.sqrt(mean),c=(G-mean)/mean;all.push(a,b,c);pk=Math.max(pk,Math.abs(a),Math.abs(b),Math.abs(c));aver+=a*a+b*b+c*c;}diag.push(Math.sqrt(mean));grid.push(gRow);}
 const sgrad=opt.grad||0,sH=opt.Hess||0;if(sgrad||sH){let npts=nd+1,a=all.slice(),at=(i,l,k)=>a[(i*npts+l)*3+k];for(let i=0;i<nt;i++)for(let l=0;l<=nd;l++)for(let k=0;k<3;k++){if(l>0&&sgrad)all.push(sgrad*(at(i,l,k)-at(i,l-1,k))/step);if(i>0&&sgrad)all.push(sgrad*(at(i,l,k)-at(i-1,l,k))*nt/S);if(l>0&&l<nd&&sH)all.push(sH*(at(i,l-1,k)-2*at(i,l,k)+at(i,l+1,k))/(step*step));if(i>0&&i+1<nt&&sH)all.push(sH*(at(i-1,l,k)-2*at(i,l,k)+at(i+1,l,k))*nt*nt/(S*S));}}const reg=opt.reg||0;if(reg){for(let j=3;j<ng;j++)all.push(reg*x[j]);for(let j=ng;j<m;j++)all.push(reg*x[j]*(1+Math.floor((j-ng)/nc)));}
 if(opt.ranger){all.push(2*Math.max(0,.48-S),2*Math.max(0,S-1.65),2*Math.max(0,hiR-2.65),2*Math.max(0,hh-2.80),2*Math.max(0,1.75-hh));}
 let obs={pk,rms:Math.sqrt(aver/(3*nt*(nd+1))),S,we,hh,yaw:Array.from(ca),mU,loR,hiR,Zmin,Zmax,w:diag};if(!jac)return {f:all,obs,grid};
 let J=[];for(let j=0;j<m;j++){let h=2e-6*(1+Math.abs(x[j])),xx=x.slice();xx[j]+=h;let b=run(xx,opt).f;J.push(Float64Array.from(b,(v,i)=>(v-all[i])/h));}return {f:all,J};}
 return {run,m,start:init};}
function hhooks(d){let n=d.p.length,src=rgen.replace('K=144,J=12,N=1024','K=144,J=12,N='+n);let derive=new Function('a',src+'let r=Float64Array.from(a),im=new Float64Array(N);fft(r,im);for(let i=0;i<N;i++){let k=4*(i<N/2?i:i-N),v=r[i];r[i]=-k*im[i];im[i]=k*v;}fft(r,im,true);return r;');return {port:d,Ld:derive(d.q.map((q,i)=>(d.p[i]**2-.1521)/(d.w*q))),layer:.055};}
function geometryCheck(grid,S,hh){
 const nt=grid.length,nd=grid[0].length,h=S/(nt-1),dt=Math.PI/(4*(nd-1));let gap=1e9,at=[],diam=0,pk=0,kpt=[],mxG=0,lowU=1,hpeak=0,meanWs=[];
 const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cr=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
 function diff(lst,i,ds){let n=lst.length;if(i===0)return lst[0].map((v,j)=>(-3*v+4*lst[1][j]-lst[2][j])/(2*ds));if(i===n-1)return lst[i].map((v,j)=>(3*v-4*lst[i-1][j]+lst[i-2][j])/(2*ds));return lst[i].map((_,j)=>(lst[i+1][j]-lst[i-1][j])/(2*ds));}
 const y=1.6449273,z=1.37952286;for(let i=0;i<nt;i++){
  const Vrow=grid[i].map(x=>x[2]),Urow=grid[i].map(x=>x[1]);let wsum=0;
  for(let j=0;j<nd;j++){let [F,U,V]=grid[i][j],N=cr(U,V),nrm=Math.sqrt(dot(N,N));N=N.map(v=>v/nrm);
   let S2=diff(grid.map(r=>r[j][1]),i,h),M2=diff(Urow,j,dt),T2=diff(Vrow,j,dt);
   let L=dot(N,S2),M=dot(N,M2),C=dot(N,T2),e=dot(U,U),f=dot(U,V),g=dot(V,V),w2=e*g-f*f;
   let k=(L*C-M*M)/w2,tr=(g*L-2*f*M+e*C)/w2,cur=(Math.abs(tr)+Math.sqrt(Math.max(0,tr*tr-4*k)))/2;
   wsum+=(j===0||j===nd-1?.5:1)*g/(nd-1);if(cur>pk){pk=cur;kpt=[i,j,k,tr];}
   let x=F[0],yy=F[1],zz=F[2],xx=Math.max(Math.abs(x),Math.abs(yy));let dd=Math.sqrt(y*y+x*x+yy*yy-2*y*xx+(zz-z)**2);
   if(dd<gap){gap=dd;at=[i,j,...F];}diam=Math.max(diam,2*Math.hypot(x,yy,zz-hh));if(zz<z+.287)lowU=Math.min(lowU,U[2]);hpeak=Math.max(hpeak,zz);
  }meanWs.push(Math.sqrt(wsum));}
 return {gap,at,dhard:diam,pk,kpt,lowU,hpeak,firstW:meanWs[0],lastW:meanWs.at(-1),terminalUPrime:(3*meanWs.at(-1)-4*meanWs.at(-2)+meanWs.at(-3))/(2*h)};
}

function potentialCheck(grid,S,d,choose=0){
 let nt=grid.length,nP=grid[0].length,n=2*(nP-1),h=S/(nt-1),w=[],Qdirect=[],Mdirect=[],Lng=[],Jr=[];
 let src=rgen.replace('K=144,J=12,N=1024','K='+Math.floor(n/2-1)+',J=12,N='+n);
 const spec=new Function('a','j', src+'let re=Float64Array.from(a),im=new Float64Array(N);fft(re,im);for(let i=0;i<N;i++){let m=4*(i<N/2?i:i-N),r=re[i],b=im[i];if(i===N/2){re[i]=im[i]=0;}else if(j===1){re[i]=-m*b;im[i]=m*r;}else{re[i]=-m*m*r;im[i]=-m*m*b;}}fft(re,im,true);return Array.from(re);');
 const dot=(a,b)=>a.reduce((z,v,j)=>z+b[j]*v,0),cr=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],sym=a=>a.concat(a.slice(1,-1).reverse());
 function diff(arr,t,step){let n=arr.length;if(t===0)return arr[0].map((v,j)=>(-3*v+4*arr[1][j]-arr[2][j])/(2*step));if(t===n-1)return arr[t].map((v,j)=>(3*v-4*arr[t-1][j]+arr[t-2][j])/(2*step));return arr[t].map((v,j)=>(arr[t+1][j]-arr[t-1][j])/(2*step));}
 for(let i=0;i<nt;i++){let gg=grid[i],G=gg.map(([x,u,v])=>dot(v,v)),ww=Math.sqrt(sym(G).reduce((s,v)=>s+v/n,0));w.push([ww]);let L=[];
  for(let j=0;j<nP;j++){let [x,u,v]=gg[j],N=cr(u,v),dn=Math.sqrt(dot(N,N)),ss=diff(grid.map(r=>r[j][1]),i,h);L.push(dot(N,ss)/(dn*dot(u,u)));}
  Lng.push(sym(L));}
 const uu=w.map((_,i)=>diff(w,i,h)),kk=uu.map((_,i)=>-w[i][0]*diff(uu,i,h)[0]);let Zs=Lng.map((r,i)=>r.map(v=>w[i][0]*v)),Z=[Array(n).fill(0)];
 for(let i=1;i<nt;i++)Z.push(Z[i-1].map((v,j)=>v+h*(Zs[i][j]+Zs[i-1][j])/2));
 const ip=Array.from({length:n},(_,i)=>d.ip[Math.round(i*d.ip.length/n)%d.ip.length]),pin=Array.from({length:n},(_,i)=>d.p[Math.round(i*d.p.length/n)%d.p.length]),p0d=Array.from({length:n},(_,i)=>d.dp[Math.round(i*d.dp.length/n)%d.dp.length]),q0=Array.from({length:n},(_,i)=>d.q[Math.round(i*d.q.length/n)%d.q.length]);
 let mean=Z.at(-1).reduce((s,v)=>s+v/n,0),dis=Z.at(-1).map((v,j)=>mean-d.w*ip[j]-v),max=0,ii=[],rms=0,maxs=0,sum=0,qmin=10;
 let Q=q0.slice(),lastdq=[];
 for(let i=0;i<nt;i++){let t=i/(nt-1),g=t*t*(3-2*t),dg=6*t*(1-t)/S;if(choose===1){g=t;dg=1/S;}const zz=Z[i].map((v,j)=>v+g*dis[j]),ss=Zs[i].map((v,j)=>v+dg*dis[j]),zt=spec(zz,1),ztt=spec(zz,2),wi=w[i][0],p=zt.map((v,j)=>(d.w*pin[j]+v)/wi),dq=ztt.map((v,j)=>(d.w*p0d[j]+v)/(wi*wi)+uu[i][0]*ss[j]/wi);
  if(i)Q=Q.map((v,j)=>v+h*(lastdq[j]+dq[j])/2);lastdq=dq;
  for(let j=0;j<n;j++){let r=Q[j]*ss[j]-p[j]**2-kk[i];if(Math.abs(r)>max){max=Math.abs(r);ii=[i,j,kk[i],Q[j],ss[j],p[j]];}rms+=r*r/(nt*n);qmin=Math.min(qmin,Q[j]);}
 }
 return {max,ii,rms:Math.sqrt(rms),qmin,terminalZmax:Math.max(...dis.map(Math.abs)),Kv:[Math.min(...kk),Math.max(...kk),kk[0],kk.at(-1)],T:S,k0:kk[0],wEnd:w.at(-1)[0]};
}
const point=[1.6416593818547123,2.498584290566641,2.800027574149351,-0.04789212260494518,0.0035314544194036874,0.0045769461395621614,-0.0063864746885920354,0.0034005587304022154,0.0028895026501760163,-0.08508624034024015,0.012149848156862878,-0.0007394057261780168,-0.001166218583990357,-0.0031441761428310537,0.011535629177449684,-0.0029189163522520397,-0.006593688833028035,-0.004748352144400737,0.00041073298107041607,0.0017386250195002152,0.002736722701151021,-0.00015570301542735043,-0.001101647125927824,-0.0013730067943011424,0.00017005584995305573,0.0005081996011815206,-0.0754563986717775,-0.011155570615404217,-0.04253474910112074,0.006493734408083087,0.011268293377024455,-0.002047851259692087,0.0029903197900007987,0.008241203999888085,-0.004757498064501409,0.0008730316378209275,0.0007164509267368681,0.004763832708193707,-0.00009662891144533728,-0.0011678341379776015,-0.0011830348901965908,-0.00022529696724876862,0.000028548873761945082,0.008860565513003618,-0.04148690674273565,0.011493819574809353,-0.007162737564949988,-0.021621222191187926,0.0026531233709639287,0.00040316071996923214,0.0023738102724233426,0.0031408382140189284,-0.001103099248593438,-0.0050744576503249025,-0.0016059848407051001,-0.00041799388626168223,0.0027265414483308554,-0.0015237548022923226,0.0008685828818439336,0.0008331997668206952,-0.007340946138032899,-0.011992484189466605,-0.009934364488476741,0.0031723517738132772,-0.0015692403422727633,0.0013776924754214151,-0.00018336980986386316,0.0004667975952525525,-0.0017909077304021053,-0.00015808995164975475,0.00014172111345349875,0.00009908535667553228,0.0010307460644798684,0.0013553822182462833,0.001961309712115016,-0.0005979665771897246,-0.0019968902657693005];
const d=seedData(),frame=initialFrame(d);
if(process.argv.includes("--solver-input")) {
 const {q,p,dp,ip}=d;
 console.log(JSON.stringify({f:frame.slice(0,257),q,p,dp,ip,x:point}));
} else {
 const sol=direct(frame,d.p,5,4,101,128,hhooks(d)).run(point);
 const checks=geometryCheck(sol.grid,point[0],point[2]);
 console.log(JSON.stringify({metric:sol.obs.pk,rms:sol.obs.rms,checks,gauss:potentialCheck(sol.grid,point[0],d)}));
}
