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
function addRadius(x,r){x.e=up(x.e+r);return x;}
function cell(fs,P){const z=[fs.Btt,fs.Bst,fs.Bss,fs.W,fs.v,fs.va,fs.p].map(x=>sampleAngularTimeModel(x,P.g,2)),K=mono(fs.K),wi=mono(fs.wi2),w2=B.inverse(wi),
  h=Array.from({length:8},()=>Array.from({length:M+1},()=>[0,0,0,0,0])),F=B.constant(0,2.34e-9),cc=B.constant(0,8.959391e-11);
 let kw=0,kwder=0;const modMax=x=>B.norm(x),realLow=x=>x.c[0]-up(x.e+Math.abs(x.c[1])+Math.abs(x.c[2])+1e-14);
 function harmonicDerivative(x){let sum=0;for(let j=1;j<x.error.length;j++){
   let c=Math.abs(x.error[j]);for(let q=0;q<x.l.length;q++)c=up(c+Math.max(Math.abs(x.l[q][j]??0),Math.abs(x.h[q][j]??0)));sum=up(sum+j*c);}
   return up(sum*7.527);}
 // Derivative bounds in the true physical angle on the whole closed cell.
 const dw=harmonicDerivative(fs.W),dv=harmonicDerivative(fs.v);
 for(let n=0;n<=H;n++){const [C,Mix,X,W0,v0,va,p]=z.map(q=>field(q,n)),W=B.add(W0,B.scale(cc,2)),v=B.add(v0,cc),b=B.sqrtInverse(W),f=B.multiply(b,B.multiply(b,b)),Fc=B.multiply(F,B.inverse(B.scale(C,-1))),
  facV=B.multiply(f,B.add(B.scale(K,2),B.scale(B.multiply(F,B.multiply(b,b)),3))),
  G0=B.multiply(f,B.scale(B.add(B.add(X,C),B.scale(B.multiply(K,v),2)),-2)),
  // Coefficient of the constant northern log-radius profile per unit amplitude,
  // including the complete unmatched determinant terms and angular cutoff.
  G=B.add(G0,B.constant(0,2.34e-9*2.01*(2+3*2.55/.6315+2*(1+1/.3882)))),
  coef=[B.scale(B.multiply(C,f),-1),B.multiply(Mix,f),B.scale(B.multiply(B.subtract(X,B.constant(0,B.norm(Fc))),f),-1),facV,G,B.add(B.multiply(mono(fs.u),B.multiply(f,X)),B.multiply(p,facV)),B.multiply(f,X),B.add(B.scale(B.multiply(mono(fs.u),B.multiply(f,Mix)),2),B.multiply(va,facV))];
  const vl=realLow(v),wl=realLow(W);if(vl<=1||wl<.6)throw Error('unresolved polar coefficient');
  // For pointwise sup over unsampled angles use the global certified real
  // minimum v>.675 (from W>.631); the actual local box below is refined
  // by the Fourier absolute sum after sampling. The analytic bound on Z
  // is independent of the frozen conductivity trial.
  for(let c=0;c<coef.length;c++)for(let j=0;j<=M;j++){const v=coef[c],[a,e]=P.w[c===1||c===7?1:0][n][j],out=h[c][j];for(let k=0;k<3;k++){const t=v.c[k]*a;out[k]+=t;out[4]+=Math.abs(t);}
    out[3]+=Math.abs(a)*v.e+e*B.norm(v);}
 }
 function zeroBounds(x){let lo=x.l[0][0],hi=x.h[0][0],rad=0;for(let j=0;j<x.error.length;j++){let t=x.error[j];
   for(let k=j===0?1:0;k<x.l.length;k++)t=up(t+Math.max(Math.abs(x.l[k][j]??0),Math.abs(x.h[k][j]??0)));
   rad=up(rad+Math.abs(t));}return [lo-rad-EPS,hi+rad+EPS];}
 const [vL,vH]=zeroBounds(fs.v),[wL,wH]=zeroBounds(fs.W),vl=vL-9e-11,wl=wL-1.8e-10,wh=wH+1.8e-10;
 if(vl<1||wl<.56)throw Error('full real polar value unresolved');const pref=up(Math.sqrt(wh)/(4*vl*vl));
 kw=up(2*pref);kwder=up(pref*(.362+2*(dw/(2*wl)+2*dv/vl)));
 const m=h.map((v,c)=>v.map((x,j)=>B.make(x.slice(0,3),up(x[3]+EPS*x[4]+P.alias[j]*[40,8,48,60,350,90,45,25][c]))));
 return {m,kw,kwder,wi:up(B.norm(wi)),w2:up(B.norm(w2)),Kabs:B.norm(K)};
}
function coeff(q,j,k,d,chan){
 const u=q[j+k],v=q[Math.abs(j-k)];let t;
 if(chan==='cc')t=B.scale(B.add(u,v),.5/w0(j));else if(chan==='ss')t=B.scale(B.subtract(v,u),.5/w0(j));
 else if(chan==='cs')t=B.scale(B.add(u,B.scale(v,Math.sign(k-j))),.5/w0(j));
 else t=B.scale(B.add(u,B.scale(v,Math.sign(j-k))),.5/w0(j));
 const row=B.multiply(t,B.fromIntervals([toFloat(div(U,fromFloat(d)))]));
 return B.norm(j===k&&(chan==='cc'||chan==='ss')?B.subtract(row,B.constant(1)):row);}

