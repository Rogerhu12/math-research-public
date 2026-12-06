import {original,run} from "./reference.mjs";
const d="../2026-12-06-e68bc6c3-matching-inner/",rates=[[20,"0.000418522733"],[40,"0.000414606269"],[60,"0.000410398548"],[80,"0.000405812992"],[100,"0.000400899902"],[120,"0.000395938737"],[140,"0.000390828863"],[160,"0.000385644153"],[180,"0.000380118217"],[200,"0.000374505253"],[220,"0.000368907213"],[240,"0.000363426462"],[260,"0.000358121905"],[280,"0.000353103858"],[300,"0.000348220104"],[320,"0.000341609427"],[340,"0.000334801478"],[360,"0.000327715092"],[380,"0.000320728669"],[396,"0.000315529953"],[400,"0.000314256514"],[420,"0.000308109051"],[440,"0.000302266752"],[460,"0.000295123395"],[480,"0.000289672135"],[500,"0.000282186323"],[520,"0.000275726078"],[540,"0.000272260979"],[560,"0.000268333191"],[580,"0.000265816911"],[596,"0.000264798084"]];
let s=original(d+"root-margin.mjs","fa5d42b8df32254b453a16c5ab04df17249d4b36345065be4d0a2c7422195e14").replace(new URL(d+"metric-library.mjs",import.meta.url).href,new URL("./metric-library.mjs",import.meta.url).href)
 .replace('for(const row of rows){','for(const row of rows){const mu=I(rates.find(([end])=>row.k<end)[1]);')
 .replace('row.k===435','row.k===595').replace('cap=I(".00003")','cap=I(".00006")')
 .replace('let left=zero,gain=zero,','let initialCost=zero,left=zero,gain=zero,')
 .replace('if(row.k>=396)gain=','if(row.k<396)initialCost=add(initialCost,mul(h,mul(a,mul(rho,maxp))));if(row.k>=396)gain=')
 .replace('return {start:rows[0].l','return {initialCostUpper:String(initialCost[1]),start:rows[0].l');
await run('const rates='+JSON.stringify(rates)+';\n'+s);
