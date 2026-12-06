import {readFile} from 'node:fs/promises';
import {pathToFileURL} from 'node:url';
import {decodePositiveMicrophase,readPositiveMicrophase} from './2026-12-06-e68bc6c3-amplitude-R487-positive-microphase-scalar-provider.mjs';
import {readMicrophase} from './2026-12-06-e68bc6c3-amplitude-R487-microphase-scalar-provider.mjs';
import {createConstantAmplitudeSolver} from './2026-12-06-e68bc6c3-amplitude-constant-amplitude-physical-branch-solver.mjs';
/** Choose the actual two-control physical branch at the A1693 predictor.
 * The interpolation initializes the solve; the included observation is for its nonlinear output. */
export async function solveA1693PhysicalBranch(maxIterations=2){
 const pre='2026-12-06-e68bc6c3-amplitude-',rd=async n=>JSON.parse(await readFile(new URL('./'+pre+n,import.meta.url),'utf8'));
 const [P,M,base]=await Promise.all([readPositiveMicrophase(),readMicrophase(),Promise.all(Array.from({length:6},(_,j)=>rd('R487-threefold-46-part'+(j+1)+'.json')))]);
 const bytes=[],word=n=>{while(n>=128){bytes.push(n%128+128);n=Math.floor(n/128);}bytes.push(n);};for(let j=0;j<base[0].totalCols;j++){word(0);word(base[0].rows);}
 const {c,z}=decodePositiveMicrophase(base,[{start:0,count:base[0].totalCols,rows:base[0].rows,scale:1,eta:0,lambda:0,eps:P.z.eps,payload:Buffer.from(bytes).toString('base64')}]);
 const x=.64527,neg=x*(x-.82)/1.82,pos=x*(x+1)/(.82*1.82),eta=neg*M.z.eta+pos*P.z.eta,Z=z.Z.map((row,i)=>row.map((v,j)=>v+neg*(M.z.Z[i][j]-v)+pos*(P.z.Z[i][j]-v))),lambda=x*1e-6,solver=createConstantAmplitudeSolver(P.data,lambda);
 const input=solver.etaObs(c,Z,z.eps,eta),fit=solver.refitEta(c,{...z,Z},eta,maxIterations);return {data:P.data,c,z:fit,lambda,input};}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){const q=await solveA1693PhysicalBranch();console.log(JSON.stringify({lambda:q.lambda,eta:q.z.eta,eps:q.z.eps,input:q.input,projection:q.z.r,history:q.z.H},null,2));}
