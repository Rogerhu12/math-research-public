import {readFileSync,writeFileSync,existsSync} from "node:fs";
import {createHash} from "node:crypto";
import {tmpdir} from "node:os";
import {join} from "node:path";
const body=String.raw`
const arithmetic=base.slice(0,base.indexOf("function field("))+base.slice(base.indexOf("const decimalPi="),base.indexOf("function yaw("));
const sharp=arithmetic.replace("(S>>154n)","(abs(mid)<S/100n?4n:(S>>154n))");
const start=source.indexOf("\nconst sq=");
const end=source.lastIndexOf(String.fromCharCode(96)+";\nnew Function");
const cert=source.slice(start,end);
const definitions=cert.slice(0,cert.indexOf("const signs="));
const e=new Function(sharp+definitions+"return {S,one,zero,f0,b0,e0,a0,r0,rat,I,add,sub,neg,mul,div,sq,sqrt,hull,abs,mn,mx,period,advance,geo,show,need};")();
const specs=[[100,85,180,15],[85,70,160,15],[70,55,180,15],[55,35,230,15],[35,20,180,15],[20,10,160,15],[10,5,120,15],[5,2,170,15],[2,1,120,15]];
const asBig=a=>a.map(BigInt),asText=a=>a.map(String);
let y,bounds,sums,signs,stages,si,j,steps;
if(saved){
 y=saved.y.map(asBig);bounds=asBig(saved.bounds);sums=saved.sums.map(asBig);
 signs=saved.signs.map(asBig);stages=saved.stages;si=saved.si;j=saved.j;steps=saved.steps;
}else{
 y=[e.div(e.f0,e.sq(e.sq(e.r0))),e.sub(e.div(e.mul(e.r0,e.b0),e.f0),e.rat(4)),e.div(e.a0,e.r0),e.e0];
 bounds=[0n,e.S,e.S,100n*e.S,100n*e.S,0n,100n*e.S,0n];sums=[e.zero,e.zero,e.zero];
 signs=[e.period(e.I(e.a0[0])),e.period(e.I(e.a0[1]))];
 e.need(signs[0][1]<0n&&signs[1][0]>0n,"period signs");
 stages=[];si=0;j=0;steps=0;
}
let used=0;
while(si<specs.length&&used<limit){
 const [start,end,count,ord]=specs[si];
 const time=i=>e.rat(count*start+i*(end-start),100*count),step=e.rat(end-start,100*count);
 const rt=e.hull(time(j),time(j+1));let box;[y,box]=e.advance(rt,time(j),step,y,ord);
 const v=e.geo(rt,box);
 for(let k=0;k<8;k++)bounds[k]=(k===0||k===5||k===7)?e.mx(bounds[k],v[k]):e.mn(bounds[k],v[k]);
 const [p,vv,H,E]=box,aa=e.mul(rt,H),bb=e.mul(e.mul(rt,e.mul(e.sq(rt),p)),e.add(e.rat(4),vv));
 const vals=[aa,e.sqrt(e.sub(E,e.sq(e.add(aa,bb)))),e.sqrt(e.sub(E,e.sq(e.sub(aa,bb))))];
 sums=sums.map((x,i)=>e.add(x,e.mul(e.neg(step),vals[i])));
 j++;steps++;used++;
 if(j===count){stages.push([end,...y.map(e.show)]);si++;j=0;}
}
const state={y:y.map(asText),bounds:asText(bounds),sums:sums.map(asText),signs:signs.map(asText),stages,si,j,steps};
let gates=null;
if(si===specs.length){
 const [peak,minNorm,minYaw,minC,minK,peakShape,minHess,maxK]=bounds;
 gates={
 compact:peak<e.rat(544,100)[0]&&minNorm>e.rat(409,1000)[1]&&minYaw>e.rat(49,100)[1]&&minC>e.rat(18,100)[1]&&minK>e.rat(465,1000)[1]&&peakShape<e.rat(25,10)[0]&&minHess>0n&&maxK<e.rat(3)[0],
 tail:y[0][0]>e.rat(118,10000)[1]&&y[0][1]<e.rat(121,10000)[0]&&e.abs(y[1])<e.rat(63,1000000)[0]&&y[2][0]>e.rat(9856,10000)[1]&&y[2][1]<e.rat(9861,10000)[0]&&y[3][0]>e.one[1]&&y[3][1]<e.rat(100011,100000)[0]
 };
}
return {state,progress:{steps,stage:si,within:j,bounds:bounds.map(v=>e.show(e.I(v))[0]),finished:si===specs.length,gates}};
`;
const hash=s=>createHash("sha256").update(s).digest("hex");
const base=readFileSync(new URL("./2026-12-06-e68bc6c3-amplitude-exact-annulus.mjs",import.meta.url),"utf8");
const source=readFileSync(new URL("./2026-12-06-e68bc6c3-scale86-polar-core.mjs",import.meta.url),"utf8");
const source_sha256=hash(source),arithmetic_sha256=hash(base),driver_body_sha256=hash(body);
if(source_sha256!=="fbe93b362a47af9f9c08b4d8fd46fbe889cdc384ddca1b482b8cb551d8f372a9"||arithmetic_sha256!=="6f579cca5e2827d5b7331e1827ea3c7e62d120178d59ff07332cd498cfeeeaac")throw Error("source identity");
const file=process.argv[2]||join(tmpdir(),"e68-scale86-polar-checkpoint.json");
let saved=existsSync(file)?JSON.parse(readFileSync(file,"utf8")):null;
if(saved&&(saved.source_sha256!==source_sha256||saved.arithmetic_sha256!==arithmetic_sha256||saved.driver_body_sha256!==driver_body_sha256))throw Error("checkpoint identity");
const run=new Function("base","source","saved","limit",body);
let result;
do{result=run(base,source,saved?.state||null,80);saved={source_sha256,arithmetic_sha256,driver_body_sha256,state:result.state,gates:result.progress.gates};writeFileSync(file,JSON.stringify(saved));console.error(JSON.stringify(result.progress));}while(!result.progress.finished);
if(!result.progress.gates.compact||!result.progress.gates.tail)throw Error("terminal gate");
console.log(JSON.stringify({runtime:process.version,source_sha256,arithmetic_sha256,driver_body_sha256,dyadic_bits:224,state:result.state,gates:result.progress.gates}));
