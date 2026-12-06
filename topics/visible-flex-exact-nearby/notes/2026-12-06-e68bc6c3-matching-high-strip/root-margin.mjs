import {original,run} from "./reference.mjs";
const d="../2026-12-06-e68bc6c3-matching-inner/",mu=process.argv[4]??".00028";if(!/^0?\.\d+$/.test(mu)||Number(mu)<=0||Number(mu)>.0006)throw Error("positive signed residual lower bound");
const s=original(d+"root-margin.mjs","17cd42a52d79a9e498ce52b39046d4b18117b8ff6f30ee97698ce0a11b132500").replace(new URL(d+"metric-library.mjs",import.meta.url).href,new URL("./metric-library.mjs",import.meta.url).href)
 .replace('mu=I(".00023199")','mu=I('+JSON.stringify(mu)+')').replace('row.k===435','row.k===595').replace('cap=I(".00003")','cap=I(".00006")');
await run(s);
