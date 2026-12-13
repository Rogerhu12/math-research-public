// The trial recurrence through anchor() is from the original diagonal-strip
// script at 311e24d202de. This fixes the tested input if the strip is redesigned.
'use strict';
const {sqrt,abs,min,max}=Math,pi=3.141592653589793;
const ell=4.318005, u0=0.5767754, A=.46, d=1.62, T=1.4;
const directions=[[0.0991853,-1.161362],[0.4186126,-0.8668884],[0.4865937,-0.1566946],[0.6510913,0.2783698],[0.8682623,0.3375672],[1.2373114,0.9358771],[1.3628714,1.3127428],[1.2756319,1.1542059],[1.1222264,0.9965958]];
const guide=[
[0.8472912,0.9285264,0.9839725,0.9191962,0.9596915,0.6933422,0.3516829,0.2555135,0.2632416],
[0.9486555,0.7749996,0.8969635,0.8009481,0.9451618,0.6157914,0.4870933,0.3268138,0.1762699],
[0.9122224,0.8121084,0.809812,0.7267216,0.7479389,0.5961218,0.5151668,0.3780149,0.2378479],
[0.8783126,0.829823,0.7107574,0.6039053,0.5910134,0.5821997,0.5315964,0.435214,0.304041],
[0.890974,0.788314,0.5732971,0.4666959,0.4927156,0.5294309,0.5520188,0.5100549,0.3650523],
[0.8960501,0.745303,0.4474603,0.3274493,0.3631915,0.4486857,0.562915,0.5938234,0.4628524],
[0.891275,0.6977056,0.3306325,0.1892617,0.2028519,0.3474217,0.5749436,0.6789893,0.5846821],
[0.8631891,0.6723341,0.1834094,0.0169911,0.0537713,0.30496,0.5602865,0.7283238,0.7256488],
[0.8148499,0.6805405,0.1163602,-0.2060106,-0.2220667,0.3630277,0.5550875,0.726489,0.8981134],
[0.9662629,0.7610702,-0.0294184,-0.4208976,-0.4107286,0.3527189,0.7221368,0.8112345,0.8754084],
[0.9829607,0.7570224,-0.221794,-0.6198296,-0.5581072,0.296744,0.7962787,0.891694,0.9249116],
[0.9826981,0.7530368,-0.4046599,-0.8400985,-0.7492924,0.2846051,0.8882148,0.9528924,0.9630357],
[0.9890784,0.8368492,-0.697236,-0.986269,-0.9857672,0.32602,0.9843447,0.9858347,0.9879075]];
function sin(a){if(Math.abs(a)>3.2)throw Error('sine domain');let x=-a*a;return a*(1+x*(1/6+x*(1/120+x*(1/5040+x*(1/362880+x*(1/39916800+x*(1/6227020800+x*(1/1307674368000+x*(1/355687428096000+x*(1/121645100408832000+x*(1/51090942171709440000+x*(1/25852016738884976640000+x/15511210043330985984000000))))))))))))}
function cos(a){if(Math.abs(a)>3.2)throw Error('cosine domain');let x=-a*a;return 1+x*(1/2+x*(1/24+x*(1/720+x*(1/40320+x*(1/3628800+x*(1/479001600+x*(1/87178291200+x*(1/20922789888000+x*(1/6402373705728000+x*(1/2432902008176640000+x*(1/1124000727777607680000+x*(1/620448401733239439360000+x/403291461126605635584000000))))))))))))}

const plus=(v,w,l=1)=>[v[0]+l*w[0],v[1]+l*w[1],v[2]+l*w[2]],mul=(v,l)=>[v[0]*l,v[1]*l,v[2]*l],dot=(v,w)=>v[0]*w[0]+v[1]*w[1]+v[2]*w[2];
const C=directions.map(([a,p])=>({a,p,F:cos(p),G:sin(p),b:ell/9*sin(a-p),h:ell/9*cos(a-p)}));
const dd=v=>dot(v,v), norm=v=>sqrt(dd(v));
function sinc(a){const x=-a*a;return 1+x*(1/6+x*(1/120+x*(1/5040+x*(1/362880+x*(1/39916800+x/6227020800)))))}
function cosc(a){const x=-a*a;return a*(1/2+x*(1/24+x*(1/720+x*(1/40320+x*(1/3628800+x*(1/479001600+x/87178291200))))))}
function step([X,U,E,N],i,k,f=1){
 let {F,G,b,h}=C[i];h*=f;
 let p=plus(mul(U,F),E,G),q=plus(mul(E,F),U,-G),a=h*k,z=sin(a),c=cos(a),p1=plus(mul(p,c-1),N,z);
 return [plus(plus(plus(X,p,h*sinc(a)),q,b*f),N,h*cosc(a)),plus(U,p1,F),plus(E,p1,G),plus(mul(N,c),p,-z)]
}
const nq=4096,cos2=Array.from({length:nq},(_,i)=>cos(pi/2*(i+.5)/nq)**2);
function data(β){let c=cos(β),s=sin(β),w=0;for(let i=0;i<nq;i++)w+=sqrt(1-c*c*cos2[i]);w*=pi/(2*nq);
 let v=[[A+T*s/β+c*u0,.47,-w-s*(d-u0)],[c,0,s],[0,1,0],[-s,0,c]];
 return {β,c,s,w,v}
}
function res(D,k,check=false){
 let v=D.v;
 for(let i=0;i<9;i++)v=step(v,i,k[i]);
 let [X,,,N]=v;
 if(check&&N[0]+N[1]>-1.4)throw Error('axis');
 return [(X[0]-X[1])/sqrt(2),X[2],(N[0]-N[1])/sqrt(2),N[2]]
}
function jac(D,k){const δ=.001;
 return k.map((t,i)=>{let a=k.slice(),b=k.slice();a[i]+=δ;b[i]-=δ;let y=res(D,b);return res(D,a).map((q,j)=>(q-y[j])/(2*δ))})
}
function solve(A,b){let n=b.length;for(let i=0;i<n;i++){let v=A[i],z=b[i];for(let j=i+1;j<n;j++){let w=A[j],m=w[i]/v[i];if(!m)continue;for(let k=i+1;k<n;k++)w[k]-=m*v[k];b[j]-=m*z}}for(let i=n-1;i>=0;i--){let v=A[i];for(let j=i+1;j<n;j++)b[i]-=v[j]*b[j];b[i]/=v[i]}return b}

