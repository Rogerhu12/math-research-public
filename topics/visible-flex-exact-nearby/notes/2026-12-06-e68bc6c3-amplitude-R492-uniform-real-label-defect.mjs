import {readFile} from 'node:fs/promises';
import {pathToFileURL} from 'node:url';
import {readScalarNodes} from './2026-12-06-e68bc6c3-R487-46-scalar-nodes.mjs';
import {physicalRayEncloser,orderedRayComponents} from './2026-12-06-e68bc6c3-R487-46-scalar-ordered-ray-certificate.mjs';
export function labelBounds(low,high,co,tw){const N=low.length,LL=2.094395102393193,LH=2.094395102393197,slack=2e-10,LT=(j,upper)=>j*(j<0!==upper?LH:LL);
 if(N!==128||high.length!==N||co.length!==64)throw Error('data shape');const h=x=>{const [c,s]=tw(x);let cn=1,sn=0,v=x;for(let j=0;j<64;j++){const n=cn*c-sn*s;sn=sn*c+cn*s;cn=n;v+=co[j]*sn;}return v;};
 const ll=low.map(h),hh=high.map(h),at=(j,upper)=>{const k=Math.floor(j/N),i=(j%N+N)%N;return (upper?hh[i]:ll[i])+LT(k,upper)+(upper?slack:-slack);};
 const a=.65469954836798,b=.65469954836801;if(!((1178*a-769)**2<5-5e-11&&(1178*b-769)**2>5+5e-11))throw Error('quadratic target');
 let l=1,u=-1,nl=1,nu=-1;for(let i=0;i<N;i++){l=Math.min(l,(at(i,false)+at(-1-i,false))/2+a*LL/2-slack);u=Math.max(u,(at(i+1,true)+at(-i,true))/2+b*LH/2+slack);nl=Math.min(nl,(at(i,false)+at(-i,false))/2+a*LL/2-slack);nu=Math.max(nu,(at(i,true)+at(-i,true))/2+b*LH/2+slack);}
 return {completeReal:[l,u],gridOnly:[nl,nu]};}
export async function verifyUniformDefect(){const parent='2026-12-06-e68bc6c3-',get=async x=>JSON.parse(await readFile(new URL('./'+parent+x,import.meta.url),'utf8')), [nodes,data,t,lab]=await Promise.all([readScalarNodes(),get('amplitude-frozen-conformal-metric-data.json'),get('R487-46-scalar-material-time.json'),get('R487-46-scalar-one-odd-label.json')]);const {I,trigonometry}=orderedRayComponents(),run=physicalRayEncloser(),grid=Array.from({length:128},(_,i)=>i/128),lam=[I('-.000103')[0],I('.000103')[1]];const a=run(data,nodes,t.tau,grid,lam,-1,{steps:1024}),b=run(data,nodes,t.tau,grid,lam,1,{steps:1024});if(a.endTime!==a.cutEnd||b.endTime!==b.cutEnd)throw Error('incomplete flow');const val=labelBounds(a.positions,b.positions,lab.base.phase.coefficients,trigonometry());if(val.completeReal[0]<=-.02320||val.completeReal[1]>=.02278)throw Error('all-real defect');return {lowerSteps:a.steps,upperSteps:b.steps,...val,lowerFeet:a.positions,upperFeet:b.positions};}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href)console.log(JSON.stringify(await verifyUniformDefect(),null,2));
