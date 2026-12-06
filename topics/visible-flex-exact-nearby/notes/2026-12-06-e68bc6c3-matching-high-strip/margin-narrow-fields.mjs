import {original,run} from "./reference.mjs";
const s=original("../2026-12-06-e68bc6c3-matching-inner/root-margin-fields.mjs","cc6814151c651b14fd820fcc54bec2d008583a405875c1cfcdf8e051ca96fdd4")
 .replace("[0n,S/4n,S/2n]","[-S,0n,S]").replace(".000001291",".000001490").replace(".000245",".0003110").replace("k<436","k<596")
 .replace(".00006600000001",".00007460000001").replace(".0006",".00070").replace('sig=[0n,I(".0625")[1]]','sig=[I("-.0625")[0],0n]').replace('rh[1]],I(0),sig','rh[1]],I(1),sig').replace('I("2.9939")[0],I("2.9945")[1]','I("3.5137")[0],I("3.5144")[1]');
await run(s);
