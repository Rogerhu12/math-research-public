import {readFileSync} from 'node:fs';
import {physicalSlopeCurvature} from './2026-12-06-e68bc6c3-R487-low-schur-physical-curvature-column.mjs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {ONE,I,div,mul,sq,add,min,max,upper,ep,zero}=pairedFieldPrimitives();
const data=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url),'utf8'));
const model=physicalSlopeCurvature(data,4.061398403453756e-6,6.581255954053919e-7);
const lo=I('.015625')[0],end=I('2.125')[1],N=8192n,mag=x=>x[1]>-x[0]?x[1]:-x[0];
const grid=[...new Set([0n,lo,end,...model.pieceCuts.flat(),...Array.from({length:Number(N)+1},(_,i)=>end*BigInt(i)/N)].filter(x=>x>=0n&&x<=end))].sort((a,b)=>a<b?-1:a>b?1:0);
const lower=v=>{if(v<0n)throw Error('nonnegative coordinate expected');return Number(v)/2**128*(1-4e-15)-1e-34;};
let refined=0,nested=0,unrefinedUpper=0n;
let best=0n,slope=0n,wmin=10n*ONE,log=zero,box=null;
for(let i=1;i<grid.length;i++){
 const l=grid[i-1],r=grid[i],d=r-l,z=model.at([l,r]),gain=mul([d,d],z.u),
  wl=ep(log[0]+min(0n,gain[0]))[0],w=[wl,wl];
 if(r>lo){
  wmin=min(wmin,wl);slope=max(slope,mag(div(z.c,w)));function visit(left,right,values,depth){const dc=min(mag(values.dc),I('2499.092')[1]),cc=div([dc,dc],sq(w))[1];
   if(!depth)unrefinedUpper=max(unrefinedUpper,cc);
   if(cc>I(1900)[1]&&depth<5){const half=(left+right)>>1n;refined++;visit(left,half,model.at([left,half]),depth+1);visit(half,right,model.at([half,right]),depth+1);return;}
   nested++;if(cc>best){best=cc;box=[left,right];}
  }visit(l,r,z,0);
 }
 log=add(log,gain);
}
console.log(JSON.stringify({state:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',eta:4.061398403453756e-6,lambdaMetric:6.581255954053919e-7,
 relativeSouthClockSupport:[.015625,2.125],cells:grid.length-1,refined,nested,unrefinedUpper:upper(unrefinedUpper),radiusQ128Minimum:wmin.toString(),weightedSlopeQ128:slope.toString(),weightedCurvatureQ128:best.toString(),
 radiusMinimum:lower(wmin),slopeUpper:upper(slope),curvatureUpper:upper(best),worst:box.map(v=>[lower(v),upper(v)])},null,2));