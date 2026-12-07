import {readFileSync} from 'node:fs';
import {ONE,I,fromFloat,toFloat,add,sub,mul,div,abs} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {amplitudeCells,generateAlignedCaps} from './2026-12-07-e68bc6c3-R549-projected-finite-part.mjs';

const nonneg=x=>[0n,x],hi=x=>toFloat(nonneg(x))[1],lo=x=>toFloat([x,x])[0];
const upper=([a,b])=>b;
const absRow=([a,b])=>abs([fromFloat(a)[0],fromFloat(b)[1]]);
const max=(x,y)=>x>y?x:y;
const min=(x,y)=>x<y?x:y;
const times=(x,y)=>upper(mul(nonneg(x),nonneg(y)));
const over=(x,y)=>upper(div(nonneg(x),[y,y]));
export function signedCurvatureChange(data,old){
 const opts={eta:'1.335e-10',southShift:'2.5e-11',northShift:'4.5e-10'};
 const caps=generateAlignedCaps(data,old,opts),get=amplitudeCells(data);
 const eta=I(opts.eta)[1],shell=I('3.25e-6')[1];
 const north=Number(old.roots[1].lowerQ160)/Number(ONE);
 const radii=caps.map((cell,j)=>{
    let lower=ONE*1000n,slope=lower,relative=0n,change=0n;
    for(const p of cell){
       if(p.t[0]>.00015)break;
       const mu=fromFloat(p.kap[0][0])[0],em=absRow(p.deltaKap[0]);
       const mup=absRow(p.kap[1]),ep=absRow(p.deltaKap[1]);
       const lowmu=mu-em,t=fromFloat(p.t[1])[1];
       const phys=lowmu-times(t,mup+ep);
       if(phys<=0n)throw Error('root collar lost monotonicity');
       lower=min(lower,lowmu);slope=min(slope,phys);relative=max(relative,over(em,mu));
       const dt=upper(sub(fromFloat(p.t[1]),fromFloat(p.t[0])));
       change+=times(dt,over(ep,lowmu)+over(times(mup,em),mul([mu,mu],[lowmu,lowmu])[0]));
    }
    return {lowerMu:lo(lower),inwardDerivativeLower:lo(slope),relative:hi(relative),alignedLogDerivativeIntegral:hi(change)};
 });
 const roots=[4.671418214845624,6.230920331077978],mid=5.45176731631273;
 const cuts=[roots[0]+.00014,mid,roots[1]-.00014];
 const pulseEdges=[1/16,1/16+7/32,1/16+21/32,1/16+28/32];
 // The four rounded hulls contain the exact locations RN-h*(a+l+e),RN-h*(a+l).
 const bands=pulseEdges.map(x=>[north-(x+1/32)/64-1e-12,north-x/64+1e-12]);
 const full=[bands[3][0],bands[0][1]],jumps=[1n,2n,2n,1n];
 const halves=[];
 for(let side=0;side<2;side++){
    const T=[cuts[side],cuts[side+1]],nodes=[...new Set([T[0],T[1],...bands.flat().filter(t=>T[0]<t&&t<T[1])])].sort((a,b)=>a-b);
    const jumpMin=bands.map(()=>ONE*100n);
    let finite=0n,count=0,minimum=ONE*100n,relative=0n,etaPrime=0n,scaledK=0n;
    function visit(l,r,level){
      if(level>35)throw Error('unresolved true curvature box');
      const split=()=>{const m=(l+r)/2;visit(l,m,level+1);visit(m,r,level+1);};
      if(r-l>.00035){split();return;}
      let b;try{b=get(l,r)}catch{split();return;}
      const kap=-fromFloat(b.k[1])[1],kp=absRow(b.kp);
      const pulse=(l<full[1]&&r>full[0])?shell:0n;
      const dk=times(eta,absRow(b.eta[1]))+pulse;
      const dkp=times(eta,absRow(b.eta[2])),knew=kap-dk;
      if(knew<=0n){split();return;}
      const dt=upper(sub(fromFloat(r),fromFloat(l)));
      const e1=times(dt,over(dkp,knew));
      const e2=times(dt,over(times(kp,dk),mul([kap,kap],[knew,knew])[0]));
      etaPrime+=e1;scaledK+=e2;finite+=e1+e2;minimum=min(minimum,knew);
      relative=max(relative,over(dk,kap));count++;
      for(let j=0;j<4;j++)if(l<bands[j][1]&&r>bands[j][0])jumpMin[j]=min(jumpMin[j],knew);
    }
    for(let i=0;i+1<nodes.length;i++)visit(nodes[i],nodes[i+1],0);
    const edge=bands.reduce((a,b,j)=>a+(b[0]<T[1]&&b[1]>T[0]?over(jumps[j]*shell,jumpMin[j]):0n),0n);
    halves.push({side,count,minimumExterior:lo(minimum),relative:hi(relative),amplitudeSlope:hi(etaPrime),
      denominatorChange:hi(scaledK),pulseSlope:hi(edge),integratedLogDifference:hi(finite+edge)});
 }
 return {eta:opts.eta,x:'3.25e-6',radii,halves};
}
if(process.argv[1]?.endsWith('R556-critical-log-curvature.mjs')){
 const read=n=>JSON.parse(readFileSync(new URL(n,import.meta.url)));
 console.log(JSON.stringify(signedCurvatureChange(read('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),read('2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json')),null,2));
}
