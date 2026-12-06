import {original,run} from "./reference.mjs";
const [s,output]=process.argv.slice(2);
if(!["-.0625","-.03125","0"].includes(s)||!output)throw Error("select-narrow.mjs MATERIAL OUTPUT");
const old=original("../2026-12-06-e68bc6c3-matching-pulse-center/select.mjs","1df9db4b1ddd80d192e5319e43365092a584d1996b48585002de17008e27ff1c");
const src=old.replace("return d<.022?12:d<.032?4:1;","return y<.09?12:d<.022?12:d<.032?4:1;")
 .replace("r=sg*(.000066-.0006*geom.y)","r=sg*(.0000746-.00070*geom.y)");
if(!src.includes(".0000746-.00070*geom.y")||!src.includes("return y<.09?12:"))throw Error("missing selector changes");
process.argv.splice(2,process.argv.length-2,"root",output,"1",s);
await run(src);
