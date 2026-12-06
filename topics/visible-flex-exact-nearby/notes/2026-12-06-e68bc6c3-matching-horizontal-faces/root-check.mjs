import {epsilon,slope} from "./pressure.mjs";
import fs from "node:fs";
import path from "node:path";
import {original,run,low} from "../2026-12-06-e68bc6c3-matching-high-strip/reference.mjs";
const [dir,geoFile]=process.argv.slice(2);
const grid=JSON.parse(fs.readFileSync(path.join(dir,"material-y.json"))),g=JSON.parse(fs.readFileSync(geoFile)),[l,m,r]=g.knots,H=(r-l)/2,T=JSON.parse(fs.readFileSync(path.join(dir,"trial-knots.json"))),center=T[1],half=(T[2]-T[0])/2;
if(!(l===m-H&&r===m+H&&l>=-1&&r<=1&&T[0]===center-half&&T[2]===center+half&&l>=T[0]&&r<=T[2]))throw Error("dyadic subinterval");
let src=original(low+"root.mjs","47a5f39aa22fad0966819648aab1332989e922018a8fddec0b251a4559654719");
const edit=(old,n)=>{if(!src.includes(old))throw Error("missing donor text "+old);src=src.replace(old,n);};
edit(new URL(low+"metric-library.mjs",import.meta.url).href,new URL("./metric-library.mjs",import.meta.url).href);
edit('limitArg="436"','limitArg="'+(grid.length-1)+'"');edit("end>436","end>"+(grid.length-1));edit("geo.knots.map(library)","geo.knots.map(t=>library(t,1900))");
edit(".385*.125**3",".385*"+H+"**3");edit("eps=.000066,slope=.0006","eps="+epsilon+",slope="+slope);
edit("const b=lag(pt[k]),u=combined(left,b),v=combined(right,b);","const b=lag(pt[k]),bt=lag(("+m+"-("+center+")+"+H+"*pt[k])/"+half+"),u=combined(left,bt),v=combined(right,bt);");
edit('const stem=path.join(dir,`checked-${sg}-${W}-${R}-${Q}-`);','const stem=path.join(dir,'+JSON.stringify("checked-"+m+"-")+ '+sg+"-"+W+"-"+R+"-"+Q+"-");');
edit('path.join(dir,"parameter-root-"+sg+"-"+end+".json")','path.join(dir,"parameter-root-'+m+'-"+sg+"-"+end+".json")');
try{await run(src);}catch(e){console.error(e.message);process.exitCode=1;}
