import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {selectPhysicalDirections} from './2026-12-06-e68bc6c3-R487-low-schur-select-directions.mjs';

const [file,digest,dir]=process.argv.slice(2);
const packet=readVerifiedPhysicalCache(file,digest);
selectPhysicalDirections(packet,dir);
const H=1/64,E=1/32,L=7/32,root=6.230920331077978;
const R=packet.makeRuntime(),trial=R.makeTrial(),times=R.times;
const metric=R.K.mesh(R.state.gamma,R.state.cfg).metric,warp=R.state.warp;
const {grid}=JSON.parse(readFileSync(join(dir,'directional-head.json')));
const {selected}=JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R487-broad-phase-control-receipt.json',import.meta.url)));
const shape=Object.fromEntries(selected.map(row=>[row.m,row.heldCoefficients]));
const angleCount=192,degree=R.state.degree;
const angles=Array.from({length:angleCount},(_,k)=>{
 const t=(k+.5)*Math.PI/angleCount;
 const y=Math.atan2((1-warp*warp)*Math.sin(t),(1+warp*warp)*Math.cos(t)-2*warp);
 const jac=3*(1+warp*warp+2*warp*Math.cos(y))/(1-warp*warp);
 const second=-6*warp*Math.sin(y)*jac/(1-warp*warp);
 const cx=Array.from({length:8},(_,j)=>Math.cos(j*t));
 const ax={};
 for(const m of [3,7]){
  let A=0,Ad=0,Add=0;
  for(const [j,c] of shape[m].entries()){A+=c*cx[j];Ad-=3*j*c*Math.sin(j*t);Add-=9*j*j*c*cx[j];}
  ax[m]=[A,Ad,Add];
 }
 return {cx,jac,second,ax,cos:Array.from({length:degree+1},(_,j)=>Math.cos(j*y)),sin:Array.from({length:degree+1},(_,j)=>Math.sin(j*y))};
});
const endPoints=[];
for(const start of [1/16,1/4])for(const k of [0,1,3,4])for(let z=0;z<=16;z++)endPoints.push(root-H*(start+k*L+E*z/16));
const lo=Math.min(...endPoints),hi=Math.max(...endPoints);
const cut=[...new Set([lo,hi,...endPoints,...grid.filter(t=>lo<t&&t<hi),...times.filter(t=>lo<t&&t<hi)])].sort((a,b)=>a-b);
const timeNodes=[.5-Math.sqrt(3/5)/2,.5,.5+Math.sqrt(3/5)/2],weights=[5/18,4/9,5/18];
const output=[];let i=0,k=0;
for(let z=1;z<cut.length;z++){
 const l=cut[z-1],r=cut[z];while(k+1<grid.length&&l>=grid[k+1])k++;while(i+1<times.length&&l>=times[i+1])i++;
 for(let ig=0;ig<3;ig++){
  const t=l+(r-l)*timeNodes[ig],f=(t-times[i])/(times[i+1]-times[i]),cf=trial.coefficients(i,f),met=metric.at(t),w2=met.w**2,u=met.u,K=met.k/w2;
  const rows={3:new Float64Array(12),7:new Float64Array(24)};
  for(const ag of angles){
   let v=0,p=0,q=0,vy=0,vyy=0,py=0;
   for(let j=0;j<cf.length;j++){
    const [c,d,e]=cf[j];v+=c*ag.cos[j];p+=d*ag.cos[j];q+=e*ag.cos[j];
    vy-=j*c*ag.sin[j];vyy-=j*j*c*ag.cos[j];py-=j*d*ag.sin[j];
   }
   const a=ag.jac*vy,aa=ag.jac**2*vyy+ag.second*vy,pa=ag.jac*py;
   const W=2*v-(p*p+a*a)/w2,C=(aa+u*p)/w2-1,S=(q-u*p)/w2-1,M=(pa-u*a)/w2,F=S*C-M*M-K*W,J=W**(-1.5);
   if(!(W>1.14&&C<0))throw Error('physical shell shape');
   for(const m of [3,7]){
    const [A,Ad,Add]=ag.ax[m],WG=2*A-2*Ad*a/w2+2*(2*v-W);
    const f0=(W+A*C)*J,f1=((A*u+p)*(S-C)-2*M*(Ad-a)+2*K*p*A+3*F*p*A/W)*J;
    const f2=(S*Add+2*M*u*Ad+w2*(-2*C*(S+1)-2*S*(C+1)+4*M*M+2*K*W-K*WG+F*(2-1.5*WG/W)))*J;
    for(let j=0;j<=m;j++)for(const [n,b] of [f0,f1,f2].entries())rows[m][n*(m+1)+j]+=b*ag.cx[j]/angleCount;
   }
  }
  output.push(t,k,(t-grid[k])/(grid[k+1]-grid[k]),(r-l)*weights[ig],...rows[3],...rows[7]);
 }
}
const arr=new Float64Array(output);if(arr.length%40)throw Error('design layout');
writeFileSync(join(dir,'moderate-samples.bin'),Buffer.from(arr.buffer));
const geom=new Float64Array(2*grid.length);for(let z=0;z<grid.length;z++){const g=metric.at(grid[z]);geom[2*z]=g.w;geom[2*z+1]=g.u;}writeFileSync(join(dir,'geometry.bin'),Buffer.from(geom.buffer));
