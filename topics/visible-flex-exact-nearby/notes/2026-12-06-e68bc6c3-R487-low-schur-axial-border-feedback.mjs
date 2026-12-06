import {I,U,add,sub,mul,div,sq,sqrt,scale,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function priceAxialSchurFeedback(){
 const sum=(...a)=>a.reduce(add),prod=(...a)=>a.reduce(mul),T=I('11.97');
 const d=I('.00000001576721'),w=I('1.722'),w2=I('2.966'),r=I('2.105'),rmin=I('1.0839'),
   W=I('.63157593'),L=div(sq(r),W),L32=mul(L,sqrt(L)),ell=sqrt(sub(L,U)),
   Hess=add(L,mul(I('9.292'),sq(L))),Fi=I('.000000001004317'),fc=I('.00000000000004362'),
   trace=I('1.00001'),portTest=I('2.106'),kw=I('1.13737218'),ax=I('9.40925');
 const polar=(m,n,lam)=>prod(I(8),sum(prod(I(lam),I(m)),I(n)),portTest,trace);
 const adj=sum(I('.000002888504'),polar('.000004572','.000001531','.226'),polar('.000001645','.00000002122','.144'));
 const bulk=(m,mp,supLength,derLength)=>mul(d,sum(prod(div(w,rmin),m,supLength,add(L,mul(Hess,ell))),prod(L32,mp,derLength)));
 const normalize=(m,mp)=>prod(r,div(Fi,prod(I('.38823342'),W,sqrt(W))),sum(prod(I(2),w2,m,I('8.525')),prod(mp,w,I('1.511'))));
 const kweight=m=>prod(fc,I('42.217'),m,add(U,L),r,T);
 const am=I('1.235'),ac=I('13.261'),phase=I(1),pc=I(5),northW=I('.0097334'),northRadius=I('2.10317612'),tangent=I('.003264'),
   northEll=div(tangent,I('2.103')),Ln=add(U,sq(northEll)),hn=add(Ln,mul(I('2.2'),sq(Ln))),
   // Orthogonal tangent to the true northern round pole changes by at most its intrinsic arc.
   northV=add(div(northW,mul(I('.9997'),northRadius)),I('.000000050499')),
   boundary=prod(am,div(northW,northRadius),add(mul(hn,northEll),mul(Ln,northV)));
 const capC=mul(I('2.104'),mul(I('.635'),I('1.0004'))),capB=add(mul(I('2.104'),mul(I('.635'),I('.0003'))),I('.00000019704')),
   minC=sub(mul(I('2.103'),mul(I('.6344'),I('.9996'))),I('.0000072')),radC=div(sum(prod(I('.405'),I('4.43')),sq(capB),I('.000000001885')),minC);
 for(const x of [add(capC,capB),add(radC,capB)])if(x[1]>=I('2.2')[0])throw Error('northern cut Hessian budget');
 const bareEta=add(bulk(am,ac,T,I('2.12')),boundary),barePhase=bulk(phase,pc,I('1.436'),I('1.436'));
 const eta=sum(bareEta,normalize(am,ac),kweight(am),prod(portTest,I('.000011165'))),
       phi=sum(barePhase,normalize(phase,pc),kweight(phase));
 const values={adjointRawResidual:adj,kwFieldFeedback:div(adj,kw),symmetricPhysicalEtaBeforeCap:bareEta,symmetricPhysicalPhase:barePhase,
  etaR501Normalization:normalize(am,ac),phaseR501Normalization:normalize(phase,pc),etaFrozenKwWeight:kweight(am),phaseFrozenKwWeight:kweight(phase),
  northCutUpperRadialHess:radC,rhoAtNorthDerivative:boundary,finalUnscaledEta:eta,finalCompactMetric:phi,kwEtaFeedback:div(eta,kw),kwPhaseFeedback:div(phi,kw),rawScalarRhsToKw:div(ax,kw)};
 for(const [v,hi] of [[adj,'.000052'],[eta,'.00061'],[phi,'.000056']])if(v[1]>=I(hi)[0])throw Error('physical axial feedback exceeds '+hi);
 return Object.fromEntries(Object.entries(values).map(([k,v])=>[k,toFloat(v)]));
}
console.log(JSON.stringify(priceAxialSchurFeedback(),null,2));
