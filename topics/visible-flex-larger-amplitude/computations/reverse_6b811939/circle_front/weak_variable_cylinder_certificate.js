'use strict';
// Positivity, monotonicity, and Riemann quadratures give a lower bound for one
// actual shifted pair. Neither angle is obtained by a floating point inversion.
const T=1n<<80n,ceil=(a,b)=>-floor(-a,b);
function floor(a,b){if(b<=0n)throw Error('positive denominator required');const q=a/b;return a<0n&&a%b?q-1n:q;}
const c=(i,j=1n)=>[floor(i*T,j),ceil(i*T,j)],A=(u,v)=>[u[0]+v[0],u[1]+v[1]],S=(u,v)=>[u[0]-v[1],u[1]-v[0]],mul=(u,v)=>{const z=[u[0]*v[0],u[0]*v[1],u[1]*v[0],u[1]*v[1]],l=z.reduce((x,y)=>x<y?x:y),h=z.reduce((x,y)=>x>y?x:y);return[floor(l,T),ceil(h,T)];},inv=u=>{if(u[0]<=0n)throw Error('denominator');return[floor(T*T,u[1]),ceil(T*T,u[0])];},div=(u,v)=>mul(u,inv(v)),m=(n,u)=>mul(c(BigInt(n)),u);
function atanInv(d){let v=c(0n),pow=d;for(let j=0;j<20;j++){const a=c(1n,pow*BigInt(2*j+1));v=j%2?S(v,a):A(v,a);pow*=d*d;}return [v[0],A(v,c(1n,pow*41n))[1]];}
const pi=S(m(16,atanInv(5n)),m(4,atanInv(239n))),P=mul(pi,c(1n,2n)),Z=c(0n),one=c(1n),low=c(1n,5n),hi=c(7n,2n),r=c(47n,100n),d=c(17n,1000n),eps=c(1n,200n);
const mid=div(S(mul(P,div(S(hi,r),S(hi,low))),mul(mul(eps,d),c(1n,2n))),S(one,mul(eps,c(1n,2n)))),H=A(mid,d),lo=S(mid,d);
function smooth(v){const f=x=>{if(x<=0n)return Z;if(x>=T)return one;const t=[x,x];return mul(mul(t,mul(t,t)),A(c(10n),mul(t,A(c(-15n),m(6,t)))));};return[f(v[0])[0],f(v[1])[1]];}
function rho(x){return A(low,mul(S(hi,low),A(mul(S(one,eps),smooth(div(S(x,lo),m(2,d)))),mul(eps,smooth(div(x,H))))));}
function trig(x,odd){const x2=mul(x,x);let v=odd?x:one,z=v;for(let j=1;j<=12;j++){const k=2*j+(odd?1:0);v=mul(mul(v,x2),c(1n,BigInt(k*(k-1))));z=j%2?S(z,v):A(z,v);}const k=26+(odd?1:0);v=mul(mul(v,x2),c(1n,BigInt(k*(k-1))));return[S(z,[0n,v[1]])[0],z[1]];}
function certificate(N=4096){if(!Number.isInteger(N)||N<32||N>65536)throw Error('quadrature budget');const h=mul(P,c(1n,BigInt(N))),target=[c(3n,20n),c(87n,100n)].map(z=>mul(mul(r,P),z)),I=[[0n,0n]],X=[[0n,0n]],Y=[[0n,0n]],ones=k=>mul(h,[BigInt(k)*T,BigInt(k)*T]);let a=rho(Z),sa=trig(Z,1),ca=trig(Z,0);
 for(let j=1;j<=N;j++){const t=ones(j),b=rho(t),sb=trig(t,1),cb=trig(t,0),w=[a[0],b[1]],s=[sa[0],sb[1]],co=[cb[0]>0n?cb[0]:0n,ca[1]];I.push(A(I[j-1],mul(w,h)));X.push(A(X[j-1],mul(mul(w,s),h)));Y.push(A(Y[j-1],mul(mul(w,co),h)));a=b;sa=sb;ca=cb;}
 const boxes=target.map(t=>{let j=0;while(j+1<N&&I[j+1][1]<t[0])j++;let k=j;while(k<N&&I[k][0]<t[1])k++;if(k===N)throw Error('unisolated arc');const x=[X[N][0]-X[k][1],X[N][1]-X[j][0]],y=[Y[j][0],Y[k][1]];return{x,y};});const radUpper=c(253n,1000n),b=boxes[1];if(A(mul(b.x,b.x),mul(b.y,b.y))[1]>=mul(radUpper,radUpper)[0])throw Error('radius bound');const macro=S(boxes[0].x,radUpper),window=div(m(2,mul(hi,S(P,H))),r);
 if(macro[0]<=c(335n,1000n)[1]||window[0]<=c(16n,10n)[1])throw Error('material requirements unresolved');
 const quarter=X[N][0]-Y[N][1];if(quarter<=c(387n,1000n)[1]||window[0]<=P[1])throw Error('quarter-phase mark');const str=x=>(Number(x)/Number(T)).toPrecision(14);return{waistA_upper:X[N][1].toString(),waistB_upper:Y[N][1].toString(),N,quarterLowerDyadic:String(quarter),quarterLowerDisplay:str(quarter),windowMinusQuarterLowerDyadic:String(window[0]-P[1]),macroLowerDyadic:String(macro[0]),scale:'2^80',macroLowerDisplay:str(macro[0]),windowLowerDyadic:String(window[0]),windowLowerDisplay:str(window[0]),radialPairAngles:['3pi/40','87pi/200']};}
module.exports={certificate,interval:{A,S,mul,c,div,T}};