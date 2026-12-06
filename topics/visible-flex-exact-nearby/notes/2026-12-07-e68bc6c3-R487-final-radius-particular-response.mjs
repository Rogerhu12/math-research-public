import {I,U,add,mul,div,sq,sqrt,exp,sub,scale,toFloat,fromFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function refinedParticularBounds(ritz,port){
 const Q=fromFloat,F=I('.000000007608'),z=div(F,mul(I(1449),I('3.14'))),upper=x=>toFloat(x)[1],hyp=(x,y)=>sqrt(add(sq(x),sq(y))),
  low=[Q(port.threeModeDualUpper),Q(port.sevenModeDualUpper)],gauge=hyp(I('.00000000000000044181'),I('.00000000000000008747')),
  rows=ritz.rows.map((r,i)=>{
    const a=Q(r.closureFactor),b=Q(r.leftParameterClosureFactor),h=Q(r.zeroNodalToH1),az=Q(r.zeroNodalCoercivityLower),
     rhs=hyp(add(low[i],mul(a,z)),gauge),node=mul(Q(r.nodalInverseUpper),rhs),
     full=add(mul(add(U,mul(h,hyp(a,b))),node),div(mul(h,z),az));
    return {m:r.m,reducedSourceUpper:upper(rhs),actualNodeCorrectionUpper:upper(node),actualWholeH1CorrectionUpper:upper(full)};
  }),area=add(I('.000000000004896412'),mul(mul(I('2.105'),sq(I('2.105'))),add(I('.000000000000846263'),Q(port.northCert.trueWeakForceWiener)))),
  a0=I('.0000000000000002105886'),B=I('1.1373480'),R=I('17.730'),s=I('.47274194'),
  nu=div(add(area,mul(R,div(a0,B))),s),kap=div(add(a0,add(mul(I('.000022976836'),nu),mul(I('253.191'),sq(nu)))),B);
 const G=mul(nu,I('.312483')),p=mul(nu,I('1.107')),k=mul(nu,I('10.45')),D=sub(exp(scale(G,2)),U),d=add(mul(p,I('1.512')),D),a=mul(p,I('.513'));
 const cof=add(mul(I('15.677'),d),scale(mul(I('1.141'),a),2)),raw=add(I('.000000001884828'),add(cof,add(sq(d),add(sq(a),add(mul(k,I('4.42428')),mul(I('4.42428'),mul(add(I('2.477'),k),D)))))));
 return {rows,zeroShiftWholeRawGaussSup:upper(mul(exp(scale(G,4)),raw)),fullAllAngularSourceUpper:upper(hyp(low[1],Q(ritz.highSevenBodyAndCaps))),zeroShiftNewMetricUpper:upper(nu),zeroShiftNewMultiplierUpper:upper(kap),zeroShiftAreaWeakSourceUpper:upper(area)};
}

if(typeof process!=='undefined'&&process.argv[1]?.endsWith('final-radius-particular-response.mjs')){
 const {readFile}=await import('node:fs/promises');
 const read=n=>readFile(new URL('./2026-12-07-e68bc6c3-R487-'+n+'-receipt.json',import.meta.url),'utf8').then(JSON.parse);
 console.log(JSON.stringify(refinedParticularBounds(await read('certified-low-material-inverses'),await read('final-radius-cap-source')),null,2));
}
