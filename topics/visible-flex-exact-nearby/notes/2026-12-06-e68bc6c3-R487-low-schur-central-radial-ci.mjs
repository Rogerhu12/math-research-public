import {createHash} from 'node:crypto';
import {current,currentTimes,metricData,makePhysicalRuntime} from './2026-12-06-e68bc6c3-R487-scalar-physical-microphase-refits.mjs';
import {packBalancedJets,visitBalancedElements} from './2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs';
import {physicalRadiusOracle} from './2026-12-06-e68bc6c3-R487-low-schur-physical-radius-oracle.mjs';
import {trueAngularWeakRows} from './2026-12-06-e68bc6c3-R487-low-schur-true-angular-weak-rows.mjs';
import {centralElementAssembly,locationInFixedGrid,certifyCentralDirichlet} from './2026-12-06-e68bc6c3-R487-low-schur-true-meridian-elements.mjs';
const hash=createHash('sha256');for(const row of current.Z){const b=Buffer.alloc(8*row.length);for(let j=0;j<row.length;j++)b.writeDoubleLE(row[j],j*8);hash.update(b);}
const identity=hash.digest('hex'),timeIdentity=createHash('sha256').update(JSON.stringify(currentTimes)).digest('hex');
if(identity!=='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203'||timeIdentity!=='86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8')throw Error('physical identity changed');
const cuts=[4.65,5.05,6,6.60],grid=[];for(let i=0;i<cuts.length-1;i++){const l=cuts[i],r=cuts[i+1],n=Math.ceil(2600*(r-l));for(let j=0;j<n;j++)grid.push(l+(r-l)*j/n);}grid.push(cuts.at(-1));
const modes=[3,7],kernel=trueAngularWeakRows(14,512,'.035'),models=modes.map(m=>centralElementAssembly(grid,m,kernel.project)),bounds=[25,5,200,3000],
 metric=physicalRadiusOracle(metricData,current.gamma,current.lambda_metric),packet=packBalancedJets(makePhysicalRuntime());
global.gc?.();let active=-1,hulls=null,count=0,subpanels=0;
function flush(){if(active<0)return;for(const m of models)m.element(active,hulls);count++;if(count%1000===0)console.log('physical meridian elements completed '+count);hulls=null;}
visitBalancedElements(packet,grid,(i,l,r,coeff)=>{
 if(r<=grid[0]||l>=grid.at(-1))return;const idx=locationInFixedGrid(grid,l,r);
 if(active!==idx){flush();active=idx;}
 const p=kernel.rows({l,r,endTime:currentTimes.at(-1),coeff,metric:metric.atMaterial(l,r),pointsOnly:true,type:{Wlower:.63100457,minusBttLower:.35177188},complexBounds:bounds});
 if(!hulls)hulls=p;else for(let k=0;k<p.length;k++)for(let j=0;j<p[k].length;j++){const old=hulls[k][j],v=p[k][j];if(v[0]<old[0])old[0]=v[0];if(v[1]>old[1])old[1]=v[1];}
 subpanels++;
});flush();
for(let i=0;i<models.length;i++){const system=models[i].finish(),gap=certifyCentralDirichlet(system),report={identity,timeIdentity,run:process.env.GITHUB_RUN_ID,commit:process.env.GITHUB_SHA,interval:[grid[0],grid.at(-1)],sourceProof:'0df927dba3c86ab64b522f1ef18ebaf7bce6dc3a',radius:metric.receipt,angularModes:modes[i],maximumPhysicalFrequency:3*modes[i],angularMouths:'Dirichlet on both material latitudes',elements:count,subpanels,nodalScalarDimension:system.n,minElement:system.minH,maxElement:system.hmax,maxima:system.maxima,integrated:system.integrated,gap};
 console.log('CENTRAL_RADIAL_SCHUR_RECEIPT '+JSON.stringify(report));}
