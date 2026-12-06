import {readFileSync,writeFileSync} from 'node:fs';
import {physicalOpticalGrid,orthogonalOpticalHead,effectiveTrial,squareInverse} from './2026-12-06-e68bc6c3-R487-low-schur-optical-sector.mjs';
import {certifyEffectiveHead} from './2026-12-06-e68bc6c3-R487-low-schur-effective-audit.mjs';
import {createHash} from 'node:crypto';
import {mobiusCosineMatrix} from './2026-12-06-e68bc6c3-mobius-scalar-boundary-wrapper.mjs';
import {scalarPolarPort} from './2026-12-06-e68bc6c3-amplitude-full-threefold-scalar-polar-boundary.mjs';
import {angularPhysics,physicalCuts} from './2026-12-06-e68bc6c3-R487-low-schur-field.mjs';
import {runLow,certifyDyadicSchur} from './2026-12-06-e68bc6c3-R487-low-schur-frames.mjs';
import {readScalarProblem} from './2026-12-06-e68bc6c3-R487-low-schur-input.mjs';
const problem=readScalarProblem(),z=problem.z,hd={time:problem.times};
const M=Number(process.argv[2]||24),sub=Number(process.argv[3]||3),substep=Number(process.argv[4]||.4),angles=Number(process.argv[5]||145),capDegree=Number(process.argv[6]||M);
if(!(M>=1&&M<=64&&sub>0&&substep>0&&angles>=2*M+1&&capDegree>=M&&capDegree<=64))throw Error('invalid finite observation request');
const sample=angularPhysics(problem,angles,M), capAngles=Math.max(161,angles), capSample=angularPhysics(problem,capAngles,M), C=mobiusCosineMatrix(46,capDegree,.43),caps=[0,847].map((r,side)=>{
 const v=C.map(row=>row.reduce((s,x,j)=>s+x*z[r][j],0)),m=problem.metric.at(hd.time[r]);
 const out=scalarPolarPort(v,{w:m.w,north:!!side,pad:6,volterraSteps:144,jacobian:true});
 return {J:out.J,v,p:out.p,d0:out.d0,mass:m.dEta[0],field:capSample(side?846:0,side?1:0),capDefect:out.normalizedDefect};
});
const cuts=physicalCuts(problem),R=runLow({time:hd.time,material:sample,caps,mobius:mobiusCosineMatrix(M,1,-.43),M,sub,substep,cuts});
const exact=certifyDyadicSchur(R.H,R.inv),bytes=Buffer.alloc(16*R.rows*R.rows);let offset=0;
for(const A of [R.H,R.inv])for(const row of A)for(const val of row){bytes.writeDoubleLE(val,offset);offset+=8;}
const matrixSHA256=createHash('sha256').update(bytes).digest('hex');
if(process.argv[7]==='optical'){
 const fit=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-R487-46-scalar-one-odd-label.json',import.meta.url)));
 const grid=physicalOpticalGrid(problem,fit.base.phase.coefficients),inv=M===24?R.inv:squareInverse(R.H),headModes=(process.argv[8]||'3,6,7').split(',').map(Number);
 for(const k of headModes){const U=orthogonalOpticalHead(M,k,grid),E=effectiveTrial(R.H,inv,U),price=certifyEffectiveHead(R.H,inv,U,E,squareInverse(E));console.log(JSON.stringify({M,k,price}));}
}else if(process.argv[7])writeFileSync(process.argv[7],JSON.stringify({M,rows:R.rows,order:'both Float64LE row major, H then approximate inverse',payload:bytes.toString('base64')}));
delete R.H;delete R.inv;
console.log(JSON.stringify({schema:'R487-low-schur-physical-cayley-yoshida4-v1',input:'4bb2a665f35cbd85fa9c6f5b2cca2822c9fb29b1',M,sub,substep,angles,capAngles,capDegree,panelPieces:cuts.reduce((s,c)=>s+c.length-1,0),capCenters:caps.map(c=>c.d0),capDefects:caps.map(c=>c.capDefect),matrixSHA256,observation:R,dyadicMatrixCertificate:exact,status:'finite angular projection and numerical transfer; true polar continuum energy charged separately; frozen KW and fixed-turn Jacobi model'},null,2));
