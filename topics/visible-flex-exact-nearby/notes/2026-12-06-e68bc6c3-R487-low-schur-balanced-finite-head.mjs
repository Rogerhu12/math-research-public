import {angularPhysics,physicalCuts} from './2026-12-06-e68bc6c3-R487-low-schur-field.mjs';
import {runLow,certifyDyadicSchur} from './2026-12-06-e68bc6c3-R487-low-schur-frames.mjs';
import {scalarPolarPort} from './2026-12-06-e68bc6c3-amplitude-full-threefold-scalar-polar-boundary.mjs';
import {mobiusCosineMatrix} from './2026-12-06-e68bc6c3-mobius-scalar-boundary-wrapper.mjs';
import {physicalOpticalGrid,orthogonalOpticalHead,effectiveTrial,squareInverse} from './2026-12-06-e68bc6c3-R487-low-schur-optical-sector.mjs';
import {certifyEffectiveHead} from './2026-12-06-e68bc6c3-R487-low-schur-effective-audit.mjs';
import {createHash} from 'node:crypto';

export function observeBalancedFiniteHead(runtime,trial,harmonicTimes,Hout,options={}){
 const {state,times}=runtime,N=times.length-1,M=options.physicalModes??24,sub=options.subdivisions??3,substep=options.maxHamiltonStep??.4,angles=options.angles??Math.max(161,4*M+33),capModes=options.capModes??M;
 const near=options.cutTime??5.44979216741113,mid=times.reduce((a,x,i)=>Math.abs(x-near)<Math.abs(times[a]-near)?i:a,0),anchor=state.anchor;
 if(!(M>0&&M<=capModes&&Array.isArray(harmonicTimes)&&anchor>0&&anchor<mid&&mid<N&&Array.isArray(Hout)&&trial.panels===N))throw Error('current state, exact balanced field, frozen H clock and physical anchor required');
 const metric=runtime.K.mesh(state.gamma,state.cfg).metric,P={state,times,metric,kw:runtime.kw,trial,mid,harmonicTimes,extraPhysicalCuts:options.extraPhysicalCuts||[]};
 if(!(metric.at(times[mid]).k<0))throw Error('seam outside negative band');
 const sample=angularPhysics(P,angles,M),capSample=angularPhysics(P,Math.max(161,angles),M),C=mobiusCosineMatrix(state.degree,capModes,state.warp);
 const caps=[0,N].map((node,side)=>{
  const cf=trial.coefficients(side?N-1:0,side?1:0),v=C.map(row=>row.reduce((s,x,j)=>s+x*cf[j][0],0)),m=metric.at(times[node]),out=scalarPolarPort(v,{w:m.w,north:!!side,pad:6,volterraSteps:144,jacobian:true});
  return {J:out.J,v,p:out.p,d0:out.d0,mass:m.dEta[0],field:capSample(side?N-1:0,side?1:0),capDefect:out.normalizedDefect};
 });
 const cuts=physicalCuts(P),r=runLow({time:times,material:sample,caps,mobius:mobiusCosineMatrix(M,1,-state.warp),M,sub,substep,cuts,mid,anchor});
 const b=Buffer.alloc(8*r.rows*r.rows);let n=0;for(const row of r.H)for(const x of row)b.writeDoubleLE(x,8*n++);const frameSHA256=createHash('sha256').update(b).digest('hex'),full=certifyDyadicSchur(r.H,r.inv);
 const grid=physicalOpticalGrid(P,Hout,options.labelPoints??512,options.labelSub??3),head=[];
 for(const k of (options.headModes??[3,6,7])){const U=orthogonalOpticalHead(M,k,grid),E=effectiveTrial(r.H,r.inv,U),price=certifyEffectiveHead(r.H,r.inv,U,E,squareInverse(E));head.push({k,price});}
 delete r.H;delete r.inv;
 return {stateDegree:state.degree,nodes:times.length,eta:state.gamma,KW:state.lambda,metricControl:state.lambda_metric??0,mid,anchor,physicalModes:M,angles,capModes,steps:r.steps,cutTime:times[mid],turn:grid.turn,frameSHA256,pieces:cuts.reduce((s,c)=>s+c.length-1,0),capCenters:caps.map(c=>c.d0),capDefects:caps.map(c=>c.capDefect),full,head,status:'exact finite dyadic elimination at a numerical physical transfer and two observed optical labels of the supplied complete balanced C4 field'};
}
