import { I, U, abs, add, sub, mul, div, sq, scale, fromFloat, toFloat } from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

export function lockingCertificate(receipt) {
  const state = '27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203';
  const times = '86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8';
  if (!receipt.complete || receipt.run !== '47694706878' || receipt.stateSha256 !== state || receipt.timesSha256 !== times)
    throw Error('expected the completed original weighted physical comparison');
  const flow = receipt.transport;
  const phase = receipt.phase;
  if (!flow.exactFullCubicTime || flow.physicalParents !== 3673 || flow.materialCells !== 7185)
    throw Error('wrong physical comparison partition');
  const center = fromFloat(phase.finalPhysicalC);
  const absoluteCenter = [abs(center), abs(center)];
  if (absoluteCenter[1] >= I('1e-8')[0]) throw Error('fitted point outside the checked material expansion');
  const base = fromFloat(phase.baseResidual);
  const linear = fromFloat(phase.linearParameterResidual);
  const quadratic = fromFloat(phase.quadraticParameterResidual);
  const material = add(base, add(mul(absoluteCenter, linear), mul(sq(absoluteCenter), quadratic)));
  let deviation = I(0);
  for (let j = 1; j <= phase.physicalOutputLabel.length; j++) {
    const magnitude = abs(fromFloat(phase.physicalOutputLabel[j - 1]));
    deviation = add(deviation, scale([magnitude, magnitude], 3 * j));
  }
  const lower = sub(U, deviation);
  const upper = add(U, deviation);
  const alpha = [1693, 2228, 733];
  const defect = add(fromFloat(phase.realE0), mul(upper, material));
  const slope = mul(I('.6659933'), lower);
  const half = div(defect, slope);
  const radius = I('5.596426104e-8');
  if (half[1] >= radius[0] || lower[0] <= 0n) throw Error('strict irrational bracket failed');
  const left = sub(center, radius);
  const right = add(center, radius);
  const limit = I('5.597424556e-8');
  if (abs(left) >= limit[0] || abs(right) >= limit[0]) throw Error('physical parameter range');
  // The sharp outward root bound uses the proved half-width, while the two OPEN faces use radius.
  const exact = add(absoluteCenter, half);
  if (exact[1] >= I('5.597424555e-8')[0]) throw Error('declared R511 constant interval too narrow');
  return {run:receipt.run,stateSha256:state,timesSha256:times,physicalParents:flow.physicalParents,
    completeMaterialCells:flow.materialCells,irrationalPolynomial:alpha,selectedRoot:'(-1114+3 sqrt(3))/1693',
    fittedPhysicalC:phase.finalPhysicalC,outputSlope:toFloat([lower[0],upper[1]]),
    completeMaterialErrorAtFit:toFloat(material)[1],finiteRealCircleError:phase.realE0,fullEvenErrorAtFit:toFloat(defect)[1],
    signedDerivativeMagnitudeLower:toFloat(slope)[0],halfWidth:toFloat(half)[1],absoluteRootUpper:toFloat(exact)[1],
    strictOuterFaces:[toFloat(left)[0],toFloat(right)[1]],analyticNarrowStripPassed:false};
}

if (typeof process !== 'undefined' && process.argv[1]?.endsWith('amplitude-locked-physical-phase-and-weak-rows.mjs')) {
  const {readFileSync} = await import('node:fs');
  const input = new URL('./2026-12-06-e68bc6c3-amplitude-weighted-physical-foot-receipt.json', import.meta.url);
  console.log(JSON.stringify(lockingCertificate(JSON.parse(readFileSync(input,'utf8'))), null, 2));
}
