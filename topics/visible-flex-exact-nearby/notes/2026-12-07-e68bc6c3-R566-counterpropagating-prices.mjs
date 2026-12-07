// Nonnegative majorants of normalized (time,physical angle) jets through order four.
// The interval is the entire true negative annulus.
const n=4, ids=[];for(let d=0;d<=n;d++)for(let t=0;t<=d;t++)ids.push([t,d-t]);
const make=f=>Array.from({length:n+1},(_,t)=>Array.from({length:n+1},(_,a)=>t+a<=n?f(t,a):0));
const scalar=v=>make((t,a)=>t+a===0?v:0),scale=(p,c)=>make((t,a)=>p[t][a]*c),add=(...p)=>make((t,a)=>p.reduce((s,x)=>s+x[t][a],0));
function mul(x,y){return make((t,a)=>{let h=0;for(let s=0;s<=t;s++)for(let b=0;b<=a;b++)h+=x[s][b]*y[t-s][a-b];return h;});}
const center=process.argv.includes('--centered-complex');
const broad=center||process.argv.includes('--broad-complex');
const complex=broad||process.argv.includes('--complex-envelope');
const cap=(x,b)=>{if(complex)return x;x[0][0]=Math.min(x[0][0],b);return x;};
function power(x,lower,index){
 const y=scale(x,1/lower);y[0][0]=0;let yk=scalar(1),w=1,p=scalar(1);
 for(let j=1;j<=n;j++){w*=Math.abs(index-j+1)/j;yk=mul(yk,y);p=add(p,scale(yk,w));}
 return scale(p,index>0?x[0][0]**index:lower**index);
}
const fac=[1,1,2,6,24],der=(p,dt,da)=>make((t,a)=>t+a+dt+da>n?0:p[t+dt][a+da]*fac[t+dt]/fac[t]*fac[a+da]/fac[a]);
const background=[[1.621,1.890,45.55,1693,88546],[2.136,2.003,49.51,1822],[3.368,5.063,164.1],[95.89,273.8],[3.190e6]];
const metric=v=>make((t,a)=>(a===0?v[t]:0)/fac[t]);
const w=metric([1.724,1.90,4,50,70000]),u=metric([1.1,.93,22,36000,0]),k=metric([.93,22,36000,0,0]);
const iw2=power(w,.99,-2),w2=mul(w,w),w3=mul(w2,w);
function fields(d3,d4){
 const o=[1.36e-8,6.7e-7,.0001,d3,d4],v=make((t,a)=>((center?7.4:broad?2.3:complex?1.6:1)*background[t][a]+(center?1.2:broad?1.08:complex?1.05:1)*o[t]*9**a)/(fac[t]*fac[a]));
 const p=der(v,1,0),a=der(v,0,1);
 const W=cap(add(scale(v,2),mul(iw2,add(mul(p,p),mul(a,a)))),7.04);
 const C=cap(add(scalar(1),mul(iw2,add(der(a,0,1),mul(u,p)))),51);
 const S=cap(add(scalar(1),mul(iw2,add(der(p,1,0),mul(u,p)))),8);
 const M=cap(mul(iw2,add(der(a,1,0),mul(u,a))),4.3);
 const invC=power(C,complex?.45:.385,-1),invW=power(W,complex?.64:.627,-1);
 const det=add(mul(S,C),mul(M,M)),F=cap(add(det,mul(k,mul(W,iw2))),.00061);
 const fw=mul(w2,power(W,complex?.64:.627,-1.5));
 const frozen=mul(mul(w2,power(W,complex?.64:.627,.5)),mul(scale(power(v,.313,-2),.25),mul(C,invC)));
 const Z=metric([2,2.238,4000,0,0]),err4=2.646*(2*mul(fw,F)[2][0]+2.136e-9*2*mul(frozen,Z)[2][0])/.020;
 const c0=cap(mul(M,invC),12),H=cap(mul(add(mul(u,S),mul(p,mul(F,invW))),invC),24);
 const g=cap(add(scale(mul(p,mul(det,mul(invC,invW))),2),u),14);
 const La=scale(mul(der(W,0,1),invW),.5),La2=der(La,0,1);
 const Qinv=mul(power(w,.99,-1),mul(invC,power(W,complex?.64:.627,.5)));
 const Qlog=add(mul(der(C,0,1),invC),La);
 const L=mul(mul(Qinv,Qinv),add(La2,mul(La,La),mul(Qlog,La)));
 const V=mul(mul(w3,Qinv),add(scale(mul(k,mul(iw2,power(W,complex?.64:.627,-.5))),2),scale(mul(F,power(W,complex?.64:.627,-1.5)),3)));
 const B=add(scale(add(der(g,1,0),mul(c0,der(g,0,1))),.5),scale(mul(g,g),.25),scale(mul(H,g),.5),mul(k,L),V);
 const cplus=(broad?c0[0][0]:12)+Qinv[0][0],along=x=>x[1][0]+cplus*x[0][1];
 const err3=2.646*(mul(fw,F)[1][0]+2.136e-9*mul(frozen,Z)[1][0])/.020;return {lowThree:err3,lowFour:err4,B:B[0][0],alongB:along(B),H:H[0][0],alongH:along(H),cplus};
}
if(center){const b=fields(6.655e6,8.187e13);if(!(b.B<5.83e12&&b.H<1e6&&b.alongH<5.2e12))throw Error('centered strip budget');console.log(JSON.stringify({B:b.B,H:b.H,alongH:b.alongH}));process.exit(0);}
if(broad){
 const b=fields(6.655e6,8.187e13);
 if(!(b.B<2.48e10&&b.H<31000&&b.alongH<2.61e10))throw Error('wide strip budget');
 console.log(JSON.stringify({B:b.B,H:b.H,alongH:b.alongH}));
 process.exit(0);
}
if(complex){const b=fields(6.655e6,8.187e13);if(!(b.B<8.34e9&&b.H<10600))throw Error('strip budget'); console.log(JSON.stringify({B:b.B,H:b.H}));process.exit(0);}
const zero=fields(0,0),d3=zero.lowThree*1.00000001+1,first=fields(d3,0),second=fields(d3,first.lowFour*1.00000001+1);
console.log(JSON.stringify({zero,first,second}));

