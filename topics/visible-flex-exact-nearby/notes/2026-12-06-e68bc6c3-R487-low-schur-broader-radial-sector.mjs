import {rawConormalFar} from './2026-12-06-e68bc6c3-R487-low-schur-complete-raw-polar-ports.mjs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {I,ONE,one,two,add,sub,neg,mul,div,sq,ep,upper}=pairedFieldPrimitives();const pt=n=>[n,n],hi=x=>upper(x[1]),lo=x=>Number(x[0])/2**128*(1-1e-14)-1e-16,exp=x=>[ep(x[0])[0],ep(x[1])[1]];
function r(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}const rt=x=>[r(x[0]*ONE),r(x[1]*ONE)+1n];
function cosBound(a){let s=one,t=one;const b=sq(a);for(let j=1;j<=13;j++){t=div(mul(t,b),I((2*j)*(2*j-1)));s=j%2?sub(s,t):add(s,t);}return s;}
export function broaderRadialSector(m,n,strip){
 const s=I(strip),r=I('.017'),h=div(one,I(12000)),rho=div(s,r),T=sub(I('.38823'),mul(I('.14498'),rho)),W=sub(I('.63157'),mul(I('.06267'),rho)),fac=div(one,mul(W,rt(W))),
  Wprime=div(mul(I('3.444'),add(mul(I('1.510108'),I('1.140087')),mul(I('.511009'),I('7.524385')))),I(3)),Y=div(mul(Wprime,s),W),Y3=mul(sq(Y),Y),Y5=mul(Y3,sq(Y)),
  argW=add(sub(Y,div(Y3,I(3))),div(Y5,I(5))),
  argT=mul(sub(I('1.570796326794897'),div(I('.24325552'),I('7.524385'))),rho),angle=add(argT,mul(I('1.5'),argW)),
  cA=cosBound(angle),Dm=div(mul(T,cA),mul(I('7.001'),rt(I('7.001')))),
  DS=mul(I('7.525'),fac),ES=mul(I('1.141'),fac),GS=mul(add(I('8.152'),div(I('.000000027927'),T)),fac),VS=mul(fac,add(I('19.086'),div(mul(I('8.904'),I('.000000027927')),W)));
 if(Y[1]>=ONE||angle[1]>=I('1.570796326794896')[0]||Dm[0]<=0n)return null;
 const c=sub(one,div(add(mul(mul(two,h),ES),mul(sq(h),add(GS,VS))),Dm));
 if(c[0]<=0n)return null;
 const ct=add(rt(div(DS,cA)),div(mul(h,ES),rt(Dm))),ca=add(rt(div(mul(sq(I('1.141')),fac),mul(T,cA))),div(mul(h,GS),rt(Dm))),cv=div(mul(h,VS),rt(Dm)),
  M=div(add(sq(ct),add(sq(ca),sq(cv))),c),der=mul(c,Dm),L=I(1+3*(n+1)),G=I(n+1-m),
  tail=mul(exp(neg(mul(s,G))),rt(add(one,exp(neg(mul(I(4*m),s)))))),cf=mul(tail,M),
  Wout=I('.56890'),ft=div(one,mul(Wout,rt(Wout))),T0=I('.24325'),rawNorm=mul(ft,add(add(I('7.525'),I('2.282')),add(add(I('8.152'),div(I('.000000027927'),T0)),div(add(I('19.086'),div(mul(I('8.904'),I('.000000027927')),Wout)),I(3*(n+1)))))),
  rtTail=mul(exp(neg(mul(r,G))),rt(add(one,exp(neg(mul(I(4*m),r)))))),raw=mul(rawNorm,rtTail),all=add(raw,cf);
 return {m,n,strip,physicalWAngularDerivative:hi(Wprime),argW:hi(argW),argT:hi(argT),argD:hi(angle),complexRadialReD:lo(Dm),complexRatio:lo(c),complexUniformRadialCoercivity:lo(der),skeletonCorrectionAnalytic:hi(M),normFromSourceRadialToNodalDual:hi(rt(div(M,der))),bare:hi(raw),allRadialEliminated:hi(all),oneLoss:hi(mul(L,all)),paired:hi(mul(L,sq(all)))};
}

const chosen=[[497,'.01219'],[781,'.01304'],[978,'.01333'],[1119,'.01347'],[1574,'.01375'],[2048,'.01391'],[4096,'.01416']];
export function terminalGlobalSectorRows(){
 const params={mRel:'.000032812390',mixed:'.000011441088',capConstant:'.225624',capError:'.000797577'};
 return chosen.map(([n,s])=>{const rho=broaderRadialSector(46,n,s),port=rawConormalFar(params,46,n),a=rho.allRadialEliminated+port.total,
  weak=a*(1+1e-14)+1e-100,loss=weak*(1+3*(n+1))*(1+1e-14)+1e-98;
  return {...rho,truePolar:port.total,completePhysicalWeak:weak,completePhysicalOneLoss:loss,completePhysicalProduct:weak*loss*(1+1e-14)+1e-270};
 });
}
if(process.argv[1]?.endsWith('R487-low-schur-broader-radial-sector.mjs'))console.log(JSON.stringify(terminalGlobalSectorRows(),null,2));
