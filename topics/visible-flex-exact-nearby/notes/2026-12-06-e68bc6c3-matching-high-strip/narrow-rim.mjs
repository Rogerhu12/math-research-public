import fs from "node:fs";
import path from "node:path";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
import {readTrial,makeLibrary} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
const {S,interval:I,rational:R,add,sub,mul,div,minimum,maximum,rootMetric}=fixed,L=makeLibrary(),work=process.argv[2];
const p=['m','zero','p'].map(k=>readTrial(path.join(work,k+'-0.json.gz'))[0].P.map(L.fi)),a=rootMetric(sub(R(2,3),R('993993685275221','10000000000000000000')))[0];
const b=[p[0][2],sub(mul(2,p[1][2]),div(add(p[0][2],p[2][2]),2)),p[2][2]],lo=b.reduce((m,v)=>minimum(m,v[0]),10n*S),hi=b.reduce((m,v)=>maximum(m,v[1]),-10n*S),direct=div([lo,hi],mul(2,a)),width=div(mul(2,I('.0000746')),mul(I('3.14159265'),a)),tail=I('.00001059279673'),neg=I('.0030799358833203273'),final=sub(add(add(direct,width),tail),neg);
console.log(JSON.stringify({a:a.map(String),firstCoefficients:p.map(z=>z[1].map(String)),fourthCoefficients:p.map(z=>z[2].map(String)),bernstein:b.map(z=>z.map(String)),selectedRimMoment:direct.map(String),width:width.map(String),QTransfer:tail.map(String),negativeLower:neg.map(String),upperConditional:String(final[1]),scale:String(S)}));
if(!(final[1]<0n))throw Error("conditional budget does not close");
