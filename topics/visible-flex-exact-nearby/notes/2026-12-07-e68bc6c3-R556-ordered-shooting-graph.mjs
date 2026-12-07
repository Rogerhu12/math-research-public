import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
export function broadSolvedShellColumn(){
 const {ONE,I,as,add,sub,mul,div,sq,absTop,ex,upper,one,zero}=pairedFieldPrimitives();
 const pos=x=>[0n,x[1]], P=s=>pos(I(s)), times=(...x)=>x.reduce(mul,one),sum=(...x)=>x.reduce(add,zero),Q=(x,dx)=>({x,dx});
 const plus=(...v)=>Q(sum(...v.map(s=>s.x)),sum(...v.map(s=>s.dx))),
  prod=(a,b)=>Q(mul(a.x,b.x),sum(mul(a.x,b.dx),mul(a.dx,b.x),mul(a.dx,b.dx))),
  product=(...v)=>v.reduce(prod,Q(one,zero)),fixed=x=>Q(x,zero);
 const c1=P('.565'),dc1=P('5.484'),k0=P('.025502'),eta=P('.000000000227'),log=mul(P('1.235'),eta),
  de=pos(sub(ex(mul(I(2),log)),one)), e=sum(one,de), w=P('1.594'),iw=pos(div(one,I('1.5816'))), iw2=sq(iw),
  z=P('.000000019210'),ps=times(w,P('.00000013310')),aa=times(w,P('.000000019582')),
  hx=P('.000002280'),hm=P('.0000005126'),hc=P('.00000012444'),du=mul(c1,eta),dk=mul(dc1,eta),
  v=Q(P('1.552'),z),p=Q(P('2.096'),ps),a=Q(P('.1781'),aa),u=Q(P('.391'),du),k=Q(k0,dk),
  w2=Q(sq(w),mul(sq(w),de)),Inv=Q(iw2,mul(iw2,de)),K=prod(k,Inv);
 function frame(b,H,direction,perp){return Q(b,sum(mul(de,perp),mul(e,H),times(e,du,iw2,sum(direction.x,direction.dx))));}
 const X=frame(P('.0401'),hx,p,P('1.0401')),C=frame(P('1.097'),hc,p,P('2.097')),M=frame(P('.1781'),hm,a,P('.1781'));
 const wL=I('1.1488'),W0=P('4.426'),
  dw=sum(mul(I(2),z),times(I(2),e,iw2,sum(mul(p.x,ps),mul(a.x,aa))),times(e,iw2,sum(sq(ps),sq(aa))),times(de,iw2,sum(sq(p.x),sq(a.x)))),
  W=Q(W0,dw),winv=Q(pos(div(one,wL)),pos(div(dw,mul(wL,sub(wL,dw))))),J0=P('.815'),
  relJ=pos(div(mul(I('1.501'),dw),sub(wL,dw))),J=Q(J0,mul(J0,relJ)),
  F=Q(P('.00001'),sum(prod(X,C).dx,prod(M,M).dx,prod(K,W).dx)),
  V=plus(prod(fixed(I(2)),K),product(fixed(I(3)),F,winv)),
  A0=fixed(P('2.32')),A1=fixed(P('.789')),A2=fixed(P('3.132')),A=A0.x,
  XC=plus(X,C),two=fixed(I(2)),
  U0=prod(J,plus(prod(X,A2),prod(plus(product(two,u,M),prod(V,a)),A1),product(w2,V,A0),
     prod(w2,plus(prod(two,XC),product(fixed(I(4)),K,v),prod(F,plus(two,product(fixed(I(3)),plus(prod(two,v),W),winv)))))));
 const T=sum(dw,mul(A,C.dx)),rel=mul(relJ,P('.009')),
  p0=sum(mul(add(J.x,J.dx),T),rel),pa=product(J,A0,M).dx,
  f=prod(J,plus(prod(plus(a,A1),M),prod(p,C))).dx;
 const ell=div(I(7),I(2048)),D1L2=P('.0002308'),D1L1=times(I(2),sq(ell)),D0L1=times(I(2),ell,sq(ell)),trace=I('1.000008');
 const root=a=>{let lo=0n,hi=a[1]>ONE?a[1]:ONE;const n=a[1]*ONE;while(lo+1n<hi){let c=(lo+hi)>>1n;if(c*c>=n)hi=c;else lo=c;}return [0n,hi];};
 const gradient=mul(root(sum(sq(p0),sq(pa))),D1L2),regular=times(trace,sum(mul(f,D1L1),mul(U0.dx,D0L1))),all=sum(gradient,regular);
 return Object.fromEntries(Object.entries({gamma:log,c1,dc1,deltaW:dw,dX:X.dx,dC:C.dx,dM:M.dx,dF:F.dx,dV:V.dx,deltaDerivativeTau:p0,deltaDerivativeTheta:pa,deltaValue:f,dU0:U0.dx,gradient,value:regular,weak:all}).map(([k,v])=>[k,upper(v[1])]));
}

