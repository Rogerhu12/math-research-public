import {I,U,add,mul,div,sub,sq,exp,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function pricePositiveMeanGauge() {
 const half=I('.00000035'),rate=I('.198888282'),m=I('.000000000001225'),
  c=I('.00000001'),nu0=div(scale(m,4),rate),all=div(scale(add(m,c),4),rate),
  gg=div(I('.000000109369'),half),ss=div(I('.000000387445'),half),
  kk=div(I('.000003657211'),half),enlarge=exp(scale(mul(half,gg),2));
 function fees(n){return [mul(n,gg),mul(n,mul(ss,enlarge)),mul(n,mul(kk,enlarge))];}
 const [G,H,k]=fees(nu0),D=sub(exp(scale(G,2)),U),d=add(mul(H,I('1.512')),D),
  a=mul(H,I('.513')),cof=add(mul(I('15.677'),d),scale(mul(I('1.141'),a),2)),
  raw=add(I('.000000001884828'),add(cof,add(sq(d),add(sq(a),add(mul(k,I('4.42428')),mul(I('4.42428'),mul(add(I('2.477'),k),D))))))),
  residual=mul(exp(scale(G,4)),raw),F=fees(all);
 if(residual[1]>=I('.0000000042')[0]||all[1]>=I('.0000002012')[0])throw Error('positive annular mean-gauge budget');
 return {entireAdmissibleScalarMagnitude:1e-8,slopeResponseMagnitude:toFloat(div(I(4),rate))[1],meanZeroPhysicalMetricAtCenter:toFloat(nu0)[1],maxPhysicalMetricAtPhase:toFloat(all)[1],centerFullRawGaussResidual:toFloat(residual)[1],phaseRangeLogRadiusSlopeCurvatureFees:F.map(t=>toFloat(t)[1])};
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('amplitude-positive-only-mean-gauge-prices.mjs'))console.log(JSON.stringify(pricePositiveMeanGauge(),null,2));