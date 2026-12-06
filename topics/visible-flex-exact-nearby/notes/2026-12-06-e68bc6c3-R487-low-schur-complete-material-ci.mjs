import {createHash} from 'node:crypto';
import {readFileSync} from 'node:fs';
import {current,currentTimes,metricData,harmonic,checkpoint,makePhysicalRuntime} from './2026-12-06-e68bc6c3-R487-scalar-physical-microphase-refits.mjs';
import {packBalancedJets,visitBalancedElements} from './2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs';
import {physicalRadiusOracle} from './2026-12-06-e68bc6c3-R487-low-schur-physical-radius-oracle.mjs';
import {trueAngularWeakRows} from './2026-12-06-e68bc6c3-R487-low-schur-true-angular-weak-rows.mjs';
import {centralElementAssembly,locationInFixedGrid} from './2026-12-06-e68bc6c3-R487-low-schur-true-meridian-elements.mjs';
import {physicalBorderAssembly,actualFrozenKWBound} from './2026-12-06-e68bc6c3-R487-low-schur-material-arrow-assembly.mjs';
import {putPolarRows,priceMaterialBorderedInertia,finiteH1DualUpper} from './2026-12-06-e68bc6c3-R487-low-schur-material-arrow-inertia.mjs';
import {frozenHarmonicHull} from './2026-12-06-e68bc6c3-R487-low-schur-frozen-harmonic-hull.mjs';
import {actualMaterialGaugeObserver} from './2026-12-06-e68bc6c3-R487-low-schur-actual-material-gauges.mjs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {I,ONE,as,sub,div,neg,hull,max,min,absTop,upper}=pairedFieldPrimitives(),st='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',tt='86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8';
const hash=createHash('sha256');for(const row of current.Z){const b=Buffer.alloc(8*row.length);for(let j=0;j<row.length;j++)b.writeDoubleLE(row[j],j*8);hash.update(b);}
const id=hash.digest('hex'),time=createHash('sha256').update(JSON.stringify(currentTimes)).digest('hex');if(id!==st||time!==tt)throw Error('changed final scalar or clock');
const T=currentTimes.at(-1),anchor=currentTimes[current.anchor],turn=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json',import.meta.url),'utf8'));
if(turn.stateSha256!==st)throw Error('incorrect turn file');
const diam=[0,.001,.0025,.005,.010,.015],layers=[];for(let i=0;i<2;i++){const root=turn.roots[i],l=Number(BigInt(root.lowerQ160))/2**160,r=Number(BigInt(root.upperQ160))/2**160;
 for(let j=0;j<diam.length-1;j++)layers.push({pole:i?'north':'south',dist:[diam[j],diam[j+1]],l:(i?l+diam[j]:l-diam[j+1])-3e-15,r:(i?r+diam[j+1]:r-diam[j])+3e-15,count:0,minNegative:null,maxRatio:0n,diagonal:null});}
const cuts=[...new Set([0,4.65,5.05,anchor,6,6.60,T])].sort((a,b)=>a-b),grid=[];
for(let i=0;i<cuts.length-1;i++){const l=cuts[i],r=cuts[i+1],density=l>=4.65&&r<=6.6?2600:1450,n=Math.ceil((r-l)*density);for(let j=0;j<n;j++)grid.push(l+(r-l)*j/n);}grid.push(T);
const modes=[3,7],kernel=trueAngularWeakRows(14,256,'.045'),kb=actualFrozenKWBound(harmonic,checkpoint.normalization),
 bounds=[18,3,20,45],models=modes.map(m=>({core:centralElementAssembly(grid,m,kernel.project,bounds,{freeBoundary:true}),params:physicalBorderAssembly(grid,m,kernel.project,kb.kw)})),
 border={harmonic:frozenHarmonicHull(harmonic),normalization:checkpoint.normalization,lambdaKW:current.lambda,materialWeak:true},
 metric=physicalRadiusOracle(metricData,current.gamma,current.lambda_metric,{amplitudeAverageWidth:'.00002',averageLogWidth:'.000001',maxDepth:16}),
 packet=packBalancedJets(makePhysicalRuntime()),gauge=actualMaterialGaugeObserver(packet,anchor,current.target),rad=v=>{const n=I(v)[1];return [-n,n];},
 type={Wlower:.63157593,minusBttLower:.38823342,residualUpper:I('.000000001885')[1],jetBounds:[[I('.30482508')[0],I('4.770958')[1]],rad('1.510108'),rad('.511009'),rad('8.151067'),rad('1.140087'),[I('-7.524385')[0],I('-.38823342')[1]]]};
