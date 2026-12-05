/* Reduced sine-eight balance at the true R440 zero. Run from the topic notes. */
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
const path=new URL("./2026-12-06-e68bc6c3-amplitude-fourmode-riemann-certificate.mjs",import.meta.url);
const primary=readFileSync(path,"utf8");
if(createHash("sha256").update(primary).digest("hex")!=="29f7c335ec50a300da286536a0dc2b182ed90e146d117cedc24d90d603018add"){
 throw Error("R436 kernel digest");
}
const cut=primary.indexOf("function need(c,m)");
const {rgen,rutil,rshape2}=new Function(primary.slice(0,cut)+";return {rgen,rutil,rshape2};")();
const begin=rshape2.indexOf("  for(let i=0;i<N;i++){\n   let a=intervals");
const end=rshape2.indexOf("\n }\n return",begin);
if(begin<0||end<begin)throw Error("R436 spacetime-box interface");
const boxes=(rshape2.slice(0,begin)+"  observe(intervals,rt);"+rshape2.slice(end))
 .replace("function shortShapes(rows,N=8192,nt=32,slab=0)","function shortShapes(rows,N,nt,slab,observe)");
const second=String.raw`function observeSecond(rows) {
 const N=8192, nt=32, wt=rat(2,N);
 const enclose=(x,y)=>x?I(mn(x[0],y[0]),mx(x[1],y[1])):y;
 let B8,T8,ratio8,reduced,initialP8,count=0;
 function observe(intervals,table) {
  let p4=zero,p8=zero,b4=zero,b8=zero,t4=zero,t8=zero;
  const tr=table[2]+ce(4n*Q,BigInt(N));
  for(let i=0;i<N;i++){
   const left=intervals[i],right=neg(intervals[(N-i)%N]),sum=add(left,right),gap=sub(left,right);
   if(gap[0]<=0n)throw Error("Riemann gap");
   const qinv=div(gap,mul(rat(2),kap));
   const obs=div(mul(kap,sq(sum)),mul(rat(2),gap)),pc=div(mul(kap,sum),gap);
   const cs=wid(I(table[0][i]),tr),sn=wid(I(table[1][i]),tr),idx=(2*i)%N;
   const cs8=wid(I(table[0][idx]),2n*tr),sn8=wid(I(table[1][idx]),2n*tr);
   p4=add(p4,mul(pc,sn));p8=add(p8,mul(pc,sn8));
   b4=add(b4,mul(obs,cs));b8=add(b8,mul(obs,cs8));
   t4=add(t4,mul(qinv,cs));t8=add(t8,mul(qinv,cs8));
  }
  p4=mul(wt,p4);
  if(p4[0]>0n||p4[1]<0n)return;
  b4=mul(wt,b4);b8=mul(wt,b8);t4=mul(wt,t4);t8=mul(wt,t8);p8=mul(wt,p8);
  const ratio=div(t8,t4),h=sub(b8,mul(ratio,b4));
  B8=enclose(B8,b8);T8=enclose(T8,t8);ratio8=enclose(ratio8,ratio);
  reduced=enclose(reduced,h);initialP8=enclose(initialP8,p8);count++;
 }
 shortShapes(rows,N,nt,5,observe);
 const inside=(x,a,b)=>x[0]>a[1]&&x[1]<b[0];
 if(count!==3||!inside(B8,rat(1077,100000),rat(2015,100000))||
    !inside(T8,rat(14961,10000),rat(16876,10000))||
    !inside(ratio8,rat(1335,10000),rat(1508,10000))||
    !inside(reduced,rat(269,100000),rat(1542,100000))||initialP8[0]<=rat(22128,100000)[1]){
  throw Error("second feedback moment sign or coverage");
 }
 return {timeBoxes:count,p8:initialP8.map(num),b8:B8.map(num),t8:T8.map(num),
         quotient:ratio8.map(num),reduced:reduced.map(num)};
}`;
const generate=new Function(rgen+"return generate;")();
const verify=new Function(rutil+boxes+second+"return observeSecond;")();
console.log(JSON.stringify(verify(generate()[5])));
