/* Calibrate an auxiliary trace, then enclose the DtN at the original physical data. */
import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync,unlinkSync} from 'node:fs';
import {join} from 'node:path';
import {readBalancedMeridianInput} from './2026-12-07-e68bc6c3-R580-balanced-meridian-input.mjs';

const original=new URL('./2026-12-07-e68bc6c3-R570-verified-polar-meridian.mjs',import.meta.url);
const raw=readFileSync(original),blob=createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex');
if(blob!=='5af9e17d9736a138823c8fd49e82182459ce97c2')throw Error('different R570 cap verification');
let code=raw.toString();
function replace(a,b){if(code.split(a).length!==2)throw Error('missing original signed cap expression '+a);code=code.replace(a,b);}
replace('d=hex(floatHex(C.d))','d=C.dQ??hex(floatHex(C.d))');
replace('if(C.d >= -2.09 || C.d <= -2.12)','if(d[1]>=I("-2.09")[0] || d[0]<=I("-2.12")[1])');
replace('let qv=add(tail(v,2),mul(absRel,eL))', 'const update=[];let qv=add(tail(v,2),mul(absRel,eL))');
replace('qv=add(qv,mul(wt[j],abs(add(target,induced))));',
  'if(j<=J)update.push(div(neg(add(target,induced)),times)); qv=add(qv,mul(wt[j],abs(add(target,induced))));');
replace('return {...wide,rawWeakWiener:',`const mid=x=>(x[0]+x[1])/2n;
 const dNext=mid(add(d,mul(d,div(sub(V[0],vm),mul(two,vm)))));
 const centers=[mean,...osc.slice(0,354).map(v=>div(mul(A0,v),two))];
 return {centers:centers.map(x=>x.map(String)),meanFee:String(me[1]),oscFee:String(oerr[1]),primFee:String(rawPrimitiveRemainder[1]),dNext:String(dNext),update:update.map(x=>Number(mid(x))/2**128),...wide,rawWeakWiener:`);
code+=`
export function calibratedCap(state,side,J,passes){
 if(state.degree!==96||state.warp!==.43)throw Error('different physical boundary');
 const P=pairedFieldPrimitives(),cap=actualPolarTracePrimitives(),m=fixedCutMetrics(P)[side],v=state.Z[side?state.Z.length-1:0];
 const K=3*J+8,sel=selectedData[side],u=Number(m.u[0])/2**128;
 let ac=Array.from({length:J},(_,i)=>sel.ac[i]??0),dQ=P.hex(P.floatHex(sel.d));
 const history=[];let best=null,bestScore=Infinity;
 for(let pass=0;pass<passes;pass++){
  const C=approximateRadial(ac,side,u,J,K,12);Object.assign(C,{J,K,d:sel.d,dQ});
  const cur=verifyRadialTrial(P,C,side,m,101);
  const z=verifyScalarTrial(P,cap,v,C,cur,m,side,101);
  if(z.centers.length!==355 || BigInt(z.meanFee)<0n || BigInt(z.oscFee)<0n)throw Error('physical signed rows');
  const score=z.momentMeanError+z.momentOscShared;
  if(!Number.isFinite(score))throw Error('nonfinite weak error');
  history.push({pass,d:dQ.map(String),ac:[...ac],score,mean:z.physicalMeanMisfit,angular:z.physicalAngularMisfit,cur:cur.diagnostic});
  if(score<bestScore){best={...z,pass,dQ:dQ.map(String),ac:[...ac]};bestScore=score;}
  ac=ac.map((q,i)=>q+z.update[i]);const next=BigInt(z.dNext);dQ=[next,next];
 }
 return {side,J,K,passes,best,history};
}
`;
const tmp=new URL('./.r628-recenter-cap-'+process.pid+'.mjs',import.meta.url);
writeFileSync(tmp,code,{flag:'wx'});
try {
 const {calibratedCap}=await import(tmp.href), packet=readBalancedMeridianInput(process.argv[2]);
 const out=process.argv[3], side=Number(process.argv[4]), J=Number(process.argv[5]??12);
 if(![0,1].includes(side)||!Number.isInteger(J)||J<7||J>24)throw Error('valid cap and trial degree required');
 const row=calibratedCap(packet.cutState,side,J,5);
 writeFileSync(join(out,'calibrated-cap-'+side+'.json'),JSON.stringify(row)+'\n');
 console.log('CALIBRATED_R497_CAP',JSON.stringify({side,J,pass:row.best.pass,meanFee:row.best.meanFee,oscFee:row.best.oscFee,primFee:row.best.primFee,history:row.history.map(({mean,angular,score})=>({mean,angular,score}))}));
} finally {unlinkSync(tmp);}
