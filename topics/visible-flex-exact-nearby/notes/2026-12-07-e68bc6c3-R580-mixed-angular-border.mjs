/* Directed complete comparisons and dyadic sieve at the true R580 field. */
import {I,U,ONE,add,sub,mul,div,sqrt,scale,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const A=(...v)=>v.map(I).reduce(add),P=(...v)=>v.map(I).reduce(mul),D=(a,b)=>div(I(a),I(b)),S=x=>sqrt(I(x));
const upper=x=>toFloat(I(x))[1],lower=x=>toFloat(I(x))[0];
const cuts=[2**22,2**23,2**26,2**62],H=cuts[3],L=cuts[0];
const thresholds=[250000,24000,4096],e=I('9.383'),eh=I('.000632'),B=I('1360.00000000001'),s=I(700),b=I('2.23');
const X=P('1.21582','1.21582',1918),Y=P('1.21582',9810),eps=I('1e-15');
const edge=n=>3n*BigInt(n)/10n-950000n;
if(upper(A(log(I(4)),P(63,log(I(10))),-152))>=0)throw Error('edge tail');
function repeated(a,b){
 const x=D(1,3n*edge(a)),y=D(1,3n*edge(b)),best=a>b?x:y;
 return P('.66666801',A(D(P(X,X,best),2),D(P(X,X,X,x,y),6),P(130,Y,Y,A(P(X,x),eps),A(P(X,y),eps)),'.000001'));
}
const V=n=>A(10000,P(3,repeated(n,L)));
function raw(a,b){
 const first=a===H&&b===H?'.155033':a===H||b===H?'.807933':4700;
 const mix=A(D(P('.817',e,V(Math.min(a,b))),L),D(P(e,e,A(D(V(L),L),1)),L));
 const caps=a===H&&b===H?P('.578',eh):P('1.155',e);
 return A(first,repeated(a,b),mix,caps,'1e-10');
}
const eta0=A(D(A(P(A(s,b),B),P(2,s,b)),sub(I(L),s)),D(P(2,b,b,b),P(3,L,L)),'1e-9');
const inflated=(a,b)=>A(raw(a,b),eta0,D(P(s,A(...cuts.map(i=>raw(i,b)))),sub(I(L),s)));
const max=(a,b)=>[(a[0]>b[0]?a:b)[0],(a[1]>b[1]?a:b)[1]];
const d=thresholds.map(t=>I(4*t)),G=cuts.slice(0,3);
const rowSums=G.map((i,k)=>A(...G.map((j,p)=>D(A(B,max(inflated(i,j),inflated(j,i))),S(P(d[k],d[p]))))));
const rho=rowSums.reduce(max),d1=I('1e12'),Hlo=sub(I(2n**62n),I(1000000));
const g0=sub(D('.09615',1e6),D(A(4096,'.708'),H));
if(lower(P(4,Hlo,sub(g0,D('.708',Hlo))))<=1e12)throw Error('strong neighbor');
function cross(reverse){
 return A(D(B,S(d1)),S(A(...G.map((j,p)=>{const x=reverse?inflated(j,H):inflated(H,j);return D(P(x,x),d[p]);}))));
}
const cEG=cross(false),cGE=cross(true),invG=D(1,sub(U,rho));
const margin=sub(sub(I('.5714555'),inflated(H,H)),P(cEG,cGE,invG));
const dm=d[2],inv=A(D(invG,dm),D(P(A(1,D(P(cEG,invG),S(dm))),A(1,D(P(cGE,invG),S(dm)))),margin));
if(lower(margin)<=.1283||upper(inv)>=7.86)throw Error('Schur margins');
const abs=x=>x<0n?-x:x,ceil=(a,b)=>(a+b-1n)/b,mod=(a,q)=>(a%q+q)%q;
const a=add(U,div(add(I(-1114),scale(sqrt(I(3)),3)),I(1693)));
function convergent(M){let b=(a[0]+a[1])/2n,c=ONE,p0=0n,q0=1n,p1=1n,q1=0n;
 for(;;){const k=b/c, p=k*p1+p0,q=k*q1+q0;if(q>M)return [p1,q1];[p0,p1,q0,q1]=[p1,p,q1,q];[b,c]=[c,b%c];}}
function inverse(p,q){let b=p,c=q,s=1n,t=0n;while(c){const k=b/c;[b,c,s,t]=[c,b-k*c,t,s-k*t];}if(b!==1n)throw Error('not coprime');return mod(s,q);}
function count(M,N,T){const [p,q]=convergent(M),inv=inverse(p,q),B=I('.708')[1],diff=(a[0]*q-p*ONE),dif2=(a[1]*q-p*ONE),er=abs(diff)>abs(dif2)?abs(diff):abs(dif2);
 const W=ceil(2n*q*(BigInt(T)*ONE+B)+2n*N*M*er,M*ONE)+1n;
 let n=0;const bl=I('.69235791178')[0],bh=I('.70735567359')[1],tt=BigInt(T)*ONE;
 for(let r=-W;r<=W;r++){if((q+r)%2n)continue;
  let j=mod((q+r)/2n*inv,q);if(j<M)j+=ceil(M-j,q)*q;
  for(;j<N;j+=q){const k=(2n*p*j-r)/q;if(k%2n!==1n)throw Error('parity');
   const lo=(2n*j*a[0]-k*ONE)*j+2n*bl,hi=(2n*j*a[1]-k*ONE)*j+2n*bh;
   if(lo<=2n*tt&&hi>=-2n*tt)n++;}}
 return n;}

const counts=Array.from({length:40},(_,j)=>{const n=j+22;return count(1n<<BigInt(n),1n<<BigInt(n+1),thresholds[n===22?0:n<26?1:2]);});
const exceptional=counts.reduce((s,x)=>s+x,0);
if(exceptional!==650791)throw Error('finite range count');
console.log(JSON.stringify({central:G.map(k=>upper(repeated(k,k))),crossToExceptional:G.map(k=>upper(repeated(k,H))),rho:upper(rho),cEG:upper(cEG),cGE:upper(cGE),margin:lower(margin),inverse:upper(inv),counts,exceptional,total:L+exceptional}));
