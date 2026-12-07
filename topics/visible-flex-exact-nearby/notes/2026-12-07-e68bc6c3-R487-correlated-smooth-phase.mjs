/** Export the fields of the physical R522 trial for a local real Taylor quadrature. */
import {readFileSync,mkdirSync,openSync,writeSync,closeSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {join} from 'node:path';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {signedPhysicalDensity} from './2026-12-07-e68bc6c3-R487-signed-material-density.mjs';
import {prepareShapeColumns,materialAngularBasis} from './2026-12-07-e68bc6c3-R487-phase-density-metric-shapes.mjs';
import {selectedResponseFields} from './2026-12-07-e68bc6c3-R487-selected-phase-response-fields.mjs';
const {ONE,cd}=pairedFieldPrimitives();
const [file,sha,dir,label]=process.argv.slice(2);
const P=readVerifiedPhysicalCache(file,sha),runtime=P.makeRuntime(),shape=prepareShapeColumns(runtime,P.metricData);
const H=JSON.parse(readFileSync(label,'utf8')).phase.physicalOutputLabel;
const response=selectedResponseFields(dir),target=join(dir,'correlated-phase.bin');
const output=openSync(target,'w'),scale=2**128,number=x=>Number(x)/scale;
function write(values){const b=Buffer.allocUnsafe(values.length*8);for(let i=0;i<values.length;i++)b.writeDoubleLE(values[i],8*i);if(writeSync(output,b)!==b.length)throw Error("short phase-field write");}
function packet(p){
 const degree=p.re.length-1,k=p.K,row=[degree,k,number(p.error+cd(p.norm,1n<<50n))+1e-285];
 for(let t=0;t<=degree;t++){
  row.push(number(p.re[t][k]));
  for(let j=1;j<=k;j++)row.push(number(p.re[t][k+j]+p.re[t][k-j]),number(p.im[t][k-j]-p.im[t][k+j]));
 }
 write(row);
}
function bmodel(T,q){const m=(q[0]+q[1])>>1n;return T.model([[m]],[[0n]],q[1]-m);}
let basis=null,cells=0;
const trialIds=[3,7].map(m=>createHash('sha256').update(readFileSync(join(dir,'phase-response-m'+m+'-lambda.bin'))).digest('hex'));
const expected=['661ac712a9cba9ab20891c7c0bebb89aee345c4946c4aa409ebb93aeb2bf30cc','d6e16470e0ae2458654392ad97acde042a9648d6efb0abc60e5d1b4680fcdddc'];
const originalTrial=trialIds.every((v,j)=>v===expected[j]);
console.log('R522_TRIAL_IDENTITIES '+JSON.stringify({trialIds,originalTrial}));
const info=signedPhysicalDensity(runtime,P.metricData,H,join(dir,'correlated-density'),{onCell(o){
 const {T,op,ph,J,q,parent,r,lo,hi}=o;
 if(!basis)basis=materialAngularBasis(T,runtime.state.warp,7);
 const controls=shape.shapes(T,parent,q.clock),vectors=response(T,o,basis);
 // y is the Moebius angle. dx/dy is basis.jac and d/dtheta is J d/dy.
 const fields=[op.W,op.C,op.M,ph.invW2,ph.u,ph.v,ph.vt,T.multiply(J,T.derivative(ph.v)),o.speed,ph.clockDerivative,bmodel(T,shape.timeOverRoot(T,o)),r,basis.jac];
 for(const c of controls)fields.push(c.g,c.du,c.dk);
 for(const a of vectors)fields.push(a.z,a.p,a.a,bmodel(T,a.eta));
 write([number(hi-lo),fields.length]);for(const f of fields)packet(f);
 cells++;
},onProgress:q=>{if(q.parents)console.log('PHASE_FIELDS '+q.parents+'/'+q.total);}});
closeSync(output);
if(cells!==4704||!info.complete||info.trueDensityError>.005131||info.maxTrialL1>1.226980)throw Error('existing physical cover or density enclosure changed');
writeFileSync(join(dir,'correlated-phase-index.json'),JSON.stringify({cells,raw:sha,state:P.stateSha256,clock:P.timesSha256,trialIds,originalTrial,coverage:info.gapFee,densityError:info.trueDensityError}));
