/** Stream the derivative design to runner-local files. Only a short proof receipt is publishable. */
import {writeFileSync,readFileSync,mkdirSync} from 'node:fs';
import {join} from 'node:path';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {cubicElementPrimitives,transportElementPowers} from './2026-12-06-e68bc6c3-amplitude-physical-cubic-cell-models.mjs';
const {ONE,I,as,add,neg,mul,div,absTop,zero,one,cd,upper,scalar}=pairedFieldPrimitives(),{interpolationWeights}=cubicElementPrimitives();
export function materialTrialArchive(dir,T,{modes,radialOrder,warp=.43}){
 mkdirSync(dir,{recursive:true});const n=radialOrder,m=modes,d=2*(m+1),L=interpolationWeights(n),quad=L.map(p=>p.reduce((a,b,k)=>add(a,div(b,I(k+1))),zero)),
 mass=L.map(p=>p.reduce((a,b)=>a+absTop(b),0n)),packet=[],data=Array.from({length:d},()=>zero);
 let ap=one,expected=as(1)[0],peakT=0n,peakY=0n;
 for(let j=1;j<=m;j++){ap=mul(ap,as(warp));data[2*j+1]=div(j%2?ap:neg(ap),I(j));}
 const td=(l,v)=>cd(l*v,ONE),wn=Array.from({length:m+1},(_,j)=>T.weight(j));
 function element({hi,lo,derivativeSamples:S}){
  const H=as(hi),L=as(lo),dt=H[0]-L[0];if(H[0]!==expected||dt<=0n||S.length!==n+1)throw Error('noncontiguous archived derivative trial');expected=L[0];
  const file=join(dir,String(packet.length)+'.bin'),binary=new Float64Array((n+1)*d),initial=data.slice();
  for(let l=0;l<=n;l++){if(S[l].length!==d)throw Error('wrong angular size');binary.set(S[l],l*d);}
  writeFileSync(file,Buffer.from(binary.buffer));let derivative=0n,variation=0n,previous=ONE;
  for(let j=0;j<=m;j++){const weight=wn[j]*BigInt(j?2:1),k=2*j,nn=BigInt(j);previous+=td(weight,nn*(absTop(data[k])+absTop(data[k+1])));
   for(let l=0;l<=n;l++){const sr=as(S[l][k]),si=as(S[l][k+1]),q=mul([-dt,-dt],quad[l]),
      abs=td(weight,td(mass[l],absTop(sr)+absTop(si)));derivative+=abs;variation+=nn*abs;
    data[k]=add(data[k],mul(q,sr));data[k+1]=add(data[k+1],mul(q,si));}}
  peakT=peakT>derivative?peakT:derivative;const yy=previous+td(dt,variation);peakY=peakY>yy?peakY:yy;
  packet.push({file,initial,lo:L[0],hi:H[0],l:lo,r:hi});
 }
 function finish(){if(expected)throw Error('incomplete transport archive');const sorted=packet.slice().reverse();let cached=-1,opened;
  function get(i){if(i<0||i>=sorted.length)throw Error('archive row out of range');if(cached===i)return opened;const e=sorted[i],b=readFileSync(e.file);
   const f=new Float64Array(b.buffer,b.byteOffset,b.byteLength/8),rows=Array.from({length:n+1},(_,j)=>f.subarray(j*d,(j+1)*d));
   opened=transportElementPowers(e.r,e.l,e.initial,rows);cached=i;return opened;}
  function locate(s){let a=0,b=sorted.length;while(b-a>1){const m=(a+b)>>1;if(sorted[m].lo<=s)a=m;else b=m;}return a;}
  return{entries:sorted,get,locate,endpoint:data.slice(),derivative:peakT,orientationBound:peakY,summary:{panels:sorted.length,
   wholeTimeDerivativeUpper:upper(peakT),wholeMaterialDerivativeUpper:upper(peakY)}};}
 return {element,finish};
}
