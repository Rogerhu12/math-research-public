import {readFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
import {capFormEnvelope} from './2026-12-06-e68bc6c3-R498-positive-cap-form-envelope.mjs';
const read=name=>JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-'+name+'.json',import.meta.url),'utf8'));
const state='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203';
import {positiveTanhcInterval} from './2026-12-06-e68bc6c3-R498-common-radial-sturm-certificate.mjs';

const U=1n<<128n;
const ceil=(p,q)=>p/q+(p%q!==0n?1n:0n);
const up=(a,b)=>ceil(a*b,U),lo=(a,b)=>a*b/U,du=(a,b)=>ceil(a*U,b);
const abs=x=>x>=0n?x:-x;
function freeStep(D,c,h,top){
 // All quantities in this Riccati map are nonnegative.
 const h2=[lo(h,h),up(h,h)],tc=positiveTanhcInterval(lo(c,h2[0]),up(c,h2[1])),
  b=[lo(h,tc[0]),up(h,tc[1])];
 if(D===null)return top?du(U,b[0]):U*U/b[1];
 const numerator=top?D+up(c,b[1]):D+lo(c,b[0]),denominator=top?U+lo(D,b[0]):U+up(D,b[1]);
 return top?du(numerator,denominator):numerator*U/denominator;
}
export function polarPoissonFormError(model,nu){
 const {rows,L,bmin,tiny,zeroTraceReserve:alpha}=model;
 if(alpha<=0n||nu[0]<=0n)throw Error('strict zero-trace coercivity and positive frequency required');
 const s=[lo(nu[0],nu[0]),up(nu[1],nu[1])],N=rows.length,at=new Array(N+1);at[N]=[null,null];
 for(let i=N-1;i>=0;i--){
  const {k,h}=rows[i],cl=lo(s[0],k[0]),ch=up(s[1],k[1]);if(cl<0n)throw Error('negative positive-cap cell curvature');
  at[i]=[freeStep(at[i+1][0],cl,h,false),freeStep(at[i+1][1],ch,h,true)];
 }
 let y=U,A=0n,D=0n,V=0n,far=null;
 for(let i=0;i<N;i++){
  const r=rows[i],h=r.h,dy=up(at[i][1],y),tA=abs(r.a[0]-U)>abs(r.a[1]-U)?abs(r.a[0]-U):abs(r.a[1]-U),
    tD=abs(r.d[0]-U)>abs(r.d[1]-U)?abs(r.d[0]-U):abs(r.d[1]-U),q=du(2n*up(r.k[1],r.a[1]),bmin[0])+tiny[1],
    sourceA=up(tA,dy),sourceD=up(tD,y),sourceV=up(q,y);
  A+=up(h,du(up(sourceA,sourceA),alpha));
  D+=up(h,du(up(up(sourceD,sourceD),up(s[1],r.k[1])),r.d[0]));
  V+=up(h,up(sourceV,sourceV));
  if(i+1===N)far=du(y,h);
  else y=du(y,U+lo(h,at[i+1][0]));
 }
 const capV=du(up(up(L,L),V),2n*alpha),capFar=du(up(L,up(far,far)),alpha),error=3n*(A+D+capV+capFar);
 return {angularFrequencyQ128:nu.map(String),radialDerivativeQ128:String(A),angularDerivativeQ128:String(D),potentialQ128:String(capV),outerTraceQ128:String(capFar),upperAbsoluteFormErrorQ128:String(error),upperDisplay:Number(error)/2**128*(1+4e-15)+1e-34};
}

if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 const data=read('amplitude-frozen-conformal-metric-data'),cover=read('R487-low-schur-complete-material-receipt'),orders=read('R498-physical-turning-layer-form-receipt');
 if(orders.state!==state||cover.ports.id!==state)throw Error('incompatible physical identity');
 const rows=[],cells=32768;
 for(const [side,os] of orders.sideRows.entries()){
  const m=capFormEnvelope(data,side,cells,cover.ports.turnLayers);
  for(const o of os.row)rows.push({side:os.side,j:o.j,...polarPoissonFormError(m,o.nuQ128.map(BigInt))});
 }
 console.log(JSON.stringify({status:'Certified unprojected positive-cap form remainder after retaining the whole angular Poisson trial term, on the actual curvature-angle spectral orders.',state,cells,rows},null,2));
}
