
import {readFileSync} from 'node:fs';
import {calculate} from './2026-12-05-a95a6ced-frozen-waist-integer-fourier.mjs';
import {beginRun,rk,slope,hermite,metric,ivMetric,rootTable,rowNorm,warpJetBudget} from './2026-12-05-a95a6ced-threecycle-clock-field.mjs';
const pi=Math.PI,eps=Number.EPSILON;
const up=x=>x*(1+20*eps)+1e-285;
function circle(r){
 if(Math.abs(r)>8)throw Error('angular range');
 let nr=Math.round(4*r/pi),x=2*r-nr*(pi/2),z=-x*x,t=x,u=1,s=t,c=u;
 for(let k=1;k<=10;k++){t*=z/((2*k+1)*(2*k));u*=z/((2*k-1)*(2*k));s+=t;c+=u;}
 switch((nr%4+4)%4){case 0:return [c,s];case 1:return [-s,c];case 2:return [-c,-s];default:return [s,-c];}}
function values(p,F,z,r,theta=false){
 const [cs,sn]=circle(r);
 let ur=0,vr=0,urr=0,vrr=0,urrr=0,vrrr=0, u=0,v=((p[1][3][0]*z+p[1][2][0])*z+p[1][1][0])*z+p[1][0][0],f=F[0],lift=f*r,c=1,s=0,limit=p[0][0].length-1,a=p[0],b=p[1];
 for(let k=1;k<F.length;k++){
  const nc=c*cs-s*sn,ns=s*cs+c*sn;c=nc;s=ns;
  f+=2*F[k]*c;if(theta)lift+=F[k]*s/k;
  if(k<=limit){const av=((a[3][k]*z+a[2][k])*z+a[1][k])*z+a[0][k],bv=((b[3][k]*z+b[2][k])*z+b[1][k])*z+b[0][k];u-=2*s*av;v+=2*c*bv;if(theta){ur-=4*k*c*av;vr-=4*k*s*bv;urr+=8*k*k*s*av;vrr-=8*k*k*c*bv;urrr+=16*k*k*k*c*av;vrrr+=16*k*k*k*s*bv;}}
 }return [u,v,f,lift,ur,vr,urr,vrr,urrr,vrrr];
}
function normPoly(p,R){
 let total=0;for(let j=0;j<p.length;j++)total+=rowNorm(p[j],0)*R**j;return up(total);}
function prep(M,J,c){
 const prefix=process.env.STRONG_FOOT;
 if(!prefix)throw Error('missing complete strong-foot prefix');
 const b=JSON.parse(readFileSync(prefix+'.json','utf8')),a=readFileSync(prefix+'.foot64');
 if(M!==b.M||J!==b.J||b.rows.length!==J||a.byteOffset%8)throw Error('invalid complete field');
 const field=new Float64Array(a.buffer,a.byteOffset,a.byteLength/8);
 if(field.length!==J*2*4*(b.keep+1))throw Error('incomplete strong Fourier trial');
 return {M,J,c,h:b.h,p:b.guardP,rad:b.guardRadius,rows:b.rows,keep:b.keep,field,
  clock:{F:Float64Array.from(b.F),FErr:b.FErr,fe1:b.fe1,rhoErr:b.rhoErr}};
}
function getPoly(d,i){
 const k=d.keep+1,offset=i*8*k;
 return [0,1].map(v=>[0,1,2,3].map(n=>d.field.subarray(offset+(4*v+n)*k,offset+(4*v+n+1)*k)));
}
const inc=x=>Math.abs(x)*1e-13+1e-15;
const lower=x=>x-inc(x),upper=x=>x+inc(x);
const int=(a,b=a)=>[lower(a),upper(b)],hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])];
const plus=(a,b)=>int(a[0]+b[0],a[1]+b[1]),negative=a=>[-a[1],-a[0]],minus=(a,b)=>plus(a,negative(b));
function times(a,b){const v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return int(Math.min(...v),Math.max(...v));}
function quot(a,b){if(b[0]<=0)throw Error('nonpositive divisor');return times(a,int(1/b[1],1/b[0]));}
function expSmall(q){if(Math.max(...q.map(Math.abs))>.15)throw Error('scalar exponent cell too large');
 function evalp(x){let t=1,s=1;for(let k=1;k<=13;k++){t=t*x/k;s+=t;}return s;}
 return [lower(evalp(q[0])-1e-14),upper(evalp(q[1])+1e-14)];}
