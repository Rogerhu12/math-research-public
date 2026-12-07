'use strict';
const fs=require('fs'),C=require('./four_roll_cap_word'),B=require('./four_roll_bridge'),F=require('./four_roll_gated'),I=require('./four_roll_receiver');
function run(target,word,capDir,stages,emit=console.log){
 const inp={...I.INPUT,a:target.p.cut,span:target.p.span,kx:0,ky:0};
 function cap(J,N){const data=JSON.parse(fs.readFileSync(capDir+'/cap-'+J+'-'+N+'.json'));if(data.chart!==target.chart||data.J!==J||data.N!==N)throw Error('wrong complete cap word');return C.restore(data);}
 const reference=cap(target.capJ,target.capNr),E=F.canonical(reference,inp,target.x,target.m,target.j,target.p,160);
 for(const stage of stages){
  const {m,j,nr,nq,steps,capJ,capNr}=stage,current=cap(capJ,capNr),
   p={...word.p,localWeight:stage.localWeight??.008,worldWeight:stage.worldWeight??2200,peakScale:stage.peakScale??2e-7},
   x=B.liftWord(word.x,word.m,word.j,m,j);
  if(global.gc)global.gc();
  const z=B.run(current,{makeRows:F.rows,nrad:m,J:j,nr,nq,steps,roll:0,initial:x,physical:{...p,frozenE:E}},v=>emit({stage,progress:v}));
  word={m,j,capJ,capNr,chart:target.chart,p,x:Array.from(z.x),k:z.k,h:z.hist.at(-1)};
  emit({stage,last:word.h,roll:word.k,heap:process.memoryUsage()});
 }
 return word;
}
module.exports={run};
if(require.main===module){
 const [target,warm,capDir,out,definition]=process.argv.slice(2),stages=JSON.parse(definition),
  answer=run(JSON.parse(fs.readFileSync(target)),JSON.parse(fs.readFileSync(warm)),capDir,stages,x=>console.log(JSON.stringify(x)));
 fs.writeFileSync(out,JSON.stringify(answer));
}
