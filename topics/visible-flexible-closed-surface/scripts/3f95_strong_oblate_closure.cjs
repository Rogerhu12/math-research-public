#!/usr/bin/env node
'use strict';

const crypto=require('node:crypto');
const src=require('./3f95_strong_oblate_native.cjs');
const cap=require('./3f95_strong_oblate_mouth.cjs');
const pos=require('./3f95_strong_oblate_positions.cjs');
const {dsolve}=require('./3f95_strong_smyth_darboux_cap.cjs');
const {coastControl}=src,{capDesign,boundaryData}=cap;
function solveQuadratic(H,g,cons){
 const n=g.length,dx=dsolve(Float64Array.from(H),Float64Array.from(g),1e-8),inv=cons.map(c=>dsolve(Float64Array.from(H),Float64Array.from(c.a),1e-8)),dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0);let active=[],x=dx.slice();
 for(let it=0;it<50;it++){let violation=2e-9,jadd=-1;for(let j=0;j<cons.length;j++)if(!active.includes(j)){const c=cons[j],w=(c.r-dot(c.a,x))/Math.max(.001,Math.hypot(...c.a));
   if(w>violation){violation=w;jadd=j;}}
  if(jadd<0)return x;active.push(jadd);
  for(let loop=0;loop<20;loop++){const m=active.length;if(!m){x=dx.slice();break;}
    const A=new Float64Array(m*m),b=new Float64Array(m);for(let i=0;i<m;i++){const j=active[i],c=cons[j];b[i]=c.r-dot(c.a,dx);for(let k=0;k<=i;k++)A[i*m+k]=dot(c.a,inv[active[k]]);}
    let lm;try{lm=dsolve(A,b,1e-10);}catch{active.pop();break;}
    let idx=-1,min=-1e-8;for(let i=0;i<m;i++)if(lm[i]<min){idx=i;min=lm[i];}
    if(idx!==-1){active.splice(idx,1);continue;}
    x=dx.map((v,i)=>v+lm.reduce((z,s,j)=>z+s*inv[active[j]][i],0));break;
  }
 }return x;
}
function constrainedPhysical(joinFn,opts,initial=null){
 const {N=384,K=5,M=6,J=7,epochs=12,nCoast=4,nReturn=5,decay=8}=opts,np=2+nCoast+nReturn,
 caps=[.1,.035,...Array(nCoast).fill(.42),...Array(nReturn).fill(.35)],lo=[.64,.11,...Array(nCoast).fill(-1.5),...Array(nReturn).fill(-1.8)],
 hi=[1.19,.33,...Array(nCoast).fill(1.5),...Array(nReturn).fill(1.8)],ca=new Map();
 function measure(p){let cp=p.slice(2+nCoast),key=cp.join(','),j=ca.get(key);if(!j){j=joinFn(N,cp);ca.set(key,j);}
  const src=coastControl(j.join,N,[p[1],...p.slice(2,2+nCoast)],Math.max(30,K*3));
  const cap=capDesign(src.coeff,{D:p[0],input:src,neg:1,decay,modes:M,bands:J,K});
  const order=opts.traceWeight??1;
  const material=boundaryData(src.coeff,cap.d,192,M+3,0);
  const err=Array.from({length:M+1},(_,m)=>((cap.pred[m]||0)-material[m][1])*(1+3*m)**order);
  // The prescribed scalar Dirichlet lift keeps only K modes. Track the first
  // omitted true position modes with their second angular derivative weight.
  for(let m=K+1;m<=M+3;m++)err.push(material[m][0]*(1+3*m)**(order+1));
  const rm=Math.hypot(...err),guards=[
    8.60-j.km,j.curvatureMin-.47,8.62-src.maxK,src.minW-.19,8.55-cap.s.fieldCurvature,cap.s.mH-.045,1.856-cap.d.h];
  return {src,cap,j,err,rm,guards};}
 let x=initial?initial.slice():[1,.196171875,...Array(nCoast+nReturn).fill(0)],curr=measure(x),hist=[];
 function snap(){return {x:x.slice(),rm:curr.rm,err:curr.err,guards:curr.guards,physicalK:curr.cap.s.fieldCurvature,scalar:curr.cap.s.err};}hist.push(snap());
 for(let it=0;it<epochs;it++){const n=x.length,H=new Float64Array(n*n),g=new Float64Array(n),cols=[],dgs=[];
  for(let j=0;j<n;j++){const eps=.006*caps[j],p=x.slice();p[j]+=eps;const tr=measure(p);
    cols.push(tr.err.map((u,i)=>(u-curr.err[i])/eps));dgs.push(tr.guards.map((u,i)=>(u-curr.guards[i])/eps));}
  for(let j=0;j<n;j++){for(let k=0;k<curr.err.length;k++){g[j]-=cols[j][k]*curr.err[k];for(let a=0;a<=j;a++)H[j*n+a]+=cols[j][k]*cols[a][k];}
    H[j*n+j]+=(.0007/caps[j])**2;}
  const cons=curr.guards.map((v,i)=>({a:dgs.map(q=>q[i]),r:-v*.8})).filter(c=>Math.hypot(...c.a)>1e-8);
  for(let j=0;j<n;j++){const a=Array(n).fill(0);a[j]=1;cons.push({a,r:Math.max(-caps[j],lo[j]-x[j])},{a:a.map(v=>-v),r:Math.max(-caps[j],x[j]-hi[j])});}
  const dx=solveQuadratic(H,g,cons);let ok=false;
  for(let rate of [1,.6,.3,.15,.06,.025,.01]){const p=x.map((v,i)=>v+rate*dx[i]);if(p.some((v,i)=>v<lo[i]-1e-8||v>hi[i]+1e-8))continue;
    const a=measure(p);if(a.rm<curr.rm*.99996&&a.guards.every(v=>v>=0)){x=p;curr=a;ok=true;break;}}
  hist.push(snap());if(!ok)break;
 }return {x,hist,src:curr.src,cap:curr.cap,adjust:curr.j.adjust};
}
function hash(array){
 const data=Float64Array.from(array);
 if(new Uint8Array(new Uint16Array([1]).buffer)[0]!==1)throw Error('Expected little-endian binary64');
 return crypto.createHash('sha256').update(Buffer.from(data.buffer)).digest('hex');
}
function option(argv,name,fallback){const i=argv.indexOf(name);return i<0?fallback:argv[i+1];}