function expClock(q){let m=1;while(Math.max(...q.map(Math.abs))/m>.1)m*=2;
 let r=expSmall(quot(q,int(m)));while(m>1){r=times(r,r);m/=2;}return r;}
function adjointFoot(z,first,last){
 const I=int,cut=(a,b)=>{const v=[Math.max(a[0],b[0]),Math.min(a[1],b[1])];if(v[0]>v[1])throw Error('empty adjacent material Jacobian');return v;};
 const node=i=>cut(z[i-1].jm,z[i].jm);
 const D=[],ds=[];let lambda=I(0);
 for(let i=last-1;i>=first;i--){
  const c=z[i],{a,b,beta,A,dt}=c,q2=times(I(.5),c.rate);
  const L=minus(q2,times(I(2),times(beta,times(a,b))));
  const M=quot(plus(q2,times(beta,plus(I(1),times(b,b)))),A);
  const g=expSmall(times(dt,L)),eg=hull(I(1),g),source=times(beta,a);
  const lambdaLeft=plus(times(g,lambda),times(dt,times(eg,source)));
  const lambdaRange=plus(times(eg,lambda),times(hull(I(0),dt),times(eg,source)));
  D[i]=minus(times(M,lambdaRange),quot(times(beta,b),A));
  ds[i]=(D[i][0]+D[i][1])*.5;lambda=lambdaLeft;
 }
 let h=times(lambda,z[first].Wb);
 for(let i=0;i<first;i++)h=plus(h,z[i].base);
 for(let i=last;i<z.length;i++)h=plus(h,z[i].base);
 h=plus(h,minus(times(I(ds[last-1]),node(last)),times(I(ds[first]),node(first))));
 for(let i=first;i<last;i++){
  const c=z[i];if(i>first)h=plus(h,times(minus(I(ds[i-1]),I(ds[i])),node(i)));
  h=minus(h,times(c.dt,times(minus(D[i],I(ds[i])),times(c.A,c.Wa))));
 }
 return h;
}
function curve(data,start,forward,branch,initialError=3e-13,clockIntegral=false){
 const {clock,h,M,J,c}=data;
 const controls=[];
 let r=start,Dint=0,peak=0,w45=0,trackError=initialError,logLo=0,logHi=0, jac=int(1),thetaIntegral=int(0),massClock=int(0),massIntegral=int(0);
 const out=x=>Math.abs(x)*1e-12+1e-15;
 const absInterval=(a,b)=>[a<=0&&b>=0?0:Math.min(Math.abs(a),Math.abs(b)),Math.max(Math.abs(a),Math.abs(b))];
 for(let k=0;k<J;k++){
  const j=forward?k:J-1-k,t=j*h,p=getPoly(data,j),F=clock.F,dir=forward?1:-1,step=h*dir,z0=forward?0:1,z1=1-z0;
  function v(z,r){const [u,v,f]=values(p,F,z,r),m=metric(t+h*z,c);return -m[0]*(u+branch*m[4]*v)/f;}
  const g0=v(z0,r),g1=v(.5,r+step*g0/2),g2=v(.5,r+step*g1/2),g3=v(z1,r+step*g2),rnew=r+step*(g0+2*g1+2*g2+g3)/6,g4=v(z1,rnew);
  const l=forward?r:rnew,rr=forward?rnew:r,d0=forward?g0:g4,d1=forward?g4:g0;
  const a=h*d0,b=3*(rr-l)-h*(2*d0+d1),d=-2*(rr-l)+h*(d0+d1);
  const imag=up(.375*(Math.abs(a)+2*1.125*Math.abs(b)+3*1.125**2*Math.abs(d))+1e-13);
  const vbar=up((Math.abs(a)+2*1.125*Math.abs(b)+3*1.125**2*Math.abs(d))/h+1e-10);
  const Z=Math.max(0,2*(M+7)*imag),expup=2**Math.ceil(2*Z);
  const U=normPoly(p[0],1.125),V=normPoly(p[1],1.125),fn=rowNorm(F,0);
  // Complex meridian bounds on |t-t_j| < .019 from the oscillator series:
  // |d/a|<5 and |(d/a)n|<90. Safety margin also covers rounded Hermite jets.
  const jb=warpJetBudget(t,h,c);if(jb.complex>2)throw Error("guarded Taylor polynomial exceeds complex envelope");const werr=up(jb.ray*(6*(U+1e-12)+100*(V+1e-12)));const big=up(expup*(vbar*fn+12*(U+1e-12)+200*(V+1e-12)));
  const tail=up(big*2**(-45)); // truncate the Chebyshev expansion after order 46
  const count=64,co=rootTable(2*count)[0];let samp=0,raderr=0;
  for(let s=0;s<=count;s++){
   const z=s===count?1:(1-co[s])/2,rz=l+z*(a+z*(b+z*d)),dr=(a+z*(2*b+z*3*d))/h;
   const [u,v,f]=values(p,F,z,rz),mer=metric(t+h*z,c),iv=ivMetric(t+h*z,t+h*z,c);
   let ake=Math.max(Math.abs(mer[0]-iv.coef[0][0]),Math.abs(mer[0]-iv.coef[0][1])),ne=Math.max(Math.abs(mer[4]-iv.n[0]),Math.abs(mer[4]-iv.n[1]));
   raderr=Math.max(raderr,ake*(U+5*V)+6*ne*V);
   samp=Math.max(samp,Math.abs(f*dr+mer[0]*(u+branch*mer[4]*v)));
  }
  // The basic unit rotation costs <2e-14, including range reduction for
  // |r|<8; all positive powers here cost <(3e-14)(M+7) in complex modulus.
  // Point evaluations include the three-lift Hermite conversion and Horner.
  const round=up(1e-13*(M+8)*(1+vbar*fn+6*U+100*V)+raderr+3e-12/h);
  const factor=1/(1-.5*(46*pi/(2*count))**2);
  const res=up(factor*(samp+tail+round+werr)+tail+werr+clock.FErr*vbar);
  const [E,lip,vdiff,nhi,utheta,vtheta,early,betaLo,betaHi,nlo]=data.rows[j];
  const dt=up(h), growth=up(dt*lip);if(growth>.2)throw Error('path step');
  trackError=up((trackError+up(dt*up(res+vdiff)))/(1-growth));
  if(clockIntegral){
   const rm=l+.5*(a+.5*(b+.5*d)),mid=values(p,F,.5,rm,true), angleRadius=up(.5*dt*vbar+3e-12);
   const full=(row,ord)=>up(row.reduce((sum,q)=>sum+rowNorm(q,ord),0));
   const spread=(row,mid,k)=>{const time=up(row.reduce((sum,q,i)=>sum+i*rowNorm(q,0),0));
     const norm=full(row,0),der=full(row,1);
     return up(.5*time+angleRadius*der+3e-12*(M+8)*(1+norm+der)+k*trackError);};
   const du=spread(p[0],mid[0],utheta),dv=spread(p[1],mid[1],vtheta),de=early?up(nhi*E):E;
   const uabs=absInterval(mid[0]-du-de-out(mid[0]),mid[0]+du+de+out(mid[0]));
   const vabs=absInterval(mid[1]-dv-out(mid[1]),mid[1]+dv+out(mid[1]));
   const nvLo=Math.max(0,nlo*vabs[0]-de-out(nlo*vabs[0])),nvHi=up(nhi*vabs[1]+de);
   const er1=data.rows[j][10],H0=data.rows[j].slice(11,14),H1=data.rows[j].slice(14,17);
   if(H1.length!==3)throw Error('missing first derivative data');
   const eFirst=early?up(nhi*er1):er1;
   const pbox=[lower(data.p-data.rad),upper(data.p+data.rad)],miv=ivMetric(t-3e-15,t+h+3e-15,c,pbox);
   const nI=[Math.max(0,nlo),nhi],Ai=miv.coef[0],betaI=[betaLo,betaHi];
   const valU=plus(int(mid[0]-du,mid[0]+du),int(-de,de)),valV=int(mid[1]-dv,mid[1]+dv);
   const valNV=plus(times(nI,valV),int(-de,de));
   const eeF=up(clock.FErr+3e-12*(M+8)*(1+rowNorm(F,0))),fmid=int(mid[2]-eeF,mid[2]+eeF);
   function angular(i,Hu){
    const row=p[i],r0=mid[4+i],norm=full(row,1);
    const ugen=up(3e-12*(M+8)*(1+norm)),df=quot(int(r0-ugen,r0+ugen),fmid);
    const tim=up(.5*row.reduce((sum,q,k)=>sum+k*rowNorm(q,1),0)/.65);
    const rTube=up(angleRadius+trackError/.65+5e-12),w2=full(row,2),w3=full(row,3),w4=full(row,4);
    const rcharge=up(3e-12*(M+8)*(1+w2+w3*rTube));
    const t2=up(.5*row.reduce((sum,q,k)=>sum+k*rowNorm(q,2),0));
    const j2=up(Math.min(w2,Math.abs(mid[6+i])+rTube*(Math.abs(mid[8+i])+.5*rTube*w4)+t2+rcharge));
    const j1=up(Math.min(norm,Math.abs(r0)+rTube*j2+tim+w2*rTube+ugen));
    const fmin=Math.max(.65,lower(fmid[0]-rTube*(rowNorm(F,1)+clock.fe1)));
    const h2local=up(j2/(fmin*fmin)+j1*(rowNorm(F,1)+clock.fe1)/(fmin**3));
    const off=up(tim+Math.min(Hu[2],h2local)*(2*angleRadius+trackError));
    return plus(df,int(-off,off));
   }
   const ux=plus(angular(0,H0),int(-eFirst,eFirst)),nvx=plus(times(nI,angular(1,H1)),int(-eFirst,eFirst));
   const qtheta=times(int(2),minus(times(valU,ux),times(valNV,nvx)));
   const ctheta=negative(times(Ai,plus(ux,times(int(branch),nvx))));
   const dtI=int(h-3e-15*h,h+3e-15*h),growth=expSmall(times(times(int(dir),dtI),ctheta)),jn=times(jac,growth);
   thetaIntegral=plus(thetaIntegral,times(dtI,times(betaI,times(qtheta,hull(jac,jn)))));
   jac=jn;
   // For a waist label in true normal angle, the actual material derivative
   // of either characteristic is -v exp(-int beta(1-S)), without a speed jet.
   const au=absInterval(valU[0],valU[1]),av=absInterval(valNV[0],valNV[1]);
   const square=w=>int(w[0]*w[0],w[1]*w[1]);
   const massRate=times(betaI,minus(int(1),minus(square(au),square(av))));
   const clockInc=times(dtI,massRate),nextMass=plus(massClock,clockInc);
   const ce=hull(massClock,nextMass),ex=expClock(forward?negative(ce):ce);
   const bound=data.vmax[j],ve=early?E:(nlo>0?up(E/nlo):2*bound);
   const nvlo=Math.max(0,-valV[1]-ve),nvhi=Math.min(bound,-valV[0]+ve);
   if(nvlo>nvhi)throw Error('empty unscaled physical v interval');
   const weighted=times(betaI,times(qtheta,times(int(nvlo,nvhi),ex)));
   const jm=times(int(nvlo,nvhi),ex),sa=times(int(branch),valNV),sz=times(int(branch),nvx);
   controls[j]={jm,a:plus(valU,sa),b:minus(valU,sa),beta:betaI,rate:miv.q,A:Ai,
     Wa:times(jm,plus(ux,sz)),Wb:times(jm,minus(ux,sz)),base:times(dtI,weighted),dt:dtI};
   massIntegral=plus(massIntegral,times(dtI,weighted));massClock=nextMass;
   let sl=uabs[0]**2-nvHi**2,sh=uabs[1]**2-nvLo**2;
   sl-=out(uabs[0]**2+nvHi**2);sh+=out(uabs[1]**2+nvLo**2);
   const ys=[betaLo*sl,betaLo*sh,betaHi*sl,betaHi*sh];
   const addLo=h*Math.min(...ys),addHi=h*Math.max(...ys);
   logLo=logLo+addLo-out(logLo+addLo)-out(addLo);logHi=logHi+addHi+out(logHi+addHi)+out(addHi);
  }
  peak=Math.max(peak,res);w45=Math.max(w45,tail);Dint=up(Dint+up(h*res));r=rnew;
 }
 let p=getPoly(data,forward?J-1:0),y=values(p,clock.F,forward?1:0,r,true)[3],ye=up(Math.abs(r)*clock.FErr+1e-13*(M+8)*(1+Math.abs(r))*rowNorm(clock.F,0));
 const wr=forward?start:r,wei=forward?initialError:trackError,wp=getPoly(data,0);
 const ev=values(wp,clock.F,0,wr),re=up(data.rows[0][0]+clock.rhoErr+4.2*wei+3e-12*(M+8)*(1+rowNorm(wp[1][0],0)));
 const wrho=int(-ev[1]-re,-ev[1]+re);
 const hderiv=times(forward?wrho:quot(wrho,jac),thetaIntegral);
 const mh=forward?massIntegral:times(expClock(negative(massClock)),massIntegral);
 const scans=[];
 for(const l of [.12,.19,.25,.32,.4,.5])for(const r of [.035,.08,.14,.21]){
  const e=adjointFoot(controls,Math.ceil(l/h),Math.floor((pi/2-r)/h));
  scans.push(forward?e:times(expClock(negative(massClock)),e));
 }
 const best=[Math.max(...scans.map(x=>x[0])),Math.min(...scans.map(x=>x[1]))];
 const hm=[Math.max(mh[0],hderiv[0],best[0]),Math.min(mh[1],hderiv[1],best[1])];if(hm[0]>hm[1])throw Error('two physical Jacobian comparisons disagree');
 return {r,y,ye,trackError,jac,Hderiv:hm,Hmass:mh,Hspeed:hderiv,Hadjoint:best,log:[logLo,logHi],integratedDefect:Dint,maxDefect:peak,maxChebTail:w45};}
