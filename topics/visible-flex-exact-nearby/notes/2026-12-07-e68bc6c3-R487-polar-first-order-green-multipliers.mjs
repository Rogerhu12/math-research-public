/* Physical Fourier multiplication prices used by the nonconstant polar Green equations.
 * Each row is an aggregate of true continuum moments over every intersecting cell.
 */
import {I,U,fromFloat,add,sub,mul,div,scale,abs,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {timeBallAlgebra,upper} from './2026-12-06-e68bc6c3-R487-green-time-ball.mjs';
import {sampleAngularTimeModel} from './2026-12-06-e68bc6c3-R487-green-cubic-trial.mjs';
import {certifiedPhysicalBasis} from './2026-12-06-e68bc6c3-R487-certified-physical-angular-dft.mjs';
import {physicalGalerkinWeights} from './2026-12-06-e68bc6c3-R487-low-schur-true-physical-projection.mjs';
import {visitFinalPhysicalTimeModels} from './2026-12-06-e68bc6c3-R487-green-field-models.mjs';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
const B=timeBallAlgebra(2),M=14,H=256,J=7,EPS=1e-12,up=x=>upper(x*(1+EPS)+1e-260),w0=j=>j?.5:1;
function basis(){
 const p=physicalGalerkinWeights(24,H,'.045'),g=certifiedPhysicalBasis({size:2*H,degree:195,warp:0}),N=H+1,cut=z=>z.map(row=>row.subarray(0,N));
 const w=[[],[]];for(let k=0;k<N;k++){const unit=Array.from({length:N},(_,i)=>i===k?[1n<<128n,1n<<128n]:[0n,0n]);for(let h=0;h<2;h++)w[h][k]=p.project(unit,0n,!!h).slice(0,M+1).map(a=>{const l=Number(a[0])/2**128,r=Number(a[1])/2**128,t=(l+r)/2;return [t,up(Math.max(t-l,r-t)+3e-16*(Math.abs(l)+Math.abs(r)+Math.abs(t)))];});}
 return {g:{...g,size:N,C:cut(g.C),S:cut(g.S)},w,alias:p.tailQ128.slice(0,M+1).map(x=>up(Number(x)/2**128))};}
const field=(f,i)=>B.make(f.powers.map(t=>t[i]),typeof f.error==='number'?f.error:f.error[i]),mono=f=>B.fromIntervals(f.l.map((q,j)=>[q[0],f.h[j][0]]),f.error[0]);
function cell(fs,P){
 const z=[fs.Btt,fs.Bst,fs.Bss,fs.W].map(a=>sampleAngularTimeModel(a,P.g,2)),Q=mono(fs.K),wi=mono(fs.wi2),h=Array.from({length:3},()=>Array.from({length:M+1},()=>[0,0,0,0,0]));let Kabs=B.norm(Q);
 
 for(let i=0;i<=H;i++){const [C,Y,X,W]=z.map(a=>field(a,i)),iw=B.sqrtInverse(W),f=B.multiply(iw,B.multiply(iw,iw)),coef=[B.scale(B.multiply(C,f),-1),B.multiply(Y,f),B.scale(B.multiply(X,f),-1)];
  for(let c=0;c<3;c++){const q=coef[c];for(let j=0;j<=M;j++){const [a,e]=P.w[c===1?1:0][i][j],out=h[c][j];for(let k=0;k<3;k++){const t=q.c[k]*a;out[k]+=t;out[4]+=Math.abs(t);}out[3]+=Math.abs(a)*q.e+e*B.norm(q);}}
 }
 // Only coefficient moments use the DFT. Global exact bounds used for sources below
 // are intentionally independent of angular interpolation between its samples.
 const caps=[18,3,20];const m=h.map((v,c)=>v.map((x,j)=>B.make(x.slice(0,3),up(x[3]+EPS*x[4]+P.alias[j]*caps[c]+(c===2?2e-8:0)))));
 const wb=B.norm(wi);return{m,wb,Kabs};}
function coeff(q,j,k,d,chan){
 const u=q[j+k],v=q[Math.abs(j-k)];let t;
 if(chan==='cc')t=B.scale(B.add(u,v),.5/w0(j));else if(chan==='ss')t=B.scale(B.subtract(v,u),.5/w0(j));
 else if(chan==='cs')t=B.scale(B.add(u,B.scale(v,Math.sign(k-j))),.5/w0(j));
 else t=B.scale(B.add(u,B.scale(v,Math.sign(j-k))),.5/w0(j));
 const row=B.multiply(t,B.fromIntervals([toFloat(div(U,fromFloat(d)))]));
 return B.norm(j===k&&(chan==='cc'||chan==='ss')?B.subtract(row,B.constant(1)):row);}
const sides=[.225620999,.143429934],lengths=[1,1.5,2,2.5,3,3.5,4,4.5];
function accumulator(side,len){return{side,len,count:0,lo:Infinity,hi:0,radialReciprocalUpper:0,endpointWi2:0,Kabs:0,
 blocks:Array.from({length:4},()=>Array.from({length:J+1},()=>new Float64Array(J+1)))};}
const reservoirs=sides.map((d,b)=>lengths.map(x=>accumulator(b,x))),P=basis();
const packet=readVerifiedPhysicalCache(process.argv[2],process.argv[3]),run=packet.makeRuntime(),end=run.times.at(-1);
const result=visitFinalPhysicalTimeModels(run,packet.metricData,{timeOrder:4,withResidual:false,extraTimes:[...lengths,...lengths.map(x=>end-x)],visit(l,r,fs){
 const hit=reservoirs.flat().filter(s=>s.side===0?l<s.len:r>end-s.len);if(!hit.length)return;
 const {m,wb,Kabs}=cell(fs,P);
 for(const side of [0,1]){const group=hit.filter(x=>x.side===side);if(!group.length)continue;const d=sides[side],tmp=Array.from({length:4},(_,c)=>Array.from({length:J+1},(_,j)=>Array.from({length:J+1},(_,k)=>{
  if(c===1&&!k||c===2&&!j||c===3&&(!j||!k))return 0;
  return up(coeff(m[[0,1,1,2][c]],j,k,d,['cc','cs','sc','ss'][c]));})));
  for(const s of group){s.count++;s.lo=Math.min(s.lo,l);s.hi=Math.max(s.hi,r);s.Kabs=Math.max(s.Kabs,Kabs);s.radialReciprocalUpper=Math.max(wb,s.radialReciprocalUpper);
   if(side===0?r===s.len:l===end-s.len)s.endpointWi2=wb;
   for(let c=0;c<4;c++)for(let j=0;j<=J;j++)for(let k=0;k<=J;k++)s.blocks[c][j][k]=Math.max(s.blocks[c][j][k],tmp[c][j][k]);
  }}
 }});
function small(s,m){const [D,S,T,G]=s.blocks,cols=a=>Math.max(...Array.from({length:m},(_,k)=>up(Array.from({length:m},(_,j)=>(j+1)/(k+1)*a[j+1][k+1]).reduce((u,v)=>u+v,0)))),meanCol=a=>up(Array.from({length:m},(_,j)=>3*(j+1)*a[j+1][0]).reduce((u,v)=>u+v,0)),meanRow=a=>up(Math.max(...Array.from({length:m},(_,k)=>a[0][k+1]/(3*(k+1)))));
 return{m,ER:cols(D),EX:cols(S),GR:cols(T),GX:cols(G),E0:meanCol(D),G0:meanCol(T),meanD:D[0][0],meanR:meanRow(D),meanX:meanRow(S)};}
const rows=reservoirs.flat().map(({blocks,...s},i)=>({...s,prices:[3,7].map(m=>small(reservoirs.flat()[i],m))}));
if(rows.some(s=>!s.count||!(s.endpointWi2>0)))throw Error('missing exact polar endpoint');
console.log('DIRECTED_POLAR_GREEN_MULTIPLIERS '+JSON.stringify({state:packet.stateSha256,clock:packet.timesSha256,raw:packet.fileSha256,sourceModelOrder:4,realProjection:512,fullCellCount:result.cells,rows}));
