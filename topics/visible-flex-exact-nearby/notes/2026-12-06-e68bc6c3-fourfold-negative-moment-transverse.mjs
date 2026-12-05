/* Certified full-circle derivative of the first R436 mixed-curvature moment. */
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

const verification = String.raw`
function checkMoment(rows) {
  const count = 8192;
  const timeCount = 32;
  const slab = 5;
  const velocity = add(u, mul(sq(kap), I(rat(55,2000)[0], rat(66,2000)[1])));
  const norm = rat(2,count);
  let fluxBounds, momentBounds, derivativeBounds;
  const hull = (x,y) => x ? I(mn(x[0],y[0]), mx(x[1],y[1])) : y;

  function observe(intervals, table) {
    let flux = zero, moment = zero;
    // Half an angular cell in phi has width pi/N < 4/N.
    const trigError = table[2] + ce(4n * Q, BigInt(count));
    for (let i=0; i<count; i++) {
      const a = intervals[i];
      const b = neg(intervals[(count-i)%count]);
      const gap = sub(a,b);
      if (gap[0] <= 0n) throw new Error("Degenerate Riemann gap");
      const cosine = wid(I(table[0][i]),trigError);
      const sine = wid(I(table[1][i]),trigError);
      const shapeFlux = div(mul(mul(rat(2),kap),mul(a,b)),gap);
      const scaledShear = div(mul(kap,add(a,b)),gap);
      flux = add(flux,mul(cosine,shapeFlux));
      moment = add(moment,mul(sine,scaledShear));
    }
    flux = mul(norm,flux);
    moment = mul(norm,moment);
    const derivative = sub(mul(rat(-4),flux),mul(velocity,moment));
    fluxBounds = hull(fluxBounds,flux);
    momentBounds = hull(momentBounds,moment);
    derivativeBounds = hull(derivativeBounds,derivative);
  }
  shortShapes(rows,count,timeCount,slab,observe);
  const strictlyBetween = (x,lo,hi) => x[0]>lo[1] && x[1]<hi[0];
  if (!strictlyBetween(fluxBounds,rat(-175020,100000),rat(-157861,100000)) ||
      !strictlyBetween(momentBounds,rat(-1804,100000),rat(2460,100000)) ||
      !strictlyBetween(derivativeBounds,rat(632100,100000),rat(699061,100000))) {
    throw new Error("Certified whole-slab derivative margins failed");
  }
  return {flux:fluxBounds.map(num),moment:momentBounds.map(num),
          derivative:derivativeBounds.map(num)};
}
`;
const checkMoment = new Function(kernels.rutil + withObserver + verification
                                + "\nreturn checkMoment;")();
console.log(JSON.stringify(checkMoment(rows[5])));
