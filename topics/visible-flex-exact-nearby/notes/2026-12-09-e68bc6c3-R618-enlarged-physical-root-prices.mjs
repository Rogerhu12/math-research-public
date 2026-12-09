/* The four true root and shoulder boxes at the stated seven-component radius. */
import {createHash} from 'node:crypto';
import {readFileSync} from 'node:fs';
import {runInNewContext} from 'node:vm';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

const prefix='2026-12-08-e68bc6c3-R603-';
const pins={
 '2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs':'7f6bc48900087f2fd2fe174210849a15fe3d9ab9',
 [prefix+'aligned-scalar-root-prices.mjs']:'9f1d3793d5eb1d443408a3c80dab2aef8fb7bdeb',
 [prefix+'complex-root-joint-velocity.mjs']:'ea56ecb54d20999dbff86ae7943a68675d3081ac',
 [prefix+'moving-root-metric-jets-receipt.json']:'1b778da80d3646a1760d19a44fb8441da44198bb',
 [prefix+'two-sided-base-jets-receipt.json']:'ff5d8b4b6f7ce820c9cbe075c5f9d8e601a64182',
 [prefix+'root-alignment-shoulders-receipt.json']:'6ed9cf56e9d2639f86874873c14ffa366a0cd95d'
};
const files={};
for(const [p,sha] of Object.entries(pins)){
 const b=readFileSync(new URL(p,import.meta.url));
 const actual=createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');
 if(actual!==sha)throw Error(p);
 files[p]=b.toString('utf8');
}
function extract(name,begin,end){
 const s=files[prefix+name],lo=s.indexOf(begin),hi=s.indexOf(end,lo);
 if(lo<0||hi<=lo)throw Error(name);
 return s.slice(lo,hi);
}
const core=extract('aligned-scalar-root-prices.mjs','function alignedScalarRootPrices','if(process.argv');
const radius="const e=I('2e-6')";
if(core.split(radius).length!==2)throw Error('original state radius');
const read=p=>JSON.parse(files[prefix+p+'-receipt.json']);
const rootCore=core.replace(radius,"const e=I('.00035')")
 .replace("referenceScalarEightJetRadius:'2e-6'","referenceScalarSevenJetRadius:'.00035'");
const compute=runInNewContext('('+rootCore+')');
const wrapper=extract('complex-root-joint-velocity.mjs','function complexRootPrices','const read=p');
const transform=runInNewContext('('+wrapper+')');
const {rows}=transform(A,compute,read('moving-root-metric-jets'),read('two-sided-base-jets'),read('root-alignment-shoulders').rows);
function accumulatedRootBudgets(A,rows) {
 const {I,U,Z,add,mul,toFloat}=A;
 const terms=['betaScalar','betaEta','betaScalarScalar','betaScalarEta','betaEtaEta'];
 const lens=['.00008','.00008','.00006','.00006'];
 const newRoot=terms.map(key=>rows.reduce((s,row,i)=>add(s,mul(mul(I(22),I(lens[i])),row.q160[key].map(BigInt))),Z));
 // The corrected previous complete envelope includes the old root terms.
 const covered=['141.044364','9960.969280','1054.817190','50802.138594','647733675.460'];
 return Object.fromEntries(terms.map((key,i)=>[key,toFloat(add(I(covered[i]),newRoot[i]))]));
}
const totals=accumulatedRootBudgets(A,rows);
for(const row of rows){
 const a=row.side===0;
 if(row.decimal.WLower[0]<(a ? .59866 : 1.06430)||row.decimal.minusCLower[0]<(a ? .51498 : .45860))throw Error('root denominator');
}
console.log(JSON.stringify({pins,radius:'.00035',rows,totals}));
