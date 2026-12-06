import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {resolve} from 'node:path';
import {ONE,I,U,add,sub,mul,div,sym,sqrt,exp,toFloat,cd} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric,MetricSplit} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
export function angularPolarPrimitiveCosts(data,rr){
 const M=directedR487Metric(data,{eta:rr.eta,lambda:rr.lambdaMetric,order:0}),steps=['.001','.002','.004','.008','.0125','.025','.04'],rows=[];
 for(let side=0;side<2;side++){
  const root=rr.roots[side],z=sub([BigInt(root.lowerQ160),BigInt(root.upperQ160)],M.southJoin);
  let leaves=0,least=ONE*100n,acc=0n;const integrals=[];
  function interval(l,r,depth){
   const domain=side?add(z,[l,r]):sub(z,[l,r]);let k;
   try{const a=M.evaluate(domain,U,domain);k=add(a.k[0],sym(a.kError));}
   catch(e){if(!(e instanceof MetricSplit))throw e;}
   if(!k||k[0]<=0n||100n*k[0]<97n*k[1]){
    if(depth>=44)throw Error('positive interval failed '+String(l)+' '+String(r));
    const mid=(l+r)>>1n;interval(l,mid,depth+1);interval(mid,r,depth+1);return;
   }
   leaves++;if(k[0]<least)least=k[0];
   acc+=cd((r-l)*ONE,k[0]); 
  }
  for(let j=0;j+1<steps.length;j++){
   const l=I(steps[j])[0],r=I(steps[j+1])[1];acc=0n;
   for(let i=0n;i<80n;i++)interval(l+(r-l)*i/80n,l+(r-l)*(i+1n)/80n,0);
   integrals.push(acc);
  }
  for(let j=0;j+1<steps.length;j++){
   const du=I(steps[j]),w=I(side?'1.722':'1.003'),b=I(side?'.4724':'.5507'),W=I(side?'1.1246':'.6444'),wlo=I(side?'1':'.997'),u=I(side?'.390':'.086'),zeta=I(side?'3.043':'1.276'),f=I('.000000001885'),
    zd=side?add(z,du):sub(z,du),m=M.evaluate(zd,I('.00001'),zd),uf=add(m.u[0],sym(m.uError)),u0=root.uIntervalQ160.map(BigInt),action=side?sub(u0,uf):sub(uf,u0),g=div(I('4.21'),mul(wlo,b)),
    h=add(mul(du,add(mul(u,add(U,div(I('8.152'),b))),mul(f,add(div(mul(g,mul(w,w)),W),div(mul(I('2.105'),w),mul(W,b)))))),mul(g,action)),
    Md=exp(add(mul(zeta,du),div(h,I(2)))),core=mul(Md,add(div(du,I(8)),mul(sqrt(div(I(2),I(3))),mul(du,sqrt(du))))),invK=integrals.slice(j).reduce((a,b)=>a+b,0n),
    sqrtTwoInt=sqrt(mul(I(2),[0n,invK])),maxOneOverE=mul(mul(w,w),mul(sqrt(I('7.001')),I('7.525'))),normFactor=mul(sqrtTwoInt,sqrt(maxOneOverE)); 
   rows.push({side:side?'north':'south',core:steps[j],length:'.04',leaves,minOuterK:toFloat([least,least])[0],inverseCurvatureIntegralUpper:toFloat([0n,invK])[1],timeCoreUpper:toFloat(core)[1],weightedAngularPrimitiveFactor:toFloat(sqrtTwoInt)[1],unweightedAngularPrimitiveFactor:toFloat(normFactor)[1]});
  }
 }
 return {status:'Directed prices on the final physical metric. The time core and angular primitive terms act on different specified norms; the full collar angular mean is charged separately.',state:rr.stateSha256,eta:rr.eta,lambdaMetric:rr.lambdaMetric,rows};
}
if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 const read=n=>JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-'+n,import.meta.url),'utf8'));console.log(JSON.stringify(angularPolarPrimitiveCosts(read('amplitude-frozen-conformal-metric-data.json'),read('R487-final-physical-turning-circles-receipt.json')),null,2));
}
