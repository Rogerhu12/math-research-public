// Actual R590 P46 curvature charts; only new finite arithmetic, no physical-producer replay.
import {I,U,add,sub,mul,div,exp,log,sqrt,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const identities={
 '2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs':'7f6bc48900087f2fd2fe174210849a15fe3d9ab9',
 '2026-12-08-e68bc6c3-R592-forty-seven-root-density.py':'005b55e22eb268a86d68fff3163cb987d0a02935'
};
for(const [name,want] of Object.entries(identities)){
 const b=readFileSync(new URL(name,import.meta.url));
 const got=createHash('sha1').update(Buffer.from('blob '+b.length+'\0')).update(b).digest('hex');
 if(got!==want)throw Error('input identity '+name);
}

const S=(...xs)=>xs.map(I).reduce(add),P=(...xs)=>xs.map(I).reduce(mul),D=(a,b)=>div(I(a),I(b)),E=(...xs)=>exp(P(...xs)),K=(x,n)=>P(...Array(n).fill(x)),one=I(1);
const upper=(x,y)=>{if(I(x)[1]>=I(y)[0])throw Error("upper gate "+y);};
const lower=(x,y)=>{if(I(x)[0]<=I(y)[1])throw Error("lower gate "+y);};
const up=x=>toFloat(x)[1],lo=x=>toFloat(x)[0];
const qS="1.007004839444",qN=".919527625130",qStar="1.007006",qp="1.000041",r=".012";
const ip=E(".006101508713"),K1=D("2.633590006551855","1.117977525742260"),bn=".739814705575";
const trajectory=P(qStar,qp,K1,ip,r),southY=P(qStar,qp,"1.385556925",r),
 northX=P(qStar,qp,D(ip,bn),r),southX=P(qStar,qp,"1.418830097",r);
const qToMaterial=[P(qS,"1.385556925",".014"),P(qN,"2.251539710",".014")];
qToMaterial.forEach(x=>upper(x,".030"));upper(trajectory,".028642");upper(southY,".016744");upper(southX,".017146");upper(northX,".016435");
const edge=(w,a,x,inv,dt,drift)=>S(P(S(P(w,a,E(46,x)),P(18,"2.851e-12",E(3,x))),inv),P(dt,drift));
const eS=edge("1.001970958228","2.151e-9",southX,"1.754267939","2.1e-13",".444134163");
const eN=edge("1.592792518355","1.368e-9",northX,".789707217","3.8e-12",".244930319");
const foot=P(3,"1.138",S(eN,D(S(P("2.220475190",ip,eS),"4.141374e-9"),bn)));
upper(foot,"1.185241e-7");
const comp=(f,g)=>[P(f[0],g[0]),P(f[1],g[1]),S(P(f[2],K(g[1],2)),P(f[1],g[2])),S(P(f[3],K(g[1],3)),P(3,f[2],g[1],g[2]),P(f[1],g[3]))];
const inverse=([m,M,b,c])=>[D(1,M),D(1,m),D(b,K(m,3)),S(D(c,K(m,4)),D(P(3,K(b,2)),K(m,5)))];
const hs=inverse([".9999728693","1.0000271307",".054035","79.78924"]);
const footBound="1.25e-7",h=[".9926651","1.0073413","5.38","3886"];
const oldPsi=[[".81348742","1.52339064","7.414657","1906.74791"],[".90493466","1.13516476",".474707","273.10714"]];
const er=[".000080890",".000015271"];
const inverseLabels=oldPsi.map((ps,side)=>{
 const e=I(er[side]),rr=inverse([sub(one,e),S(1,e),D(e,".014"),D(P(2,e),K(".014",2))]);
 const tmp=side?[0,0,0,0].map(I):comp([0,D(footBound,r),D(P(2,footBound),K(r,2)),D(P(6,footBound),K(r,3))],ps);
 const sm=[sub(hs[0],tmp[1]),S(hs[1],tmp[1]),S(hs[2],tmp[2]),S(hs[3],tmp[3])];
 return comp(rr,comp(ps,inverse(comp(h,sm))));
});
const oldChi=[[".65643044","1.22927531","2.097284","333.93424"],[".88092939","1.10505216",".324526","164.11543"]];
const directA=oldChi.map((p,side)=>{
 const old=comp(hs,p),e=I(er[side]),d=side?I(0):I(footBound),rr=[sub(one,e),S(1,e),D(e,".014"),D(P(2,e),K(".014",2))];
 const sm=[sub(old[0],D(d,r)),S(old[1],D(d,r)),S(old[2],D(P(2,d),K(r,2))),S(old[3],D(P(6,d),K(r,3)))];
 return comp(sm,rr);
});
const directChi=directA.map(v=>comp(h,v));
const phiOld=P(".010","1.000080890"),realA=D(1,P("1.523391","1.0000271307")),t2=K(D(phiOld,".073"),2),
 oldRe=sub(realA,D(P("1.62",t2),sub(one,t2))),diskFee=D(footBound,sub(I(r),phiOld)),
 newRe=sub(oldRe,S(diskFee,P(".000080890",S("1.62",diskFee))));
lower(newRe,".62523");lower(P(".010",newRe),".0062523");
const image=P(".00401975552",".957504389"),derivative=D(1,P(newRe,".957504389"));
lower(image,".00384893");upper(derivative,"1.671");
const directPricesA=[[".65634911","1.22941852","2.188193","484.212253"],[".88089203","1.10509902",".391742","272.056955"]];
const directPricesChi=[[".65153486","1.23844405","10.335965","7752.265091"],[".87443078","1.11321189","6.964910","5525.569021"]];
for(const [rows,bounds] of [[directA,directPricesA],[directChi,directPricesChi]])rows.forEach((row,i)=>row.forEach((x,j)=>(j?upper:lower)(x,bounds[i][j])));
const prices=[[".80745884","1.53483727","16.012093","8447.420631"],[".89830158","1.14360110","6.790900","5030.869329"]];
inverseLabels.forEach((row,i)=>row.forEach((x,j)=>(j?upper:lower)(x,prices[i][j])));
const numeric=rows=>rows.map(row=>row.map((x,i)=>i===0?lo(x):up(x)));
const exact=x=>x.map(String);
const result={qToMaterial:qToMaterial.map(up),K1:up(K1),trajectory:up(trajectory),southMaterial:up(southY),southX:up(southX),northX:up(northX),southEdge:up(eS),northEdge:up(eN),oneFoot:up(foot),footBound,labels:numeric(inverseLabels),directA:numeric(directA),directChi:numeric(directChi),phiOld:up(phiOld),realA:lo(realA),oldRealA:lo(oldRe),derivativeFee:up(diskFee),newRealA:lo(newRe),aImage:lo(P(".010",newRe)),hImage:lo(image),inverseDerivative:up(derivative),exactQ160:{oneFoot:exact(foot),newRealA:exact(newRe),image:exact(image),inverseDerivative:exact(derivative),inverseLabels:inverseLabels.map(row=>row.map(exact))}};

console.log("R592_P46_CURVATURE_LABELS "+JSON.stringify(result));
