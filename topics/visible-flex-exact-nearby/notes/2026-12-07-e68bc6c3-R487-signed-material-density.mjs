import {readFileSync,writeFileSync,mkdirSync,unlinkSync} from 'node:fs';
import {join} from 'node:path';
import {serialize,deserialize} from 'node:v8';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {realCircleLaurent} from './2026-12-06-e68bc6c3-amplitude-compressed-real-laurent-model.mjs';
import {materialPhysicalWorkspace,DivideTransportCell} from './2026-12-06-e68bc6c3-amplitude-physical-cubic-workspace.mjs';
import {anchoredScalarPowers,angularOpticalPackets} from './2026-12-06-e68bc6c3-amplitude-anchored-scalar-optical-jets.mjs';
import {fullOpticalPolynomials} from './2026-12-06-e68bc6c3-amplitude-optical-polynomial-residual-cell.mjs';
import {completeOpticalSquareRootSeed,opticalReciprocalSeed} from './2026-12-06-e68bc6c3-amplitude-optical-polynomial-square-root.mjs';
import {anchoredVelocityDesign} from './2026-12-06-e68bc6c3-amplitude-anchored-material-velocity.mjs';
import {canonicalMaterialPolynomial,exactMaterialIntegral,opticalSpeedDesign} from './2026-12-06-e68bc6c3-amplitude-integrated-physical-material-flow.mjs';
import {northDensityTrace} from './2026-12-07-e68bc6c3-R487-northern-material-density-trace.mjs';
const {ONE,I,cd,upper,max}=pairedFieldPrimitives(),p=(a,b)=>cd(a*b,ONE),f=a=>Number(a)/Number(ONE);
export function signedPhysicalDensity(runtime,metricData,H,dir,{onCell=null,onProgress=()=>{}}={}){
 const K=48,degree=3,T=realCircleLaurent({order:6,minimumProductWidth:108,compression:'.000000000001'}),W=materialPhysicalWorkspace(runtime,metricData,T,{primitiveTolerance:'1e-14',onProgress}),
 J=W.J,rows=[],M=T.multiply,add=T.add,sub=T.subtract,zero=T.constant(0),one=T.constant(1),
 options={modes:64,grid:512,timeDegree:degree},trueC=I('.00000000008959391')[1],fmax=I('.00000000234')[1],bins=Array(16).fill(0n);
 mkdirSync(dir,{recursive:true});W.visit(({lo,hi,parent,block})=>{const fn=join(dir,rows.length+'.bin');
  writeFileSync(fn,serialize(anchoredScalarPowers(block,parent.a,parent.b)));rows.push({lo,hi,parent,fn});});
 rows.sort((a,b)=>a.hi>b.hi?-1:a.hi<b.hi?1:0);
 let carry=null,init=null,last=ONE,covered=0n,gaps=0n,cells=0,splits=0,total=0n,peak=0n,peakR=0n,peakRy=0n;
 function visit(lo,hi,par,field,depth=0){
  const mid=(lo+hi)>>1n,split=()=>{if(depth>=42||mid===lo||mid===hi)throw Error('unresolved density interval');splits++;visit(mid,hi,par,field,depth+1);visit(lo,mid,par,field,depth+1);};
  let q;try{q=W.fields(lo,hi,par,field,depth);}catch(e){if(e instanceof DivideTransportCell)return split();throw e;}
  const {ph,speed}=q,op=fullOpticalPolynomials(T,{...ph,J});op.W=add(op.W,T.model([[0n]],[[0n]],2n*trueC));
  const S=completeOpticalSquareRootSeed(T,op.W,options),inv=opticalReciprocalSeed(T,op.C,options),C2=M(op.C,op.C),
   dt=ph.clockDerivative,G=M(dt,J),bnum=M(G,sub(M(speed,S),op.M)),cs=M(op.C,bnum),reaction=M(M(dt,ph.u),sub(M(op.M,op.M),M(M(speed,speed),op.W))),
   coeff=opticalSpeedDesign(T,op.C,bnum,inv,K+8,degree,1),inv2=M(inv,inv),h=opticalSpeedDesign(T,C2,reaction,inv2,K+8,degree,1),
   width=hi-lo;
  if(f(width)*f(coeff.total)*K>1.3&&depth<14)return split();
  if(!carry){if(hi!==ONE)throw Error('uncovered northern root');init=northDensityTrace(T,H,op,ph,runtime.state.warp,K);carry=init.incoming;}
  let r=exactMaterialIntegral(T,carry,canonicalMaterialPolynomial(T,zero,K,0),width);
  for(let it=0;it<2;it++){
   const source=M(h,r.U),v=anchoredVelocityDesign(T,carry,width,coeff,{modes:K,degree,source});
   r=exactMaterialIntegral(T,carry,v,width);
  }
  const Ry=T.derivative(r.U),es=sub(M(S,S),op.W),res=add(add(M(C2,r.Us),M(cs,Ry)),M(reaction,r.U));
  let seed=0n;for(const a of S.re[0])seed+=a;
  if(seed<=S.error||es.total>=I('.01')[0])throw Error('material positive square-root branch');
  const sqFee=p(p(p(p(p(op.C.total,G.total),speed.total),Ry.total),es.total),cd(ONE*ONE,I('1.49')[0]));
  const Ffee=p(p(p(dt.total,fmax),ph.u.total+p(p(op.C.total,ph.vt.total),cd(ONE*ONE,I('.6315')[0]))),r.U.total);
  const err=cd((res.total+sqFee+Ffee)*ONE*ONE,I('.388')[0]*I('.388')[0]);
  if(err>I('.00010')[1]&&depth<2)return split();
  const integral=p(width,err);
  if(onCell)onCell({T,ph,op,speed,lo,hi,parent:par,q,field,r:r.U,ry:Ry,integral,J});
  carry=r.outgoing;covered+=width;total+=integral;peak=max(peak,err);peakR=max(peakR,r.U.total);peakRy=max(peakRy,Ry.total);cells++;bins[Math.min(15,Number(mid*16n/ONE))]+=integral;
 }
 for(let i=0;i<rows.length;i++){const a=rows[i];if(a.hi>last)throw Error('overlap');
  gaps+=last-a.hi;const field={...deserialize(readFileSync(a.fn)),angularBuilder:angularOpticalPackets};unlinkSync(a.fn);
  if(a.hi>a.lo)visit(a.lo,a.hi,a.parent,field);last=a.lo;
  if(i===0||i%300===0)onProgress({parents:i+1,total:rows.length,cells,splits,rawIntegral:upper(total),peak:upper(peak)});
 }
 gaps+=last;if(covered+gaps!==ONE||gaps!==W.gap||!init)throw Error('incomplete material coverage');
 // Constant meridional continuation on every uncertain clock gap. tau_s < 2.35.
 const gapFee=p(gaps,p(W.gapVelocityBound(),peakRy)+p(I('25')[1],peakR));
 // R505 bounds all suffixes. Their difference on the same foot is <.401, exp(.401)<1.494.
 // R516 gives sup A'<1.000028 and |A''|<.055. Periodic degree one gives |A'-1|<.00312.
 // The northern H0' bound 1.137465 and Q_N>.7416 imply terminal label price <.00479.
 const modelError=p(I('1.494')[1],total+gapFee+init.error),trueError=modelError+p(I('1.016')[1],I('.00479')[1]);
 return {complete:true,parents:rows.length,cells,splits,modes:K,degree,fitTerminalError:upper(init.error),finiteCompositionError:upper(init.finiteCompositionError),
  streamResidualIntegral:upper(total),gapFee:upper(gapFee),maxTrialL1:upper(peakR),maxTrialAngularDerivativeL1:upper(peakRy),
  fittedDensityError:upper(modelError),trueDensityError:upper(trueError),bins:bins.map(upper)};
}
if(process.argv[1]?.endsWith('R487-signed-material-density.mjs')){
 const [path,digest,dir,label]=process.argv.slice(2),P=readVerifiedPhysicalCache(path,digest),H=JSON.parse(readFileSync(label,'utf8')).phase.physicalOutputLabel;
 const out=signedPhysicalDensity(P.makeRuntime(),P.metricData,H,dir,{onProgress:q=>{if(q.parents)console.log('DENSITY_PROGRESS '+JSON.stringify(q));}});
 console.log('DENSITY_CERTIFICATE '+JSON.stringify({state:P.stateSha256,clock:P.timesSha256,raw:P.fileSha256,...out}));
}