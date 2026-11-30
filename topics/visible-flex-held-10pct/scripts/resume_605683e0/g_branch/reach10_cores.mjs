import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';

const script=path.dirname(fileURLToPath(import.meta.url));
const donor=fs.readFileSync(path.resolve(script,'../../geometry_f9f458c8_compact_gap_cores.mjs'));
if(createHash('sha256').update(donor).digest('hex')!=='25cc8de833b11b4f1d69c2d5c0b7431cb27065d5d131bcefc641ff79dfd1de5b')throw Error('Changed exact Bernstein routines');
const text=donor.toString(),start=text.indexOf('const positiveDepth'),end=text.indexOf('const output=');
if(start<0||end<start)throw Error('Missing original integer certificate');
// Only the reported support lower bound is changed; every polynomial is still tested exactly.
const block=text.slice(start,end).replace('[-82n*d]','[-80n*d]').replace('support_lower_0_82','support_lower_0_80');
const {certificate,certifyPositive,sum,scale}=Function('const denominator=1000000000000n;'+block+';return {certificate,certifyPositive,sum,scale}')();
const candidates=[
  {
    "g": "142200000000",
    "rho_floor_1e4": 3200,
    "rho_ceiling_1e4": 65010,
    "numerators": [
      "123900000000",
      "-27681985471",
      "14490871955",
      "-4907650840",
      "2935272609",
      "-2174245649",
      "662859503",
      "-462802035",
      "348993786",
      "14243039",
      "0",
      "0",
      "-78322427",
      "46443333",
      "-28587368",
      "38515608",
      "-20926087",
      "9681823",
      "-9635233",
      "4005845",
      "-485118",
      "855097",
      "-41620",
      "-334464"
    ],
    "name": "shorter-column",
    "diameter_hundredths": 284
  },
  {
    "g": "145000000000",
    "rho_floor_1e4": 3170,
    "rho_ceiling_1e4": 90900,
    "numerators": [
      "123900000000",
      "-29650617120",
      "15130842093",
      "-5377635982",
      "3939595554",
      "-2621146971",
      "1088468062",
      "-1042289669",
      "610988196",
      "-252469418",
      "282939937",
      "-115988392",
      "44369924",
      "-58138041",
      "4592368",
      "0",
      "3764126",
      "6709199",
      "-3132581",
      "2023333",
      "-2009035",
      "765996",
      "-418644",
      "0"
    ],
    "name": "intermediate",
    "diameter_hundredths": 290
  },
  {
    "g": "150000000000",
    "rho_floor_1e4": 3100,
    "rho_ceiling_1e4": 168600,
    "numerators": [
      "123900000000",
      "-31438244101",
      "16232264816",
      "-6103789584",
      "5118433184",
      "-3389916212",
      "1768022455",
      "-1891498347",
      "1144821626",
      "-782683614",
      "845939869",
      "-452119520",
      "410706217",
      "-387990058",
      "194851409",
      "-224498074",
      "168962439",
      "-91238797",
      "117257799",
      "-66372683",
      "45717267",
      "-54509979",
      "22487131",
      "-22838684",
      "20659628",
      "-6261531",
      "10017920",
      "-5219499",
      "1289753",
      "-3039998",
      "0",
      "0",
      "0",
      "794686",
      "-328988",
      "694965",
      "-413868",
      "359552",
      "-445357",
      "95115",
      "-237184",
      "121150",
      "0",
      "91421",
      "8267",
      "-4216",
      "-14383",
      "-12661"
    ],
    "name": "diameter-three",
    "diameter_hundredths": 300
  }
];
function cylinderWidth(coeff,den){
 let width=[2n*den],last=[1n],poly=[0n,1n];
 for(let j=1;j<=coeff.length;j++){
  if(j%2===0)width=sum(width,scale(poly,2n*BigInt(coeff[j-1])));
  [last,poly]=[poly,sum([0n,...scale(poly,2n)],scale(last,-1n))];
 }
 if(width[1]!==0n)throw Error('Non-even width');
 const sign=certifyPositive(width.slice(2).map(v=>-v));
 return {max_width_normal_cos3phi:0,exact_equatorial_diameter_numerator:String(width[0]),
   denominator:String(den),quotient_width0_minus_width_over_cos3phi_squared:sign};
}
const outputs=candidates.map(input=>{
 const result=certificate(input),den=1000000000000n;
 const D=BigInt(input.diameter_hundredths),g=BigInt(input.g),floor=BigInt(input.rho_floor_1e4);
 if(!(20n*g*100n>=D*den && 10n*floor*100n>D*10000n))throw Error('Core radius or gap does not reach the stated scale');
 const full48=[...input.numerators,...Array(48-input.numerators.length).fill('0')];
 return {...result,actual_diameter:cylinderWidth(input.numerators,den),full_48_normal_support_numerators:full48,diameter_comparison_hundredths:input.diameter_hundredths,
   exact_max_column_principal_curvature_upper:'10000/'+floor,
   exact_lower_column_rolling_radius_over_D: String(floor*100n)+'/'+String(10000n*D),
   exact_support_gap_over_D:String(2n*g*100n)+'/'+String(den*D)};
});
console.log(JSON.stringify({scope:'Complete rational plane cores and their infinite straight cylinders under the 0.1D reach standard',outputs},null,2));
