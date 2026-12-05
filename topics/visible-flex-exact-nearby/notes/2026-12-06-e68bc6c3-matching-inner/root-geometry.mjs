import fs from "node:fs";
import {library} from "./metric-library.mjs";
const [old,output]=process.argv.slice(2),g=JSON.parse(fs.readFileSync(old));
if(String(g.knots)!=="-0.125,0,0.125")throw Error("old collar jet atlas");
const knots=[0,.03125,.0625],tables=knots.map(s=>library(s,1800).buildTable().map(t=>t.map(r=>r.map(String))));
fs.writeFileSync(output,JSON.stringify({...g,knots,tables}));

