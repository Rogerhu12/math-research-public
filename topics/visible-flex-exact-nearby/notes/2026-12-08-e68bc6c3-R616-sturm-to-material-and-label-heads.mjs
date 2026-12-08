import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {capJets} from './2026-12-08-e68bc6c3-R616-composed-real-label-jets.mjs';
function pinned(name,expected){
 const text=readFileSync(new URL(name,import.meta.url),'utf8');
 const actual=createHash('sha1').update('blob '+Buffer.byteLength(text)+'\0').update(text).digest('hex');
 if(actual!==expected)throw Error('kernel checksum '+name);
 return text;
}

function part(s,a,b){const i=s.indexOf(a),j=s.indexOf(b,i);if(i<0||j<=i)throw Error('missing section '+a);return s.slice(i,j)}
const manifest=pinned('2026-12-08-e68bc6c3-R616-complete-cap-prices.mjs','34853c7c6fc1eb5c104b147835ecfd64b5083b2c');
const local=pinned('2026-12-08-e68bc6c3-R616-local-spectral-cap-columns.mjs','b80e4f20c4e50264c93b35995b345a1fffb94011');
const cols=pinned('2026-12-08-e68bc6c3-R607-angular-and-radial-columns.mjs','ddbef1cfe0a18b697d12a21c79c7ed07451869cf');
const kernels=Function('pinned',part(manifest,'const kernels={','function wholePrices')+'\nreturn kernels')(pinned);
const input=JSON.parse(readFileSync(process.argv[2],'utf8')),boxes=input.boxes??input;
if(createHash('sha256').update(JSON.stringify(boxes)+'\n').digest('hex')!=='aa21e896c6870e899d484327f452a15f1d7878f0d8aaccda780c3dacbf5cd2c8')throw Error('signed R607 radial boxes');
Function(part(local,'function enrichWindows','function localTailColumn')+'\nreturn enrichWindows')()(kernels,boxes);
const caps=Function(part(cols,'const caps=','// Each absolute')+'\nreturn caps')();
caps.forEach((c,i)=>[c.m,c.M,c.B,c.C]=capJets[i]);
function radialHeadInteraction(A,c,help,tail,V,Js,limits){
 const {I,U,Z,add,sub,mul,div,scale,sq,sqrt,exp,log,toFloat}=A,pow=(x,n,d=1)=>{if(d!==1)return exp(scale(log(x),n,d));let y=U;for(let i=0;i<n;i++)y=mul(y,x);return y;};
 const cap=(x,y)=>x[1]<=y[1]?x:y,choose=(n,k)=>{let a=1n;for(let j=1;j<=k;j++)a=a*BigInt(n-j+1)/BigInt(j);return a};
 const N=8,cs=help.coefficientRows(c,N),v=I(c.v),m=I(c.m),M=I(c.M),L0=pow(M,1,3),L1=pow(M,4,3),a=div(scale(I(c.B),5,6),pow(m,2,3)),Qe=div(pow(div(I(c.qmax),I(3)),2,3),I(c.d));
 const B=I(c.B),v0=pow(m,-1,6),v1=div(B,mul(I(6),pow(m,13,6))),v2=add(div(I(c.C),mul(I(6),pow(m,19,6))),div(mul(I(13),sq(B)),mul(I(36),pow(m,25,6))));
 function adjointA(g){const aa=add(mul(v2,g[0]),add(mul(add(div(scale(v1,2),m),div(mul(v0,B),pow(m,3))),g[1]),mul(div(v0,sq(m)),g[2])));return add(mul(mul(L0,add(U,scale(v,2,9))),g[0]),mul(sqrt(M),aa));}
 const adj=new Map();for(const L of limits.filter(l=>l>0)){const g=[0,1,2].map(n=>pow(I(L),6*n+1,6));adj.set(L,{g,A:adjointA(g)});}
 const edges=[0,1,2,8,32,128,512,1024,2048,3072,4096,5120,6144,7168,8192,9216,10240,11264,12288,13312,14336,15360];
 for(let k=16384;k<=4*Math.max(...Js);k*=2){edges.push(k,k*5/4,k*3/2,k*7/4);}
 const out=Js.flatMap(H=>limits.map(L=>({side:c.side,H,L,partial:Z,best:null})));
 for(let i=0;i<edges.length-1;i++){
  const k=I(edges[i]),b=I(edges[i+1]),kk=sqrt(add(U,sq(k))),s1=add(L1,div(a,kk));
  const sstar=sqrt(add(sq(s1),sq(div(L0,kk)))),dd=add(sq(b),scale(v,2,9)),tt=add(sq(b),scale(v,1,9));
  const lowLambda=i<2?Z:pow(div(sub(scale(sq(k),9),v),sq(I(c.qmax))),1,3),hiLambda=pow(div(add(scale(sq(b),9),v),sq(I(c.qmin))),1,3);
  const rb=help.blockBound(c,lowLambda,hiLambda,tail),weights=[rb],mm=new Map();
  for(let j=1;j<=N;j++)weights.push(mul(rb,j%2?mul(pow(tt,j-1),dd):pow(tt,j)));
  function dn(n,z){const key=n+','+z;if(mm.has(key))return mm.get(key);let u;
   if(n<2)u=sqrt(weights[2*z+n]);else{u=dn(n-2,z+1);for(let j=0;j<=n-2;j++)u=add(u,scale(mul(V[j],dn(n-2-j,z)),choose(n-2,j),9));}
   mm.set(key,u);return u;}
  const d=Array.from({length:N+1},(_,n)=>dn(n,0)),cn=cs.map(row=>row.reduce((sum,z,l)=>add(sum,mul(z,d[l])),Z));
  const av=add(U,dd);
  const unlimited=mul(rb,mul(pow(L0,5,3),mul(pow(sstar,1,3),pow(av,1,6))));
  const kNum=edges[i];let mat=I(7);if(kNum>0){ const den=sq(kk);for(let n=1;n<=16;n++){const ratio=div(add(I(38),scale(sq(div(I(n),I('.0019'))),2)),den);if(ratio[1]<U[1])mat=cap(mat,mul(I(850),pow(ratio,n)));}}
  let tc=null;if(kNum>=65536){const lam=scale(pow(k,2,3),2);if(mul(lam,I(c.A))[0]<I(2)[1])throw Error('scaled tail');tc=tail(c,[lam[0],lam[0]]);}
  const highPrices=new Map(),tailHead=new Map(),tailLower=new Map(),lowPrices=new Map();
  for(const H of Js){
   const Hq=I(H),j3=pow(Hq,1,3);
   let high=unlimited;
   for(let n=1;n<=N;n++){const bound=mul(j3,sq(div(cn[n-1],pow(Hq,n))));high=cap(high,bound);}
   highPrices.set(H,high);
   if(tc){const aa=add(add(U,sq(k)),scale(v,2,9));const mu0=mul(tc,mul(pow(L0,5,3),mul(pow(sstar,1,3),pow(aa,1,6))));
    const mu1=mul(pow(Hq,-1,3),mul(tc,mul(pow(L0,4,3),mul(pow(s1,2,3),pow(aa,1,3)))));tailHead.set(H,cap(mu0,mu1));}
  }
  for(const L of limits){
   const obs=adj.get(L);const finite=g=>sq(cap(mul(L0,g.g[0]),div(g.A,sq(kk))));const val=L===0?unlimited:L===-1?mul(rb,sq(mat)):mul(rb,finite(obs));
   lowPrices.set(L,val);
   if(tc){const aa=add(add(U,sq(k)),scale(v,2,9));const u=mul(tc,mul(pow(L0,5,3),mul(pow(sstar,1,3),pow(aa,1,6))));
    tailLower.set(L,L===-1?mul(tc,sq(mat)):L!==0?mul(tc,finite(obs)):u);}
  }
  for(const o of out){
   if(tc){const t=mul(Qe,add(o.partial,sqrt(mul(tailHead.get(o.H),tailLower.get(o.L)))));if(!o.best||t[1]<o.best[1]){o.best=t;o.K=kNum;}}
   o.partial=add(o.partial,sqrt(mul(highPrices.get(o.H),lowPrices.get(o.L))));
  }
 }
 return out.map(({side,H,L,K,best})=>({side,H,L,K,upper:toFloat(L===-1?mul(I('1.782'),best):best)[1],Q160:(L===-1?mul(I('1.782'),best):best).map(String)}));
}
const head=part(cols,'function relativeJets',' const sp=clip(inputs.finiteAnn').replace(" const old=c.side==='south'?['1.53483727','16.012093','8447.420631']:['1.14360110','6.790900','5030.869329'];"," const old=c.side==='south'?['1.527263026','8.248126865','2354.760596']:['1.137957557','1.057008376','586.471367'];");
const end=`const td=clip(inputs.lowMixed,'const wider=[','const sharp=pars.map');const tail=Function('raw','I','div','mul',td+'\\nreturn tail;')(raw,I,div,mul);return raw.currentRadialParameters.flatMap((p,i)=>{const c={...p,...caps[i]};return radialHeadInteraction(A,c,help,tail,truePotentialJets(A,c,9),Js,[0,355,16384,-1])});}`;
const price=Function('radialHeadInteraction',head+end+'\nreturn sharpenedRadial;')(radialHeadInteraction);
const cuts=[65536,131072,262144,524288,1048576,2097152,4194304,2**24,2**30,2**36,2**42,2**46];
const result=price(A,kernels,caps,cuts);
console.log(JSON.stringify({limitMeaning:{0:'all nonconstant optical',355:'optical 1..355',16384:'optical 1..16384',[-1]:'R615 material 0..354'},result}));