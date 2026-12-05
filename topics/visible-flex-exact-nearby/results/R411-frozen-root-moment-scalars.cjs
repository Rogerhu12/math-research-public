// Complete this scalar comparison only after both signed collar tests and all twelve annular shards pass.
const fs=require("node:fs"),crypto=require("node:crypto"), vm=require("node:vm");
const rootBytes=fs.readFileSync(process.argv[2]);
const h=bytes=>crypto.createHash("sha256").update(bytes).digest("hex");
if(h(rootBytes)!=="d585f000581b03751713e801d7dda2c1633673fbb71db961d652f94de6ae41cd")throw Error("Wrong physical root trial");
const dir=__dirname, verifier=fs.readFileSync(dir+"/../notes/2026-12-05-a95a6ced-positive-cap/validate.cjs","utf8"), metricSource=fs.readFileSync(dir+"/R395-positive-cap-budget.mjs","utf8");
if(h(verifier)!=="86b25e04dfc4ce0017eb329df982b905048215da91728ac9b6ff08c85c4e5914")throw Error("Wrong outward rounding code");
if(crypto.createHash("sha1").update("blob "+Buffer.byteLength(metricSource)+"\0").update(metricSource).digest("hex")!=="0edd08b166f11c1ee3f9fd46330f34ccd1aa4d5f")throw Error("Wrong R395 metric");
const library=verifier.slice(verifier.indexOf("const {S,interval"),verifier.indexOf("function mainCap("));
const {fi,S,interval,rootMetric,rational,sub,add,mul,div}=Function("vm","metricSource",library+"return {fi,S,interval,rootMetric,rational,sub,add,mul,div};")(vm,metricSource);
const a=rootMetric(sub(rational(2,3),rational("993993685275221","10000000000000000000")))[0];
const p=JSON.parse(rootBytes).root[0].P[1],model=div(fi(p),mul(2,a));
if(!(model[0]>interval("-.049657")[1]&&model[1]<interval("-.049656")[0]))throw Error("normalized model row");
const angleError=div(rational(4,1000),mul(rational(314159,100000),a)), transfer=mul(232,rational(7722884,100000000000000)),g=interval("-.04726647973124"),G=interval("-.04726533032148");
const lower=sub(sub(sub(model,angleError),transfer),G),upper=sub(add(add(model,angleError),transfer),g);
if(!(lower[0]>interval("-.003517")[1]&&upper[1]<interval("-.001264")[0]))throw Error("unsigned interval");
console.log("normalized model",model.map(z=>Number(z)/Number(S)),"true moment range after the continuous comparisons",[Number(lower[0])/Number(S),Number(upper[1])/Number(S)]);