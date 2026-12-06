/* New observation on the exact R460 metric. No prior geometric certificate is rerun.
   Scientific arithmetic uses outward 224-bit dyadic intervals; displayed numbers are diagnostics. */
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
function pinned(name,expected){
 const b=readFileSync(new URL(name,import.meta.url));
 if(createHash("sha256").update(b).digest("hex")!==expected)throw Error("source digest "+name);
 return b.toString("utf8");
}
const base=pinned("./2026-12-06-e68bc6c3-amplitude-exact-annulus.mjs","6f579cca5e2827d5b7331e1827ea3c7e62d120178d59ff07332cd498cfeeeaac");
const source=pinned("./2026-12-06-e68bc6c3-scale86-polar-core.mjs","fbe93b362a47af9f9c08b4d8fd46fbe889cdc384ddca1b482b8cb551d8f372a9");

function rawObservation(base,source,saved,limit){

const arithmetic=base.slice(0,base.indexOf("function field("))+base.slice(base.indexOf("const decimalPi="),base.indexOf("function yaw("));
const sharp=arithmetic.replace("(S>>154n)","(abs(mid)<S/100n?4n:(S>>154n))");
const cert=source.slice(source.indexOf("\nconst sq="),source.lastIndexOf(String.fromCharCode(96)+";\nnew Function"));
const definitions=cert.slice(0,cert.indexOf("const signs="));
const e=new Function(sharp+definitions+"return {S,one,zero,f0,b0,e0,a0,r0,rat,I,add,sub,neg,mul,div,sq,sqrt,hull,abs,mn,mx,advance,show,need,field,series,jets,op};")();
function intrinsic(rt,box){
 const Y=e.series(rt,box,2),ops=e.jets(3),rj=[rt,e.one,e.zero];
 const G=e.field(rj,Y,ops,true)[0],K=ops[3](G,Y[3]);
 const gam=e.mul(rt,G[0]);
 const lap=e.div(e.add(e.mul(e.rat(2),K[2]),e.mul(e.sub(e.div(e.one,rt),gam),K[1])),Y[3][0]);
 const B=e.sub(e.mul(e.rat(4),K[0]),e.div(lap,K[0]));
 return {B,K:K[0],lap};
}
const specs=[[100,85,180,15],[85,70,160,15],[70,55,180,15],[55,35,230,15],[35,20,180,15],[20,10,160,15],[10,5,120,15],[5,2,170,15],[2,1,120,15]];
const asBig=a=>a.map(BigInt),asText=a=>a.map(String);
let y,peak,where,kmin,kmax,si,j,steps,samples;
if(saved){ y=saved.y.map(asBig);peak=BigInt(saved.peak);where=saved.where;kmin=BigInt(saved.kmin);kmax=BigInt(saved.kmax);si=saved.si;j=saved.j;steps=saved.steps;samples=saved.samples;}
else{y=[e.div(e.f0,e.sq(e.sq(e.r0))),e.sub(e.div(e.mul(e.r0,e.b0),e.f0),e.rat(4)),e.div(e.a0,e.r0),e.e0];peak=-1000000n*e.S;where=null;kmin=1000000n*e.S;kmax=0n;si=0;j=0;steps=0;samples=[];}
let used=0;
while(si<specs.length&&used<limit){
 const [start,end,count,ord]=specs[si];
 const time=i=>e.rat(count*start+i*(end-start),100*count),step=e.rat(end-start,100*count);
 const rt=e.hull(time(j),time(j+1));let box;
 [y,box]=e.advance(rt,time(j),step,y,ord);
 const val=intrinsic(rt,box);
 e.need(val.K[0]>0n,"positive intrinsic K");
 if(val.B[1]>peak){peak=val.B[1];where={si,j,r:e.show(rt),B:e.show(val.B),K:e.show(val.K),lap:e.show(val.lap)};}
 kmin=e.mn(kmin,val.K[0]);kmax=e.mx(kmax,val.K[1]);
 if(j===0)samples.push({si,r:e.show(rt),B:e.show(val.B),K:e.show(val.K),lap:e.show(val.lap)});
 j++;steps++;used++;
 if(j===count){si++;j=0;}
}
const state={y:y.map(asText),peak:String(peak),where,kmin:String(kmin),kmax:String(kmax),si,j,steps,samples};
return {state,progress:{steps,si,j,peak:e.show(e.I(peak))[0],where,kmin:e.show(e.I(kmin))[0],kmax:e.show(e.I(kmax))[0],finished:si===specs.length}};

}
console.log(JSON.stringify(rawObservation(base,source,null,40)));
