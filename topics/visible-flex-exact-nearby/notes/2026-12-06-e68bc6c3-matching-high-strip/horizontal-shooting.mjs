import {fixed,energies} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
const {S,interval:I,rational:R,add,sub,mul,div,absMax,minimum,maximum}=fixed,zero=I(0),one=I(1);
const [ta,pa,na="3200"]=process.argv.slice(2),t=Number(ta),part=Number(pa),steps=Number(na);
if(![0,1].includes(t)||!Number.isSafeInteger(part)||part<0||part>3||!Number.isSafeInteger(steps)||steps<3200)throw Error("frequency face, quarter of the material side, ODE resolution");
const A=[["2.9944369910720","-.0073291402461",".0000394341575","-.0000001378014"],["3.5137696354885","-.0081948516837",".0000397489789","-.0000001853009"]][t].map(I);
const pad=I(".000000005"),at=(p,s)=>p.reduceRight((a,b)=>add(b,mul(s,a)),zero),span=[-S,S];
const aa=[at(A,span),at([A[1],mul(2,A[2]),mul(3,A[3])],span),at([A[2],mul(3,A[3])],span),A[3]];
const ac=[I("3.53"),I(".0083"),I(".000041"),I(".00000019"),zero];
if(aa.some((v,i)=>absMax(i===0?add(v,[-pad[1],pad[1]]):v)>=ac[i][0]))throw Error("curvature amplitude bounds");
const sum=a=>a.reduce(add,zero),conv=(a,b)=>a.map((_,i)=>sum(a.slice(0,i+1).map((v,j)=>mul(v,b[i-j]))));
const om=t?I("6.1"):I("5.3"),d=mul(I(".005"),om),F=[I(1),I(1),I("19.75"),I(650),I(63733)],q=[one];
for(let j=1;j<5;j++)q[j]=div(mul(d,q[j-1]),j);
const K=conv(ac,q.map((v,i)=>mul(v,F[i]))),g=K.map(v=>mul(I(".36"),v)),ex=[one];
for(let j=1;j<5;j++)ex[j]=div(sum(Array.from({length:j},(_,i)=>mul(i+1,mul(g[i+1],ex[j-1-i])))),j);
const X=ex.map(v=>mul(I("1.19"),mul(I("2.055"),v))),M4=mul(4,conv(X,X)[4]),corner=div(M4,81n*64n**4n);
const lo=[],hi=[];
for(let j=0;j<=96;j++){
 const s=R(-192+96*part+j,192),amp=at(A,s),r=energies(I(t),s,[sub(amp,pad),add(amp,pad)],steps);
 lo.push(sub(r[0],1));hi.push(sub(r[1],1));if(j%24===0)console.log("vertex",j);
}
let cL=S,cH=S;for(let i=0;i<32;i++)for(const [sign,row] of [[-1,lo],[1,hi]]){const u=row.slice(3*i,3*i+4),a=u.reduce((s,v)=>minimum(s,v[0]),S),b=u.reduce((s,v)=>maximum(s,v[1]),-S),mid=div([a+b,a+b],2),del=mul(div([b-a,b-a],2),R(7,4)),rad=add(del,corner);
 const clear=(sign===1?sub(mid,rad):sub(mul(-1,mid),rad))[0];if(sign<0)cL=minimum(cL,clear);else cH=minimum(cH,clear);}

console.log(JSON.stringify({t,part,steps,from:-1+part/2,to:-1+(part+1)/2,vertices:97,cells:32,modelRadius:String(pad[1]),derivativeUpper:String(M4[1]),interpolationPrice:String(corner[1]),lowerClearance:String(cL),upperClearance:String(cH),scale:String(S)}));
if(!(cL>0n&&cH>0n))throw Error("horizontal shooting tube did not close");
