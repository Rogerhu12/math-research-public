import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {physicalSlopeCurvature} from './2026-12-06-e68bc6c3-R487-low-schur-physical-curvature-column.mjs';
export function radialFeedbackTransfer(data){
 const {ONE,I,as,add,sub,mul,div,sq,absTop,ex,upper,one,zero}=pairedFieldPrimitives();
 const pos=x=>[0n,x[1]], P=s=>pos(I(s)), times=(...x)=>x.reduce(mul,one),sum=(...x)=>x.reduce(add,zero),Q=(x,dx)=>({x,dx});
 const plus=(...v)=>Q(sum(...v.map(s=>s.x)),sum(...v.map(s=>s.dx))),
  prod=(a,b)=>Q(mul(a.x,b.x),sum(mul(a.x,b.dx),mul(a.dx,b.x),mul(a.dx,b.dx))),
  product=(...v)=>v.reduce(prod,Q(one,zero)),fixed=x=>Q(x,zero);
 const M0=physicalSlopeCurvature(data,4.061398403453756e-6,6.581255954053919e-7),L=I('6.2128')[0],R=I('6.2300')[1],m=[0n,0n,0n];
 for(let i=0n;i<512n;i++){
  const z=M0.at(sub([L+(R-L)*i/512n,L+(R-L)*(i+1n)/512n],M0.southJoin));
  [z.c,z.dc,z.k].forEach((e,j)=>{if(absTop(e)>m[j])m[j]=absTop(e);});
 }
 const c1=pos([0n,m[0]]),dc1=pos([0n,m[1]]),k0=add(pos([0n,m[2]]),P('.0000005435')),eta=P('.0000000001879'),log=mul(P('1.235'),eta),
  de=pos(sub(ex(mul(I(2),log)),one)), e=sum(one,de), w=P('1.594'),iw=pos(div(one,I('1.5816'))), iw2=sq(iw),
  z=P('.000000009605'),ps=times(w,P('.00000006655')),aa=times(w,P('.000000009791')),
  hx=P('.000001140'),hm=P('.0000002563'),hc=P('.00000006222'),du=mul(c1,eta),dk=mul(dc1,eta),
  v=Q(P('1.552'),z),p=Q(P('2.095'),ps),a=Q(P('.178'),aa),u=Q(P('.391'),du),k=Q(k0,dk),
  w2=Q(sq(w),mul(sq(w),de)),Inv=Q(iw2,mul(iw2,de)),K=prod(k,Inv);
 function frame(b,H,direction,perp){return Q(b,sum(mul(de,perp),mul(e,H),times(e,du,iw2,sum(direction.x,direction.dx))));}
 const X=frame(P('.040'),hx,p,P('1.040')),C=frame(P('1.096'),hc,p,P('2.096')),M=frame(P('.178'),hm,a,P('.178'));
 const wL=I('1.149'),W0=P('4.425'),
  dw=sum(mul(I(2),z),times(I(2),e,iw2,sum(mul(p.x,ps),mul(a.x,aa))),times(e,iw2,sum(sq(ps),sq(aa))),times(de,iw2,sum(sq(p.x),sq(a.x)))),
  W=Q(W0,dw),winv=Q(pos(div(one,wL)),pos(div(dw,mul(wL,sub(wL,dw))))),J0=P('.814'),
  relJ=pos(div(mul(I('1.501'),dw),sub(wL,dw))),J=Q(J0,mul(J0,relJ)),
  F=Q(P('.00001'),sum(prod(X,C).dx,prod(M,M).dx,prod(K,W).dx)),
  V=plus(prod(fixed(I(2)),K),product(fixed(I(3)),F,winv)),
  A0=fixed(P('2.32')),A1=fixed(P('.789')),A2=fixed(P('3.132')),A=A0.x,
  XC=plus(X,C),two=fixed(I(2)),
  U0=prod(J,plus(prod(X,A2),prod(plus(product(two,u,M),prod(V,a)),A1),product(w2,V,A0),
     prod(w2,plus(prod(two,XC),product(fixed(I(4)),K,v),prod(F,plus(two,product(fixed(I(3)),plus(prod(two,v),W),winv)))))));
 const T=sum(dw,mul(A,C.dx)),rel=mul(relJ,P('.008768')),
  p0=sum(mul(add(J.x,J.dx),T),rel),pa=product(J,A0,M).dx,
  f=prod(J,plus(prod(plus(a,A1),M),prod(p,C))).dx;
 const ell=div(I(7),I(2048)),D1L2=P('.0002308'),D1L1=times(I(2),sq(ell)),D0L1=times(I(2),ell,sq(ell)),trace=I('1.000008');
 const root=a=>{let lo=0n,hi=a[1]>ONE?a[1]:ONE;const n=a[1]*ONE;while(lo+1n<hi){let c=(lo+hi)>>1n;if(c*c>=n)hi=c;else lo=c;}return [0n,hi];};
 const gradient=mul(root(sum(sq(p0),sq(pa))),D1L2),regular=times(trace,sum(mul(f,D1L1),mul(U0.dx,D0L1))),all=sum(gradient,regular);
 return Object.fromEntries(Object.entries({gamma:log,c1,dc1,deltaW:dw,dX:X.dx,dC:C.dx,dM:M.dx,dF:F.dx,dV:V.dx,deltaDerivativeTau:p0,deltaDerivativeTheta:pa,deltaValue:f,dU0:U0.dx,gradient,value:regular,weak:all,radius:mul(all,I(28621))}).map(([k,v])=>[k,upper(v[1])]));
}
if(typeof process!=='undefined'&&process.argv[1]){
 const {pathToFileURL}=await import('node:url');
 if(pathToFileURL(process.argv[1]).href===import.meta.url){
  const {readFileSync}=await import('node:fs');
  const data=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url),'utf8'));
  const result=radialFeedbackTransfer(data);
  if(result.weak>=1.761602e-10||result.radius>=5.041880e-6)throw Error('column drift exceeds stated enclosure');
  console.log(JSON.stringify(result,null,2));
 }
}
