import {priceTwoRows} from './2026-12-07-e68bc6c3-R487-two-actual-weak-rows-along-the-phase.mjs';
import {lockedBulkTransfer} from './2026-12-07-e68bc6c3-R487-locked-physical-bulk-transfer.mjs';
import {finishLocked} from './2026-12-07-e68bc6c3-R487-locked-physical-border-transfer.mjs';
import {lockedSeparatedRows} from './2026-12-07-e68bc6c3-R487-locked-complete-low-feedback.mjs';
import {I,U,Z,fromFloat,add,sub,mul,div,sq,sqrt,scale,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const output={scalar:'.00000000008959390',collar:'.0000000007860204',auxiliary:'.00000000000005019300'};
const up=x=>toFloat(x)[1],s=(...q)=>q.reduce(add,Z),p=(...q)=>q.reduce(mul,U);
export function finalLabelBorders(){
 const rows=priceTwoRows(output.scalar,'.00000000080',1024,{terminalRadius:true}), annular=lockedBulkTransfer(output), b2=finishLocked(annular,output),fixed=finishLocked(annular,{...output,frozenProfile:true});
 if(!(rows.oppositeFaceMargin[0]>0&&rows.nuRootByDerivative[1]<up(I(output.collar))&&rows.multiplierMax[1]<up(I(output.auxiliary))))throw Error('failed locked row identity');
 const c=I(output.scalar),kk=I(output.auxiliary),cap=p(sqrt(I(2)),I('1.000008'),c,add(mul(I('.227'),I('.000167')),mul(I('1.1'),I('.0000000004')))),strength=s(fromFloat(annular.deltaBodyL2),I('.00000000002251637'),I('.000000000000001'),cap,mul(kk,I('40.053')));
 const high=lockedSeparatedRows(annular,{...output,frozenProfile:true,lowRhs:'.000000024080',analyticRhs:'.0000032',inverse:[4691,3092]});
 const highStrength=s(p(sqrt(I('11.970')),I('2.967'),fromFloat(high.F),fromFloat(high.J)),mul(I('40.053'),kk),p(I(2),I('.70'),div(c,sub(I('.04'),c))));
 if(!(up(strength)<.000000024080&&up(highStrength)<.0000032&&fixed.lockedFullRadialInverse[0]<4691&&fixed.lockedFullRadialInverse[1]<3092))throw Error('unpaid transfer');
 return {input:{...output,phaseReceipt:'d0db2a1c37be000451ba94a42602060570dc381b',physicalState:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203'},rows,annular,b2,fixed,realCompleteWeakSource:up(strength),shiftedAnalyticSource:up(highStrength),high};
}
if(import.meta.url===`file://${process.argv[1]}`) console.log(JSON.stringify(finalLabelBorders(),null,2));