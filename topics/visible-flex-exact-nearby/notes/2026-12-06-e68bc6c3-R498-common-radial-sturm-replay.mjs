import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {makePositiveReferenceMesh,pricePositiveReference,referenceChebyshevOctave} from './2026-12-06-e68bc6c3-R498-common-radial-sturm-certificate.mjs';

const data=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url),'utf8'));
const fixedPoint=1n<<128n;
const points=[],octaves=[];
for(const side of [0,1]){
  const mesh=makePositiveReferenceMesh(data,side,16384);
  const prices=[];
  for(const nu of [1024,2048,3360,4096,8192,32768]){
    const s=BigInt(nu)**2n*fixedPoint;
    prices.push({nu,...pricePositiveReference(mesh,[s,s],true)});
  }
  points.push({side,prices});
  const interpolationMesh=makePositiveReferenceMesh(data,side,8192);
  for(let power=20;power<=25;power++) octaves.push(referenceChebyshevOctave(interpolationMesh,power));
}
function summarize(points,octaves,sha){const exact={point:points.map(x=>x.prices.map(p=>[p.nu,p.dirichletQ128,p.freeToFixedQ128])),octaves:octaves.map(x=>[x.side,x.power,x.nodesQ128,x.fitErrorQ128])};return {metricEta:4.061398403453756e-6,metricLambda:6.581255954053919e-7,positiveLength:"1/16",pointMeshCells:16384,interpolationMeshCells:8192,frequencies:points[0].prices.map(x=>x.nu),freeToFixed:points.map(x=>x.prices.map(p=>p.displayFreeToFixed)),octaveErrors:octaves.map(x=>[x.side,x.power,x.floatError,x.relativeUpper]),q128ExactFieldsSha256:sha(JSON.stringify(exact))};}
const result=summarize(points,octaves,s=>createHash('sha256').update(s).digest('hex'));
const receipt=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-R498-common-radial-sturm-receipt.json',import.meta.url),'utf8'));
if(result.q128ExactFieldsSha256!==receipt.q128ExactFieldsSha256) throw Error('exact Sturm result differs from recorded receipt');
process.stdout.write(JSON.stringify(result,null,2)+'\n');
