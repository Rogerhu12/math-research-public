import {epsilon,slope} from "./pressure.mjs";
import fs from "node:fs";
import path from "node:path";
import {original,run} from "../2026-12-06-e68bc6c3-matching-high-strip/reference.mjs";
const [dir,geom]=process.argv.slice(2),g=JSON.parse(fs.readFileSync(geom)).knots,T=JSON.parse(fs.readFileSync(path.join(dir,"trial-knots.json"))),Y=JSON.parse(fs.readFileSync(path.join(dir,"material-y.json"))),H=(g[2]-g[0])/2,HT=(T[2]-T[0])/2;
if(!(g[1]-H===g[0]&&g[1]+H===g[2]&&T[1]-HT===T[0]&&T[1]+HT===T[2]&&g[0]>=T[0]&&g[2]<=T[2]))throw Error("dyadic scalar cell");
const d="../2026-12-06-e68bc6c3-matching-inner/";let s=original(d+"scalar-relative.mjs","e3d3c4da717368b2290f40cf2f198cedd5dcee4868d6c1ef61a019e7748b5280");
s=s.replace(new URL(d+"metric-library.mjs",import.meta.url).href,new URL("./metric-library.mjs",import.meta.url).href)
.replace('limitArg="436"','limitArg="'+(Y.length-1)+'"').replace("end>436","end>"+(Y.length-1)).replace('"0,0.03125,0.0625"',JSON.stringify(String(g)))
.replace("eps=.000066,slope=.0006","eps="+epsilon+",slope="+slope).replace(".385*.03125**3",".385*"+H+"**3").replace('b=lag(i*.25)','b=lag(('+g[0]+'+'+H+ '*i-('+T[1]+'))/'+HT+')').replace('bt=lag((1+pt[k])/4)','bt=lag(('+g[1]+'+'+H+ '*pt[k]-('+T[1]+'))/'+HT+')').replace('Math.abs(v)>=.00007','Math.abs(v)>=.002');
try{await run(s);}catch(e){console.error(e.message);process.exitCode=1;}
