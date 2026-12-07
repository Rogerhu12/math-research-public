import {I,U,Z,add,sub,mul,div,sq,sqrt,scale,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
const sum=(...x)=>x.reduce(add,Z),prod=(...x)=>x.reduce(mul,U),top=x=>toFloat(x)[1];
export function compareNatural(row){
 const north=row.side==='north',m=row.m,wl=I(north?'.009733273':'.01831563'),rh=I(north?'.00619':'.01829');
 const rmax=I(north?'.635':'.998'),rmin=I(north?'.634':'.998'),f=I(row.normalizedDirichletIncrement),dc=I(row.centerIncrement);
 const lo=I('2.06'),d0=I('2.104'),xi=div(dc,I('2.1031'));
 const eta=div(I(row.energy??(m===3?'2.135727e-9':'3.465329e-9')),I(16)),G=north?mul(I('1.235'),eta):Z;
 const t=div(sum(mul(exp(scale(G,2)),sum(row.m===15?Z:I('2.85e-12'),prod(I('1.000008'),I(16),eta))),mul(sub(exp(scale(G,2)),U),I('2.21212'))),sq(I('2.09')));
 const da=add(div(f,sub(U,I('.010847'))),mul(I('.003000411'),xi)),dCur=prod(I('1.016'),div(I(2),I('.909')),da);
 const deltaV=prod(rh,I('2.09'),div(f,I(4))),deltaU=sum(deltaV,prod(rh,I('2.12'),sum(div(add(mul(I('1.001'),t),mul(I('.0141'),f)),I('.9997')),div(add(mul(I('.0431'),f),mul(I('.00027'),t)),I(3)))));
 const dD=add(mul(I('.000343201'),da),mul(I('4.128e-7'),xi)),deltaSupport=sum(mul(dc,I('1.0000012')),mul(d0,dD));
 const deltaY=sum(deltaV,deltaU,deltaSupport,div(prod(I('2.14'),rh,dCur),I('1.499')));
 const deltaA=mul(rmax,add(div(dCur,sq(lo)),div(prod(I('2.032'),deltaY),prod(lo,sq(lo))))),deltaPotential=div(mul(I(6),deltaY),sq(sq(lo)));
 const k0=I('.0004'),a=I('1.998'),weight=div(I(2),prod(lo,sq(lo))),amin=div(rmin,sq(d0));
 const z=div(add(I('.061'),div(prod(weight,k0),prod(amin,a,sqrt(a)))),sub(I('.939'),div(prod(weight,k0),prod(amin,sq(a)))));
 const grad=add(U,z),mass=add(sqrt(div(k0,a)),div(mul(z,sqrt(k0)),a));
 const ell=add(mul(deltaA,sq(grad)),mul(deltaPotential,sq(mass)));
 const naturalPhysical=add(mul(exp(scale(G,3)),ell),mul(sub(exp(scale(G,3)),U),I('.30')));
 const oldGap=div(I(north?'4.828840e-14':'8.46263e-13'),prod(I(north?'.143':'.225'),sq(wl)));
 const oldRaw=prod(I(11),oldGap,add(I('.30'),prod(I('.112'),I('224.02'))));
 const fullCut=mul(I('1.0000161'),add(naturalPhysical,oldRaw));
 return {m,side:row.side,curvatureDifference:top(dCur),developedSupportDifference:top(deltaY),coefficientDifference:top(deltaA),potentialDifferenceOverK:top(deltaPotential),
 naturalToNaturalHOneHalf:top(naturalPhysical),originalRawMinusNatural:top(oldRaw),completeFieldCutTransfer15:top(add(fullCut,I(row.seamFormOnIndices0Through15)))};
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const rec=JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R562-complete-projected-polar-gap-receipt.json',import.meta.url)));
 console.log(JSON.stringify(rec.map(compareNatural),null,2));
}