function main(){
 const M=Number(process.argv[2]??2048),J=Number(process.argv[3]??4096),c=2/3-.0000993993685275221;
 const d=prep(M,J,c);
 if(d.p!==Number(process.env.GUARDED_P)||d.rad!==Number(process.env.GUARDED_RADIUS))throw Error('mismatched true and finite parameter');
 d.vmax=[];
 for(let i=0;i<J;i++){
   const t=i*d.h,t1=(i+1)*d.h,box=ivMetric(t-3e-15,t1+3e-15,c,int(d.p-d.rad,d.p+d.rad)),r=d.rows[i];
   r[7]=box.coef[2][0];r[8]=box.coef[2][1];
   if(d.rad){
    const mid=ivMetric(t-3e-15,t1+3e-15,c,int(d.p));
    const D=(a,b)=>upper(Math.max(Math.abs(a[1]-b[0]),Math.abs(a[0]-b[1])));
    r[2]=upper(r[2]+D(box.coef[0],mid.coef[0])*r[11]+D(times(box.coef[0],box.n),times(mid.coef[0],mid.n))*r[14]);
   }
 }
 let sup=upper(1.15);
 for(let j=0;j<J;j++){
  const r=d.rows[j],n=r[3],early=r[6],delta=early?upper(n*r[0]):r[0];
  const ux=upper(r[12]+(early?upper(n*r[10]):r[10])),nv=upper(n*r[14]+delta);
  const mer=ivMetric(j*d.h-3e-15,(j+1)*d.h+3e-15,c,[lower(d.p-d.rad),upper(d.p+d.rad)]);
  const rate=upper(mer.coef[0][1]*ux+r[8]*(1+nv*nv)+1e-13);
  sup=upper(sup*expSmall(int(upper(d.h*rate)))[1]);
  if(!(sup<1e5))throw Error('unscaled v envelope');
  d.vmax.push(sup);
 }
 const b0=curve(d,0,false,-1,3e-13,true),left=curve(d,pi/2,true,1,3e-13,true),foot=curve(d,left.r,false,-1,left.trackError,true);
 const logd=minus(foot.log,left.log),D=expClock(logd);
 const second=times(int(2),minus(minus(times(D,left.Hderiv),b0.Hderiv),foot.Hderiv));
 const sl=minus(minus(int(pi-3e-15,pi+3e-15),int(foot.y-foot.ye-foot.trackError,foot.y+foot.ye+foot.trackError)),int(b0.y-b0.ye-b0.trackError,b0.y+b0.ye+b0.trackError));
 console.log(JSON.stringify({M,J,p:d.p,radius:d.rad,symmetricMaterialLift:sl,centerReciprocal:D,conditionalCycleSecond:second,globalV:sup,b0,left,foot}));
}
main();
