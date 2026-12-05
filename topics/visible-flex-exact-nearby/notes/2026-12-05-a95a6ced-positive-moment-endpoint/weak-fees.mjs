// Conditional fee at the specified Q384 endpoint for a complete signed pressure bound.
import fs from "node:fs";
import crypto from "node:crypto";
const root=fs.readFileSync(process.argv[2]);
if(crypto.createHash("sha256").update(root).digest("hex")!=="0cd4569d6865b087ec27ee4441cc4c0e7c8da14713a056479713e9b2225f3baa")throw Error("Wrong Q384 pressure trial");
const value=JSON.parse(root).root[0].P[1];
// Binary64 values in this narrow decimal interval differ by less than 1e-16.
if(value!==-.10654087379638563)throw Error("Unexpected selected root pressure");
const old=fs.readFileSync(new URL("../../results/R395-positive-cap-budget.mjs",import.meta.url),"utf8");
if(crypto.createHash("sha1").update("blob "+Buffer.byteLength(old)+"\0").update(old).digest("hex")!=="0edd08b166f11c1ee3f9fd46330f34ccd1aa4d5f")throw Error("Wrong fixed-point library");
const names=["S","interval","rational","range","mul","div","sub","add","square","radical","rootMetric","requireBound"];
const {S,interval,rational,range,mul,div,sub,add,square,radical,rootMetric,requireBound}=Function(old.slice(0,old.indexOf("const lead="))+";return {"+names.join(",")+"}")();
const H=interval('7.34'),K0=interval('.025'),X=interval('.55'),W=interval('5.5'),L=interval('1.690'),r=interval('1.14');
const V=rational(2049,2048),d=div(mul(2,V),sub(1,rational(1,2048))),kap=mul(div(square(H),K0),add(1,mul(K0,square(X)))),beta=add(V,mul(d,add(kap,interval('7.7'))));
const aX=div(X,radical(add(1,mul(K0,square(X))),2n)),rX=div(X,add(1,mul(K0,square(X))));
const I=div(sub(L,rX),square(aX)),C=div(add(add(div(1,r),mul(add(4,W),I)),div(mul(3,beta),X)),mul(r,interval('3.1415')));
const c=sub(rational(2,3),rational('993993685275221','10000000000000000000')),[a]=rootMetric(c);
const P=range(interval('-.106540873796386'),interval('-.106540873796385')),radius=interval('.00135');
const raw=div(P,mul(2,a)),cost1=div(mul(2,radius),mul(a,interval('3.1415'))),cost2=mul(C,interval('.00000001823609'));
const donor=range(interval('-.04726647973124'),interval('-.04726533032148')),gap=sub(sub(sub(raw,cost1),cost2),donor);
requireBound(C[1]<6657n*S&&gap[0]>interval('.0000667')[1],'second moment conditional accounting');
console.log(JSON.stringify(Object.fromEntries(Object.entries({beta,I,C,raw,cost1,cost2,gap}).map(([k,v])=>[k,v.map(String)]))));