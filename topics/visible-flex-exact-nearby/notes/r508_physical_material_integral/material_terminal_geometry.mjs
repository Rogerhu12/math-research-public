import fs from 'node:fs';
import {createFrozenMetric} from '../2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric.mjs';
import {logBump} from '../2026-12-06-e68bc6c3-R487-physical-log-bump-time-jets.mjs';
import {makeScalarKWTimeJets} from '../2026-12-06-e68bc6c3-scalar-frozen-kw-time-jets.mjs';
const json = path => JSON.parse(fs.readFileSync(path, 'utf8'));
const meta = json(process.argv[2]);
const input = json(new URL('../2026-12-06-e68bc6c3-R487-scalar-harmonic-coordinate-checkpoint.json',import.meta.url));
const metric = createFrozenMetric(json(new URL('../2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url)),{eta:meta.eta,lambda:meta.lambdaMetric,logBump});
const hbuf = Buffer.from(input.HBinary64LE,'base64');
input.H = Array.from({length:input.HRows}, (_,i)=>Array.from({length:input.HCols},(_,j)=>hbuf.readDoubleLE(8*(i*input.HCols+j))));
const kw = makeScalarKWTimeJets(input,input.normalization);
const {A,reference,center}=input.normalization;
const data=json(process.argv[3]).map(t=>{
 const {u,k,w,dEta}=metric.at(t), h=Array.from(kw.coefficients(t).v);
 h[0]-=center;
 return [u,k,w,dEta[1],dEta[0],-.5*A/reference*kw.cutoff(t).chi,...h];
});
fs.writeFileSync(process.argv[4],JSON.stringify(data));