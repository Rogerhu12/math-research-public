import assert from 'node:assert/strict';
export async function defectSpectrum(dn,cfg,packet,write,out){
 const stage=76,cell=dn.tail.cells[stage],p=cell.profiles[0],e=cell.engine,y=new Float64Array(50);y.set(packet.response.checkpoint.states[stage+1]);
 const {createMomentumPhysicalJetEvaluator}=await import(process.env.CLOSING_TAIL_CACHE+'/f6tail_momentum_physical_jets.mjs');
 const h=.25,f=e.rhs(y,p,0),s=Float64Array.from(y,(v,j)=>v+h*f[j]/2),x=h/2;
 const ev=createMomentumPhysicalJetEvaluator(e,{spacing:2})(s,p,x);assert.equal(ev.minA,packet.response.history.at(-1).minA);
 const z=ev.perAngle.map(v=>v.darboux),N=z.length;assert.equal(N,384);const theta=2*Math.PI*4/N;
 const modes=[];let energy=0;
 for(let k=0;k<=N/2;k++){
   let c=0,d=0;for(let j=0;j<N;j++){const a=2*Math.PI*j*k/N;c+=z[j]*Math.cos(a);d+=z[j]*Math.sin(a);}
   const w=(k===0||k===N/2)?1:2;c*=w/N;d*=w/N;
   const er=(c*c+d*d)/w;energy+=er;modes.push({k,cos:c,sin:d,energy:er,atRow4:c*Math.cos(k*theta)+d*Math.sin(k*theta)});
 }
 const bands=[];for(const [lo,hi] of [[0,48],[49,64],[65,96],[97,192]]){
  const a=modes.slice(lo,hi+1),energy0=a.reduce((v,x)=>v+x.energy,0);
  bands.push({lo,hi,energy_fraction:energy0/energy,rms:Math.sqrt(energy0),atRow4:a.reduce((v,x)=>v+x.atRow4,0),sum_amplitude:a.reduce((v,x)=>v+Math.hypot(x.cos,x.sin),0)});
 }
 const row={stage,x,theta,minA:ev.minA,root_relative:ev.rootRelativeResidual,true_native_angle_count:N,actual_point_residual:z[4],
            maximum_abs:Math.max(...z.map(Math.abs)),rms:Math.sqrt(energy),bands,dominant:modes.toSorted((a,b)=>b.energy-a.energy).slice(0,12),all_modes:modes};
 write(out,JSON.stringify(row,null,2)+'\n');console.log(JSON.stringify({bands,top:row.dominant.slice(0,5),maximum:row.maximum_abs}));
}

// node --no-use-std-math-pow angular_native_spectrum.mjs <recovered> <response_0011.json.gz> <output>
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
import {gunzipSync} from 'node:zlib';
import {createHash} from 'node:crypto';
if(process.argv[1]&&fileURLToPath(import.meta.url)===path.resolve(process.argv[1])){
 const [recovered,field,out]=process.argv.slice(2);
 const dir=path.join(path.resolve(recovered),'bundle/topics/visible-flexible-closed-surface');
 process.env.VISIBLE_FLEX_SOURCE_ROOT=path.join(dir,'repro/source-root');
 process.env.CLOSING_TAIL_CACHE=path.join(process.env.VISIBLE_FLEX_SOURCE_ROOT,'topics/large-amplitude-twist-flex/scripts');
 const load=name=>import(pathToFileURL(path.join(dir,'scripts',name)));
 const {createRecalibrationFactory}=await load('closing_weighted_tail.mjs'),{subdividePhysical}=await load('950f-tail-subdivision.mjs');
 const {createFastSplitFluxMomentumTailEngine}=await import(pathToFileURL(path.join(process.env.CLOSING_TAIL_CACHE,'f6tail_fast_split_flux_engine.mjs')));
 const raw=fs.readFileSync(field);assert.equal(createHash('sha256').update(raw).digest('hex'),'2a28cb5299c4e237f519ce28578efb36ca94dd3938641a3e8af6065fbe578241');
 const packet=JSON.parse(gunzipSync(raw)),cfg=packet.config,phys=createRecalibrationFactory(cfg).assemble();
 const stages=subdividePhysical(phys,cfg.depth,cfg.shootingParts),cell=stages.cells[76];assert.equal(cell.rawCell,0);assert.equal(cell.rawSegment,4);
 cell.engine=createFastSplitFluxMomentumTailEngine({modes:cfg.modes,spacing:cfg.spacing,quadrature:cfg.quadrature,mu:cell.mu,orientation:cfg.orientation,projectionFloor:cfg.projectionFloor});
 await defectSpectrum({tail:{cells:stages.cells}},cfg,packet,fs.writeFileSync,out);
}
