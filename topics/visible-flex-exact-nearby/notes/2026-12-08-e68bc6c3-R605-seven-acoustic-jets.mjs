/* The actual acoustic velocity uses seven of the eight scalar jets. */
import{writeFileSync}from'node:fs';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
function velocityJetConversion(A,eta,platform=false){
 const{I,U,Z,add,sub,mul,div,exp,toFloat}=A,e=I(eta),
 j=platform?Z:mul(I(64657),e),du=mul(I('.008276'),e),
 q2=exp(mul(I('1.6552'),e)),d=add(mul(I('.4'),j),du);
 const f=mul(q2,add(add(U,j),d)),b=div(mul(q2,add(U,d)),sub(U,j));
 if(f[1]>=I('1.01')[0]||b[1]>=I('1.01')[0])throw Error('velocity jet chart gate');
 return{etaRadius:eta,platform,
  toReference:{decimal:toFloat(f),q160:f.map(String)},
  toPhysical:{decimal:toFloat(b),q160:b.map(String)}};
}
const rows=[];for(const r of ['1e-12','1e-11','1e-10','1e-9','1e-8','1e-7'])
 for(const p of [true,false])rows.push(velocityJetConversion(A,r,p));
const text=JSON.stringify({omitJet:'H_ss only from acoustic velocity estimates; keep it for Gauss and physical C2',rows},null,2)+'\n';
if(process.argv[2])writeFileSync(process.argv[2],text);else console.log(text);
