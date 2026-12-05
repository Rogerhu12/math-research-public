/* Certified signs for tracking the first R436 shear moment on a growing negative collar. */
import { readFileSync } from "node:fs";
import { createHash } from "node:crypto";

const primaryName = "./2026-12-06-e68bc6c3-amplitude-fourmode-riemann-certificate.mjs";
const primary = readFileSync(new URL(primaryName, import.meta.url), "utf8");
const digest = createHash("sha256").update(primary).digest("hex");
if (digest !== "29f7c335ec50a300da286536a0dc2b182ed90e146d117cedc24d90d603018add") {
  throw new Error("The certified R436 kernel changed");
}

const split = primary.indexOf("function need(c,m)");
const kernels = new Function(primary.slice(0, split) + ";return {rgen,rutil,rshape2};")();
const runTogether = process.argv.includes("--with-primary");
const rows = runTogether
  ? new Function(primary + "\nreturn rows;")()
  : new Function(kernels.rgen + "\nreturn generate();")();

// Reuse the exact full-space/time enclosures of the R436 shape certificate.
// This hook receives each angular enclosure already widened by the true PDE error.
const name = "function shortShapes(rows,N=8192,nt=32,slab=0)";
const probe = "  for(let i=0;i<N;i++){\n   let a=intervals[i],b=neg(intervals[(N-i)%N])";
if (!kernels.rshape2.includes(name) || !kernels.rshape2.includes(probe)) {
  throw new Error("Unknown R436 shape-enclosure interface");
}
const withObserver = kernels.rshape2
  .replace(name, "function shortShapes(rows,N,nt,slab,observe)")
  .replace(probe, "  observe(intervals,rt);\n" + probe);

const verification = String.raw`function checkFeedback(rows) {
  const N=8192, nt=32, wl=mul(w,add(one,mul(u,rat(55,2000))));
  const wt=rat(2,N);
  let allB, allD, allFeedback, allK0=0n, active=0;
  const hull=(x,y)=>x?I(mn(x[0],y[0]),mx(x[1],y[1])):y;
  function observe(intervals,table) {
    let moment=zero, bMoment=zero, dMoment=zero, maxK0=0n;
    const trigError=table[2]+ce(4n*Q,BigInt(N));
    for(let i=0;i<N;i++){
      const aa=intervals[i],bb=neg(intervals[(N-i)%N]);
      const gap=sub(aa,bb),sum=add(aa,bb);
      if(gap[0]<=0n) throw Error("Riemann gap");
      const cs=wid(I(table[0][i]),trigError), sn=wid(I(table[1][i]),trigError);
      const scaledShear=div(mul(kap,sum),gap);
      const squaredOverQ=div(mul(kap,sq(sum)),mul(rat(2),gap));
      const inverseQ=div(gap,mul(rat(2),kap));
      const rankOne=div(mul(kap,add(rat(4),sq(sum))),mul(rat(2),mul(wl,gap)));
      moment=add(moment,mul(scaledShear,sn));
      bMoment=add(bMoment,mul(squaredOverQ,cs));
      dMoment=add(dMoment,mul(inverseQ,cs));
      maxK0=mx(maxK0,rankOne[1]);
    }
    moment=mul(wt,moment);
    if(moment[0]>0n || moment[1]<0n) return;
    // Any exact zero on this slab must be in one of these closed time cells.
    bMoment=mul(wt,bMoment); dMoment=mul(wt,dMoment);
    const feedback=neg(div(bMoment,dMoment));
    active++; allB=hull(allB,bMoment); allD=hull(allD,dMoment);
    allFeedback=hull(allFeedback,feedback); allK0=mx(allK0,maxK0);
  }
  shortShapes(rows,N,nt,5,observe);
  const inside=(x,lo,hi)=>x[0]>lo[1]&&x[1]<hi[0];
  if(!active || !inside(allB,rat(35389,1000000),rat(53607,1000000)) ||
     !inside(allD,rat(110631,10000),rat(113336,10000)) ||
     !inside(allFeedback,rat(-479,100000),rat(-315,100000)) ||
     allK0>=rat(35254,10000)[0]) throw Error("Feedback sign or shape");
  return {possibleTimeCells:active,squaredShear:allB.map(num),inverseQ:allD.map(num),
          gaussianControl:allFeedback.map(num),zeroControlShape:num(allK0)};
}`;
const checkFeedback = new Function(kernels.rutil + withObserver + verification
                                + "\nreturn checkFeedback;")();
console.log(JSON.stringify(checkFeedback(rows[5])));