import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {completeTubeDerivative} from './2026-12-07-e68bc6c3-R549-regular-shooting-graph.mjs';
export function uniformFirstFoot(expanded){
const unit=broadSolvedShellColumn();
const d=completeTubeDerivative(expanded.degree);
const change=Number(d.operatorDifference);if(!(change<.000086364&&4272.099*.000086364<.369&&4272.099/(1-4272.099*.000086364)<6770))throw Error('uniform full inverse gate');
if(unit.weak+expanded.load.weak>=7e-10)throw Error('unit geometric column gate');
const price=(()=>{
// Outward Q128 arithmetic for the complete m=3 solved shell columns.
const U=1n<<128n;
const floor=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b);
const ceil=(a,b)=>-floor(-a,b);
function I(v){
 const [part,ex='0']=String(v).toLowerCase().split('e');
 const [integer,frac='']=part.split('.');
 const power=Number(ex)-frac.length;
 const numerator=BigInt((integer||'0')+frac)*U*10n**BigInt(Math.max(0,power));
 const den=10n**BigInt(Math.max(0,-power));
 return [floor(numerator,den),ceil(numerator,den)];
}
const low=a=>a.reduce((x,y)=>x<y?x:y),high=a=>a.reduce((x,y)=>x>y?x:y);
const plus=(...a)=>a.reduce(([l,h],[s,t])=>[l+s,h+t],I(0));
const minus=(a,b)=>[a[0]-b[1],a[1]-b[0]];
const times=(...a)=>a.reduce((x,y)=>{const t=x.flatMap(v=>y.map(w=>v*w));return[floor(low(t),U),ceil(high(t),U)];},I(1));
const div=(a,b)=>{if(b[0]<=0n)throw Error('denominator');return times(a,[floor(U*U,b[1]),ceil(U*U,b[0])]);};
const sq=a=>times(a,a),abs=a=>[0n,high([-a[0],a[1]])];
function intsqrt(n){
 if(n<0n)throw Error('radicand');if(n<2n)return n;
 let r=1n<<BigInt(Math.ceil(n.toString(2).length/2));
 for(;;){const y=(r+n/r)>>1n;if(y>=r)return r;r=y;}
}
const rt=a=>[intsqrt(a[0]*U),1n+intsqrt(a[1]*U)];
const hyp=(a,b)=>rt(plus(sq(a),sq(b)));
const up=x=>Number(x[1])/Number(U)*(1+3e-15)+1e-30;
const down=x=>Number(x[0])/Number(U)*(1-3e-15)-1e-30;
const fee=(m,r)=>plus(I(m),[-I(r)[1],I(r)[1]]);
const one=I(1),hz=I('1.000003'),alpha=I('.304343'),beta=I('.004130'),az=I('.09738581');
const ms=I(6770),gap=I('.00261975141'),s=I('.00036448590'),sigma=I('.000426481091'),eL=I('.000041492');
const normI=plus(one,div(rt(I(82)),times(I(1449),I('3.14'))));
const angle=I('.021199'),eps=I('.000000000043');
const typeChange=I('.000184364'),geom=I('7e-10');
const obs=[
 {raw:'1.138971e-7',h:'.000013634',Z:'2.729851e-10',left:['5.023657644443133e-9','1.338595155e-9'],dot:['-4008295294097201658602713275953353','-4008295294097201658602713275874948']},
 {raw:'1.202798e-7',h:'.000013732',Z:'3.289453e-10',left:['5.005572270998053e-9','1.409227966e-9'],dot:['-3993865291880717488230657796123411','-3993865291880717488230657796045006']}];
const w=I('1.5941'),wmin=I('1.5815'),iw2=div(one,sq(wmin)),W=I('1.1487'),C=I('.474'),MD=I('.1782');
const p=I('2.097'),a=I('.1782'),u=I('.391'),A=I('2.319475'),Ad=I('.788364'),Add=I('3.131726');
const hp=div(I(7),I(2048)),hh=sq(hp),L=I('.01515');
const DC=plus(times(iw2,plus(times(Add,hh),times(plus(times(u,A),p),hp))),times(I(2),hh,I('2.098')));
const DM=plus(times(iw2,plus(times(Ad,hp),times(u,Ad,hh),times(a,hp))),times(I(2),hh,MD));
const DW=plus(times(I(2),A,hh),times(I(2),iw2,plus(times(p,A,hp),times(a,Ad,hh))),times(I(2),hh,I('7.535')));
const regular=times(I('1.00060'),L,plus(times(div(w,rt(W)),plus(DM,times(div(MD,C),DC))),times(I('.19'),plus(hh,div(DC,C),div(DW,times(I(2),W))))));
const qmin=I('.002'),dk=I('1.246e-9');
const weight=times(I('.000209'),div(L,times(I(2),rt(qmin))));
const root=div(times(I('1.00060'),L,dk),times(I(4),qmin,rt(qmin)));
const direct=minus(I('.00517906290'),plus(regular,weight,root));
const KW=times(I('3.63e-9'),rt(I('.0171')),I(10),div(DC,C));
const rows=obs.slice(0,1).map((o,j)=>{
 const bZ=times(hz,I(o.raw)),Y=plus(I(o.raw),times(alpha,bZ));
 const action=plus(abs(plus(fee(...o.left),times(sigma,o.dot.map(BigInt)))),I(o.Z),times(eL,normI,I(o.h)));
 const proj=div(plus(action,times(angle,Y)),rt(minus(minus(one,eps),sq(angle))));
 const nodal=hyp(div(proj,s),div(Y,gap));
 const err=plus(times(nodal,plus(one,times(hz,hyp(alpha,beta)))),div(times(hz,bZ),az));
 const response=plus(times(plus(I(o.h),err),plus(one,times(ms,typeChange))),times(ms,plus(geom,KW)));
 const fieldPhase=times(response,hyp(I('7.675846'),div(I('13.192431'),I(16))));
 return {pair:up(action),effectiveNorm:up(Y),firstProjection:up(proj),nodalError:up(nodal),wholeError:up(err),geometricResponse:up(response),phaseFeedback:up(fieldPhase),...(j===0?{firstLower:down(minus(direct,fieldPhase))}:{})};
});
const result={regular:up(regular),exponential:up(weight),metricRoot:up(root),fixedFirstLower:down(direct),externalColumn:up(KW),rows};
if(result.rows[0].firstLower<=.0034145||result.rows[0].geometricResponse>=.000210032)throw Error('ordered-column gate');
return result;
})();
return {fullDerivative:{interior:d.interior,caps:d.caps,densityFlux:d.densityFlux,operatorDifference:d.operatorDifference,originalR549SmoothInverseUpper:8452.69,updatedR556SmoothInverseUpper:4272.099},geometricColumn:unit,selectedColumn:price,smoothInverseUpper:4272.099,fullInverseUpper:6770};
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const report=JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R556-expanded-radial-lock-receipt.json',import.meta.url)));
 console.log(JSON.stringify(uniformFirstFoot(report),null,2));
}
