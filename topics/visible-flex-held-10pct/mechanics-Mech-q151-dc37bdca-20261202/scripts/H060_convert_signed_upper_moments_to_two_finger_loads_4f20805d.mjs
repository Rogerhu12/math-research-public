import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
const digest=t=>createHash("sha256").update(t,"utf8").digest("hex");
function mechanics(rows){
const need=(x,s)=>{if(!x)throw Error(s)};
need(rows.length===4&&rows.every(([angle,F,M],i)=>angle===110+5*i&&F>0&&M<0),"Unexpected actual upper control sequence");
const survey=rows.map(([theta_deg,finger_radial_N,upper_M_Nm])=>({theta_deg,finger_radial_N,upper_M_Nm,
  tangential_N_at_5_10_15_mm:[5,10,15].map(r=>Math.abs(upper_M_Nm)*1000/(2*r))}));
const trap=(i,j)=>Math.PI/180*(rows[j][0]-rows[i][0])*(rows[j][2]+rows[i][2])/2;
const coarse=trap(0,2),fine=trap(0,1)+trap(1,2),next=trap(2,3),pct=100*Math.abs((coarse-fine)/fine);
need(coarse<0&&fine<0&&survey[2].tangential_N_at_5_10_15_mm[1]===Math.abs(rows[2][2])*1000/20,"Couple conversion");
return {controls:survey,trapezoid_110_120_J:{step10:coarse,step5:fine,delta_pct:pct},
  next_120_125_J:next,trapezoid_110_125_step5_J:fine+next,
  comparison:"Only the signed trapezoid for the 110 to 120 degree interval is compared, using the same accepted 5 degree controls; not an independent continuation or a whole cycle loss.",
  free_end:true,sign:"Torque on shell for increasing theta. A negative value calls for restraining the shell.",new_equilibria:0};
}
function fromReport(text){
const lines=text.split("\n").filter(s=>s.startsWith(".6 mm固定/自由去110/115/120°"));
if(lines.length!==1)throw Error("No unique accepted record");
const line=lines[0],sha=digest(line);
if(sha!=="329e55517eeb79fe07ddc873ef4d190f33e7dbbe7ea69f26a3cf236b91adc373")throw Error("Use the registered report from 4b740ae3");
const m=line.match(/上矩（N·m）([^，]+)，每指（N）([^，]+)，/);
const t=line.match(/125°每指([.0-9]+) N，上[/]合矩(−[.0-9]+) N·m/);
const torques=m[1].split("/").concat(t[2]).map(v=>Number(v.replace("−","-")));
const forces=m[2].split("/").concat(t[1]).map(Number);
return {source:["REPORT.md","4b740ae3beea12342dbdf74e7b68e2e807c57eeb","11.2",sha],
  registration:line.match(/\(results\/runs\/47798504521\/[^)]+\)/)[0].slice(1,-1),precision:"Printed precision of the registered four simultaneous readings.",
  ...mechanics(torques.map((v,i)=>[110+5*i,forces[i],v]))};
}
const result=fromReport(readFileSync(process.argv[2]||"REPORT.md","utf8"));
process.stdout.write(JSON.stringify(result,null,2)+"\n");
