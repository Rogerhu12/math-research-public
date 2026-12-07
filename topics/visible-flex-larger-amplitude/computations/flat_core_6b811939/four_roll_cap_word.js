'use strict';
// Preserve the actual solved cap coefficients and evaluate them without the
// dense Newton matrices captured by makeSpin's fit/response closures.
const fs=require('fs'),I=require('./four_roll_receiver'),{capMetric}=require('../south_6b811939/south_two_peak');
function restore(word){
 const {J,N}=word,H=2*J+1,F=3*J+2,
  metric=capMetric(I.INPUT.R,I.INPUT.p,I.INPUT.K,{weights:I.INPUT.weights}),
  t=Array.from({length:N},(_,i)=>(1-Math.cos(Math.PI*i/(N-1)))/2),
  w=t.map((_,i)=>(i%2?-1:1)*(i===0||i===N-1?.5:1)),
  base=new Float64Array(F*N),y=Float64Array.from(word.y),k=Array.from({length:H},(_,i)=>2*(i-J));
 if(y.length!==F*N)throw Error('cap word dimension');
 for(let i=0;i<N;i++){const g=metric(t[i]);base[J*N+i]=g[5];base[H*N+i]=g[4];}
 function interpolate(s){
  const psi=new Float64Array(N),j0=t.findIndex(x=>Math.abs(s-x)<4e-16);let sum=0;
  if(j0>=0)psi[j0]=1;else{for(let j=0;j<N;j++){psi[j]=w[j]/(s-t[j]);sum+=psi[j];}for(let j=0;j<N;j++)psi[j]/=sum;}
  const a=new Float64Array(F),g=metric(s);for(let i=0;i<F;i++)for(let j=0;j<N;j++)a[i]+=psi[j]*(y[i*N+j]-base[i*N+j]);a[J]+=g[5];a[H]+=g[4];return a;
 }
 function coeff(x){
  const a=interpolate(x*x),v=k.map((z,i)=>x**Math.abs(z+2)*a[i]),out=[];
  for(let j=0;j<=J;j++){const h=(j?2:1)*x**(2*j)*a[H+j],re=j?v[J+j]+v[J-j]:v[J],im=j?v[J+j]-v[J-j]:0;out.push([h+re,im,h-re]);}
  return out;
 }
 return {y,coeff,defect:word.defect,metric:x=>metric(x*x)[0],KAt:x=>metric(x*x)[3]};
}
function build(chart,J,N){
 const ans=require('./four_roll_positive_port').positiveCap('n',J,N,chart),word={J,N,chart,y:Array.from(ans.cap.y),defect:ans.cap.defect,pole:ans.rows.at(-1)||null},light=restore(word);
 let difference=0;
 for(let i=0;i<=64;i++){const x=i/64,a=ans.cap.coeff(x),b=light.coeff(x);for(let j=0;j<a.length;j++)for(let z=0;z<3;z++)difference=Math.max(difference,Math.abs(a[j][z]-b[j][z]));}
 if(difference!==0)throw Error('restored cap differs by '+difference);
 return {word,difference};
}
module.exports={restore,build};
if(require.main===module){
 const [chart='near',j='9',n='20',out]=process.argv.slice(2),start=Date.now(),r=build(chart==='near'?0:chart,+j,+n);
 fs.writeFileSync(out,JSON.stringify(r.word));
 console.log(JSON.stringify({J:+j,N:+n,chart:r.word.chart,defect:r.word.defect,coefficientDifference:r.difference,milliseconds:Date.now()-start,bytes:fs.statSync(out).size}));
}
