import {original,run} from "./reference.mjs";
const dir="../2026-12-06-e68bc6c3-matching-inner/";
let code=original(dir+"check.mjs","e7cc330766ec044f70072c7d6a6b3562d5f6644ca1501b85c92b5d3ab0f6a948")
 .replace(new URL(dir+"metric-library.mjs",import.meta.url).href,new URL("./metric-library.mjs",import.meta.url).href)
 .replace('lag(s/.125)','lag((s+.03125)/.03125)');
await run(code);
