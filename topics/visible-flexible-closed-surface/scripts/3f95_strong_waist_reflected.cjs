#!/usr/bin/env node
'use strict';
const crypto=require('node:crypto');
const {r327Meridian}=require('./3f95_strong_oblate_native.cjs');
const {waistTrace,motherKnots,waistBranch,newmannPhysical}=require('./3f95_strong_waist_neumann.cjs');
const {ellRim}=require('./3f95_strong_oblate_mouth.cjs');
const {D3H,poly,diskSpectrum,capFieldMeasure,fullDiskSamples}=require('./3f95_strong_oblate_positions.cjs');
function finiteSample(sp,knots,ts){
 const out=[];let block=0;for(const t of ts){while(block+2<knots.length&&t>knots[block+1])block++;
 const a=knots[block],w=knots[block+1]-a,v=(t-a)/w,q=Array.from({length:sp[0].length},()=>Array.from({length:3},()=>[0,0,0]));
 const weight=Array.from({length:3},(_,order)=>Array.from({length:6},(_,j)=>poly(D3H[j],v,order)*w**((j%3)-order)));
 for(let m=0;m<q.length;m++)for(let c=0;c<3;c++)for(let r=0;r<3;r++){
  let z=0;for(let j=0;j<6;j++)z+=weight[r][j]*sp[block+(j>=3?1:0)][m][c][j%3];q[m][c][r]=z;}
 out.push(q);}return out;}
function centerCap(sp){const dz=sp.at(-1)[0][2][0]-.35;for(const ring of sp)ring[0][2][0]-=dz;return dz;}
function fullFine(ch,sp,knots,d,width,N=384,angles=145){
 const us=Array.from({length:angles},(_,i)=>i*Math.PI/(3*(angles-1))),t=Array.from({length:N+1},(_,i)=>i/N),
   field=finiteSample(sp,knots,t);let peak=0,K=0,W=10,norm=0,mix=0,where;
 for(let j=1;j<=N;j+=12){const ids=Array.from({length:Math.min(12,N+1-j)},(_,i)=>i+j),q=capFieldMeasure(fullDiskSamples(ch,field,d,width,ids,us,0,0,false),[]);
  if(q.peak>peak){peak=q.peak;where=q.location;}K=Math.max(K,q.K);W=Math.min(W,q.W);norm=Math.max(norm,q.norm);mix=Math.max(mix,q.mixed);}
 return {peak,K,W,norm,mix,where,N,angles};}
function alignedReceiver(p,d,options={}){
 const {spans=96,angles=144,steps=1152,modes=64,checkRadial=384,checkAngular=145,width=[.55,.4,.3]}=options,
  nodes=[...new Set([...Array.from({length:spans+1},(_,i)=>i/spans),...motherKnots(d)])].sort((a,b)=>a-b),
  st={...newmannPhysical(p,d),recordNodes:nodes},sp=ellRim(st,angles,steps,nodes.length-1,(rr,g)=>diskSpectrum(rr,g,modes)),
  move=centerCap(sp),ch=[],last=sp.at(-1);
 for(let m=0;m<last.length;m++)for(let k=0;k<3;k++){if(!m&&k===1)continue;
  ch.push({f:3*m,comp:k,c:[k===2?m===0?.35:0:last[m][k][0],m===0&&k===2?1:0,0]});}
 const cap=fullFine(ch,sp,nodes,d,width,checkRadial,checkAngular),waist=cylinderStats(ch,1024);
 return {cap,waist,sp,nodes,ch,width,move};
}
function cylinderStats(ch,n=1024){
 let peak=0,K=0,minRadius=Infinity,maxRadius=0,support=Infinity;
 for(let j=0;j<=n;j++){const u=j*Math.PI/(3*n),A=[0,0],D=[0,0],E=[0,0];for(const q of ch){if(q.comp===2)continue;
  const k=q.f,y=q.c[0],a=q.comp===1?Math.sin(k*u):Math.cos(k*u),b=k*(q.comp===1?Math.cos(k*u):-Math.sin(k*u));
  A[q.comp]+=y*a;D[q.comp]+=y*b;E[q.comp]-=k*k*y*a;}
  const x=D[0]-A[1],y=D[1]+A[0],xx=E[0]-2*D[1]-A[0],yy=E[1]+2*D[0]-A[1],ss=x*x+y*y,r=Math.hypot(...A);
  peak=Math.max(peak,Math.abs(ss-1));K=Math.max(K,Math.abs(x*yy-y*xx)/ss**1.5);
  minRadius=Math.min(minRadius,r);maxRadius=Math.max(maxRadius,r);support=Math.min(support,(A[0]*y-A[1]*x)/Math.sqrt(ss));}
 return {peak,K,minRadius,maxRadius,support,angles:n+1};}

function main(argv){const ch=waistTrace(r327Meridian(768),128),elements=!argv.includes('--suffix'),
 Y=elements?.1648863040745865:.16488284831806424,
 hash=a=>crypto.createHash('sha256').update(Buffer.from(Float64Array.from(a).buffer)).digest('hex');let p=null;
 const runs=elements?[[6,3,14],[9,5,14],[13,7,14],[17,9,16],[21,11,16]]:[[6,4,12],[9,6,15],[13,8,15],[17,10,15],[21,12,15]];
 const max=argv.includes('--small')?9:21;
 for(const [M,L,iterations] of runs){if(M>max)break;const g=L+5,
 z=waistBranch(ch,{M,J:elements?11+4*L:g+3*L,elements:elements?L:null,local:elements?null:[g,L],
   amp:.025,design:false,iterations,cg:85,startY:Y},p);p=z.p;const w=alignedReceiver(p,z.d);
 console.log(JSON.stringify({stage:'actual-closed-planar-waist',M,L,amp:p.amp,Y:p.Y,state:hash(p.x),field:hash(w.sp.flat(4)),
  waist:hash(w.ch.flatMap(v=>v.c)),nodes:hash(w.nodes),shift:w.move,caps:w.cap,cylinder:w.waist,accepted:p.hist.length,
  scalarMax:p.err,scalarRMS:p.rms}));}}
module.exports={alignedReceiver,cylinderStats,centerCap,finiteSample,fullFine};
if(require.main===module)main(process.argv.slice(2));
