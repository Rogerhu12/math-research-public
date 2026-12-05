import fs from "node:fs";
import {fixed,profileFour} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
import {library} from "./metric-library.mjs";
import {shiftedCurvatureBounds} from "./shifted-curvature.mjs";
const [input,out]=process.argv.slice(2),G=JSON.parse(fs.readFileSync(input));
if(G.coordinate!=="translated"||String(G.knots)!=="0,0.03125,0.0625"||G.grid!==5000)throw Error("R438 geometry anchors");
const {interval:I,rational:R}=fixed,s=[0n,I(".0625")[1]],A=[0,0,0,I("-.0000001378014")],h=R(1,32);
const errors=G.errors.map((e,j)=>{const y=[R(j,G.grid)[0],R(j+1,G.grid)[1]],z=shiftedCurvatureBounds(fixed,profileFour,y,s,A,h);return [...e.slice(0,2),...z.map(v=>Number(v)/1e30*(1+1e-12)+1e-15)];});
const tables=G.knots.map(s=>library(s,30000).buildTable().map(t=>t.map(w=>w.map(String))));
fs.writeFileSync(out,JSON.stringify({...G,tables,errors}));

