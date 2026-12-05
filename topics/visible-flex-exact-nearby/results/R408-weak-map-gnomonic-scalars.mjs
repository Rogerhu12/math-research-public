// Fixed-point enclosure of the gnomonic disk and the weak-map Lipschitz constants.
import fs from "node:fs";
import crypto from "node:crypto";
const text=fs.readFileSync(new URL("./R395-positive-cap-budget.mjs",import.meta.url),"utf8");
const sha=crypto.createHash("sha1").update("blob "+Buffer.byteLength(text)+"\0").update(text).digest("hex");
if(sha!=="0edd08b166f11c1ee3f9fd46330f34ccd1aa4d5f")throw Error("Unexpected R395 interval arithmetic");
const endOfArithmetic=text.indexOf("function report(");
if(endOfArithmetic<0)throw Error("No pinned arithmetic section");
const {S,interval,rational,range,sub,add,mul,div,square,radical,absMax,rootMetric,profile,requireBound}=Function(text.slice(0,endOfArithmetic)+"return {S,interval,rational,range,sub,add,mul,div,square,radical,absMax,rootMetric,profile,requireBound}")();
const c=sub(rational(2,3),rational("993993685275221","10000000000000000000"));
let [a,v]=rootMetric(c);
const A=range(interval("3.366704016"),interval("3.366704017"));
const N=640,end=interval("1.05930"),h=div(end,N),h2=div(square(h),2);
for(let i=0;i<N;i++){
 const y=mul(h,i),t=range(y,mul(h,i+1)),aCell=add(a,mul(h,range(-2,2))),vCell=add(v,mul(h,range(-8,8)));
 const [K,Kp]=profile(t)(A),k=profile(y)(A)[0];
 requireBound(absMax(vCell)<2n*S&&absMax(mul(K,aCell))<8n*S,"cell first exit");
 const nextA=sub(add(a,mul(h,v)),mul(h2,mul(K,aCell)));
 const nextV=sub(sub(v,mul(h,mul(k,a))),mul(h2,add(mul(Kp,aCell),mul(K,vCell))));
 a=nextA;v=nextV;
}
requireBound(a[0]>interval(".6")[1],"spherical latitude contains x=.6");
const X=interval(".6"),v0=rational(2049,2048),C=div(mul(2,v0),sub(1,rational(1,2048)));
const kappa=mul(div(square(interval("7.33")),interval(".025")),add(1,mul(square(X),interval(".025"))));
const beta=add(v0,mul(C,add(kappa,interval("7.7"))));
requireBound(beta[1]<interval("4358")[0],"gnomonic cone constant (log 2 < .7)");
const aMin=div(X,radical(add(1,mul(square(X),interval(".025"))),2n));
const rMin=div(X,add(1,mul(square(X),interval(".025"))));
const exterior=div(sub(interval("1.686"),rMin),square(aMin));
requireBound(exterior[1]<interval("3.06")[0],"regular annulus integral");
const cap=div(beta,X),base=interval("1.14"),W=interval("10.665"),green=interval(".1585");
const mean=div(add(add(div(1,base),mul(W,exterior)),div(add(beta,1),mul(2,X))),base);
const smoothed=div(add(add(div(green,base),mul(add(1,mul(W,green)),exterior)),cap),base);
const modeTwo=div(add(add(div(1,base),mul(add(4,W),exterior)),mul(3,cap)),mul(interval("3.1415"),base));
requireBound(mean[1]<interval("3216")[0]&&smoothed[1]<interval("6379")[0]&&modeTwo[1]<interval("6097")[0],"full weak map bounds");
console.log(JSON.stringify({scale:String(S),terminalRadius:a.map(String),kappa:kappa.map(String),beta:beta.map(String),exterior:exterior.map(String),mean:mean.map(String),smoothed:smoothed.map(String),modeTwo:modeTwo.map(String)}));
