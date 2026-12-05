import {readFileSync} from "node:fs";
const prior=readFileSync(new URL("./2026-12-06-e68bc6c3-amplitude-exact-annulus.mjs",import.meta.url),"utf8");
const marker="\nconsole.log(JSON.stringify(run()));\n";
if(!prior.endsWith(marker))throw Error("Unexpected source format");
const supplemental=String.raw`const c=dec("1.057829067375143038962104067092955397"),er=rat(1,10n**27n)[1];
const init=()=>[dec(".12"),add(c,I(-er,er)),dec(".25"),rat(2)];let stats=[];
for(const [n,tn,degree,lim] of [[60,2,5,".405"],[36,3,5,".355"]]){
 const r=rat(n,100),R=rat(83,100),lambda=rat(tn,degree);let y=init();
 [y]=advance(70,n,y,n===60?60:190,13);
 const [f,a,b,E]=y,[sx,sy]=supports(r,y);const axis=[1,-1].map(j=>div(add(a,mul(rat(j),b)),sqrt(E)));
 const cs=axis.map(v=>sqrt(sub(one,mul(v,v)))),dx=mul(sqrt(E),sub(R,r));
 const gap=add(sub(sy,sx),mul(dx,sub(cs[1],cs[0]))),dz=mul(rat(2),add(f,mul(sub(R,r),b)));
 const ridge=add(gap,mul(lambda,dz)),scale=sqrt(add(one,mul(lambda,lambda))),full=div(ridge,scale),budget=sub(ridge,mul(dec(".235"),scale));
 const cot=div(cs[0],axis[0]);need(cot[0]>lambda[1]&&full[0]>dec(lim)[1],"inclined support");
 let minK=null;if(n===60){const [z,cells]=advance(60,45,y,120,13);minK=rat(100)[0];for(const [rr,yy] of cells)minK=mn(minK,field(rr,yy,op,true)[0][0]);need(minK>0n,"retained convex core");}
 stats.push({cut:n,coslope:show(cot),heightGap:show(dz),raw:show(ridge),support:show(full),budget:show(budget),minAdditionalK:minK===null?null:show(I(minK))[0]});
}return stats;`;
console.log(JSON.stringify(new Function(prior.slice(0,-marker.length)+"\n"+supplemental)()));
