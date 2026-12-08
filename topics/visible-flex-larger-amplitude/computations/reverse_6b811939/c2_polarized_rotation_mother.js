'use strict';
const M=require('./c2_polarized_rotation_design'),V=require('./c2_polarized_continuation');
function run(count=144,emit=()=>{}){
 let state=9231471;const rng=()=>{state=(Math.imul(1664525,state)+1013904223)>>>0;return state/4294967296;},width=[.09,.038,.12,.10,.09,.08,.06,.06,.06,.055,.08,.06],start=[...V.word.P,0,0,0,0,0,0],pool=[],all=[];let good=0,returned=0;
 for(let i=0;i<count;i++){const parent=i<32||!pool.length?start:pool[Math.floor(rng()*Math.min(pool.length,10))].P,scale=i<32?.8:.45+.9*rng(),p=parent.map((x,j)=>x+width[j]*scale*(rng()+rng()-1));
 let a;try{a=M.assess(p,32,12);}catch(e){}if(!a)continue;returned++;const eligible=a.h<=.995&&a.CD<=9.94&&a.ratio>=.201&&a.bad===0;
 const J=Math.abs(a.cost)+.6*Math.max(0,a.CD-9.75)**2+15*Math.max(0,a.h-.987)**2+Math.max(0,.202-a.ratio)*6;
 if(eligible){good++;all.push(a);}pool.push({...a,J});pool.sort((a,b)=>a.J-b.J);pool.length=Math.min(16,pool.length);if(i%16===15)emit({i,returned,good,score:pool[0].J});}
 return {count,returned,good,top:all.sort((a,b)=>Math.abs(a.cost)-Math.abs(b.cost)).slice(0,6),pTop:pool[0]};
}
module.exports={run};if(require.main===module)console.log(JSON.stringify(run(144,x=>console.log(JSON.stringify(x)))));