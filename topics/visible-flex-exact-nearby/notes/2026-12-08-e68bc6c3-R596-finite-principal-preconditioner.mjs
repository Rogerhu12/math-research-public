import {pathToFileURL} from 'node:url';
import {I,U,add,sub,mul,div,sq,sqrt,neg,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const A=(...z)=>z.map(I).reduce(add), P=(...z)=>z.map(I).reduce(mul), D=(x,y)=>div(I(x),I(y)), S=x=>sqrt(I(x));
const ONE=U[0],abs=x=>x<0n?-x:x,ceil=(a,b)=>(a+b-1n)/b,mod=(a,q)=>(a%q+q)%q;
const a=add(U,D(A(-1114,P(3,S(3))),1693));
function convergent(M){let b=(a[0]+a[1])/2n,c=ONE,p0=0n,q0=1n,p1=1n,q1=0n;
 for(;;){const k=b/c, p=k*p1+p0,q=k*q1+q0;if(q>M)return [p1,q1];[p0,p1,q0,q1]=[p1,p,q1,q];[b,c]=[c,b%c];}}
function inverse(p,q){let b=p,c=q,s=1n,t=0n;while(c){const k=b/c;[b,c,s,t]=[c,b-k*c,t,s-k*t];}if(b!==1n)throw Error('not coprime');return mod(s,q);}
function visit(M,N,T,include){const [p,q]=convergent(M),inv=inverse(p,q),B=I('.708')[1],diff=(a[0]*q-p*ONE),dif2=(a[1]*q-p*ONE),er=abs(diff)>abs(dif2)?abs(diff):abs(dif2);
 const W=ceil(2n*q*(BigInt(T)*ONE+B)+2n*N*M*er,M*ONE)+1n;
 let n=0;const bl=I('.69252788056')[0],bh=I('.70718570481')[1],tt=BigInt(T)*ONE;
 for(let r=-W;r<=W;r++){if((q+r)%2n)continue;
  let j=mod((q+r)/2n*inv,q);if(j<M)j+=ceil(M-j,q)*q;
  for(;j<N;j+=q){const k=(2n*p*j-r)/q;if(k%2n!==1n)throw Error('parity');
   const lo=(2n*j*a[0]-k*ONE)*j+2n*bl,hi=(2n*j*a[1]-k*ONE)*j+2n*bh;
   if(lo<=2n*tt&&hi>=-2n*tt){include(j);n++;}}}
 return n;}



const cfg={"J":[20480,24576,32768,65536,131072,262144,524288,1048576,2097152,8388608,67108864,536870912,4398046511104],"T":[5258,3421,1081,1079,777,777,777,1552,800,88,60,60],"heads":[0,2,4,7,9],"fs":[20480,1048576,8388608]};
const pi=[I('3.14159265358979323846264338327950288419716939937510')[0],I('3.14159265358979323846264338327950288419716939937511')[1]];
function trig(x,odd){
 const y=neg(sq(x));let term=odd?x:U,total=term;
 for(let i=1;i<=21;i++){term=div(mul(term,y),I((2*i-1+odd)*(2*i+odd)));total=add(total,term);}
 // |x|<=pi/2; Taylor through degree 43/42, followed by an outward absolute remainder.
 const last=div(mul(term,y),I((43+odd)*(44+odd))),tail=2n*(abs(last[0])>abs(last[1])?abs(last[0]):abs(last[1]));
 return [total[0]-tail,total[1]+tail];
}
function model(j){
 const q=BigInt(j),t=add(P(q,a),D('.7',q)),whole=t[0]/ONE;
 if(t[1]/ONE!==whole)throw Error('phase reduction boundary '+j);
 const x=P(pi,sub(t,A(whole,'.5'))),sn=trig(x,1),cs=trig(x,0);
 if(sn[0]*sn[1]<=0n)throw Error('singular reference '+j);
 const real=D(1,2n*q),imag=mul(real,div(cs,sn)),mod=sqrt(add(sq(real),sq(imag)));
 return {real,imag,mod};
}
export function finiteSignedCandidate(emit){
 const entries=[];const cut=cfg.J[0];for(let j=0;j<cut;j++)entries.push(j);
 const knots=[...new Set([...Array.from({length:43},(_,k)=>2**k),...cfg.J])].filter(x=>x>=cut&&x<=cfg.J.at(-1)).sort((a,b)=>a-b);
 for(let i=0;i<knots.length-1;i++){const m=knots[i];visit(BigInt(m),BigInt(knots[i+1]),cfg.T[cfg.J.findLastIndex(k=>k<=m)],j=>entries.push(Number(j)));}
 entries.sort((a,b)=>a-b);
 if(entries.length!==36657 || entries.some((j,i)=>i&&j<=entries[i-1]))throw Error('nonunique fixed border');
 let max=0n,peak=0,tail=0n,core=0;const small=Array(6).fill(0),actualSmall=Array(6).fill(0),driftBound=P(2,pi,'.00747211944'),thresholds=[1,2,4,8,16,32];
 for(const j of entries){
   if(!j){if(emit)emit({j,ordinaryZeroMode:true});continue;}
   const w=model(j);if(w.mod[1]>max){max=w.mod[1];peak=j;}
   if(j>=355){if(w.mod[1]>tail)tail=w.mod[1];for(let k=0;k<6;k++){if(w.mod[1]*BigInt(thresholds[k])>=ONE)small[k]++;if(mul(w.mod,A(thresholds[k],driftBound))[1]>=ONE)actualSmall[k]++;}}
   else core++;
   if(emit)emit({j,realQ160:w.real.map(String),imagQ160:w.imag.map(String)});
 }
 const drift=P(2,pi,'.00747211944',[0n,max]);
 return {magnitudes:entries.length,first:entries[0],last:entries.at(-1),coreNonzero:core,peak,
  inverseUpper:toFloat([0n,max])[1],exteriorInverseUpper:toFloat([0n,tail])[1],intervalPhasePreconditioned:toFloat(drift)[1],thresholds,exteriorSmallChordCountsUpper:small,actualPhaseSmallChordCountsUpper:actualSmall};
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){
 const rows=process.argv.includes('--rows');console.log(JSON.stringify(finiteSignedCandidate(rows?e=>console.log(JSON.stringify(e)):undefined)));
}
