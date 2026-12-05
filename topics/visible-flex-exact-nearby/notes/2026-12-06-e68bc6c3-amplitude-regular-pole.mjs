import { readFileSync } from "node:fs";
const prior = readFileSync(new URL("./2026-12-06-e68bc6c3-amplitude-exact-annulus.mjs", import.meta.url), "utf8");
const marker = "\nconsole.log(JSON.stringify(run()));\n";
if (!prior.endsWith(marker)) throw Error("Unexpected source format");
const supplement = String.raw`const center=dec("1.057829067375143038962104067092955397"),er=rat(1,10n**27n)[1];
let y=[dec(".12"),add(center,I(-er,er)),dec(".25"),rat(2)];
let stats=[],minK=rat(1000)[0],minNz=one[0],minRate=one[0],maxCurv=0n;
for(const [r,s,m,k] of [[70,45,200,14],[45,30,210,14],[30,20,240,14],[20,10,320,15],[10,5,300,15],[5,3,240,15],[3,2,200,15],[2,1,1000,15]]){
 let cells;[y,cells]=advance(r,s,y,m,k);
 if(r<=45){for(const [rr,b] of cells){
  let [normal,rate,curv]=geom(rr,b),kk=field(rr,b,op,true)[0];
  minK=mn(minK,kk[0]);minNz=mn(minNz,normal);minRate=mn(minRate,rate);maxCurv=mx(maxCurv,curv);
 }}
 const R=rat(s,100),p=div(y[0],mul(R,R)),H=div(y[1],R),v=sub(div(mul(y[2],R),y[0]),rat(2));
 stats.push([s,...[p,H,v,y[3]].map(show)]);
}
need(minK>0n&&minNz>dec(".3")[1]&&minRate>0n&&maxCurv<rat(6)[0],"finite disk shape");
const r=dec(".01"),p=div(y[0],mul(r,r)),H=div(y[1],r),v=sub(div(mul(y[2],r),y[0]),rat(2));
need(p[0]>dec(".3552")[1]&&p[1]<dec(".3553")[0]&&H[0]>dec("3.67")[1]&&H[1]<dec("3.671")[0]&&abs(v)<dec(".00014")[0]&&y[3][0]>one[1]&&y[3][1]<dec("1.002")[0],"pole entry");
return {stats,minK:show(I(minK))[0],minNz:show(I(minNz))[0],minRate:show(I(minRate))[0],maxCurv:show(I(maxCurv))[0]};`;
console.log(JSON.stringify(new Function(prior.slice(0, -marker.length) + "\n" + supplement)()));
