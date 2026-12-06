import {original,run} from "../2026-12-06-e68bc6c3-matching-high-strip/reference.mjs";
export async function amended(file,digest,changes){
 const url=new URL("../2026-12-06-e68bc6c3-matching-high-strip/"+file,import.meta.url).href;
 let code=original("./"+file,digest).replaceAll(",import.meta.url)",","+JSON.stringify(url)+")");
 const verticalLibrary=new URL("../2026-12-06-e68bc6c3-matching-high-strip/side-metric-library.mjs",import.meta.url).href;
 code=code.replaceAll(verticalLibrary,new URL("./metric-library.mjs",import.meta.url).href);
 for(const [a,b] of changes){if(!code.includes(a))throw Error("changed donor text "+file+": "+a);code=code.replace(a,b);}
 try{await run(code);}catch(e){console.error(e.message);process.exitCode=1;}
}
