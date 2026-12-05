import fs from "node:fs";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
import {makeLibrary} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
import {library} from "./metric-library.mjs";
function shift(G,libs,L,rows,fixed){const {S,interval:I,rational:R,add,sub,mul,div,square,radical,absMax}=fixed;
const W=L.buildTrig(8),slope=I(".0019722"),target=I(".001998");
const z=.6284977435660741,h=1/32,ys=G.knots.map(s=>L.add(L.fi(z),L.mul(L.interval(".005"),L.interval(String(s)))));
const cp=libs.map((lib,j)=>lib.metricLocal(rows[j],ys[j],ys[j]));
const A=cp.map(g=>L.poly(0,g.a.r,0)),sl=L.pack([[slope]],0),a0=A[0],P=A.map((p,j)=>L.minus(L.minus(p,a0),L.scaled(sl,G.knots[j])));
function bounds(p){const basis=[p[0],L.minus(L.scaled(p[1],2),L.scaled(L.sum(p[0],p[2]),.5)),p[2]];
return [Math.min(...basis.map(q=>L.boundPoly(q,1,W))),-Math.min(...basis.map(q=>L.boundPoly(q,-1,W)))];}
const start=Math.max(0,Math.floor((z-.000626)*G.grid)-1),end=Math.min(G.errors.length,Math.ceil((z+.000626)*G.grid)+2),spatial=Math.max(...G.errors.slice(start,end).map(q=>q[0]));
const da=1.25*Math.max(...cp.map(g=>g.a.err))+.385*h**3*spatial+1e-12,da0=da+cp[0].a.err+1e-12;
const all=bounds(A),err=bounds(P),av=[L.fi(all[0]-da)[0],L.fi(all[1]+da)[1]],rv=[L.fi(err[0]-da0)[0],L.fi(err[1]+da0)[1]],v=div(I(1),radical(sub(1,mul(I(".025"),square(av))),2n));
const delta=add(mul(v,rv),mul(sub(mul(slope,v),target),[0n,I(".0625")[1]]));
return {y:z,radialRange:av.map(String),circumferenceLinearResidual:rv.map(String),slope:v.map(String),poleShiftLinearResidual:delta.map(String),scale:String(S),maxThird:spatial};}
const G=JSON.parse(fs.readFileSync(process.argv[2],"utf8")), libs=G.knots.map(s=>library(s,30000));
if(G.coordinate!=="translated"||String(G.knots)!=="0,0.03125,0.0625")throw Error("wrong translated geometry");
const rows=G.tables.map(z=>z.map(t=>t.map(w=>w.map(BigInt))));
console.log(JSON.stringify(shift(G,libs,makeLibrary(),rows,fixed)));