const sides=[.225620999,.143429934],lens=[2.125,4],delta=1/16,sideBins=lens.map(L=>Array.from({length:Math.round(L/delta)},(_,j)=>({l:j*delta,r:(j+1)*delta,lo:Infinity,hi:-Infinity,cells:0,kw:0,kwder:0,
 wi:0,w2:0,Kabs:0,blocks:Array.from({length:8},()=>Array.from({length:J+1},()=>Array(J+1).fill(0))),eta:Array(J+1).fill(0)}))),P=basis();
const packet=readVerifiedPhysicalCache(process.argv[2],process.argv[3]),run=packet.makeRuntime(),end=run.times.at(-1);
const allTimes=sideBins.flatMap((g,k)=>g.flatMap(z=>[k?end-z.l:z.l,k?end-z.r:z.r]));
const result=visitFinalPhysicalTimeModels(run,packet.metricData,{timeOrder:4,withResidual:false,extraTimes:allTimes,visit(l,r,f){
 const side=r<=lens[0]?0:l>=end-lens[1]?1:-1;if(side<0)return;
 const A=cell(f,P),t=side?end-.5*(l+r):.5*(l+r),B0=sideBins[side][Math.floor(t/delta)],d=sides[side];if(!B0)throw Error('cell outside bin');
 const xx=side?end-r:l,yy=side?end-l:r;
 if(xx<B0.l-3e-14||yy>B0.r+3e-14)throw Error('crossed polar partition');B0.lo=Math.min(B0.lo,xx);B0.hi=Math.max(B0.hi,yy);B0.cells++;
 for(const k of ['kw','kwder','wi','w2','Kabs'])B0[k]=Math.max(B0[k],A[k]);
 for(let j=0;j<=J;j++)for(let k=0;k<=J;k++)for(let c=0;c<8;c++){if(c===1&&!k||c===2&&!j||c===3&&(!j||!k))continue;
  const moments=A.m[[0,1,1,2,3,5,6,7][c]],ch=['cc','cs','sc','ss','cc','cc','cc','cs'][c];let v;
  if(c===7)v=coeff(moments,j,k,d,'cs');else if(c>=4)v=B.norm(B.scale(B.add(moments[j+k],moments[Math.abs(j-k)]),.5/w0(j)/d));
  else v=coeff(moments,j,k,d,ch);B0.blocks[c][j][k]=Math.max(B0.blocks[c][j][k],up(v));}
 if(side)for(let j=0;j<=J;j++)B0.eta[j]=Math.max(B0.eta[j],up(1.234*B.norm(A.m[4][j])/(w0(j)*d)));
}});
if(sideBins.flat().some(b=>!b.cells||Math.abs(b.lo-b.l)>3e-14||Math.abs(b.hi-b.r)>3e-14))throw Error('gap in closed polar bins');
const {writeFileSync}=await import('node:fs');writeFileSync(process.argv[4],JSON.stringify({state:packet.stateSha256,clock:packet.timesSha256,sides,lens,delta,sideBins,total:result.cells}));
console.log('PROFILED_POSITIVE_COLLAR_BINS',sideBins.map(q=>q.length),packet.stateSha256);
