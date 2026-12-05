import fs from "node:fs";
import crypto from "node:crypto";
const file=new URL("../2026-12-06-e68bc6c3-matching-pulse-center/select.mjs",import.meta.url),src=fs.readFileSync(file,"utf8");
if(crypto.createHash("sha256").update(src).digest("hex")!=="1df9db4b1ddd80d192e5319e43365092a584d1996b48585002de17008e27ff1c")throw Error("pinned selector changed");
const dir=process.argv[2];if(!dir)throw Error("select-fine-root.mjs OUTPUT");
const old="return d<.022?12:d<.032?4:1;",next="return y<.09?12:d<.022?12:d<.032?4:1;";
if(!src.includes(old))throw Error("missing radial mesh");
const code=src.replace(old,next).replace('from "./common.mjs"','from '+JSON.stringify(new URL("common.mjs",file).href));
process.argv.splice(2,process.argv.length-2,"root",dir,"1","0");
await import("data:text/javascript;base64,"+Buffer.from(code).toString("base64"));