function price(power,t0=1e-9){const J=2**power,d=.0008,mins=.00175;const mu=2, qs=22,qss=36000,h=24,hp=3.03e9,b=3.21e9,bp=3.75e16,rl=80060,ir=3.573;
 const P=[0,b,qss/4+h*qs/4,5*qs*qs/16],P1=[0,bp,(hp*qs+h*qss)/4+b*qs,qs*qss*(.5+10/16)+h*qs*qs/2,15*qs**3/16];
 function pr(array,q){return array.reduce((m,v,i)=>m+v/q**i,0)}
 function int(array){return array.reduce((m,v,i)=>m+(i===0?(d-t0):i===1?Math.log(d/t0)/2:1/(2**i*(i-1)*t0**(i-1)))*v,0)}
 const pole=5/18*(3.142/2)**3, pref=5/36*(3.142/2)**2;
 const innerDerivative=ir*(int(P1)+int([0,0,38/4])+rl*int(P))+pole*11/(3*.49**3*t0**3);
 const exteriorDerivative=ir*(2.73e15/4+1.56*(pr(P1,mins)+rl*pr(P,mins)))+1.56*pole*2/(.49*d**1.5)**3;
 const end=ir*pr(P,2*t0)+pref/(.49**2*t0**3);
 const totalDerivative=2*innerDerivative+exteriorDerivative+2*end;
 const ibp=totalDerivative/(6*Math.sqrt(.31)*J);
 const root=(2.389211+10.643272)*Math.sqrt(t0/d)+(6.084563+.387734)*(t0/d)**1.5;
 const rootRaw=2/3*(1.89001**2+1.452**2)*root;
 const smin=.49*t0**1.5;
 const errWave=10/J**2+1.453*1.00001*(5/18)/(3*J*smin);
 const extRaw=2/3*(1.89001+1.452)*1847.842*errWave;
 const antiRaw=(2/3)*2*ibp;
 return {power,t0,totalDerivative,ibp,root,rootRaw,extRaw,antiRaw,raw:extRaw+antiRaw+rootRaw};}
