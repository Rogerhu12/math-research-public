import {original,run} from "../2026-12-06-e68bc6c3-matching-high-strip/reference.mjs";
const dir="../2026-12-06-e68bc6c3-matching-inner/";let s=original(dir+"check.mjs","e7cc330766ec044f70072c7d6a6b3562d5f6644ca1501b85c92b5d3ab0f6a948");
s=s.replace(new URL(dir+"metric-library.mjs",import.meta.url).href,new URL("./metric-library.mjs",import.meta.url).href).replace('lag(s/.125)','lag((s-data.knots[1])/(data.knots[2]-data.knots[1]))');
try{await run(s);}catch(e){console.error(e.message);process.exitCode=1;}
