import {I,U,add,sub,mul,div,sqrt,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const A=(...v)=>v.map(I).reduce(add),P=(...v)=>v.map(I).reduce(mul),D=(x,y)=>div(I(x),I(y)),sq=x=>P(x,x),S=x=>sqrt(I(x)),up=x=>toFloat(I(x))[1],lo=x=>toFloat(I(x))[0],lt=(x,y)=>{if(I(x)[1]>=I(y)[0])throw Error('gate '+up(x)+' >= '+lo(y))};
const KK=870000,min='.00000025059780',B=I('6.593767'),s=I('8.408215'),beta=I('2.23'),g=I('.5714555');
const cap={30:'.278131804',32:'.174836808',36:'.069349787',40:'.027520687',42:'.017336910',46:'.006880150',48:'.004334223'};
const first={26:'9.103',28:'3.221',30:'1.401',32:'.724700',34:'.417181',35:'.323509',36:'.252964',40:'.098222',42:'.061722',46:'.024461',48:'.015407'};
const repeat={26:'.06728',28:'.01532',30:'.00375',32:'.000932',34:'.000932',35:'.000932',36:'.00005810',40:'.00005810',42:'.000000908',46:'.000000908',48:'.000000908'};
function calc(l,h,T,cl=cap[l],ch=cap[h]){
 const L=I(2n**BigInt(l)),H=I(2n**BigInt(h)),TL=D(T,L),pi='3.1415926535897932384626433832795';lt(TL,'.25');const x=P(pi,TL),d0=P(2,L,sub(x,D(P(sq(x),x),6)));
 const de=P(4,sub(P(sub(H,I(KK)),sub(I(min),D(A(T,'.708'),H))),I('.708')));lt(d0,de);
 lt(D(P(2,A(T,'.708')),H),min);
 const capProducts=A(D(P('.817',cl,12000),L),D(P(sq(cl),A(1,D(12000,L))),L)),one=A(P(D(2,S(3)),cl),capProducts);
 const cO=A(first[l],repeat[l],one),cE=A(first[h],repeat[l],P(A(D(1,S(3)),D(P('3.142',A(T,'.708')),H)),ch),capProducts);
 const extra=A(D(A(P(2,s,cO),P(A(s,beta),B),P(2,s,beta)),sub(L,s)),D(P(2,sq(beta),beta),P(3,sq(L))),'1.1e-9');
 const co=A(cO,extra),ce=A(cE,extra),ordinary=D(A(B,co),d0),invO=D(1,sub(U,ordinary));
 const mixed=A(D(B,S(de)),D(co,S(d0))),margin=sub(g,A(ce,P(sq(mixed),invO)));lt(0,margin);
 return [lo(margin),up(A(D(invO,d0),D(sq(A(1,D(P(mixed,invO),S(d0)))),margin)))];
}
const rows=[[30,42,4],[30,42,8],[30,42,16],[30,46,8],[32,42,4],[34,34,1000,'.174836808','.174836808']];for(const [l,h,t,cl,ch]of rows){const r=calc(l,h,t,cl,ch);console.log(JSON.stringify([l,h,t,...r]));}
const alpha=D(A(-1114,P(3,S(3))),1693),a=A(1,alpha),span=[I('.69252788056')[0],I('.70718570481')[1]],unit=U[0];
function convergent(M){
 let n=a[0]+a[1],d=2n*unit,p0=0n,p1=1n,q0=1n,q1=0n;
 while(d){const b=n/d,p=b*p1+p0,q=b*q1+q0;if(q>M)break;
  [p0,p1]=[p1,p];[q0,q1]=[q1,q];[n,d]=[d,n%d];}return [p1,q1];
}
function gcdinv(p,q){let a=p,b=q,c=1n,d=0n;while(b){const x=a/b;[a,b]=[b,a%b];[c,d]=[d,c-x*d];}if(a!==1n)throw Error('noncoprime');return(c%q+q)%q;}
function border(l,h,T){
 let total=0;const counts=[];
 for(let i=l;i<h;i++){const M=2n**BigInt(i),N=2n*M,[p,q]=convergent(M),iv=gcdinv(p,q);
  const delta=sub(P(q,a),I(p)),abs=(x)=>x>=0n?x:-x,err=abs(delta[0])>abs(delta[1])?abs(delta[0]):abs(delta[1]);
  const max=A(D(P(2,q,A(T,'.708')),M),P(2,N,[err,err]))[1]/unit+1n;let count=0;
  for(let r=-max;r<=max;r++){if((q+r)%2n)continue;let j=(((q+r)/2n*iv-M)%q+q)%q+M;
   for(;j<N;j+=q){let k=(2n*p*j-r)/q;
    if(k%2n===0n)throw Error('wrong Maslov parity');const v=A(P(j,sub(P(j,a),D(k,2))),span);
    if(v[0]<=BigInt(T)*unit&&v[1]>=-BigInt(T)*unit)count++;
   }
  }total+=count;counts.push(count);
 }return{counts,additional:total,border:2**l+total};
}
for(const [l,h,t]of [[30,42,4],[30,42,8],[30,42,16],[30,46,8],[32,42,4]])console.log(JSON.stringify([l,h,t,border(l,h,t)]));