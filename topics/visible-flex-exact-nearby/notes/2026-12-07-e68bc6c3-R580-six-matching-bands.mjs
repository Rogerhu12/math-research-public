import {I,U,Z,ONE,add,sub,mul,div,log,exp,sqrt,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const A=(...z)=>z.map(I).reduce(add),P=(...z)=>z.map(I).reduce(mul),D=(a,b)=>div(I(a),I(b)),S=x=>sqrt(I(x)),up=x=>toFloat(I(x))[1],lo=x=>toFloat(I(x))[0];
const max=(a,b)=>I(a)[1]>I(b)[1]?I(a):I(b),min=(a,b)=>I(a)[1]<I(b)[1]?I(a):I(b);
const powers=[18,19,20,22,26,42],J=powers.map(n=>2**n),n=5,L=J[0],H=J[n];
const cutoff=a=>Number(45n*BigInt(a)/100n)-29000,c=a=>D(1,3*a), X=P('1.21582','1.21582',1918),Y=P('1.21582',9810),E=P('5e20',exp(P('-.0032547',29000)));
const h1=a=>P(X,c(cutoff(a))),h2=a=>P(h1(a),X,c(cutoff(cutoff(a))));
const s='8.286',B='6.517',beta='2.23',caps=[20.42626,16.14620,12.99781,9.38301,5.42701,.0812991].map(I);
const Ts=[14000,9000,5400,3400,1600],ds=Ts.map(x=>4*x);
function R(a,b){
 if(a<b)return R(b,a);
 const u=h2(a),v=h2(b),eps=P(2,X,E);
 return P(D(2,3),'1.000003',A(D(P(X,h1(a)),2),D(P(X,min(u,P(h1(a),h1(b)))),6),D(P(X,u,h1(b)),24),D(P(X,u,v),120),
  P(5,X,X,X,X,E),P(130,Y,Y,A(D(u,2),eps),A(D(v,2),eps))));
}
const er=(i,j)=>caps[Math.min(i,j)],wave=(i,j)=>{
 const k=Math.min(i,j),m=Math.max(i,j);
 if(k<n-1&&powers[m]-powers[k]>=5){
   if(.00155*J[m]-.0052*J[k+1]<2000)throw Error('far graph gap');return I('1e-10');}
 return A(10000,P(3,R(J[i],J[j])));};
function raw(i,j){
 let c=i===n&&j===n?A('.136356',P('.578',caps[n])):A(i===n||j===n?'.279943':1920,P('1.155',er(i,j)));
 for(let p=0;p<=n;p++){
  c=A(c,D(P('.409',A(P(er(i,p),wave(p,j)),P(wave(i,p),er(p,j)))),J[p]),D(P(er(i,p),er(p,j)),J[p]));
  for(let q=0;q<=n;q++)c=A(c,D(P(er(i,p),wave(p,q),er(q,j)),P(J[p],J[q])));
 }
 return A(c,R(J[i],J[j]),'1e-8');
}
const rawA=J.map((_,i)=>J.map((_,j)=>raw(i,j)));
const col=(i,j)=>A(rawA[i][j],D(A(P(s,A(...rawA.map(row=>row[j]))),P(A(s,beta),B),P(2,s,beta)),sub(I(L),I(s))),D(P(2,beta,beta,beta),P(3,L,L)),'1e-9');
const near=P(4,sub(sub(D(P(H-1e6,'.09615'),1e6),I(Ts.at(-1))),I(2)));
const M=ds.map((a,i)=>ds.map((_,j)=>sub(I(i===j?a:0),A(B,max(col(i,j),col(j,i))))));
const lhs=ds.map((x,j)=>A(P(B,S(D(x,near))),col(n,j))),rhs=ds.map((x,j)=>A(P(B,S(D(x,near))),col(j,n)));
const I0=ds.map((_,i)=>ds.map((_,j)=>I(i===j?1:0))),piv=[];
for(let i=0;i<n;i++){
 const di=M[i][i];piv.push(lo(di));if(di[0]<=0n)throw Error('complement');
 for(let k=0;k<n;k++)if(k!==i){
  const v=D(M[k][i],di);for(let p=0;p<n;p++){if(p!==i)M[k][p]=sub(M[k][p],P(v,M[i][p]));I0[k][p]=sub(I0[k][p],P(v,I0[i][p]));}M[k][i]=Z;}
 for(let p=0;p<n;p++){I0[i][p]=D(I0[i][p],di);M[i][p]=D(M[i][p],di);} }
const sum=(u,v)=>A(...ds.flatMap((_,i)=>ds.map((_,j)=>P(u[i],I0[i][j],v[j])))),ones=ds.map(()=>U);
const m=sub(sub(I('.5714555'),col(n,n)),sum(lhs,rhs)),inverseNorm=A(sum(ones,ones),D(P(A(1,sum(ones,rhs)),A(1,sum(lhs,ones))),m));
if(lo(m)<.128||up(inverseNorm)>8)throw Error('reconstruction');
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

const counts=Array.from({length:24},(_,k)=>{const p=k+18;return count(1n<<BigInt(p),1n<<BigInt(p+1),p===18?Ts[0]:p===19?Ts[1]:p<22?Ts[2]:p<26?Ts[3]:Ts[4]);});
const total=counts.reduce((z,k)=>z+k,L);if(total!==363343)throw Error('count');
console.log(JSON.stringify({piv,margin:lo(m),inverse:up(inverseNorm),counts,total,R:J.map(j=>up(R(j,j)))}));