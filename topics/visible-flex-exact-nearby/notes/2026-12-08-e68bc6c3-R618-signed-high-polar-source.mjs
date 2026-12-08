import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync,unlinkSync} from 'node:fs';
import {join} from 'node:path';
import {readBalancedMeridianInput} from './2026-12-07-e68bc6c3-R580-balanced-meridian-input.mjs';

const source=new URL('./2026-12-07-e68bc6c3-R570-verified-polar-meridian.mjs',import.meta.url);
const bytes=readFileSync(source);
if(createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex')!=='5af9e17d9736a138823c8fd49e82182459ce97c2')
 throw Error('different complete polar model');
const wanted='for(let j=1;j<=24;j++)intervals.push(div(add(mul(A0,osc[j-1]),div(eo,wt[j])),two));';
const outAnchor='return {...wide,rawWeakWiener:';
let text=bytes.toString();
if(text.split(wanted).length!==2||text.split(outAnchor).length!==2)throw Error('different signed projection');
text=text.replace(wanted,[
 'if(N<354)throw Error("incomplete exact angular transform");',
 'const signedHigh=[];for(let j=47;j<=354;j++)signedHigh.push(div(mul(A0,osc[j-1]),two));',
 'const shared=add([0n,oerr[1]],rawPrimitiveRemainder)[1];'
].join('\n'));
text=text.replace(outAnchor,'return {signedHigh:signedHigh.map(t=>t.map(String)),shared:String(shared),...wide,rawWeakWiener:');
const U=1n<<128n;
const abs=x=>x<0n?-x:x, ceil=(a,b)=>(a+b-1n)/b;
function root(n){if(!n)return 0n;let y=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let z=(y+n/y)>>1n;if(z>=y)return y;y=z;}}
function report(row,weight) {
 let total=0n,round=0n;
 const centers=row.signedHigh.map(([a,b],index)=>{
  const l=BigInt(a),h=BigInt(b),m=(l+h)/2n,er=abs(m-l)>abs(h-m)?abs(m-l):abs(h-m);
  const n=3n*BigInt(index+47);
  total+=ceil(2n*m*m,n);round+=ceil(2n*er*er,n);
  return String(m);
 });
 // Physical cosine moments have mass 1/2. The radius below instead uses
 // the complete Wiener remainder on all nonconstant modes, charged once.
 const j=47n,rootFreq=root(3n*j*U*U);
 const gain=(BigInt(weight)**j*rootFreq)/(100n**j);
 const common=ceil(BigInt(row.shared)*U,gain);
 const norm=root(total)+1n,ar=root(round)+1n,upper=ar+common;
 return {first:47,last:354,weight,centers,centerNormQ128:String(norm),arithmeticQ128:String(ar),
         sharedQ128:String(common),errorNormQ128:String(upper),totalNormQ128:String(norm+upper)};
}
const packet=readBalancedMeridianInput(process.argv[2]);
const temp=new URL('./.r618-high-polar-'+String(process.pid)+'.mjs',import.meta.url);
writeFileSync(temp,text,{flag:'wx'});
try{
 const model=await import(temp.href),results=[];
 // Each interval calculation checks its full angular and mean input tube.
 for(const weight of [101,104]){
  const sides=model.physicalPolarMoments(packet.cutState,weight).map(row=>report(row,weight));
  results.push(sides);
 }
 const path=join(process.argv[3],'signed-reference-cap-47-354.json');
 writeFileSync(path,JSON.stringify({state:packet.stateSha256,clock:packet.timesSha256,results})+'\n');
 const sha=createHash('sha256').update(readFileSync(path)).digest('hex');
 console.log('SIGNED_POLAR_HIGH_ON_BOTH_CAPS',JSON.stringify({sha,prices:results.map(sides=>sides.map(
  ({centers,...numbers})=>numbers))}));
}finally{unlinkSync(temp);}