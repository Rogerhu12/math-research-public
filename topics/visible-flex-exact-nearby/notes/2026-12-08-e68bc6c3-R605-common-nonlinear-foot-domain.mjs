/* New full true-foot common-domain and joint Hessian consumer.
 * Only already certified positive envelopes enter; no old producer is replayed. */
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const pins={
 '2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs':'7f6bc48900087f2fd2fe174210849a15fe3d9ab9',
 '2026-12-08-e68bc6c3-R603-middle-joint-velocity-receipt.json':'569fa28d5942cf2f63572d79d86074e3ce972545',
 '2026-12-08-e68bc6c3-R603-complex-root-joint-velocity-receipt.json':'ca5c56484d080e6f96a6045cc5032f4dad62e957',
 '2026-12-08-e68bc6c3-R603-two-sided-base-jets-receipt.json':'ff5d8b4b6f7ce820c9cbe075c5f9d8e601a64182',
 '../results/R592-analytic-characteristic-coordinates-at-the-forty-seven-mode-rotation-root.md':'e2c7337cb434eb5a4ce1a734ba5993fca8170bc9'
};
for(const [p,sha] of Object.entries(pins)){
 const b=readFileSync(new URL(p,import.meta.url));
 if(createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==sha)throw Error(p);
}
function completeFlowPrices(A,middle,root,base){
 const {I,U,Z,add,sub,mul,div,sqrt,exp,toFloat,fromFloat}=A;
 const upper=x=>[0n,fromFloat(x)[1]],qUpper=x=>[0n,BigInt(x[1])];
 const sum=xs=>xs.reduce(add,Z),R=I('.00039'),D=I('.0001'),r1=I('.0002'),r0=I('.00015'),delta=sub(r1,r0);
 const a=div(sub(U,div(I('.0027'),I('.07158'))),add(U,div(I('.0027'),I('.07158'))));
 const q=base.sides.map(s=>div(mul(div(fromFloat(s.C),a),fromFloat(s.w)),sqrt(mul(fromFloat(s.WLower),a))));
 const qw=q.map(x=>div(mul(mul(I(3),exp(I('.006102'))),x),I('.739814705')));
 const rootFirst=[Z,Z,Z],rootSecond=Array.from({length:3},()=>[Z,Z,Z]);
 for(const row of root.rows){
  const w=mul(I(22),I(row.zone==='platform'?'.00008':'.00006')),p=row.q160;
  const f=[qUpper(p.betaScalar),qUpper(p.betaEta),Z],
   m=[[qUpper(p.betaScalarScalar),qUpper(p.betaScalarEta),Z],
      [qUpper(p.betaScalarEta),qUpper(p.betaEtaEta),Z],[Z,Z,Z]];
  for(let i=0;i<3;i++){rootFirst[i]=add(rootFirst[i],mul(w,f[i]));
   for(let j=0;j<3;j++)rootSecond[i][j]=add(rootSecond[i][j],mul(w,m[i][j]));}
 }
 const middleFirst=middle.baseNorthFirst.map(upper),middleSecond=middle.baseNorthSecond.map(row=>row.map(upper));
 const first=middleFirst.map((x,i)=>add(x,rootFirst[i])),
  second=middleSecond.map((row,i)=>row.map((x,j)=>add(x,rootSecond[i][j])));
 const response=I('3.6'),noLabelHessian=second.map((row,i)=>row.map((x,j)=>
  add(mul(response,x),div(mul(mul(I(2),response),mul(first[i],first[j])),delta))));
 const cubeMiddle=['.0000005','.000000001','.00001'].map(I),
  cubeRoot=['.000002','.000000001','0'].map(I);
 const cubeDisplacement=add(sum(middleFirst.map((x,i)=>mul(x,cubeMiddle[i]))),
  sum(rootFirst.map((x,i)=>mul(x,cubeRoot[i]))));
 const geometry={
  basePhysicalWidth:mul(mul(I('2.633590007'),I('2.57')),R),
  northDerivativeBound:add(mul(I('1.042496'),I('1.138')),I('.01')),
  baseSouthNorthDerivative:div(mul(I('2.220475190'),exp(I('.006102'))),I('.739814705')),
  baseSouthMaterialDerivative:div(mul(mul(I('2.633590007'),I('2.220475190')),exp(I('.006102'))),I('.739814705')),
  northCoordinateInput:mul(I('3.1'),I('.00004')),
  totalFlowDomain: add(r1,D),flowCauchyReserve:sub(sub(R,D),r1),
  futureFlowDerivative:add(U,div(D,sub(sub(R,D),r1))),
  responseCauchyReserve:delta,cubeDisplacement
 };
 const check=(x,b)=>{if(!(x[1]<I(b)[0]))throw Error('strict gate '+b);};
 check(geometry.basePhysicalWidth,'.0027');check(geometry.northDerivativeBound,'1.2');
 check(geometry.baseSouthNorthDerivative,'3.1');check(geometry.baseSouthMaterialDerivative,'8');
 check(geometry.northCoordinateInput,'.00015');check(geometry.futureFlowDerivative,'3');
 check(cubeDisplacement,'.0001');for(const x of qw)check(x,'22');
 const dual=(x)=>({decimal:toFloat(x),q160:x.map(String)}),
  matrix=M=>M.map(row=>row.map(dual));
 return {radii:{northReference:'.00039',totalDisplacement:'.0001',largerMovingBase:'.0002',smallerMovingBase:'.00015',southPhysicalX:'.00004'},
  slots:['arbitrary reference scalar eight-jet norm','delta_eta','delta_xi'],
  geometry:Object.fromEntries(Object.entries(geometry).map(([k,v])=>[k,dual(v)])),
  rootQ:q.map(dual),rootWeight:qw.map(dual),middleFirst:middleFirst.map(dual),
  rootFirst:rootFirst.map(dual),rootSecond:matrix(rootSecond),
  completeFirst:first.map(dual),completeSecond:matrix(second),
  noNorthLabelHessian:matrix(noLabelHessian),
  fullDirectionalFormula:'V_i <= K_i + 3.6 A_i; H_ij <= 3.6 A_ij + (A_i V_j + A_j V_i)/.00005',
  proofDomain:'moving strips r_j+E(t); E(t)+remaining(t)<=D; both true feet and affine north/south labels',
  exclusions:['not a contraction test','does not transfer a weak inverse into this analytic norm','true phase control h+xi d1A3 must enter the scalar slot too']};
}
const read=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8'));
const out=completeFlowPrices(A,
 read('2026-12-08-e68bc6c3-R603-middle-joint-velocity-receipt.json'),
 read('2026-12-08-e68bc6c3-R603-complex-root-joint-velocity-receipt.json'),
 read('2026-12-08-e68bc6c3-R603-two-sided-base-jets-receipt.json'));
const text=JSON.stringify({pins,...out},null,2)+'\n';
if(process.argv[2])writeFileSync(process.argv[2],text);else console.log(text);
