import {readFile} from 'node:fs/promises';
import {pathToFileURL} from 'node:url';
import {readScalarNodes} from './2026-12-06-e68bc6c3-bidirectional-threefold-34-scalar-nodes.mjs';
import {createFocusedPolarComputation} from './2026-12-06-e68bc6c3-amplitude-threefold-volterra-and-radial-scalar-kernel.mjs';
import {makeFrozenScalarTrial} from './2026-12-06-e68bc6c3-frozen-scalar-fourier-quintic-evaluator.mjs';
import {scalarOptics} from './2026-12-06-e68bc6c3-centered-scalar-two-turn-optical-observer.mjs';

export function sectorNormalFormCosts(opt,trims=[.01,.02,.04,.08]) {
 const {table,angle}=opt,N=angle.length,L=2*Math.PI/3;
 function maxNorm(row){let sm=0,dmax=0,ci=0,js=0,vd=0;const sqrt=Math.sqrt(-row.k),w=row.w;
   for(let j=0;j<N;j++){const H=row.H[j],h=sqrt/(w*H*H),g=sqrt*row.iq[j],c=row.c[j],hp=.25*row.dk/row.k-.5*row.u-row.hs[j],a=row.ha[j],
     b=[-hp+(c-g)*a,-hp+(c+g)*a],gap=2*g,V=row.G[j]/(w**4*H*row.bt[j]),v=w*w*V/(2*h);
     sm=Math.max(sm,Math.abs(b[0])/gap,Math.abs(b[1])/gap);
     // Btt<0 means the branch c-g has sigma=-1 in the physical flux convention.
     const d=-v+(b[0]*b[1])/gap;
     dmax=Math.max(dmax,Math.abs(d));ci=Math.max(ci,Math.abs(b[0]*b[1]/gap));vd=Math.max(vd,Math.abs(v));js=Math.max(js,1/gap);
   }return [sm,dmax,ci,vd,js];}
 return trims.map(trim=>{const a=table[0].t+trim,b=table.at(-1).t-trim,rr=table.filter(r=>r.t>=a&&r.t<=b);let mx=[0,0,0,0,0],av=mx.map(()=>0),prev=null;
 for(const r of rr){const y=maxNorm(r);for(let n=0;n<5;n++){mx[n]=Math.max(mx[n],y[n]);if(prev)av[n]+=(r.t-prev.t)*(y[n]+prev.y[n])/2;}prev={t:r.t,y};}
 return {trim,peak:mx,integral:av};
 });
}
export async function observe(){
 const seed=JSON.parse(await readFile(new URL('./2026-12-06-e68bc6c3-amplitude-focused-threefold-34-cos-seed.json',import.meta.url),'utf8'));
 const K=createFocusedPolarComputation({radialOrder:4,angularOrder:2,warp:.43}),R=K.mesh(seed.gamma,seed.c).R;
 const nodes=await readScalarNodes();
 const T=makeFrozenScalarTrial(K,{mode:3,angularDegree:128,c:seed.c,gamma:seed.gamma,constant:0,lengths:R.map(r=>r.dt),nodes:nodes.map(row=>[0,1,2].map(k=>row.map(v=>v[k])))});
 return sectorNormalFormCosts(scalarOptics(K,T,{angles:128,parts:8,harmonics:32,timeWindow:[4.665,6.24]}));
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href)console.log(JSON.stringify(await observe(),null,2));