console.log(JSON.stringify(price(108,1e-9)));

function current(power,t0){const J=2**power,d=.0008,m=.6395,B=42,C=50000,iro=3.573;
 const w=12,wp=270,e=1600,k=1.02,d2=4/35*k*(wp+w*(w+e*d**1.5))+.4*k*e*Math.sqrt(d),d1=.4*w+d*d2,inv=1/(1-d*d1);
 const T=1.001,td=.4*e*1.001,dp=1.5*d2+d1*w+(1+d*d1)*e*Math.sqrt(d);
 const P2=2*d2+3*d1*d1*inv**4+td*Math.sqrt(d)*inv**2;
 const Pp=T*e*Math.sqrt(d)*inv**2+2*T*dp*inv**3+.8*w*(td*d**1.5*inv**3+3*d1*inv**4)+.8*wp;
 const zc=Pp+2*P2,rootP=1100,fac=16;
 const ds=2*((4/3)*C/m**3+12*B**2/m**4)*1.52*5/36;
 const log=Math.log(d/t0),bint=1.13e14*Math.log(.000019/t0)+3.75e16*Math.log(d/.000019);
 const id=iro/2*((2e4+rootP*80060)*log+bint+(5*zc/16+11*rootP)/t0)+ds*log+2000*d;
 const q=.00175,qs=22,qss=36000,h=24,hp=4.1e6,bb=2.04e8,bp=1.13e14,rl=80060,ir=3.573;
 const P=[0,bb,qss/4+h*qs/4,5*qs*qs/16],P1=[0,bp,(hp*qs+h*qss)/4+bb*qs,qs*qss*(.5+10/16)+h*qs*qs/2,15*qs**3/16],pr=(v,q)=>v.reduce((m,a,k)=>m+a/q**k,0);
 const pole=5/18*(3.142/2)**3,ed=ir*(2.73e15/4+1.56*(pr(P1,q)+rl*pr(P,q)))+1.56*pole*2/(.49*d**1.5)**3;
 const refinedExterior=Math.min(ed,ir*(4.121e9*rl+2.282e15+.680e15)+1.56*pole*2/(.49*d**1.5)**3); const boundary=2*7000/t0;const derivative=boundary+2*id+refinedExterior;
 const ibp=derivative/(6*Math.sqrt(.31)*J);
 const root=(2.389211+10.643272)*Math.sqrt(t0/d)+(6.084563+.387734)*(t0/d)**1.5;
 const rootRaw=2/3*(1.89001**2+1.452**2)*root;
 // Compare the directed graph evaluation using the action accumulated in each collar,
 // keeping its t^-1/2 and t^1/2 mass envelopes separate.
 const M=3.344,cc=1.453*1.00001*(5/54)/.49;
 const c1=(2.389211+10.643272)/(2*Math.sqrt(d)),c2=1.5*(6.084563+.387734)/d**1.5;
 const tc=(cc/(J*M))**(2/3);
 const waveInt=3*c1*M**(2/3)*(cc/J)**(1/3)+c2*cc/J*(2/3+Math.log(d/tc))+1847.842*(10/J**2+cc/(J*d**1.5));
 const nonPlane=2/3*(1.89001+1.452)*waveInt;
 const raw=rootRaw+nonPlane+(2/3)*.5*ibp;
 return {power,t0,d2,d1,P2,Pp,zc,id,ed,derivative,ibp,rootRaw,nonPlane,raw};}
for(const n of [59,60,64])console.log(JSON.stringify(current(n,3e-12)));
