/** Price translating the R489 dyadic-clock reference by at most 1e-12 in physical T. */
import {readFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';
import {scalarParts,decodeScalarNodes} from './2026-12-06-e68bc6c3-R487-46-scalar-nodes.mjs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {supportMetricLadder} from './2026-12-06-e68bc6c3-amplitude-scalar-witness-global-metric-enclosures.mjs';
const {ONE,I,as,qr,hex,add,sub,mul,div,sq,ex,one,scalar,absTop,min,max,upper,cd}=pairedFieldPrimitives(),p='2026-12-06-e68bc6c3-',read=n=>JSON.parse(readFileSync(new URL('./'+n,import.meta.url),'utf8')),d=I('.000000000001');
export function referenceClockTranslation(){
 const sqbox=x=>[sqrtFloor(x[0]*ONE),sqrtFloor(x[1]*ONE)+1n],h0=I('.998'),e4=ex(I(4)),
  E=div(add(e4,sqbox(sub(sq(e4),sq(h0)))),add(one,sqbox(sub(one,sq(h0))))),S0=as(4.631767316312726),e0=I('.000000000000002');
 if(ex(sub(S0,e0))[1]>=E[0]||ex(add(S0,e0))[0]<=E[1])throw Error('uncertified R487 physical clock offset');
 const parts=scalarParts.map(read),sc=[1e14,1e13,1e12],z=decodeScalarNodes(parts),T=read(p+'amplitude-scalar-witness-R487-848-clock.json').nodes.map(hex),W=supportMetricLadder(read(p+'amplitude-frozen-conformal-metric-data.json'));
 for(const u of parts)if(u.scale!==sc[['v','vt','vtt'].indexOf(u.quantity)])throw Error('integer scale');
 const raw=z.map(x=>x.map(v=>v.map((x,i)=>{const n=Math.round(x*sc[i]);if(Math.abs(n)>=2**50||n/sc[i]!==x)throw Error('bad integer');return qr(BigInt(n),BigInt(sc[i]));})));
 const b=[0n,0n,0n,0n,0n,0n],c=I('1.000001'),eps=I('.0000000001');let minStep=null,maxW=0;
 for(let i=0;i+1<T.length;i++){const h=sub(T[i+1],T[i]),h5=div(h,I(5)),h20=div(sq(h),I(20));
  if(h[0]<=I('.00004')[1])throw Error('Bernstein extrapolation domain');minStep=minStep===null?h[0]:min(minStep,h[0]);
  const w=W(Number(T[i][0])/2**128-1.1e-12,Number(T[i+1][1])/2**128+1.1e-12),inv=div(I(1),as(w[0])),inv2=sq(inv);
  maxW=Math.max(maxW,w[1]);const sum=Array(6).fill(0n);
  for(let j=0;j<129;j++){
   const [v,P,q]=raw[i][j],[V,Q,Y]=raw[i+1][j],a=mul(h5,P),A=mul(h5,Q);
   let a0=[v,add(v,a),add(add(v,scalar(a,2)),mul(h20,q)),add(sub(V,scalar(A,2)),mul(h20,Y)),sub(V,A),V];
   const prices=[];for(let k=0;k<3;k++){const v=div(I(a0.length-1),h);a0=a0.slice(1).map((x,n)=>mul(v,sub(x,a0[n])));prices.push(max(...a0.map(absTop)));}
   const n=3n*BigInt(j),[X,Y1,Z]=prices;sum[0]+=X;sum[1]+=Y1;sum[2]+=n*X;sum[3]+=Z;sum[4]+=n*Y1;sum[5]+=n*n*X;
  }
  const normalize=[I(1),inv,inv,inv2,inv2,inv2];
  for(let k=0;k<6;k++){const x=mul(mul(mul([0n,sum[k]],c),d),normalize[k])[1];b[k]=max(b[k],x);}
 }
 if(maxW>=3||minStep<=0n)throw Error('clock geometry scale');
 return {exactR487OffsetDeviation:'<2e-15',panels:T.length-1,maxShift:'1e-12',bounds:Object.fromEntries(['dv','dpOverW','daOverW','dqOverW2','dpaOverW2','daaOverW2'].map((k,j)=>[k,upper(b[j])])),maxW,minOldStep:Number(minStep)/2**128-1e-15};
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href)console.log(JSON.stringify(referenceClockTranslation()));
