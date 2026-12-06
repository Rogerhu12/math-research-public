import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const {I,U,Z,add,sub,mul,div,scale,fromFloat:F,min,max,toFloat}=A;
export function shiftedFiniteCorrelation(old,current,data,finite){
 if(old.stateSha256!==current.stateSha256||old.timesSha256!==current.timesSha256)throw Error('different true field');
 const aa=old.phase.physicalOutputLabel,bb=current.phase.physicalOutputLabel;if(aa.length!==bb.length)throw Error('different mode count');
 const d=[Z,Z,Z],h=[Z,Z,Z],abs=x=>{const m=max(-x[0],x[1]);return [m,m];};
 for(let i=0;i<aa.length;i++){
  let z=scale(abs(sub(F(aa[i]),F(bb[i]))),3),v=scale(abs(F(aa[i])),3);
  for(let k=0;k<3;k++){z=scale(z,i+1);v=scale(v,i+1);d[k]=add(d[k],z);h[k]=add(h[k],v);}
 }
 const m0=sub(U,h[0]),m1=F(finite.finitePhysicalOutputSlope[0]),
  delta1=add(div(d[1],m1),div(mul(h[1],d[0]),mul(m0,m1))),
  delta2=add(add(div(d[2],m1),div(mul(h[2],d[0]),mul(m0,m1))),mul(delta1,add(scale(div(h[1],m0),2),delta1)));
 const ans={};for(const [key,fee] of [['finiteH1OverQ',div(d[0],I('.74163025'))],['DxLogFiniteH1OverQ',delta1],['DxxLogFiniteH1OverQ',delta2]]){
  ans[key]=toFloat([F(data[key][0])[0]-fee[1],F(data[key][1])[1]+fee[1]]);
 }
 ans.northernDifferenceJets=d.map(v=>toFloat(v)[1]);return ans;
}