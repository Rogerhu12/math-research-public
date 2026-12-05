import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import {t,s,width,slope,makeLibrary} from "./common.mjs";
const [stage,dir]=process.argv.slice(2);if(!["root","inner","table"].includes(stage)||!dir)throw Error("stage directory");
fs.mkdirSync(dir,{recursive:true});
if(stage==="table"){
 const bytes=JSON.stringify(makeLibrary().buildTable(),(_k,v)=>typeof v==="bigint"?String(v):v);
 fs.writeFileSync(path.join(dir,"metric-table.json"),bytes);
 console.log(crypto.createHash("sha256").update(bytes).digest("hex"));
}else{
 const file=new URL("../2026-12-06-e68bc6c3-matching-pulse-center/select.mjs",import.meta.url),src=fs.readFileSync(file,"utf8");
 if(crypto.createHash("sha256").update(src).digest("hex")!=="1df9db4b1ddd80d192e5319e43365092a584d1996b48585002de17008e27ff1c")throw Error("selector changed");
 const code=src.replace("input,288,540,57,0,6,.34,.035,289","input,208,330,49,0,6,.34,.035,209").replace("input,208,650,55,0,6,.38,.035,209","input,192,490,49,0,6,.38,.035,193").replace("return d<.022?12:d<.032?4:1;",stage==="root"?"return y<.09?12:d<.022?12:d<.032?4:1;":"return d<.022?12:d<.032?4:1;").replace("(.000066-.0006*geom.y)","("+width+"-"+slope+"*geom.y)").replace('from "./common.mjs"','from '+JSON.stringify(new URL("common.mjs",file).href));
 process.argv.splice(2,process.argv.length-2,stage,dir,String(t),String(s));
 await import("data:text/javascript;base64,"+Buffer.from(code).toString("base64"));
}
