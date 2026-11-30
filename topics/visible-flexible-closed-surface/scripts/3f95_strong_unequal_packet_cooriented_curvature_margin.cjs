"use strict";
const fs=require("fs"),path=require("path"),crypto=require("crypto");
const source=fs.readFileSync(path.join(__dirname,"3f95_strong_unequal_packet_cooriented_polynomial.cjs"),"utf8");
if(crypto.createHash("sha256").update(source).digest("hex")!=="1483a7b2c312b24854e846fbcf36cbf5b2d9f8644370487901ae381a0ed9f0ff")throw Error("changed finite position");
function subst(a,f,t,n){if(a.split(f).length!==n+1)throw Error("position construction "+f);return a.split(f).join(t);}
const actual=subst(subst(source,".0025*v.bias",".008*v.bias",2),"angularWing,{order}","angularWing,{order,floor:.008}",1);
Function("module","require","__dirname",actual)(module,require,__dirname);
