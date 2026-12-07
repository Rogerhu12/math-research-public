import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {materialBodyTransfer} from './2026-12-07-e68bc6c3-R562-whole-material-body-transfer.mjs';
import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
const sum=(...v)=>v.reduce(add,Z),prod=(...v)=>v.reduce(mul,U),up=a=>toFloat(a)[1];
export function completeColumns(mid,polar,m,provided){
 const amps=([l,r],w)=>[r<4.6473||l>6.757?Z:mul(I('13.261'),w),r<4.6473?Z:I('1.235')];
 const body=materialBodyTransfer(mid,polar,m,provided,amps);
 const w=I('.009734'),rho=I('.00619'),d=I('2.12'),dlo=I('2.09'),u=I('.9997'),g=I('1.235'),T=I('.00297');
 const t=div(I('2.213'),sq(dlo)),tlow=I('.5'),wr=prod(w,rho,d);
 const mean=div(add(sq(w),mul(wr,sum(sub(I('1.004'),tlow),mul(I('.0141'),T),mul(I('.001'),t)))),u);
 const nonmean=div(mul(wr,sum(I('.00014'),mul(I('.0431'),T),mul(I('.00027'),t))),I(3));
 const cap=prod(I('1.000008'),div(scale(g,4),I(16)),I('.145'),add(mean,nonmean));
 const seams=div(prod(I('1.000008'),g,I(50),sq(w),I('8.3e-9')),I(16));
 const eta=sum(I(body.volumeEtaOver16),cap,seams,I(".00000005"));
 const length=I(m===3?'.0191':'.00253'),q=I('1.006e-9'),xi=I(m===3?'3.25e-6':'3.30e-6'),ell=I(m===3?7/2048:1/2048);
 const gamma=mul(xi,sq(ell)),e=exp(scale(gamma,2));
 const Cinc=sum(mul(sub(e,U),I('8.525')),mul(e,sum(q,div(prod(I('2.32'),I('.4'),xi,ell),sq(I('1.58'))),
   div(prod(I('3.132'),xi,sq(ell)),sq(I('1.58'))),div(prod(xi,ell,I('1.513')),I('1.58')))));
 const kw=div(mul(I(12),sqrt(add(mul(I('11.9701'),sq(q)),mul(length,sq(Cinc))))),I('.38821'));
 const field=I(m===3?'.00007230':'.0002805');
 return {...body,northCapDifferenceOver16:up(add(cap,seams)),wholeEtaOver16:up(eta),frozenExternalColumn:up(kw),
        retainedAngularIndices:'0 through 15',completeBorderDifference:up(sqrt(sum(sq(field),sq(eta),sq(kw))))};
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const get=s=>JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R539-'+s+'-coefficient-receipt.json',import.meta.url)));
 const mid=get('middle-radial'),polar=get('outer-polar');
 console.log(JSON.stringify([3,7].map(m=>completeColumns(mid,polar,m)),null,2));
}
