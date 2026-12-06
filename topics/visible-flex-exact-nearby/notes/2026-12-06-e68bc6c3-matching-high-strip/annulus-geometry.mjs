import {original,run} from "./reference.mjs";
const dir="../2026-12-06-e68bc6c3-matching-inner/";
let code=original(dir+"geometry.mjs","84ae6a18033a3e4709a21a2fec69ce5ada899aaf7cc2233532b782898b9dff08");
for(const name of ["shifted-curvature.mjs","metric-library.mjs"])code=code.replace(new URL(dir+name,import.meta.url).href,new URL(name,import.meta.url).href);
code=code.replace('mArg!==".03125"','mArg!=="-.03125"').replace('["face","0",mArg','["face","1",mArg')
 .replace('om=I("5.3"),c=add(I(".0196")','om=I("6.1"),c=add(I(".0573")');
await run(code);
