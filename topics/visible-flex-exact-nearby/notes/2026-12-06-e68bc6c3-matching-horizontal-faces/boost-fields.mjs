import fs from "node:fs";
import {original,run} from "../2026-12-06-e68bc6c3-matching-high-strip/reference.mjs";
const [dir,out,cfg]=process.argv.slice(2),p=JSON.parse(fs.readFileSync(cfg));
const expr=JSON.stringify,quoted=x=>"I("+expr(String(x))+")";
let code=original("../2026-12-06-e68bc6c3-matching-inner/root-margin-fields.mjs","cc6814151c651b14fd820fcc54bec2d008583a405875c1cfcdf8e051ca96fdd4");
function replace(old,next){if(!code.includes(old))throw Error("missing root field fragment "+old);code=code.replace(old,next);}
replace("[0n,S/4n,S/2n]","[-S,0n,S]");
replace("k<436","k<"+p.end);
replace('I(".000001291")',quoted(p.e0));replace('I(".000245")',quoted(p.e1));
replace('I(".00006600000001")',quoted(p.width));replace('I(".0006")',quoted(p.slope));
replace('const sig=[0n,I(".0625")[1]]',"const sig=["+quoted(p.knots[0])+"[0],"+quoted(p.knots[2])+"[1]]");
if(p.axis==="frequency") {
 replace("rh[1]],I(0),sig","rh[1]],sig,"+quoted(p.material));
} else {
 replace("rh[1]],I(0),sig","rh[1]],"+quoted(p.face)+",sig");
}
replace('I("2.9939")[0],I("2.9945")[1]','I("2.68")[0],I("3.82")[1]');
await run(code);
