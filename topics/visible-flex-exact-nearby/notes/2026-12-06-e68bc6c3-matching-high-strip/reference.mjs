import fs from "node:fs";
import crypto from "node:crypto";
export function original(name,sha) {
 const url=new URL(name,import.meta.url),src=fs.readFileSync(url,"utf8");
 if(crypto.createHash("sha256").update(src).digest("hex")!==sha)throw Error("changed reference "+name);
 return src.replace(/from "(\.[^"]+)"/g,(_a,p)=>"from "+JSON.stringify(new URL(p,url).href));
}
export function run(code){return import("data:text/javascript;base64,"+Buffer.from(code).toString("base64"));}
export const low="../2026-12-06-e68bc6c3-matching-parametric/";
