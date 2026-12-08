import {pathToFileURL} from 'node:url';
import {I,U,add,sub,mul,div,sqrt,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import { ordered } from './2026-12-08-e68bc6c3-R590-retained-edge.mjs';
const A=(...z)=>z.map(I).reduce(add),P=(...z)=>z.map(I).reduce(mul),D=(x,y)=>div(I(x),I(y)),S=x=>sqrt(I(x)),mn=(x,y)=>x[1]<y[1]?x:y,low=x=>toFloat(I(x))[0],high=x=>toFloat(I(x))[1];
const firstPrices=[[32768,"13535.37947"],[65536,"6779.222627"],[131072,"3398.098639"],[262144,"1705.452486"],[524288,"857.641932"],[1048576,"432.639392"],[2097152,"219.308858"],[4194304,"112.006189"],[8388608,"57.859327"],[16777216,"30.39778"],[33554432,"16.361548"],[67108864,"9.102283"],[134217728,"5.281897"],[268435456,"3.220627"],[536870912,"2.070243"],[1073741824,"1.400087"],[2147483648,"0.989676"],[4294967296,"0.7247"],[8589934592,"0.544781"],[17179869184,"0.417181"],[34359738368,"0.323509"],[68719476736,"0.252964"],[137438953472,"0.198874"],[274877906944,"0.156895"],[549755813888,"0.124051"],[1099511627776,"0.098222"],[2199023255552,"0.077839"],[4398046511104,"0.061722"],[8796093022208,"0.048959"],[17592186044416,"0.038844"],[35184372088832,"0.030823"],[70368744177664,"0.024461"],[140737488355328,"0.019413"],[281474976710656,"0.015407"],[562949953421312,"0.012228"],[1125899906842624,"0.009705"]],fullRows=[[16384,"411.159127"],[24576,"176.190587"],[32768,"85.416513"],[49152,"29.33465"],[65536,"21.016389"],[131072,"11.306165"],[1048576,"3.199739"],[8388608,"1.485495"],[67108864,"0.711693"],[1073741824,"0.278131804"],[4294967296,"0.174836808"],[68719476736,"0.069349787"],[1099511627776,"0.027520687"],[4398046511104,"0.01733691"],[70368744177664,"0.00688015"],[281474976710656,"0.004334223"]],mixedRows=[[16384,"1.75549"],[24576,"1.23496"],[32768,"0.936996"],[49152,"0.630958"],[65536,"0.545192"],[131072,"0.412578"],[1048576,"0.226082"],[8388608,"0.157297"],[67108864,"0.11029"],[1073741824,"0.11029"],[68719476736,"0.069349787"],[1099511627776,"0.027520687"],[4398046511104,"0.01733691"]];
function compare(J,T,groups,firstStarts,fullRows,mixedRows,rep,makeProducts){
 const L=J[0],H=J.at(-1),n=T.length,ng=groups.length,cuts=[...groups.map(g=>g[0]),n],owner=J.map((a,i)=>i===n?ng:groups.findIndex(g=>g.includes(i)));
 if(H!==2**42 || T.at(-1)+.708>=H*.00000025059780/2)throw Error('exceptional separation');
 const peakEnds=groups.map((g,k)=>k+1<ng?J[groups[k+1][0]]:Infinity);
 const full=J.map(j=>floorPrice(j,fullRows)),cross=J.map(j=>floorPrice(j,mixedRows));
 const cap=(i,j)=>Math.max(i,j)===n?cross[Math.min(i,j)]:full[Math.min(i,j)];
 const far=(i,j)=>{let a=Math.max(i,j),b=Math.min(i,j);if(owner[b]>=ng-1)return false;
  return 14683n*BigInt(J[a])-40850n*BigInt(peakEnds[owner[b]])>6000000000n;};
 const half=(j)=>{const table=floorPrice(j,firstPrices,2106),allow=2*j>870000?'1e-9':32;
   return mn(I(2106),A(table,allow));};
 const first=(i,j)=>{if(i===n&&j===n)return I('.061722');if(i===n||j===n)return I('.124052');
   if(far(i,j))return I(32);const u=half(Math.min(J[i],J[j])),h=Math.max(J[i],J[j]);
   return h>=2**21?mn(u,A(32,half(h/4))):u;};
 const V=(i,j)=>far(i,j)?I('1e-10'):A(12000,P(3,rep(J[i],J[j])));
 const fullProducts=makeProducts?.(J,j=>floorPrice(j,fullRows),rep);
 const raw=J.map((_,i)=>J.map((__,j)=>{
  let v=A(P(i===n&&j===n?'.578':'1.155',cap(i,j)),far(i,j)?0:rep(J[i],J[j]),'1e-8');
  if(fullProducts)return A(v,fullProducts(i,j));
  for(const p of cuts){
   v=A(v,D(A(P('.409',cap(i,p),V(p,j)),P('.409',V(i,p),cap(p,j)),P(cap(i,p),cap(p,j))),J[p]));
   for(const q of cuts)v=A(v,D(P(cap(i,p),V(p,q),cap(q,j)),P(J[p],J[q])));
  }return v;}));
 const B=I('6.593767'),s=I('8.408215'),bt=I('2.23');
 const col=J.map((_,i)=>J.map((__,j)=>A(raw[i][j],D(A(P(s,A(...cuts.map(k=>A(raw[k][j],first(k,j))))),P(A(s,bt),B),P(2,s,bt)),sub(I(L),s)),D(P(2,bt,bt,bt),P(3,L,L)),'1e-9')));
 const dd=T.map((v,i)=>Math.floor(low(P('6.28318',v,sub(I(1),D(P('3.14160','3.14160',v,v),P(6,J[i],J[i])))))));
 for(const g of groups)for(let k=1;k<g.length;k++) dd[g[k]]=Math.min(dd[g[k]],dd[g[k-1]]);
 if(dd.some(x=>x<=0)||T.some((x,i)=>x>=J[i]/2))return null;
 const w=dd.map(x=>S(D(1,x))),dw=w.map((v,i)=>cuts.includes(i)?v:dd[i]===dd[i-1]?I(0):sub(v,w[i-1]));
 const pk=groups.map(g=>w[g.at(-1)]),dStar=P(4,sub(P(sub(I(H),I(870000)),sub(I('.00000025059780'),D(A(T.at(-1),'.708'),H))),I('.708')));
 const head=D(B,S(dStar));
 const l=groups.map(g=>A(head,...g.map(i=>P(dw[i],A(col[n][i],first(n,i))))));
 const r=groups.map(g=>A(head,...g.map(i=>P(dw[i],A(col[i][n],first(i,n))))));
 const rect=(i,j,fn)=>A(...groups[i].flatMap(a=>groups[j].map(b=>P(dw[a],dw[b],fn(a,b)))));
 const stripe=groups.map((g,i)=>{const v=firstStarts.findLastIndex(a=>a<=J[g[0]]);
   if(v<0||i<ng-1&&firstStarts[v+1]!==undefined&&peakEnds[i]>firstStarts[v+1])throw Error('stripe');return v;});
 const M=groups.map((_,i)=>groups.map((__,j)=>{let v=rect(i,j,(a,b)=>D(A(col[a][b],col[b][a]),2));
  if(stripe[i]===stripe[j]){if(i===j)v=A(v,P(half(firstStarts[stripe[i]]),pk[i],pk[i]));}
  else v=A(v,rect(i,j,first));
  if(i===j)v=A(v,P(B,pk[i],pk[i]));return sub(I(i===j?1:0),v);}));
 const W=groups.map((_,i)=>groups.map((__,j)=>I(i===j?1:0))),piv=[];
 for(let i=0;i<ng;i++){const di=M[i][i];if(low(di)<=0)return {piv,bad:low(di)};
  piv.push(low(di));for(let k=0;k<ng;k++)if(k!==i){const f=D(M[k][i],di);for(let j=0;j<ng;j++){if(j!==i)M[k][j]=sub(M[k][j],P(f,M[i][j]));W[k][j]=sub(W[k][j],P(f,W[i][j]));}M[k][i]=I(0);}
  for(let j=0;j<ng;j++){M[i][j]=D(M[i][j],di);W[i][j]=D(W[i][j],di);}}
 const form=(x,y)=>A(...groups.flatMap((_,i)=>groups.map((__,j)=>P(x[i],W[i][j],y[j]))));
 const a=form(l,l),b=form(r,r),o=form(pk,pk),margin=sub(I('.5714555'),A(col[n][n],first(n,n),S(P(a,b))));
 if(low(margin)<=0)return {piv,bad:low(margin),rawEE:high(col[n][n])};
 return {piv,margin:low(margin),inverse:high(A(o,D(P(A(1,S(P(o,a))),A(1,S(P(o,b)))),margin))),rawEE:high(col[n][n])};
}
function floorPrice(j,rows,fallback){const i=rows.findLastIndex(row=>row[0]<=j);if(i<0){if(fallback!==undefined)return I(fallback);throw Error('insufficient range '+j);}return I(rows[i][1]);}

const ONE=U[0],abs=x=>x<0n?-x:x,ceil=(a,b)=>(a+b-1n)/b,mod=(a,q)=>(a%q+q)%q;
const a=add(U,D(A(-1114,P(3,S(3))),1693));
function convergent(M){let b=(a[0]+a[1])/2n,c=ONE,p0=0n,q0=1n,p1=1n,q1=0n;
 for(;;){const k=b/c, p=k*p1+p0,q=k*q1+q0;if(q>M)return [p1,q1];[p0,p1,q0,q1]=[p1,p,q1,q];[b,c]=[c,b%c];}}
function inverse(p,q){let b=p,c=q,s=1n,t=0n;while(c){const k=b/c;[b,c,s,t]=[c,b-k*c,t,s-k*t];}if(b!==1n)throw Error('not coprime');return mod(s,q);}
function count(M,N,T){const [p,q]=convergent(M),inv=inverse(p,q),B=I('.708')[1],diff=(a[0]*q-p*ONE),dif2=(a[1]*q-p*ONE),er=abs(diff)>abs(dif2)?abs(diff):abs(dif2);
 const W=ceil(2n*q*(BigInt(T)*ONE+B)+2n*N*M*er,M*ONE)+1n;
 let n=0;const bl=I('.69252788056')[0],bh=I('.70718570481')[1],tt=BigInt(T)*ONE;
 for(let r=-W;r<=W;r++){if((q+r)%2n)continue;
  let j=mod((q+r)/2n*inv,q);if(j<M)j+=ceil(M-j,q)*q;
  for(;j<N;j+=q){const k=(2n*p*j-r)/q;if(k%2n!==1n)throw Error('parity');
   const lo=(2n*j*a[0]-k*ONE)*j+2n*bl,hi=(2n*j*a[1]-k*ONE)*j+2n*bh;
   if(lo<=2n*tt&&hi>=-2n*tt)n++;}}
 return n;}


function run(cfg,fullRows,mixedRows){const {J,T,heads,fs}=cfg,n=T.length,groups=heads.map((v,i)=>Array.from({length:(heads[i+1]??n)-v},(_,k)=>v+k));
 const result=compare(J,T,groups,fs,fullRows,mixedRows,(a,b)=>I(ordered(a,b)));if(!result?.inverse)throw Error('nonpositive comparison');
 const knots=[...new Set([...Array.from({length:43},(_,k)=>2**k),...J])].filter(x=>x>=J[0]&&x<=J.at(-1)).sort((x,y)=>x-y),counts=knots.slice(0,-1).map((x,k)=>count(BigInt(x),BigInt(knots[k+1]),T[J.findLastIndex(v=>v<=x)]));return {...result,counts,total:counts.reduce((a,b)=>a+b,J[0])};}
const cfg={"J":[20480,24576,32768,65536,131072,262144,524288,1048576,2097152,8388608,67108864,536870912,4398046511104],"T":[5258,3421,1081,1079,777,777,777,1552,800,88,60,60],"heads":[0,2,4,7,9],"fs":[20480,1048576,8388608]};
export function repricePositiveForms(factor){
 const groups=cfg.heads.map((v,i)=>Array.from({length:(cfg.heads[i+1]??cfg.T.length)-v},(_,k)=>v+k));
 const enlarge=rows=>rows.map(([j,b])=>[j,P(factor,b)]);
 return compare(cfg.J,cfg.T,groups,cfg.fs,enlarge(fullRows),enlarge(mixedRows),(a,b)=>I(ordered(a,b)));
}

// A separately priced product may use all interior cap polarizations.
export function comparePhysicalGraphs(layout,capFactor,makeProducts){
 const {J,T,heads,fs}=layout;
 const groups=heads.map((v,i)=>Array.from({length:(heads[i+1]??T.length)-v},(_,k)=>v+k));
 const expand=rows=>rows.map(([j,b])=>[j,P(capFactor,b)]);
 const result=compare(J,T,groups,fs,expand(fullRows),expand(mixedRows),(a,b)=>I(ordered(a,b)),makeProducts);
 if(!result?.inverse)throw Error('nonpositive comparison');
 const knots=[...new Set([...Array.from({length:43},(_,k)=>2**k),...J])].filter(x=>x>=J[0]&&x<=J.at(-1)).sort((a,b)=>a-b);
 const counts=knots.slice(0,-1).map((x,i)=>count(BigInt(x),BigInt(knots[i+1]),T[J.findLastIndex(v=>v<=x)]));
 return {...result,counts,total:counts.reduce((a,b)=>a+b,J[0])};
}
if(process.argv[1] && import.meta.url===pathToFileURL(process.argv[1]).href){
 const result=run(cfg,fullRows,mixedRows);
 if(result.total!==36657 || result.margin<=.26252399 ||result.inverse>=4.979874)throw Error('matching gate');
 console.log(JSON.stringify(result));
}
