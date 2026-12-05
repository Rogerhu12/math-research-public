import {makeLibrary} from "./common.mjs";
import fs from "node:fs";
import crypto from "node:crypto";
const dir=process.argv[2];
const lib=makeLibrary(),table=lib.buildTable(),bytes=JSON.stringify(table,(_k,x)=>typeof x==="bigint"?x.toString():x);
fs.mkdirSync(dir,{recursive:true});
fs.writeFileSync(dir+"/metric-table.json",bytes);
console.log(crypto.createHash("sha256").update(bytes).digest("hex"),table.length);
