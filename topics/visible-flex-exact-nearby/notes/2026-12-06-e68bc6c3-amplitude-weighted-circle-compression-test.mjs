import {weightedCircleLaurent} from './2026-12-06-e68bc6c3-amplitude-compressed-weighted-laurent-model.mjs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {ONE,cd}=pairedFieldPrimitives();
function test(){
 const T=weightedCircleLaurent({strip:'.1',order:3,minimumProductWidth:2,compression:'0.000000000000001'}),M=13,N=17,d=3;
 function data(k,offset){const a=Array.from({length:d},(_,i)=>Array.from({length:2*k+1},(_,j)=>{
  const n=j-k,s=(j+3*i+offset)%5-2;if(Math.abs(n)>2)return BigInt(s)*4096n;
  return BigInt(s)*ONE/BigInt((i+1)*(j+offset+2));}));const b=a.map((row,i)=>row.map((z,j)=>(j+i)%2?z/7n:0n));return {a,b};}
 const A=data(M,5),B=data(N,7),a=T.model(A.a,A.b),b=T.model(B.a,B.b),z=T.multiply(a,b),dz=T.derivative(z),k=M+N,abs=x=>x<0n?-x:x;
 const rr=Array.from({length:2*d-1},()=>Array(2*k+1).fill(0n)),ii=rr.map(r=>r.slice());
 for(let t=0;t<d;t++)for(let s=0;s<d;s++)for(let j=0;j<2*M+1;j++)for(let h=0;h<2*N+1;h++){
  rr[t+s][j+h]+=A.a[t][j]*B.a[s][h]-A.b[t][j]*B.b[s][h];ii[t+s][j+h]+=A.a[t][j]*B.b[s][h]+A.b[t][j]*B.a[s][h];}
 function compare(v,der){let sum=0n;for(let t=0;t<2*d-1;t++)for(let j=-k;j<=k;j++){
  const x=der?-BigInt(j)*ii[t][j+k]:rr[t][j+k],y=der?BigInt(j)*rr[t][j+k]:ii[t][j+k],
   r=v.re[t]?.[j+v.K]??0n,h=v.im[t]?.[j+v.K]??0n;sum+=cd((abs(x-ONE*r)+abs(y-ONE*h))*T.weight(j),ONE);}
  if(sum>ONE*v.error)throw Error('unpaid real product/derivative');return Number(sum)/Number(ONE*ONE);}
 const product=compare(z,0),derivative=compare(dz,1);if(z.K>=k||z.support!==k)throw Error('manufactured tail was not exercised');
 return {productError:product,derivativeError:derivative,retainedWidth:z.K,originalWidth:k};}
export {test as verifyWeightedCompression};
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('amplitude-weighted-circle-compression-test.mjs'))console.log(JSON.stringify(test()));