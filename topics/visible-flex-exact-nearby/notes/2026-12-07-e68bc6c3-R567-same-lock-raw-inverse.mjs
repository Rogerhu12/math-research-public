import {I,Z,U,add,sub,mul,div,sq,sqrt,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {materialBodyTransfer} from './2026-12-07-e68bc6c3-R562-whole-material-body-transfer.mjs';
import {projectedCapGap} from './2026-12-07-e68bc6c3-R562-complete-projected-polar-gap.mjs';
import {compareNatural} from './2026-12-07-e68bc6c3-R562-natural-polar-transfer.mjs';
import {directionalRowsForLockedField} from './2026-12-07-e68bc6c3-R567-complete-sixteen-mode-degree.mjs';
function price(){
const sum=(...a)=>a.reduce(add,Z),prod=(...a)=>a.reduce(mul,U),top=x=>toFloat(x)[1];
const P=I('1.515'),A=I('.515'),w=I('1.724'),W=I('.630'),XX=I('2.063'),M=I('.422'),C=I('3.212'),v=I('2.213'),J=div(U,W),E=I('1.681389e-9'),f=I('1.354e-8'),cap=I('1.127e-12'),b=I('12.1');
const nu=mul(div(scale(w,2),sqrt(W)),sqrt(add(sq(add(mul(P,XX),mul(A,M))),sq(add(mul(P,M),mul(A,C))))));
let g=U;for(let j=1;j<=15;j++)g=add(g,div(I(2),sqrt(I(1+9*j*j))));const embed=mul(I('1.000008'),sqrt(g));
const phi=mul(embed,add(mul(sqrt(I(5)),J),nu));
const val=mul(I('1.235'),add(U,prod(I(6),v,J)));
const dgrad=sum(prod(I('13.261'),add(U,prod(I(6),v,J))),prod(I('7.41'),add(mul(mul(w,sqrt(add(sq(P),sq(A)))),J),mul(v,nu))));
const mass=prod(I(3),sum(mul(f,phi),prod(cap,sq(embed),J),prod(E,b,J),mul(prod(sq(w),I('2.001'),I('1.885e-9')),J)));
const eta=div(sum(mul(f,add(val,dgrad)),prod(cap,val,embed),prod(E,b,val,sqrt(I('11.971')))),I(16));
const ef=sum(I('.000080443'),mass,I('.00000401607'),I('.00000001001'));
const ep=sum(I('.00001819425'),I('.00000713018'),I('.00000005'),eta);
const delta=sqrt(add(sq(ef),sq(ep))),Mb=I('1987.763'),inv=div(Mb,sub(U,mul(Mb,delta)));
return {delta:top(delta),inverse:top(inv),field:top(ef),eta:top(ep),trueInvWGrad:top(nu),finiteProductEmbed:top(embed),testProduct:top(phi),testMetric:top(add(val,dgrad)),additionalMass:top(mass),additionalEta:top(eta)};}
export function completeLockedInverse(mid,outer,provided){
 const grid=provided??directionalRowsForLockedField(mid,outer);
 const amps=([l,r],w)=>[r<4.6473||l>6.757?Z:mul(I('13.261'),w),r<4.6473?Z:I('1.235')];
 const angular=materialBodyTransfer(mid,outer,15,grid);
 const metric=materialBodyTransfer(mid,outer,15,grid,amps);
 const caps=[false,true].map((n,i)=>compareNatural({...projectedCapGap(15,n,grid.cut[i],{energy:'1.681389e-9',zeroQuintic:true}),energy:'1.681389e-9'}));
 if(angular.gradientCoefficient>=.000080443||angular.pointwise.potential>=.000080443||metric.volumeEtaOver16>=.00001819425||caps.some(c=>c.completeFieldCutTransfer15>=.00000401607))throw Error('radial or polar envelope');
 return {angular,metric,caps,result:price()};
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const read=s=>JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R539-'+s+'-coefficient-receipt.json',import.meta.url)));
 console.log(JSON.stringify(completeLockedInverse(read('middle-radial'),read('outer-polar')),null,2));
}
