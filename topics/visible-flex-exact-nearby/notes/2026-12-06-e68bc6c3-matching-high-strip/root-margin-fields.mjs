import {original,run} from "./reference.mjs";
const s=original("../2026-12-06-e68bc6c3-matching-inner/root-margin-fields.mjs","873aca27d161432c556cd96220e29b1f92ce906edf9924c1cf109d5afaf2bd31")
 .replace("[0n,S/4n,S/2n]","[-S,0n,S]").replace(".000001291",".000006").replace(".000245",".00048").replace("k<436","k<596")
 .replace(".00006600000001",".00012000000001").replace(".0006",".0011").replace('sig=[0n,I(".0625")[1]]','sig=[I("-.0625")[0],0n]').replace('rh[1]],I(0),sig','rh[1]],I(1),sig').replace('I("2.9939")[0],I("2.9945")[1]','I("3.5137")[0],I("3.5144")[1]');
await run(s);
