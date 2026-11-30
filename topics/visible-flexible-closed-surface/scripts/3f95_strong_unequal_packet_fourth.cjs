"use strict";
// Outward order-four coefficients and all higher terms for the unequal packet field.
const fs=require("fs"),path=require("path"),crypto=require("crypto");
const read=(name,sha)=>{
 const s=fs.readFileSync(path.join(__dirname,name),"utf8");
 if(crypto.createHash("sha256").update(s).digest("hex")!==sha)throw Error("changed mathematical helper "+name);
 return s;
};
function one(src,a,b){if(src.split(a).length!==2)throw Error("source replacement "+a);return src.replace(a,b);}
function build(){
 let core=read("3f95_strong_eight_packet_boundary_point.cjs","6289489da38ab98d8c1de50d4e42492670a1a11fbfd151b925749aa72ad25f7d");
 for(const [a,b] of [
  ["const e=q(1,25),l=q(47,100),s=q(1,24);","const e=q(3,200),l=q(119,250),s=q(3,197);"],
  ["[q(1,48),q(23,24)]","[q(3,394),q(194,197)]"],
  ["sc(l,46,25)","sc(l,194,100)"],["q(6,100)","q(6,125)"],
  ["const L=q(133,500),s=div(sub(x,q(27,250)),L)","const L=q(309,1000),s=div(sub(x,q(111,1000)),L)"],
  ["[.025,.039,.114,.158,.264,.147,.160]","[.027022,.047825,.118370,.177575,.258455,.157497,.140732]"],
  ["return [[one,z],[ng(s3),c3],[z,q(-1)],[ng(c3),ng(s3)]]","return [[one,z],[z,q(-1)],[z,q(673,1000)],[q(-673,1000),z]]"]
 ])core=one(core,a,b);
 let body=read("3f95_strong_eight_fourth_order_remainder.cjs","ca36b238a3152109bd30decfc31def472e23181fe56a1f64ad980ff26ef81ae8");
 for(const [a,b] of [
  ["T=q(83,2000),w=q(1,100)","T=q(203,5000),w=q(97,10000)"],
  ["const p0=[z,z,z,q(1,24),q(-1,48)],p1=[q(1,48),q(23,24)]","const p0=[z,z,z,q(3,197),q(-3,394)],p1=[q(3,394),q(194,197)]"],
  ["[0,188,4512,4700,5300,5488,9812,10000].map(n=>q(n,10000))","[0,714,46886,47600,52400,53114,99286,100000].map(n=>q(n,100000))"],
  ["ajet(add(q(27,250),mul(q(133,500),","ajet(add(q(111,1000),mul(q(309,1000),"],
  ["const ww=q(4,100)","const ww=q(388,10000)"],
  ["const dx=add(sc(U,242),mul(sq(q(612,100)),Ua)),dy=mul(mul(q(612,100),h)","const dx=add(sc(U,169),mul(sq(q(539,100)),Ua)),dy=mul(mul(q(539,100),h)"],
  ["mul(sq(q(612,100)),add(sq(y1),sq(z1)))","mul(sq(q(539,100)),add(sq(y1),sq(z1)))"]
 ])body=one(body,a,b);
 return Function("module","require",body+"\nreturn fourth;")({},undefined)(core);
}
if(require.main===module)console.log(JSON.stringify(build()));
module.exports={build};
