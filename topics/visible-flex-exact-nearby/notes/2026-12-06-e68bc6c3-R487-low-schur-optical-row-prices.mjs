import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {physicalPhaseControl} from './2026-12-06-e68bc6c3-R487-low-schur-physical-curvature-column.mjs';
import {trueAngularWeakRows} from './2026-12-06-e68bc6c3-R487-low-schur-true-angular-weak-rows.mjs';
import {visitBalancedElements} from './2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs';
const {ONE,I,as,add,sub,mul,div,sq,neg,hull,min,max,absTop,ep,one,two,zero,upper}=pairedFieldPrimitives();
function isq(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const rt=a=>[isq(a[0]*ONE),isq(a[1]*ONE)+1n],mag=a=>[0n,absTop(a)],pt=n=>[n,n],hi=a=>upper(a[1]),low=n=>Number(n)/2**128*(1-4e-15)-1e-15,clip=(a,l,r)=>{const z=[max(a[0],l),min(a[1],r)];if(z[0]>z[1])throw Error('empty field intersection');return z;};
function bracket(root){const d=2**160,a=Number(BigInt(root.lowerQ160))/d,b=Number(BigInt(root.upperQ160))/d,view=new DataView(new ArrayBuffer(8));function next(x,dir){view.setFloat64(0,x);view.setBigUint64(0,view.getBigUint64(0)+BigInt(dir));return view.getFloat64(0);}return[next(a,-1),next(b,1)];}
export function priceFinalOpticalRows(packet,radius,turns,options={}){
 const bounds=turns.roots.map(bracket),base=5.44979216741113,extra=[...bounds.flat(),base],phaseKernel=trueAngularWeakRows(0,options.halfNodes??128,'.035'),rootKernel=trueAngularWeakRows(0,512,'.035'),log=[],q0=[null,null],Wmin=I('.63100457')[0],Wmax=I('7.000933')[1],Tmin=I('.35177188')[0],Tmax=I('7.70')[1];let baseOmega=null;
 if(turns.stateSha256!=='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203'||bounds[0][1]>=base||bounds[1][0]<=base)throw Error('unexpected turning band');
 function invRootTime(l,r,mu,depth=0){
  if(l>=r)return zero;const h=sub(as(r),as(l));let corner=null;
  for(let i=0;i<2;i++)if(l>=bounds[i][0]-.000399&&r<=bounds[i][1]+.000399){corner=div(mul(two,rt(h)),rt(I(i?'2.23':'20.08')));break;}
  if(mu.k[1]<0n){const by=div(h,rt(pt(-mu.k[1])));return !corner||by[1]<corner[1]?by:corner;}
  if(corner)return corner;if(depth>=32)throw Error('unresolved interior inverse square-root integral');
  const mid=(l+r)/2;return add(invRootTime(l,mid,radius.atMaterial(l,mid),depth+1),invRootTime(mid,r,radius.atMaterial(mid,r),depth+1));
 }
 visitBalancedElements(packet,extra,(idx,l,r,coeff)=>{
  if(l>=bounds[1][1]||r<=bounds[0][0])return;
  const metric=radius.atMaterial(l,r),{w,u,k}=metric,w2=sq(w),ks=rt([max(0n,-k[1]),max(0n,-k[0])]),h=sub(as(r),as(l)),adjust=bounds.some(v=>l<v[1]&&r>v[0]),sg=[one,neg(one)],rec=sg.map(()=>({A:null,B:0n,Olo:null,Ohi:0n,eta:0n,lambda:0n,etaSing:0n,lambdaSing:0n})),ph=physicalPhaseControl([as(l)[0],as(r)[1]]),params=[[metric.amplitudeLogDerivative,metric.c,neg(metric.dc)],[ph[0],ph[1],neg(ph[2])]];
  for(let side=0;side<2;side++)if(l<bounds[side][1]&&r>bounds[side][0]){
   const q=[];rootKernel.observeFields(coeff,metric,(j,d)=>{const W=clip(sub(mul(two,d[0]),add(sq(d[1]),sq(d[2]))),Wmin,Wmax),Z=clip(d[5],-Tmax,-Tmin);q.push(div(neg(mul(w,Z)),rt(W)));});
   const avg=rootKernel.project.project(q,I(18)[1],false)[0];q0[side]=q0[side]?hull(q0[side],avg):avg;
  }
  phaseKernel.observeFields(coeff,metric,(j,d,errors)=>{
   const [v,P,Qraw,X,Yraw,Zraw]=d.map((a,i)=>[a[0]-errors[i],a[1]+errors[i]]),Z=clip(Zraw,-Tmax,-Tmin),xi=div(X,Z),O=neg(mul(w2,Z));
   for(const reflect of [1,-1]){
    const Q=reflect===1?Qraw:neg(Qraw),Y=reflect===1?Yraw:neg(Yraw),W=clip(sub(mul(two,v),add(sq(P),sq(Q))),Wmin,Wmax),W1=rt(W);
    for(let side=0;side<2;side++){
     const t=rec[side],m=mul(sg[side],ks),c=div(neg(add(Y,div(mul(m,W1),w))),Z),q=div(m,W1),r0=mul(w,q),r1=sub(mul(u,c),mul(q,P)),r2=sub(mul(u,xi),mul(mul(q,c),P)),A=add(mul(u,add(one,xi)),mul(q,sub(Q,mul(c,P)))),B=rt(add(sq(r0),add(sq(r1),sq(r2))));
     t.B=max(t.B,B[1]);t.A=t.A?hull(t.A,A):A;t.Olo=t.Olo===null?O[0]:min(t.Olo,O[0]);t.Ohi=max(t.Ohi,O[1]);
     for(let j=0;j<2;j++){const [g,du,dk]=params[j],M=add(mul(mul(du,w),sub(mul(c,P),Q)),mul(mul(two,g),sub(mul(mul(w,q),v),mul(c,w2)))),sing=div(mul(mul(w,W1),dk),two),key=j?'lambda':'eta';t[key]=max(t[key],absTop(M));t[key+'Sing']=max(t[key+'Sing'],absTop(sing));}
    }
   }
  },true);const inv=invRootTime(l,r,metric);
  for(const c of rec){c.eta=add(mul(h,pt(c.eta)),mul(inv,pt(c.etaSing)))[1];c.lambda=add(mul(h,pt(c.lambda)),mul(inv,pt(c.lambdaSing)))[1];}
  if(l===base||r===base){const b=rec[0].Olo;baseOmega=baseOmega===null?b:max(baseOmega,b);}
  log.push({l,r,h,rec,adjust});
 });
 log.sort((a,b)=>a.l-b.l);if(!log.length||!q0.every(x=>x!==null)||!baseOmega||log[0].l!==bounds[0][0]||log.at(-1).r!==bounds[1][1]||log.some((x,i)=>i&&x.l!==log[i-1].r))throw Error('incomplete optical covering');
 const route=[...log.filter(x=>x.l>=base).map(x=>[x,0]),...log.slice().reverse().map(x=>[x,1]),...log.filter(x=>x.r<=base).map(x=>[x,0])],pieces=[];let prefix=0n,suffix=0n;
 for(const [x,j] of route){const t=x.rec[j],raw=mul(x.h,j?neg(t.A):t.A),addA=x.adjust?hull(raw,zero):raw;pieces.push({t,h:x.h,addA,before:prefix+min(0n,addA[0])});prefix+=addA[0];}
 for(let i=pieces.length-1;i>=0;i--){const p=pieces[i];p.after=suffix+max(0n,p.addA[1]);suffix+=p.addA[1];}
 const MS=max(0n,...pieces.map(p=>2n*p.after-p.before)),MM=max(0n,...pieces.map(p=>p.after));let sc=zero,et=zero,la=zero;
 for(const p of pieces){const b=p.t;sc=add(sc,mul(mul(p.h,mul(sq(pt(b.B)),pt(b.Ohi))),ep(2n*p.after-p.before-MS)));et=add(et,mul(pt(b.eta),ep(p.after-MM)));la=add(la,mul(pt(b.lambda),ep(p.after-MM)));}
 const O=pt(baseOmega),a=rt(div(mul(two,sc),mul(sq(O),O))),eta=div(et,O),lambda=div(la,O),S=(MS+1n)/2n,full=(x,e)=>e<95n*ONE?hi(mul(x,ep(e))):null;
 return {state:turns.stateSha256,halfNodes:phaseKernel.halfNodes,meridianIntervals:log.length,actualBase:base,q0:q0.map(q=>[low(q[0]),hi(q)]),baseOmegaLower:low(baseOmega),scalarPrefactor:hi(a),scalarExponent:upper(S),actualCompleteScalarH1ToL2:full(a,S),metricExponent:upper(MM),etaPrefactor:hi(eta),lambdaPrefactor:hi(lambda),actualEtaColumnLInfinity:full(eta,MM),actualPhysicalLambdaColumnLInfinity:full(lambda,MM)};
}
