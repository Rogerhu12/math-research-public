/** Compare the two scalars on the union of their physical radial partitions.
 * The radial DCT and disk-automorphism recurrences here use binary64; the
 * receipt is a floating enclosure design, not directed interval arithmetic. */
import {readFileSync,writeFileSync,renameSync} from 'node:fs';
import {resolve} from 'node:path';
import {pathToFileURL} from 'node:url';
import {readScalarNodes} from './2026-12-06-e68bc6c3-R487-46-scalar-nodes.mjs';
const prefix='2026-12-06-e68bc6c3-';
function physicalRimMatrices(a,M){
 const rows=[new Float64Array(M+1)];rows[0][0]=1;
 for(let n=1;n<=128;n++){const prev=rows.at(-1),row=new Float64Array(M+1);row[0]=a*prev[0];
  for(let j=1;j<=M;j++)row[j]=a*prev[j]+prev[j-1]-a*row[j-1];rows.push(row);}
 return rows;
}
function transformedJet(nodes,a,M){
 const matrix=physicalRimMatrices(a,M);
 return nodes.map(node=>{const out=Array.from({length:3},()=>new Float64Array(M+1));
  for(let n=0;n<node.length;n++)for(let k=0;k<3;k++){const z=node[n][k];if(z)for(let j=0;j<=M;j++)out[k][j]+=z*matrix[n][j];}
  return out;});
}
function oldPanel(i,times,nodes,M){
 const l=nodes[i],r=nodes[i+1],h=times[i+1]-times[i],h2=h*h;
 const cf=Array.from({length:M+1},(_,j)=>{const v=l[0][j],p=l[1][j]*h,q=l[2][j]*h2/2,
  D=(r[0][j]-v)-p-q,E=(r[1][j]-l[1][j])*h-2*q,G=(r[2][j]-l[2][j])*h2;
  return [v,p,q,10*D-4*E+G/2,-15*D+7*E-G,6*D-3*E+G/2];});
 return (t,newCf,out)=>{for(let j=0;j<=M;j++){const z=cf[j];
  let v=z[5],p=5*z[5],q=20*z[5];for(let k=4;k>=0;k--){v=v*t+z[k];if(k>=1)p=p*t+k*z[k];if(k>=2)q=q*t+k*(k-1)*z[k];}
  out[0][j]=(newCf[j]?.[0]??0)-v;out[1][j]=(newCf[j]?.[1]??0)-p/h;out[2][j]=(newCf[j]?.[2]??0)-q/h2;}};
}
function thetaDerivative(src,dst,a,cosine){
 const A=3*(1+a*a)/(1-a*a),B=3*2*a/(1-a*a);
 dst.fill(0);for(let j=1;j<src.length;j++){
  const d=(cosine?-j:j)*src[j];dst[j]+=A*d;dst[j+1]+=B*d/2;if(!cosine||j>1)dst[j-1]+=B*d/2;
 }
}
const binary64=s=>Buffer.from(s,'hex').readDoubleBE(0);
const sumAbs=row=>row.reduce((z,x)=>z+Math.abs(x),0);
export async function compareR489(state,times,runtime,{modes=448,radialDegree=9}={}){
 const trial=runtime.makeTrial(state),metric=runtime.K.mesh(state.gamma).metric,warp=state.warp,old=await readScalarNodes();
 const oldT=JSON.parse(readFileSync(new URL('./'+prefix+'amplitude-scalar-witness-R487-848-clock.json',import.meta.url),'utf8')).nodes.map(s=>binary64(s)+metric.southJoin);
 const oldJet=transformedJet(old,warp,modes),rc=[...new Set([...oldT,...times,...trial.balance.interval])].sort((a,b)=>a-b);
 const fields=['v','p','q','va','pa','vaa'],names=['v','p_w','va_w','ss','st','tt'],D=radialDegree+1;
 const rad=Array.from({length:D},(_,j)=>(1+Math.cos(Math.PI*(j+.5)/D))/2),wDCT=rad.map((_,k)=>rad.map((_,j)=>(k?2:1)/D*Math.cos(k*Math.PI*(j+.5)/D)));
 const samples=Array.from({length:D},()=>fields.map((_,i)=>new Float64Array(modes+1+(i===5?2:i>=3?1:0))));
 const maxima=Object.fromEntries(names.map(k=>[k,{bound:0}]));
 let i=0,j=0,cached=-1,ref,active=0,minH=Infinity,minW=Infinity,tailRaw=0;
 for(let cell=0;cell+1<rc.length;cell++){
  const l=Math.max(rc[cell],times[0],oldT[0]),r=Math.min(rc[cell+1],times.at(-1),oldT.at(-1));
  if(r<=l)continue;const mid=(l+r)/2;
  while(i+1<times.length-1&&times[i+1]<=mid)i++;while(j+1<oldT.length-1&&oldT[j+1]<=mid)j++;
  if(j!==cached){ref=oldPanel(j,oldT,oldJet,modes);cached=j;}
  const h=times[i+1]-times[i],ho=oldT[j+1]-oldT[j],w=metric.at(mid).w*Math.exp(-(r-l)),u=Math.abs(metric.at(mid).u)+.02;
  minH=Math.min(minH,ho);minW=Math.min(minW,w);active++;
  for(let n=0;n<D;n++){const t=l+(r-l)*rad[n],v=samples[n];
   ref((t-oldT[j])/ho,trial.coefficients(i,(t-times[i])/h),v);
   thetaDerivative(v[0],v[3],warp,true);thetaDerivative(v[1],v[4],warp,true);thetaDerivative(v[3],v[5],warp,false);}
  const price=[];
  for(let f=0;f<fields.length;f++){let fee=0;for(let m=0;m<samples[0][f].length;m++)for(let k=0;k<D;k++){
   let s=0;for(let n=0;n<D;n++)s+=wDCT[k][n]*samples[n][f][m];fee+=Math.abs(s);
  }price.push(fee);}
  const [v,p,q,va,pa,vaa]=price,B=[v,p/w,va/w,(q+u*p)/(w*w),(pa+u*va)/(w*w),(vaa+u*p)/(w*w)];
  for(let n=0;n<names.length;n++)if(B[n]>maxima[names[n]].bound)maxima[names[n]]={bound:B[n],time:mid,w,oldPanel:j,newPanel:i};
  for(let n=0;n<D;n++)tailRaw=Math.max(tailRaw,...samples[n].map(s=>Math.max(...s.slice(-4).map(Math.abs))));
 }
 return {modes,radialDegree,active,minOldStep:minH,minW,warp,maxima,tailRaw,metricPhase:state.lambda_metric??0,eta:state.gamma,
  southEndpointMismatch:oldT[0]-times[0],northEndpointMismatch:oldT.at(-1)-times.at(-1),target:'R489'}}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){
 const {current,currentTimes,makePhysicalRuntime}=await import('./2026-12-06-e68bc6c3-R487-scalar-physical-microphase-refits.mjs');
 const result=await compareR489(current,currentTimes,makePhysicalRuntime());
 const path=resolve(process.argv[2],prefix+'amplitude-R489-C4-geometry-transfer-screen.json');
 const receipt={status:'floating full-angle and continuous-polynomial screen; independent endpoint integration and rounding fees are still required',run:process.env.GITHUB_RUN_ID,node:process.version,...result};
 writeFileSync(path+'.tmp',JSON.stringify(receipt,null,2)+'\n');renameSync(path+'.tmp',path);console.log(JSON.stringify(receipt));}
