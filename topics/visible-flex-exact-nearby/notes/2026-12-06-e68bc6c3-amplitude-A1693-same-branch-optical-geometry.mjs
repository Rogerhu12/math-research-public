import {createHash} from 'node:crypto';
import {pathToFileURL} from 'node:url';
import {createFocusedPolarComputation} from './2026-12-06-e68bc6c3-amplitude-frozen-conformal-threefold-solver.mjs';
import {createFrozenMetric} from './2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric.mjs';
import {widePhysicalColumn} from './2026-12-06-e68bc6c3-amplitude-constant-amplitude-physical-branch-solver.mjs';
import {solveA1693PhysicalBranch} from './2026-12-06-e68bc6c3-amplitude-near-A1693-physical-branch.mjs';
import {buildR487Bidirectional} from './2026-12-06-e68bc6c3-amplitude-R487-threefold-sixjet-provider.mjs';
import {scalarNodeCollector} from './2026-12-06-e68bc6c3-R487-46-scalar-regenerate.mjs';
import {evenReturnPhase} from './2026-12-06-e68bc6c3-R487-46-scalar-one-odd-label.mjs';
import {physicalScalarRays,translatedOddLabel} from './2026-12-06-e68bc6c3-amplitude-physical-scalar-and-odd-label-fit.mjs';
export function observeA1693Physical(q,{angles=512,substeps=8,harmonics=128}={}){
 const {data,c,z,lambda}=q,ref=createFrozenMetric(data),bump=widePhysicalColumn(ref.southJoin),m=createFrozenMetric(data,{eta:z.eta,lambda,logBump:bump}),K=createFocusedPolarComputation({frozenMetric:m}),M=K.basis(c.n,c.ma),rows=K.mesh(z.gamma,c).R;
 let north=0,arcPeriod=0;for(let i=0;i<rows.length;i++){const row=rows[i],f=K.rawRowCalc(M,rows,z.Z,i,z.eps,false),j=K.secondJets(M,rows,z.Z,i,z.eps,f);
 for(const s of [0,.5,1]){const r=row.at(s),a=K.quinticSample(z.Z[i],z.Z[i+1],f.fl,f.fr,j,s).y,g=K.angularRing(c,M,r,a,z.eps,100);north+=r.w*r.dt*g.sb*(s===.5?4:1)/6;arcPeriod=Math.max(arcPeriod,Math.abs(g.period));}}
 const C=scalarNodeCollector(),out=buildR487Bidirectional(data,c,z,{na:170,ns:3,ma:319,O:2.1031944,zNorth:north,lo:4.70,hi:5.18,eta:z.eta,lambda,logBump:bump,onRing:C.cb,retain:false}),sc=[1e14,1e13,1e12],nodes=C.times.map((_,i)=>Array.from({length:129},(_,j)=>sc.map((s,k)=>C.values[k][i][j]/s))),hash=createHash('sha256');for(const col of C.values)for(const row of col)hash.update(row.join(',')+'\n');
 const roots=[[.0395512,.0397515],[1.599059,1.599263]].map(x=>x.map(t=>t+ref.southJoin)),r=physicalScalarRays(nodes,C.times,t=>m.at(t),{angles,substeps,frequency:3,brackets:roots}),alpha=(-1114+3*Math.sqrt(3))/1693,p=translatedOddLabel(r,alpha,{harmonics}),L=2*Math.PI/3,obs=evenReturnPhase(r.footRadians.map(x=>x/L),harmonics);
 return {classification:'Numerical finite nonlinear physical branch with its own complete bidirectional scalar and fitted angular labels.',options:{angles,substeps,harmonics,lambda,eta:z.eta,epsilon:z.eps,amplitudeMetricGamma:z.gamma,center:2.1031944,north,arcPeriod},projection:z.r,phaseTarget:alpha,observedRotation:obs.rho,rotationMinusTarget:obs.rho-alpha,translatedLabelBeta:p.beta,retainedLabelDefect:p.sampledDefect,derivativeNormLower:p.oneMinusAbsoluteDerivativeSum,firstEightPhysicalLabelHarmonics:p.coefficients.slice(0,8),obsBounds:obs.sampledBounds,realFeetDerivative:[Math.min(...r.materialDerivative),Math.max(...r.materialDerivative)],radialPeak:out.peak,radialIntegrated:out.integratedMax,positiveSupportSquared:out.minW,shapeProxy:out.maxShape,radiusProxy:out.maxRadius,scalarColumnsSHA256:hash.digest('hex'),quantityOrder:['v','v_tau','v_tautau'],rows:C.times.length,turns:r.roots};}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){const fit=await solveA1693PhysicalBranch();console.log(JSON.stringify(observeA1693Physical(fit),null,2));}
