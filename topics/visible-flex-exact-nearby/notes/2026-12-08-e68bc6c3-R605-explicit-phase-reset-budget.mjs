/* Explicit true-phase correction from the two actual foot residuals. */
import{readFileSync,writeFileSync}from'node:fs';
import{createHash}from'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const pins={
 '2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs':'7f6bc48900087f2fd2fe174210849a15fe3d9ab9',
 '2026-12-08-e68bc6c3-R603-moving-root-metric-jets-receipt.json':'1b778da80d3646a1760d19a44fb8441da44198bb',
 '2026-12-08-e68bc6c3-R603-complex-root-joint-velocity-receipt.json':'ca5c56484d080e6f96a6045cc5032f4dad62e957',
 '2026-12-08-e68bc6c3-R596-uniform-direct-phase-retraction.md':'d5c371b34e724d31539ad6df62b381dc2b07cf62'
};
for(const[p,sha]of Object.entries(pins)){const b=readFileSync(new URL(p,import.meta.url));
 if(createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==sha)throw Error(p);}
function phaseRetractionPrices(A,roots,complexRoot,flow){
 const {I,U,Z,add,sub,mul,div,sq,sqrt,exp,toFloat,fromFloat,abs}=A;
 const upper=x=>[0n,fromFloat(x)[1]],q=x=>[0n,BigInt(x[1])],
 N=complexRoot.complexBase[1],row=complexRoot.rows.find(x=>x.side===1&&x.zone==='platform'),
 wr=upper(N.w),ur=upper(N.u),e=I('2e-6'),eta=I('1e-7'),
 l1=q(roots.rows[1].q160.alignedLogWFirst),
 u1=q(roots.rows[1].q160.alignedUFirst),up=add(ur,mul(eta,u1)),
 er=div(U,sq(I('1.59269'))),ku=wr,k2=add(sq(wr),mul(ur,wr)),
 ps=add(upper(N.p),mul(e,wr)),as=add(upper(N.a),mul(e,wr)),
 ch=mul(er,add(k2,mul(up,ku))),
 wh=add(I(2),mul(I(2),mul(er,mul(ku,add(ps,as))))),
 lh=add(div(ch,I('.45')),div(wh,I('2.1'))),
 le=add(l1,add(div(q(row.q160.C_eta),I('.45')),div(q(row.q160.W_eta),I('2.1'))));
 if(lh[1]>=I(10)[0]||le[1]>=I(100)[0])throw Error('density log derivative');
 const pulse=I('.00342'),pulse2=sq(pulse),wmin=I('1.5814'),w2=sq(wmin),
 boost=exp(I('.0081')),u=I('.4'),a0=I('2.32'),a1=I('.789'),a2=I('3.14'),
 rawControl=[mul(pulse2,a0),div(mul(pulse,a0),wmin),div(mul(pulse2,a1),wmin),
  div(add(a0,mul(u,mul(pulse,a0))),w2),
  div(add(mul(pulse,a1),mul(u,mul(pulse2,a1))),w2),
  div(add(mul(pulse2,a2),mul(u,mul(pulse,a0))),w2),
  div(mul(pulse,a0),w2),div(mul(pulse2,a1),w2)],
 controlJets=rawControl.map(x=>mul(x,boost));
 for(let i=0;i<8;i++)if(controlJets[i][1]>=I(i===3?'2':'.0051')[0])throw Error('control scalar jets');
 const logRatio=add(mul(I(10),e),mul(I(100),eta)),
 b0=div(mul(I(3),I('.87443078')),I('.919527625130')),
 b=mul(sub(b0,div(I('.03'),I('.739814705'))),exp([-logRatio[1],-logRatio[0]])),
 m=I('.00346969'),counterterm=div(U,mul(b,m)),
 ah=q(flow.completeFirst[0].q160),ax=q(flow.completeFirst[2].q160),
 controlDisplacement=add(mul(ah,I('.0051')),ax);
 if(b[0]<=I('2.8')[1]||counterterm[1]>=I(103)[0]||controlDisplacement[1]>=I('1.6')[0])throw Error('retraction gate');
 const dual=x=>({decimal:toFloat(x),q160:x.map(String)});
 return{complexControlEightJets:controlJets.map(dual),logQScalar:dual(lh),logQEta:dual(le),logDensityRatio:dual(logRatio),
 originalLabelOverPrimitive:dual(b0),currentLabelOverPrimitive:dual(b),
 controlPerReturnDefect:dual(counterterm),
 weightedDisplacementPerControl:dual(controlDisplacement),
 displacementPerReturnDefect:dual(mul(I(103),I('1.6'))),
 physicalStrongJetPerReturnDefect:'206',
 hypotheses:'complete direct-phase hypotheses and current R605 seven-jet domain; candidate north label derivative increment <=.01 in normalized physical X',
 defect:'epsilon = ||e_plus-e_minus||_real, in normalized angle radians',
 exclusions:['raw Gauss and Cauchy equations still need their actual residual update','this does not reconstruct an exact analytic conjugacy']};
}
const read=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8'));
const out=phaseRetractionPrices(A,
 read('2026-12-08-e68bc6c3-R603-moving-root-metric-jets-receipt.json'),
 read('2026-12-08-e68bc6c3-R603-complex-root-joint-velocity-receipt.json'),
 read('2026-12-08-e68bc6c3-R605-common-nonlinear-foot-domain-receipt.json'));
const text=JSON.stringify({pins,...out},null,2)+'\n';
if(process.argv[2])writeFileSync(process.argv[2],text);else console.log(text);
