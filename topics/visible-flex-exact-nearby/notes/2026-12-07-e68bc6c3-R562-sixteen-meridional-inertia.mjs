import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {packBalancedJets,visitBalancedElements} from './2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs';
import {physicalRadiusOracle} from './2026-12-06-e68bc6c3-R487-low-schur-physical-radius-oracle.mjs';
import {trueAngularWeakRows} from './2026-12-06-e68bc6c3-R487-low-schur-true-angular-weak-rows.mjs';
import {centralElementAssembly,locationInFixedGrid} from './2026-12-06-e68bc6c3-R487-low-schur-true-meridian-elements.mjs';
import {physicalBorderAssembly,actualFrozenKWBound} from './2026-12-06-e68bc6c3-R487-low-schur-material-arrow-assembly.mjs';
import {putPolarRows,priceMaterialBorderedInertia,finiteH1DualUpper} from './2026-12-06-e68bc6c3-R487-low-schur-material-arrow-inertia.mjs';
import {frozenHarmonicHull} from './2026-12-06-e68bc6c3-R487-low-schur-frozen-harmonic-hull.mjs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {radialPrices} from './2026-12-07-e68bc6c3-R562-common-grid-coercivity.mjs';

const packet=readVerifiedPhysicalCache(process.argv[2],'089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb');
const {current,currentTimes,harmonic,checkpoint,metricData}=packet,{I}=pairedFieldPrimitives(),m=15;
const radial=radialPrices().rows.find(row=>row.m===m);
if(!(radial.coercivity>.09605485))throw Error('missing continuous zero-nodal proof');
const T=currentTimes.at(-1),anchor=currentTimes[current.anchor],cuts=[0,4.65,5.05,anchor,6,6.60,T],grid=[];
for(let i=0;i+1<cuts.length;i++){
 const l=cuts[i],r=cuts[i+1],density=l>=4.65&&r<=6.6?2600:1450,n=Math.ceil((r-l)*density);
 for(let j=0;j<n;j++)grid.push(l+(r-l)*j/n);
}
grid.push(T);
if(grid.length!==19602||grid.indexOf(anchor)<0)throw Error('changed meridional selection');
const kernel=trueAngularWeakRows(2*m,256,'.045'),bounds=[18,3,20,45],wgt=actualFrozenKWBound(harmonic,checkpoint.normalization);
const pointProjector={...kernel.project,project:kernel.project.projectPoints};
const core=centralElementAssembly(grid,m,pointProjector,bounds,{freeBoundary:true,paidCorrelatedGrid:true});
const params=physicalBorderAssembly(grid,m,pointProjector,wgt.kw);
const border={harmonic:frozenHarmonicHull(harmonic),normalization:checkpoint.normalization,lambdaKW:0,materialWeak:true};
const metric=physicalRadiusOracle(metricData,current.gamma,current.lambda_metric,{amplitudeAverageWidth:'.00002',averageLogWidth:'.000001',maxDepth:16});
const field=packBalancedJets(packet.makeRuntime()),sym=s=>[-I(s)[1],I(s)[1]];
const type={Wlower:.63157593,minusBttLower:.38823342,residualUpper:I('.000000001885')[1],jetBounds:[[I('.30482508')[0],I('4.770958')[1]],sym('1.510108'),sym('.511009'),sym('8.151067'),sym('1.140087'),[I('-7.524385')[0],I('-.38823342')[1]]]};
let active=-1,hulls=null,cells=0;
function flush(){
 if(active<0)return;
 const b=core.element(active,hulls);params.element(active,hulls,b);
 if((active+1)%2000===0)console.log('priced elements',active+1);
}
visitBalancedElements(field,grid,(cell,l,r,coeff)=>{
 const idx=locationInFixedGrid(grid,l,r);if(idx!==active){flush();active=idx;hulls=null;}
 const p=kernel.rows({l,r,coeff,metric:metric.atMaterial(l,r),endTime:T,complexBounds:bounds,type,border,pointsOnly:true});
 if(hulls===null)hulls=p;else for(let k=0;k<p.length;k++)for(let j=0;j<p[k].length;j++){
  const a=hulls[k][j],v=p[k][j];if(v[0]<a[0])a[0]=v[0];if(v[1]>a[1])a[1]=v[1];
 }
 cells++;
});flush();
const sys=core.finish(),m0=sys.minH*(1-1e-13)/12,forces=params.finish(m0),gauges=putPolarRows(sys,grid.indexOf(anchor));
console.log('SIXTEEN_MERIDIAN '+JSON.stringify({sha:packet.stateSha256,clock:packet.timesSha256,kwAtZero:true,mesh:sys.ne,n:sys.n,cells,minH:sys.minH,hmax:sys.hmax,radial,maxima:sys.maxima,integrated:sys.integrated,params:forces.price,columns:finiteH1DualUpper(sys,forces),massLower:m0}));
const scales={params:[.0625,1],gauges:[1,1],auditRows:true};
for(const [shift,young] of [[.002,.00055],[.0005,.00013],[.00145,.00025],[.00255,.00032],[.0034,.00055],[.0045,.0007],[.006,.0008]]){
 const p=priceMaterialBorderedInertia(sys,forces,gauges,scales,shift,young);
 console.log('SIXTEEN_INERTIA '+JSON.stringify(p));
 if(p.certifiedPhysicalH1Gap>0)break;
}