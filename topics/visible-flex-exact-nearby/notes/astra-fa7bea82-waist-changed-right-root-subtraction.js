// Directed scalar reception on the R281 high chart from R266 natural columns.
// All nonnegative bounds are outward-rounded on a single integer lattice.
"use strict";

const denominator = 10n ** 30n;
function decimal(value) {
    const [whole, part = ""] = value.split(".");
    if (part.length > 30) throw new Error("decimal precision");
    return BigInt(whole || "0") * denominator + BigInt(part.padEnd(30, "0"));
}
function ceilRatio(a, b) {
    if (a < 0n || b <= 0n) throw new Error("nonpositive bound");
    return (a+b-1n)/b;
}
function mul(a, b) { return ceilRatio(a*b, denominator); }
function div(a, b) { return ceilRatio(a*denominator, b); }
function ceilRoot(x, power) {
    let lo = 0n, hi = 1n;
    while (hi**power < x) hi *= 2n;
    while (hi-lo > 1n) {
        const mid = (hi+lo)/2n;
        if (mid**power >= x) hi = mid; else lo = mid;
    }
    return x===0n ? 0n : hi;
}
function root(a, n) { return ceilRoot(a * denominator**(n-1n), n); }
function display(z) {
    const units = ceilRatio(z, 10n**18n);
    return (units/10n**12n).toString()+"."+(units%10n**12n).toString().padStart(12,"0");
}
const natural = {
    high: [".065975644",".111548075",".005533813",".001326589"],
    raw: [".370204488",".223916164",".012658886",".002791032"],
    eachMean: [".033233803",".010985324",".000202342",".000057375"],
};
const oldNaturalOdd = decimal(".006118223"), oldNaturalEven = decimal(".000404351");
const r1 = decimal("1.419623"), r2 = decimal(".000625460");
const frontPrimitive = decimal(".078700858");
const amplitude = mul(decimal("10.611"), decimal("1.00819"));
const tailInput = mul(amplitude, root(mul(mul(r1,r1),r2),3n));
const oddRootFactor = div(root(decimal("5"),2n),mul(decimal(".571"),decimal("9.446614")));
const evenRootFactor = div(denominator,mul(decimal(".571"),decimal("7.83")));
const completeTailRoot = mul(oddRootFactor,oldNaturalOdd)+mul(evenRootFactor,oldNaturalEven);
const tailSupplier = {
    high: oldNaturalOdd+oldNaturalEven,
    raw: div(mul(decimal("7.83"),completeTailRoot),decimal(".73524916")),
    eachMean: mul(decimal("8.120197"),completeTailRoot),
};
const result={};
for (const name of Object.keys(natural)) {
    let sum=0n;
    for (let i=0;i<4;i++) {
        const n=BigInt(4*(97+i));
        // n/(1+n^2)^(2/3) is enclosed using its exact cube.
        const factor=root(ceilRatio(n**3n * denominator, (1n+n*n)**2n),3n);
        const q=mul(decimal(natural[name][i]),factor);
        sum+=mul(q,q);
    }
    const front=mul(mul(amplitude,frontPrimitive),root(sum,2n));
    const tail=mul(tailInput,tailSupplier[name]);
    result[name]={front:display(front),tail:display(tail),whole:display(front+tail)};
    if(name==="raw")result.normalizedLow=display(mul(decimal(".876"),front+tail));
}
result.tailInput=display(tailInput);
console.log(JSON.stringify(result));
