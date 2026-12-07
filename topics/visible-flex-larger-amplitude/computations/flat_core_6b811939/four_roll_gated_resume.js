'use strict';
const fs=require('fs'),P=require('./four_roll_positive_port'),B=require('./four_roll_bridge'),F=require('./four_roll_gated'),I=require('./four_roll_receiver');
// The target is always recomputed from the original design word. Warm words
// change the embedding only; neither the target nor its angular rule changes.
function refine(target,word,stages,emit=console.log){
 const inp={...I.INPUT,a:target.p.cut,span:target.p.span,kx:0,ky:0},
  ref=P.positiveCap('n',target.capJ,target.capNr,target.chart).cap,
  E=F.canonical(ref,inp,target.x,target.m,target.j,target.p,160);
 for(const stage of stages){
  const {m,j,nr,nq,steps,capJ,capNr}=stage,cap=P.positiveCap('n',capJ,capNr,target.chart).cap,
   p={...word.p,localWeight:stage.localWeight??.008,worldWeight:stage.worldWeight??2200,peakScale:stage.peakScale??2e-7},
   x=B.liftWord(word.x,word.m,word.j,m,j),
   z=B.run(cap,{makeRows:F.rows,nrad:m,J:j,nr,nq,steps,roll:0,initial:x,physical:{...p,frozenE:E}},()=>{});
  word={m,j,capJ,capNr,chart:target.chart,p,x:Array.from(z.x),k:z.k,h:z.hist.at(-1)};
  emit({stage,first:z.hist[0],last:word.h,roll:word.k});
 }
 return word;
}
module.exports={refine};
if(require.main===module){
 const [target,warm,out,def]=process.argv.slice(2),stages=def?JSON.parse(def):[{m:11,j:11,nr:32,nq:30,steps:42,capJ:13,capNr:26}],
  word=refine(JSON.parse(fs.readFileSync(target)),JSON.parse(fs.readFileSync(warm)),stages,z=>console.log(JSON.stringify(z)));
 fs.writeFileSync(out,JSON.stringify(word));
}
