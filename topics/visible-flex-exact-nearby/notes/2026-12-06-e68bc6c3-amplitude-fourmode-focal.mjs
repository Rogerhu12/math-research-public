/* New observation of the absolute principal curvature on the R433 trajectory. */
import {readFileSync} from "node:fs";
const name=(s)=>readFileSync(new URL("./2026-12-06-e68bc6c3-amplitude-"+s+".mjs",import.meta.url),"utf8");
const base=name("exact-annulus"),arith=base.slice(0,base.indexOf("function field("))+base.slice(base.indexOf("const decimalPi="),base.indexOf("function yaw("));
const selected=(s)=>s.split("String.raw`")[1].split("`;")[0];
const rad=selected(name("fourmode-polar")).replace("I(abs(mix))),sq(nz))","I(abs(mix))),nz)").replace('peak<dec("6.67")','peak<dec("3.25")');
const flat=selected(name("fourmode-shoulder")).replace("div(D,mul(sq(nz),sq(cb)))","div(D,mul(nz,sq(cb)))").replace('maxSec<dec("5.87")','maxSec<dec("3.25")');
new Function(arith+flat)();
new Function(arith.replace("(S>>154n)","(abs(mid)<S/100n?4n:(S>>154n))")+rad)();
