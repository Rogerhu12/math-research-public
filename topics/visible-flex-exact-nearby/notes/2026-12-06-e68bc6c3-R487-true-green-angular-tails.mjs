/* Whole physical-angular tails for genuine Green conductivity coefficients.
 * All actual-field inequalities are the successful full-annulus R496 inputs.
 * Finite DFT coefficients and radial continuity remain separate obligations.
 */
import {I,U,add,sub,mul,div,sq,sqrt,exp,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function certifyGreenAngularTails(){
 const rv=I('.30482508'),wl=I('.56890833'),pu=I('1.510108'),au=I('.511009'),vu=I('4.770958'),
  original=div(sq(add(pu,au)),sq(add(sqrt(scale(rv,2)),sqrt(wl)))),
  c=div(I('1.15'),I('3.15')),mu=div(add(original,c),sub(U,mul(original,c))),
  den=sqrt(mul(scale(rv,2),wl)),
  A11=div(add(scale(vu,2),sq(au)),den),A12=div(mul(pu,au),den),A22=div(add(scale(vu,2),sq(pu)),den),
  B=[add(div(A11,I('.84')),U),A12,add(mul(A22,I('2.15')),U)],rows=[];
 for(const ws of ['0','.001','.002','.005','.00995']){
  const w=I(ws),d=sub(I('.017'),w),
   tail=x=>div(scale(mul(x,exp(scale(d,-1537))),2),sub(U,exp(scale(d,-1)))),
   alias=x=>div(scale(mul(mul(x,exp(scale(I('.017'),-2560))),exp(scale(w,1536))),2*3073),sub(U,exp(scale(I('.017'),-4096))));
  rows.push({weight:ws,tails:[mu,...B].map(x=>toFloat(tail(x))[1]),retainedAliases:[mu,...B].map(x=>toFloat(alias(x))[1])});
 }
 return {status:'directed whole-angular tails of the specified final-field Green conductivity; no finite coefficient contraction claimed',
  scalarStateSha256:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',
  input:'R496 final whole-annulus bidirectional complex bounds, physical |Im(3 theta)|<=.017',
  radialScaleRange:[.84,2.15],originalBeltramiComplexModulusUpper:toFloat(original)[1],
  coefficientOrder:['scaled Beltrami mu','B11','B12','B22'],complexModulusUpper:[mu,...B].map(x=>toFloat(x)[1]),
  fftNodes:4096,retainedPhysicalModes:1536,weightedRows:rows,
  remaining:'finite DFT coefficients with arithmetic error; full radial second-derivative interpolation prices; genuine cap extension; posterior trial pair and KW pairing'};
}