function invGram(J){
 let g=J[0].map((_,i)=>J[0].map((_,t)=>J.reduce((a,v)=>a+v[i]*v[t],0))),h=g.map((v,j)=>solve(g.map(q=>q.slice()),g.map((_,u)=>+(u===j))));
 return J.map(v=>h.map(w=>v.reduce((a,q,i)=>a+q*w[i],0)))
}
const bound=a=>max(...a.map(abs)),l1=a=>a.reduce((s,t)=>s+abs(t),0);
function anchor(f){
 let D=data(.01+1.37*f),i=min(11,Math.floor(12*f)),x=12*f-i;
 let k=guide[i].map((v,h)=>v+x*(guide[i+1][h]-v));
 for(let it=0;it<4;it++){
  let q=res(D,k),R=invGram(jac(D,k));
  k=k.map((v,h)=>v-R[h].reduce((s,z,j)=>s+z*q[j],0))
 }
 let J=jac(D,k),R=invGram(J);
 let E=bound(res(D,k,true))+5e-8,B=0;
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)B=max(B,abs(J.reduce((s,v,h)=>s+v[i]*R[h][j],0)-(i===j?1:0)));
 if(!(B<1e-8&&bound(k)<1.015&&R.every(v=>l1(v)<200)&&E<6e-8))throw Error('anchor '+JSON.stringify({f,k,E,B}));
 return {D,k,R,E};
}


function model(t,r,n){
  const {D,k}=anchor(t),{c,s,w,β}=D,m=4096,u=11*pi/48;
  let b=0;
  for(let i=0;i<m;i++)b+=sqrt(1-(c*cos(u*(i+.5)/m))**2);
  const q=[A+T*s/β+c*(d+sin(u)),0,-w+b*u/m],y=c*cos(u);
  const M=[-sqrt(1-y*y),0,y];
  let low=k.slice(0,4).map(v=>max(-1.118,v-r)),high=k.slice(0,4).map(v=>min(1.118,v+r));
  function grid(v,j,visit){
    if(j===4){let B=plus(q,v[0],-1);visit(B,v[3],M);return}
    for(let p=0;p<=n;p++)grid(step(v,j,low[j]+(high[j]-low[j])*p/n),j+1,visit)
  }
  let erN=0,erX=0,er2=0,piece=0;
  for(let j=0;j<4;j++){
    let di=(4-j)*ell/9,ang=C[j].h*(high[j]-low[j])/n;
    erN+=ang*ang/8;
    erX+=ang*ang*di/8;
    er2+=ang*ang*di*di/8;
    piece+=ang*di/2
  }
  return {grid:f=>grid(D.v,0,f),erN,erX,er2,piece}
}
function test(r,n,P=.10,Q=.28,g=.69,h=.71){
 let X=model(0,r,n),Y=model(1,r,n),lo=30,hi=0;
 const R=.895;
 X.grid(B=>lo=min(lo,norm(B)));
 let cost=X.erX+X.er2/(lo-X.piece);
 let u=(lo-cost-.0001)/R/2;
 function m(x){return (cos(2*x)-cos(h+x))/(4*sin(2*x))}
 function val(x){return sin(x+h)*(1-cos(h-x))/4+m(x)*sin(x)**2}
 let a=g/m(P)-1,b=g/m(Q)-1,upper=0,ddmin=1e6;
 let lower=2*sin(h)+val(P)+val(Q);
 Y.grid((B,N,M)=>{
   hi=max(hi,norm(B));
   let s=dot(B,N),t=dot(B,M),z=dot(M,N),f=a*b-z*z;
   ddmin=min(ddmin,f);
   upper=max(upper,g+(dd(B)+(b*s*s+a*t*t+2*z*s*t)/f)/(4*g*R*R))
 })
 let rho=Y.erX/R+2*m(P)*Y.erN;
 return {r,n,h,a,b,lo,hi,cost,u,piece:X.piece,upper,ddmin,rho,lower,loss:lower-upper-rho}
}
function boxTest(){
 const result=test(.161,12,.10,.28,.69,.712);
 if(!(result.lo>1.27489 && result.cost<.000046 && result.u>.71214 &&
    result.a>.87 && result.b>3.88 && result.ddmin>2.67 &&
    result.lower>1.37329 && result.upper<1.37244 && result.rho<.000052))
   throw Error(JSON.stringify(result))
 return result;
}
if(typeof module!=='undefined' && require.main===module)console.log(JSON.stringify(boxTest()));
