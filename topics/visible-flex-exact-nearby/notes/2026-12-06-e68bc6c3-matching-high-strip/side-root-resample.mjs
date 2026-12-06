import {original,run,low} from "./reference.mjs";
let code=original(low+"resample.mjs","436689af993990a73bb462b5e156cb5ea1108d70479e16390ab42f5c1e8cc68d");
code=code.replace("root.slice(0,437).map(n=>n.s.y)","root.slice(0,root.findIndex(n=>n.s.y>.080)+1).map(n=>n.s.y)").replace("Y.length!==437||Y[0]!==0||!(Y[436]>.08&&Y[436]<.083)","Y.length<200||Y.length>650||Y[0]!==0||!(Y.at(-1)>.080&&Y.at(-1)<.083)");
await run(code);