function main(argv){
 const design=argv.includes('--design'),spatial=argv.includes('--spatial');
 const N=Number(option(argv,'--angular',design?'384':'768')),K=Number(option(argv,'--dirichlet','5')),
        M=Number(option(argv,'--scalar-modes',design?'7':'9')),J=Number(option(argv,'--scalar-bands',design?'8':'10'));
 if(!Number.isInteger(N)||N<192||N>3072||N%6||!Number.isInteger(K)||K<1||K>M||M>24||J>22)throw Error('Invalid angular or scalar resolution');
 const init=JSON.parse(option(argv,'--parameters','null'));let p=init;
 const nCoast=Number(option(argv,'--coast-controls','4')),nReturn=Number(option(argv,'--return-controls','5'));
 if(p!==null&&(!Array.isArray(p)||p.length!==2+nCoast+nReturn||!p.every(Number.isFinite)))throw Error('Invalid physical parameter row');
 if(design){
  const result=constrainedPhysical(src.anchoredJoin,{N,K,M,J,epochs:Number(option(argv,'--epochs','15')),traceWeight:Number(option(argv,'--trace-weight','1')),nCoast,nReturn},p);
  result.hist.forEach((v,j)=>console.log(JSON.stringify({stage:'Neumann-design',j,...v})));
  p=result.x;
 }
 if(p===null)p=[1,.196171875,...Array(nCoast+nReturn).fill(0)];
 const anchored=Boolean(design||init);
 const core=anchored?src.anchoredJoin(N,p.slice(2+nCoast)):
                      {join:src.quarticIntegrate(src.r327Meridian(N),N,.11,N/6),adjust:[.480,-.221,.135]};
 const inlet=src.coastControl(core.join,N,[p[1],...p.slice(2,2+nCoast)],Math.min(65,N/6-1));
 const leftSHA=hash(inlet.coeff.flatMap(w=>w.c));
 const trial=cap.capDesign(inlet.coeff,{D:p[0],C:Number(option(argv,'--center','.24')),input:inlet,
   neg:1,decay:8,modes:M,bands:J,K});
 const real=cap.ellRim(trial.s,144,384,64);
 console.log(JSON.stringify({stage:'actual-mouth',N,parameters:p,adjust:core.adjust,K,M,J,
   nativeSHA:leftSHA,scalarSHA:hash(trial.s.x),nativeRingModes:65,
   sourceK:inlet.maxK,sourceMinQ:inlet.minQ,sourceHorizontalSupport:inlet.minW,
   f:inlet.f,fp:inlet.p,actualIncomingK:-inlet.mu2,matchingCapK:trial.rimK,
   reference:trial.d,dirichlet:trial.beta,neumann:trial.err,scalar:trial.s.err,
   capKFromForms:trial.s.fieldCurvature,capGramFromPosition:real.gram,capRimSHA:hash(real.co.flat(3)),
   pilotRim35:cap.weightedTraces(inlet.coeff,real.co,trial.d.C)}));
 if(!spatial)return;
 const widths=[.18,.16,.065],sp=cap.ellRim(trial.s,144,384,128,(rings,d)=>pos.diskSpectrum(rings,d,55));
 let v=pos.common(inlet.coeff,sp,trial.d,widths);
 console.log(JSON.stringify({stage:'fixed-cap-common',level:0,target:'fixed meridian metric from actual-mouth',widths,
  capCoefficientSHA:hash(sp.flat(4)),...v}));
 let prior=null,work=sp;
 for(const [nb,nm,cut,steps] of [[5,5,0,22],[7,7,0,22],[5,7,.63,16],[5,10,.78,16]]){
   if(cut===0)work=sp;
   const state=pos.capCloseOptimize(inlet.coeff,work,trial.d,widths,nb,nm,cut===0?prior:null,steps,cut===0?.00026:.00024,cut);
   work=pos.overlayCapData(work,state);
   v=pos.common(inlet.coeff,work,trial.d,widths);
   console.log(JSON.stringify({stage:'fixed-cap-common',nb,nm,cut,accepted:state.his.length,
      stateSHA:hash(state.x),representedRingSHA:hash(work.flat(4)),...v}));
   prior=state;
 }
}
if(require.main===module)main(process.argv.slice(2));

module.exports={solveQuadratic};