global.gc?.();let active=-1,hulls=null,count=0,subpanels=0;
function flush(){if(active<0)return;for(const m of models){const pp=m.core.element(active,hulls);m.params.element(active,hulls,pp);}count++;if(count%2500===0)console.log('full material panels '+count);hulls=null;}
const extras=[...grid,...layers.flatMap(p=>[p.l,p.r])];
visitBalancedElements(packet,extras,(cell,l,r,coeff)=>{
 gauge.observe(l,r,coeff);const idx=locationInFixedGrid(grid,l,r);if(idx!==active){flush();active=idx;}const mt=metric.atMaterial(l,r),use=layers.filter(c=>l>=c.l&&r<=c.r);
 const inspect=use.length?d=>{const lo=max(d[5][0],type.jetBounds[5][0]),hi=min(d[5][1],type.jetBounds[5][1]);if(lo>hi)throw Error('disjoint polar turn angular-cell enclosure');
  const z=[lo,hi],ratio=div(d[4],z),diag=div(d[3],z);for(const c of use){c.count++;c.minNegative=c.minNegative===null?-hi:min(c.minNegative,-hi);c.maxRatio=max(c.maxRatio,absTop(ratio));c.diagonal=c.diagonal?hull(c.diagonal,diag):diag;}}:null;
 const p=kernel.rows({l,r,coeff,metric:mt,endTime:T,complexBounds:bounds,type,border,pointsOnly:true,cellObserver:inspect});
 if(!hulls)hulls=p;else for(let k=0;k<p.length;k++)for(let j=0;j<p[k].length;j++){const a=hulls[k][j],v=p[k][j];if(v[0]<a[0])a[0]=v[0];if(v[1]>a[1])a[1]=v[1];}
 subpanels++;
});flush();
const first={id,time,gauges:gauge.finish(),kwStrip:kb,metric:metric.receipt,panels:count,subpanels,run:process.env.GITHUB_RUN_ID,head:process.env.GITHUB_SHA,
 turnLayers:layers.map(c=>{if(!c.count)throw Error('missing requested full turn layer');return {side:c.pole,dist:c.dist,expanded:[c.l,c.r],angularCells:c.count,minNegativeBttQ128:String(c.minNegative),maxAbsMixedOverAngular:upper(c.maxRatio),diagonalRatioQ128:c.diagonal.map(String)};})};
console.log('COMPLETE_MATERIAL_PORTS '+JSON.stringify(first));
for(let q=0;q<modes.length;q++){
 const sys=models[q].core.finish(),m0=sys.minH*(1-1e-13)/12,forces=models[q].params.finish(m0),gauges=putPolarRows(sys,grid.indexOf(anchor)),cols=finiteH1DualUpper(sys,forces),out=[];
 for(const a of [.003,.0005,.00008,.000012]){const trial=priceMaterialBorderedInertia(sys,forces,gauges,{params:[.0625,1],gauges:[1,1]},a,a/2);out.push(trial);if(trial.certifiedPhysicalH1Gap>0)break;}
 console.log('COMPLETE_MATERIAL_BORDER '+JSON.stringify({id,time,run:first.run,head:first.head,m:modes[q],n:sys.n,cols,prices:forces.price,range:[0,T],gauges:['physical cap mean difference','true material Mobius first harmonic at anchor'],freeParameters:['eta per 1/16','frozen KW multiplier'],thirdSource:'actual compact phase metric column per unit, retained for full phase row',fullPolarMouths:true,allMeridionalModes:true,massLower:m0,radialMaxima:sys.maxima,inertias:out}));
}
