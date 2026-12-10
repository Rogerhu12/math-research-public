'use strict';
// This only propagates the stated roundoff intervals on printed input values.
// It does not certify the shell discretization or the numerical integrator.
const fs=require('node:fs');
function exclusions(p) {
  // Enclose squared norms in microjoules and norms in 0.001 sqrt(J).
  const [P,half,full]=p.printed_microjoules.map(BigInt);
  const [a,b,B,c,C]=p.norm_brackets.map(BigInt);
  const ok=(x,why)=>{if(!x)throw new Error(why);};
  const margin=BigInt(p.outward_rounding_microjoules);
  ok(a*a>=P+margin&&b*b<=half-margin&&B*B>=P+half+2n*margin
     &&c*c<=full-margin&&C*C>=P+full+2n*margin,'Bad norm brackets');
  // Nonnegative absolute value Lagrange weights; scale t in hundredths.
  function bound(t,hi,byFull) {
    const x=(100n-t)*(hi?2n*t-100n:100n-2n*t);
    const y=4n*t*(100n-t);
    const z=t*(hi?2n*t-100n:100n-2n*t);
    return (byFull?c*z-B*y:b*y-C*z)-a*x;
  }
  return p.percent_intervals.map(([l,r,hi,byFull])=>{
    ok(l<r&&l>=0&&r<=100&&(hi?l>=50:r<=50),'Bad range');
    const evalAt=t=>bound(BigInt(t),hi,byFull);
    // Quadratic Bernstein coefficients on the closed interval.
    const x=evalAt(l),z=evalAt(r);
    // The third coefficient at the midpoint is obtained by evaluating
    // at twice the argument with twice the base, i.e. 4 times f(midpoint).
    const t=BigInt(l+r),s=200n;
    const X=(s-t)*(hi?2n*t-s:s-2n*t),Y=4n*t*(s-t),Z=t*(hi?2n*t-s:s-2n*t);
    const fourMid=(byFull?c*Z-B*Y:b*Y-C*Z)-a*X;
    const twice=[2n*x,fourMid-x-z,2n*z];
    const mn=twice.reduce((u,v)=>u<v?u:v);
    ok(mn>0n&&mn*mn>(P+margin)*20000n**2n,'Current bound cannot exclude');
    return {interval:[l/100,r/100],dominant:byFull?'full':'half',
      double_coefficients:twice.map(String),coefficient_denominator:'20000000',
      lower_energy_J_rounded_down_1e_6:Number(mn*mn/400000000n)/1e6};
  });
}
const parameters=JSON.parse(fs.readFileSync('parameters/H060_F51_rejected_interval_4f20805d.json','utf8'));
process.stdout.write(JSON.stringify(exclusions(parameters),null,2)+'\n');
