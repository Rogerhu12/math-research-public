import {I,U,Z,ONE,add,sub,mul,div,sqrt,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const sum=(...xs)=>xs.reduce((s,x)=>add(s,I(x)),Z), prod=(...xs)=>xs.reduce((s,x)=>mul(s,I(x)),U);
const quot=(x,y)=>div(I(x),I(y)), low=x=>toFloat(x)[0], high=x=>toFloat(x)[1],root=x=>sqrt(I(x));

export function priceLayers(repeated,count,retained=false){
 const J=retained?[16384,24576,32768,65536,131072,262144,524288,1048576,2097152,8388608,67108864,536870912,4398046511104]:[18432,32768,49152,65536,131072,262144,524288,1048576,2097152,8388608,67108864,536870912,2**42];
 const T=retained?[1972,1919,807,796,825,819,819,623,614,82,80,79]:[2648,2509,1835,1806,1160,1142,1253,1240,238,238,95,79],heads=retained?[0,2,4,7,9]:[0,2,4,6,8,10],firstStarts=retained?[16384,1048576,8388608]:[18432,524288,2097152,67108864];
 const H=J.at(-1),L=J[0],n=T.length,groups=heads.map((a,i)=>Array.from({length:(heads[i+1]??n)-a},(_,k)=>a+k));
 const ng=groups.length,cuts=[...heads,n],owner=J.map((_,i)=>i===n?ng:heads.filter(k=>k<=i).length-1);
 const full=(retained?[303.85512,140.82467,66.76284,21.16917,11.19548,7.92335,5.95542,4.59544,3.60112,2.11598,.81460,.499254,.019607]:[303.85512,66.76284,55.29664,21.16917,11.19548,7.92335,5.95542,4.59544,3.60112,2.11598,.81460,.499254,.019607]).map(I);
 const mixed=(retained?[1.611208,1.611208,.906303,.580851,.412928,.346543,.300474,.264614,.234601,.183753,.126136,.126136,.019607]:[1.611208,.906303,.906303,.580851,.412928,.346543,.300474,.264614,.234601,.183753,.126136,.126136,.019607]).map(I);
 const fv=[5934.934,2984.391,1505.409,763.083,389.724,201.329,105.784,56.949,31.691,18.396,11.222,7.217,4.883,3.453,2.529,1.902,1.457,1.130,.884,.695,.548,.434,.343,.272,.216];
 const S='8.286',B='6.517',beta='2.23';
 const end=i=>owner[i]+1<ng?J[heads[owner[i]+1]]:undefined;
 const separated=(i,j)=>end(j)!==undefined&&155n*BigInt(J[i])-520n*BigInt(end(j))>50000000n;
 const far=(i,j)=>separated(i,j)||separated(j,i);
 const cap=(i,j)=>Math.max(i,j)===n?mixed[Math.min(i,j)]:full[Math.min(i,j)];
 const halfPrice=j=>{const v=fv[Math.floor(Math.log2(j))-16];if(v===undefined)return I(1920);
  const p=sum(v,j<500001?30:'1e-9');return p[1]<I(1920)[1]?p:I(1920);};
 const first=(i,j)=>{if(i===n&&j===n)return I('.136356');if(i===n||j===n)return I('.279943');if(far(i,j))return I(30);
  const u=halfPrice(Math.min(J[i],J[j])),h=Math.max(J[i],J[j]);if(h<2**21)return u;
  const v=sum(30,halfPrice(h/4));return u[1]<v[1]?u:v;};
 const V=(i,j)=>far(i,j)?I('1e-10'):sum(10000,prod(3,repeated(J[i],J[j])));
 const raw=J.map((_,i)=>J.map((__,j)=>{
  let v=sum(prod(i===n&&j===n?'.578':'1.155',cap(i,j)),far(i,j)?Z:repeated(J[i],J[j]),'1e-8');
  for(const p of cuts){v=sum(v,quot(sum(prod('.409',cap(i,p),V(p,j)),prod('.409',V(i,p),cap(p,j)),prod(cap(i,p),cap(p,j))),J[p]));
   for(const k of cuts)v=sum(v,quot(prod(cap(i,p),V(p,k),cap(k,j)),prod(J[p],J[k])));}
  return v;}));
 const col=J.map((_,i)=>J.map((__,j)=>sum(raw[i][j],quot(sum(prod(S,sum(...cuts.map(k=>sum(raw[k][j],first(k,j))))),prod(sum(S,beta),B),prod(2,S,beta)),sub(I(L),I(S))),quot(prod(2,beta,beta,beta),prod(3,L,L)),'1e-9')));
 const diagonal=T.map((t,i)=>prod('6.28318',t,sub(U,quot(prod('3.14160','3.14160',t,t),prod(6,J[i],J[i]))))[0]/ONE);
 if(retained)for(let i=1;i<n;i++)if(!heads.includes(i)&&diagonal[i]>diagonal[i-1])diagonal[i]=diagonal[i-1];
 const w=diagonal.map(d=>root(quot(1,d))),dw=w.map((x,i)=>heads.includes(i)?x:diagonal[i]===diagonal[i-1]?Z:sub(x,w[i-1]));
 if(dw.some(x=>x[0]<0n))throw Error('weight order');
 const peak=groups.map(row=>w[row.at(-1)]),near=prod(4,sub(quot(prod(H-1e6,'.09615'),1e6),I(T.at(-1)+2)));
 const signedHead=quot(B,root(near)),left=groups.map(row=>sum(signedHead,...row.map(i=>prod(dw[i],sum(col[n][i],first(n,i))))));
 const right=groups.map(row=>sum(signedHead,...row.map(i=>prod(dw[i],sum(col[i][n],first(i,n))))));
 const rectangle=(i,j,fn)=>sum(...groups[i].flatMap(a=>groups[j].map(b=>prod(dw[a],dw[b],fn(a,b)))));
 const stripe=groups.map((row,i)=>{const s=firstStarts.findLastIndex(v=>v<=J[row[0]]);
  if(firstStarts[s+1]!==undefined&&(end(row[0])??Infinity)>firstStarts[s+1])throw Error('unsplit stripe');
  return s;});
 const M=groups.map((_,i)=>groups.map((__,j)=>{let v=rectangle(i,j,(a,b)=>quot(sum(col[a][b],col[b][a]),2));
  if(stripe[i]===stripe[j]){if(i===j)v=sum(v,prod(halfPrice(firstStarts[stripe[i]]),peak[i],peak[i]));}
  else v=sum(v,rectangle(i,j,first));
  if(i===j)v=sum(v,prod(B,peak[i],peak[i]));return sub(I(i===j?1:0),v);}));
 const inv=groups.map((_,i)=>groups.map((__,j)=>i===j?U:Z)),piv=[];
 for(let i=0;i<ng;i++){const d=M[i][i];if(d[0]<=0n)throw Error('positive comparison');piv.push(low(d));
  for(let k=0;k<ng;k++)if(k!==i){const f=quot(M[k][i],d);for(let j=0;j<ng;j++){
    if(j!==i)M[k][j]=sub(M[k][j],prod(f,M[i][j]));inv[k][j]=sub(inv[k][j],prod(f,inv[i][j]));}M[k][i]=Z;}
  for(let j=0;j<ng;j++){M[i][j]=quot(M[i][j],d);inv[i][j]=quot(inv[i][j],d);}}
 const comp=(a,b)=>sum(...groups.flatMap((_,i)=>groups.map((__,j)=>prod(a[i],inv[i][j],b[j]))));
 const l=comp(left,left),r=comp(right,right),o=comp(peak,peak);
 const margin=sub(I('.5714555'),sum(col[n][n],first(n,n),root(prod(l,r))));
 if(margin[0]<=0n)throw Error('exceptional complement');
 const inverse=sum(o,quot(prod(sum(1,root(prod(o,l))),sum(1,root(prod(o,r)))),margin));
 const knots=[...new Set([...Array.from({length:43},(_,k)=>2**k),...J])].filter(j=>j>=L&&j<=H).sort((a,b)=>a-b);
 const counts=knots.slice(0,-1).map((j,k)=>count(BigInt(j),BigInt(knots[k+1]),T[J.findLastIndex(v=>v<=j)]));
 const total=counts.reduce((v,k)=>v+k,L);
 if(retained&&(total!==29392||low(margin)<=.23591933||high(inverse)>=4.995921))throw Error('retained-edge comparison');
 if(!retained&&(total!==37190||low(margin)<=.23456282||high(inverse)>=4.999977))throw Error('layered comparison');
 return {J,T,heads,firstStarts,piv,margin:low(margin),inverse:high(inverse),counts,total};
}
