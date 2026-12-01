'use strict';
const reference=require('./3f95_short_waist_d2_complete_meridian_reference.cjs');
const midpoint=b=>(b[0]+b[1])/2;
function generate(end,radial=[24,28,30,36]){
 const tab=reference.table(end,2048,true),L=midpoint(reference.asNumber(tab.Q)),
       sets={3:new Set([.45,.955]),4:new Set([1/6]),5:new Set([.045,.54,.4086272321428572,.37767949666913403,.3804154518950438,.38117547806524193])};
 for(const R of radial)for(let i=1;i<R;i++){
   const target=L*i/R;
   for(let chart=3;chart<=5;chart++){
     let lo=0,hi=chart===5?end:1;
     const at=t=>midpoint(reference.lookup(tab,chart,t,t).q);
     if(target<=at(lo)||target>=at(hi))continue;
     for(let n=0;n<45;n++){
       const t=(lo+hi)/2;if(at(t)<target)lo=t;else hi=t;
     }
     sets[chart].add((lo+hi)/2);break;
   }
 }
 return {knots:Object.fromEntries(Object.entries(sets).map(([k,v])=>[k,[...v].sort((a,b)=>a-b)])),R:radial,L};
}
module.exports={generate};
if(require.main===module)console.log(JSON.stringify(generate(.5564285714285715)));
