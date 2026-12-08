'use strict';
const pair=require('./c3_real_pair_case'),world=require('./c3_finite_pair_rich'),geo=require('./c3_finite_fermi');
function run(stage=3,read){const design=pair.design(stage,read);return audit(design.x,read);}
function audit(x,read){let receipts=[];
 for(const [Q,n,steps,rays] of [[64,42,140,24],[128,78,280,48]]){const rows=[],w=world.model(pair.word,pair.bracket,pair.eps,{q:Q,rad:n,steps:160,N:128,capture:(s,L,y)=>rows.push({s,w:y})},read)(x,true),f=geo.solve(rows,Q,rays,steps);
  const clairaut=Math.max(...f.outputs.map(a=>Math.abs(a.sin*a.rimJ)));delete f.outputs;receipts.push({w,f,clairaut});}
 return {controls:x,receipts};}
module.exports={run,audit};if(require.main===module)console.log(JSON.stringify(run(Number(process.argv[2]||3))));
