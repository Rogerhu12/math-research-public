
import {calculate} from './2026-12-05-a95a6ced-frozen-waist-integer-fourier.mjs';
import {beginRun,rk,slope,hermite,metric,ivMetric,rootTable,rowNorm,warpJetBudget} from './2026-12-05-a95a6ced-guarded-negative-zero-residual.mjs';
const pi=Math.PI,eps=Number.EPSILON;
const up=x=>x*(1+20*eps)+1e-285;
function circle(r){
 if(Math.abs(r)>8)throw Error('angular range');
 let nr=Math.round(4*r/pi),x=2*r-nr*(pi/2),z=-x*x,t=x,u=1,s=t,c=u;
 for(let k=1;k<=10;k++){t*=z/((2*k+1)*(2*k));u*=z/((2*k-1)*(2*k));s+=t;c+=u;}
 switch((nr%4+4)%4){case 0:return [c,s];case 1:return [-s,c];case 2:return [-c,-s];default:return [s,-c];}}
function values(p,F,z,r,theta=false){
 const [cs,sn]=circle(r);
 let u=0,v=((p[1][3][0]*z+p[1][2][0])*z+p[1][1][0])*z+p[1][0][0],f=F[0],lift=f*r,c=1,s=0,limit=p[0][0].length-1,a=p[0],b=p[1];
 for(let k=1;k<F.length;k++){
  const nc=c*cs-s*sn,ns=s*cs+c*sn;c=nc;s=ns;
  f+=2*F[k]*c;if(theta)lift+=F[k]*s/k;
  if(k<=limit){u-=2*s*(((a[3][k]*z+a[2][k])*z+a[1][k])*z+a[0][k]);v+=2*c*(((b[3][k]*z+b[2][k])*z+b[1][k])*z+b[0][k]);}
 }return [u,v,f,lift];
}
function normPoly(p,R){
 let total=0;for(let j=0;j<p.length;j++)total+=rowNorm(p[j],0)*R**j;return up(total);}
function prep(M,J,c){
 let w=calculate(17),g=beginRun(M,J,c,w),state=g.state,h=g.h,clock=g.clock,block=16;
 let anchors=[state];
 for(let i=0;i<J;i++){if(i)state=rk(state,clock.grid,i*h,h,c);if((i+1)%block===0)anchors.push(state);}
 return {anchors,clock,h,M,J,c,block,active:-1};}
function getPoly(data,i){
 const {block,h,clock,c,anchors}=data,base=Math.floor(i/block)*block;
 if(data.active!==base){
   let state=anchors[base/block],states=[state],slopes=[base?slope(state,clock.grid,(base-1)*h+h,c):null];
   for(let j=base;j<Math.min(data.J,base+block);j++){
    if(j)state=rk(state,clock.grid,j*h,h,c);states.push(state);slopes.push(slope(state,clock.grid,j*h+h,c));
   }
   data.active=base;data.states=states;data.slopes=slopes;
 }
 const j=i-base,{states,slopes}=data;
 if(i===0){return states[0].map(r=>[r,...Array.from({length:3},()=>new Float64Array(r.length))]);}
 return hermite(states[j],states[j+1],slopes[j],slopes[j+1],h);}
function curve(data,start,forward,branch){
 const {clock,h,M,J,c}=data;
 let r=start,Dint=0,peak=0,w45=0;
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
  peak=Math.max(peak,res);w45=Math.max(w45,tail);Dint=up(Dint+up(h*res));r=rnew;
 }
 let p=getPoly(data,forward?J-1:0),y=values(p,clock.F,forward?1:0,r,true)[3],ye=up(Math.abs(r)*clock.FErr+1e-13*(M+8)*(1+Math.abs(r))*rowNorm(clock.F,0));
 return {r,y,ye,integratedDefect:Dint,maxDefect:peak,maxChebTail:w45};}
function main(){
 const M=Number(process.argv[2]??1024),J=Number(process.argv[3]??2048),c=2/3-.0000993993685275221+Number(process.argv[4]??0);
 const d=prep(M,J,c),b0=curve(d,0,false,-1),left=curve(d,pi/2,true,1),foot=curve(d,left.r,false,-1);
 console.log(JSON.stringify({M,J,c,b0,left,foot,b1MinusB0:pi-foot.y-b0.y,angleConversionError:foot.ye+b0.ye}));
}
main();
