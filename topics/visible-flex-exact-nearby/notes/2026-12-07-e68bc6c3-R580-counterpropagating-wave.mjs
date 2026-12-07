/* Real simultaneous material and angular derivatives, reduced by i!j!. */
import {I,U,Z,add,sub,mul,div,sqrt,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const P=(...v)=>v.map(I).reduce(mul),A=(...v)=>v.map(I).reduce(add),D=(x,y)=>div(I(x),I(y)),power=(x,n)=>P(U,...Array(n).fill(x)),up=x=>toFloat(I(x))[1];
const check=(a,b)=>{if(I(a)[1]>=I(b)[0])throw Error('bound '+up(a)+' versus '+up(b));};
const n=4,F=[1,1,2,6,24],mk=f=>Array.from({length:5},(_,t)=>Array.from({length:5},(_,a)=>t+a<=n?I(f(t,a)):Z));
const C=x=>mk((t,a)=>t+a===0?x:Z),sc=(x,k)=>mk((t,a)=>P(x[t][a],k)),plus=(...v)=>mk((t,a)=>A(...v.map(f=>f[t][a])));
const times=(x,y)=>mk((t,a)=>{let s=Z;for(let i=0;i<=t;i++)for(let j=0;j<=a;j++)s=add(s,P(x[i][j],y[t-i][a-j]));return s;});
const der=(x,i,j)=>mk((t,a)=>t+a+i+j>4?Z:D(P(x[t+i][a+j],F[t+i],F[a+j]),F[t]*F[a]));
function pw(x,lo,s){const z=sc(x,D(1,lo));z[0][0]=Z;let q=C(1),sum=q,k=U;
 for(let j=1;j<=4;j++){q=times(q,z);k=P(k,D(Math.abs(s+1-j),j));sum=plus(sum,sc(q,k));}
 let base=s<0?D(1,lo):x[0][0];if(Math.abs(s*2)%2)base=sqrt(base);
 return sc(sum,power(base,Math.abs(s*2)%2?Math.abs(2*s):Math.abs(s)));}
const weighted=typeof process!=='undefined'&&process.argv.includes('--weighted-p24');
const centered=weighted||typeof process!=='undefined'&&process.argv.includes('--centered-p24');
const cap=(x,k)=>{if(!centered&&x[0][0][1]>I(k)[1])x[0][0]=I(k);return x;},metric=a=>mk((t,j)=>j?Z:D(a[t],F[t]));
const bg=[['1.621','1.890','45.55','1693','88546'],['2.136','2.003','49.51','1822'],['3.368','5.063','164.1'],['95.89','273.8'],['3.190e6']];
const wideBg=[['1.708','2.184','37.431','1101.443','2.66e8'],['2.175','2.765','52.404','5.47e6'],['3.970','9.906','4.93e5'],['37.095','8.23e5'],['9.58e9']];
const w=metric(['1.724','1.90',4,50,70000]),u=metric(['1.1','.93',22,36000,0]),k=metric(['.93',22,36000,0,0]);
const w2=times(w,w),w3=times(w2,w),iw2=pw(w,'.99',-2);
function field(d3,d4){
 const low=['1.36e-8','6.7e-7','.0001',d3,d4];
 const v=mk((t,a)=>D(A(P(weighted?1:centered?'7.4':1,(weighted?wideBg:bg)[t][a]),P(weighted?140:centered?'3.44':1,low[t],72n**BigInt(a))),F[t]*F[a]));
 const p=der(v,1,0),a=der(v,0,1),W=cap(plus(sc(v,2),times(iw2,plus(times(p,p),times(a,a)))),'7.04');
 const b=cap(plus(C(1),times(iw2,plus(der(a,0,1),times(u,p)))),51);
 const ss=cap(plus(C(1),times(iw2,plus(der(p,1,0),times(u,p)))),8),m=cap(times(iw2,plus(der(a,1,0),times(u,a))),'4.3');
 const ib=pw(b,centered?'.45':'.385',-1),iw=pw(W,centered?'.64':'.627',-1),dt=plus(times(ss,b),times(m,m));
 const f=cap(plus(dt,times(k,times(W,iw2))),'.00061'),fw=times(w2,pw(W,centered?'.64':'.627',-1.5));
 const frozen=times(times(w2,pw(W,centered?'.64':'.627',.5)),times(sc(pw(v,'.313',-2),'.25'),times(b,ib)));
 const forcing=plus(times(fw,f),sc(times(frozen,metric([2,'2.238',4000,0,0])),'4.506e-11'));
 const c=cap(times(m,ib),12),h=cap(times(plus(times(u,ss),times(p,times(f,iw))),ib),24);
 const g=cap(plus(sc(times(p,times(dt,times(ib,iw))),2),u),14);
 const l=sc(times(der(W,0,1),iw),'.5'),iq=times(pw(w,'.99',-1),times(ib,pw(W,centered?'.64':'.627',.5)));
 const lg=plus(times(der(b,0,1),ib),l),lap=times(times(iq,iq),plus(der(l,0,1),times(l,l),times(lg,l)));
 const pot=times(times(w3,iq),plus(sc(times(k,times(iw2,pw(W,centered?'.64':'.627',-.5))),2),sc(times(f,pw(W,centered?'.64':'.627',-1.5)),3)));
 const B=plus(sc(plus(der(g,1,0),times(c,der(g,0,1))),'.5'),sc(times(g,g),'.25'),sc(times(h,g),'.5'),times(k,lap),pot);
 const cp=A(centered?c[0][0]:12,iq[0][0]),along=y=>A(y[1][0],P(cp,y[0][1]));
 return {three:P(350,forcing[1][0]),four:P(700,forcing[2][0]),B:B[0][0],DB:along(B),H:h[0][0],DH:along(h)};}
if(weighted){const z=field(107,652002);for(const [key,bound] of [['B','1.33e8'],['H',2700],['DH','1.6e8']])check(z[key],bound);
 console.log(JSON.stringify({B:up(z.B),H:up(z.H),DH:up(z.DH)}));process.exit(0);}
if(centered){const z=field(107,652002);check(z.B,'5.83e12');check(z.H,'1e6');check(z.DH,'5.2e12');console.log(JSON.stringify({B:up(z.B),H:up(z.H),DH:up(z.DH)}));process.exit(0);}
const z=field(0,0);check(z.three,'1.761e7');
const f=field('1.761e7',0);check(f.four,'5.94e14');const glob=field('1.761e7','5.94e14');
for(const [k,v] of Object.entries({B:'8.3e9',DB:'2.8e17',DH:'8.1e9',H:24}))check(glob[k],v);
const l=field(65,0);check(l.four,'3.49e11');const loc=field(65,'3.49e11');
for(const [k,v] of Object.entries({B:'2.04e8',DB:'2.11e14',DH:'4.1e6'}))check(loc[k],v);

const d=I('.0008'),rd=sqrt(d),m=I('.6395'),w0=I(60),wp=I(2000),err=I(1600),ratio=I('1.10');
const d2=A(P(D(4,35),ratio,A(wp,P(w0,A(w0,P(err,d,rd))))),P('.4',ratio,err,rd));
const d1=A(P('.4',w0),P(d,d2)),iv=D(1,sub(U,P(d,d1))),T=I('1.001'),td=P('.4',err,T);
const dp=A(P('1.5',d2),P(w0,d1),P(A(1,P(d,d1)),err,rd));
const p2=A(P(2,d2),P(3,power(d1,2),power(iv,4)),P(td,rd,power(iv,2)));
const pp=A(P(T,err,rd,power(iv,2)),P(2,T,dp,power(iv,3)),P('.8',w0,A(P(td,d,rd,power(iv,3)),P(3,d1,power(iv,4)))),P('.8',wp));
const zc=A(pp,P(2,p2)),N=I(3000000),dv=P(2,'1.60',D(5,36),A(D(P(D(4,3),50000),power(m,3)),D(P(12,42,42),power(m,4))));
const ir=I('3.573'),rl=I(90000);
const pole=P(D(5,18),power(D('3.142',2),3));
const outer=A(P(ir,A(P('4.121e9',rl),P('1.90','2.282e15'),'.680e15')),D(P('1.56',pole,2),power(P('.49',d,rd),3)));
const c1=D(P('2.646',A('2.389211','10.643272')),P(2,rd)),c2=D(P('1.5',A('6.084563','.387734')),P(d,rd)),cw=D(P('1.453','1.00001',D(5,54)),'.49');
const sizes=[[60,'2.82e-10'],[61,'1.78e-10'],[62,'1.12e-10'],[63,'7.1e-11'],[64,'4.5e-11'],[65,'2.82e-11']];
function raw(j,t){
 const J=I(2n**BigInt(j)),x=I(t),ll=log(D(d,x));
 const bint=A(P('2.11e14',log(D('.000019',x))),P('2.8e17',log(D(d,'.000019'))));
 const inner=A(P(D(ir,2),A(P(A('3e5',P(N,rl)),ll),bint,D(A(P(D(5,16),zc),P(11,N)),x))),P(dv,ll),P(2000,d));
 const tvar=A(D(54000,x),P(2,inner),outer),ibp=D(tvar,P(6,sqrt(I('.30')),J));
 const rx=sqrt(D(x,d)),root=A(P('2.646',A('2.389211','10.643272'),rx),P(A('6.084563','.387734'),power(rx,3)));
 const omitted=P(D(2,3),A(power('1.89001',2),power('1.453',2)),root);
 const wave=A(P(D(cw,J),A(D(c1,x),P(c2,ll))),P(1918,A(D(10,power(J,2)),D(cw,P(J,d,rd)))));
 return A(omitted,P(D(2,3),A('1.89001','1.453'),wave),D(ibp,3));}
const rows=sizes.map(([n,t])=>[n,t,up(raw(n,t))]);
const B=I(1360),single=I(700),L=I('1e8'),K=I(1000000),J=I(2n**62n);
check(D(A(1,D('1.89','.59')),2),'2.102');
check(A(D(P('2.102',1918),3),P('6.284','.708')),B);
check(D(A(D(P('2.102',1918),2),P('9.425','.708')),3),single);
check(D(P(2,A(L,'.708')),J),D('.09615',K));
check(P(A(1,single),B,10),P('1e-11',J));
// Two Fourier tails by geometric summation, using log(1/(1-exp(-r)))<9.
check(A(P(44,log(I(10))),2,9,P('-.00016',K)),P(-12,log(I(10))));
const c=raw(62,'1.12e-10'),e=I('.35'),trunc=I('1e-9');
const ch=A(c,P(A(D(1,sqrt(I(3))),D(P('3.142',A(L,'.708')),J)),e),trunc);
const off=A(B,c,P(D(2,sqrt(I(3))),e),trunc),dg=sub(P(4,L),off);
const margin=sub(I('.5714555'),A(ch,D(power(off,2),dg)));
const norm=D(power(A(U,D(off,dg)),2),margin);check(norm,5);
console.log(JSON.stringify({absolute:up(glob.DB),local:up(loc.DB),rows,inverseIfPolarSumBelowPoint35:up(norm)}));
