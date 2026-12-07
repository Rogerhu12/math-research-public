import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {ONE,I,as,fd,cd,add,sub,neg,mul,div,sq,ep,zero,one,two}=pairedFieldPrimitives();
function isqrt(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const t=(x+n/x)>>1n;if(t>=x)return x;x=t;}}
const rt=x=>[isqrt(x[0]*ONE),isqrt(x[1]*ONE)+1n];
export function physicalGalerkinWeights(maxMode,halfNodes=512,strip='.045'){
 if(!Number.isSafeInteger(maxMode)||maxMode<0||maxMode>=halfNodes||halfNodes<4||halfNodes>2048||(halfNodes&(halfNodes-1)))throw Error('a dyadic complete angular grid is required');
 const r=I(strip),a=as(.43),a2=sq(a),cp=add(one,a2),cm=sub(one,a2),aD=mul(two,a),R=ep(r[1]),Rlo=ep(r[0]),co=div(add(R,div(one,Rlo)),two),den=sub(cp,mul(aD,co)),density=div(cm,den),
 rho=div(sub(R,a),sub(one,mul(a,R))),nodeCount=2*halfNodes,reflection=Array(halfNodes+1),cosRows=[],sinRows=[],tail=[];
 if(den[0]<=0n||mul(a,R)[1]>=ONE||r[0]<=0n)throw Error('Mobius pole within chosen strip');
 reflection[0]=one;reflection[halfNodes]=neg(one);reflection[halfNodes/2]=zero;
 function cosine(k){if(k>halfNodes/2)return neg(cosine(halfNodes-k));if(reflection[k])return reflection[k];return reflection[k]=rt(div(add(one,cosine(2*k)),two));}
 for(let l=0;l<=halfNodes;l++){
  const y=cosine(l),z=cosine(Math.abs(halfNodes/2-l)),d=add(cp,mul(aD,y)),v=div(cm,d),c=div(add(aD,mul(cp,y)),d),s=mul(z,v),rowsC=[],rowsS=[];
  let x=one,t=zero;const top=(l===0||l===halfNodes)?nodeCount:halfNodes,weight=div(v,I(top));
  for(let j=0;j<=maxMode;j++){rowsC.push(mul(weight,x));rowsS.push(mul(weight,t));const xx=sub(mul(x,c),mul(t,s)),tt=add(mul(t,c),mul(x,s));x=xx;t=tt;}
  cosRows.push(rowsC);sinRows.push(rowsS);
 }
 let rk=one;const decay=ep(-r[0]*BigInt(nodeCount)),alias=div(mul(mul(two,density),decay),sub(one,decay));
 for(let j=0;j<=maxMode;j++){tail.push(mul(alias,rk)[1]);rk=mul(rk,rho);}
 function project(samples,complexSup,odd=false){
  if(samples.length!==halfNodes+1||complexSup<0n)throw Error('closed y-grid and nonnegative Q128 supremum required');
  const w=odd?sinRows:cosRows,out=Array.from({length:maxMode+1},()=>zero);
  for(let l=0;l<samples.length;l++)for(let j=odd?1:0;j<=maxMode;j++)out[j]=add(out[j],mul(samples[l],w[l][j]));
  for(let j=odd?1:0;j<=maxMode;j++){const err=cd(complexSup*tail[j],ONE);out[j]=[out[j][0]-err,out[j][1]+err];}
  return out;
 }
 // For true point centers on a fixed Q128 grid, sum the weighted Q256
 // products first. This also pays the individual weight intervals exactly.
 function projectPoints(samples,complexSup,odd=false){
  if(samples.length!==halfNodes+1||complexSup<0n||samples.some(v=>v[0]!==v[1]))throw Error('point projection requires exact Q128 centers');
  const w=odd?sinRows:cosRows,lo=Array(maxMode+1).fill(0n),hi=Array(maxMode+1).fill(0n),start=odd?1:0;
  for(let l=0;l<samples.length;l++){
   const v=samples[l][0],a=v>=0n?0:1,b=1-a,row=w[l];
   for(let j=start;j<=maxMode;j++){lo[j]+=v*row[j][a];hi[j]+=v*row[j][b];}
  }
  return lo.map((v,j)=>{if(j<start)return zero;const e=cd(complexSup*tail[j],ONE);return [fd(v,ONE)-e,cd(hi[j],ONE)+e];});
 }
 return {projectPoints,halfNodes,fullNodes:nodeCount,maxMode,strip,tailQ128:tail,physicalCosine:(node,j)=>div(cosRows[node][j],cosRows[node][0]),project};
}
