import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {ONE,I,as,one,two,zero,add,sub,mul,div,sq,ep,upper}=pairedFieldPrimitives();
function isq(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const rt=x=>[isq(x[0]*ONE),isq(x[1]*ONE)+1n],hi=v=>upper(v[1]);
export function materialBorderPrice(n=2048) {
 const W=I('.56890833'),Wmax=I('7.000362'),w=I('1.722'),w2=sq(w),k=I('9.543'),F=I('.000000027927'),P=I('1.510108'),A=I('.511009'),Bss=I('8.151067'),Btt=I('7.524385'),Bst=I('1.140087'),ws=rt(W),f3=div(one,mul(W,ws)),grad=add(sq(P),sq(A)),det=add(mul(k,Wmax),mul(w2,F)),deltaK=add(k,div(mul(I('1.5'),mul(w2,F)),W)),kw=I('42.218'),lambda=I('.000000000000044'),z=I('.017'),p=I(3*(n+1)),exp=ep(-z[0]*BigInt(n+1)),T=I(12);
 const cases={};for(const [name,g,c] of [['amplitude',I('1.235'),I('13.261')],['compactPhysicalPhase',one,I(5)]]){
 const dw=mul(mul(two,g),grad),principal=div(c,ws),zeroOrder=add(mul(f3,add(mul(mul(two,g),add(det,mul(w2,add(Bss,Btt)))),add(mul(deltaK,dw),mul(mul(c,w),add(mul(P,Btt),mul(A,Bst)))))),mul(mul(lambda,kw),add(mul(two,g),div(dw,mul(two,W))))),lo=mul(rt(T),rt(add(sq(principal),sq(zeroOrder)))),far=mul(mul(rt(mul(two,T)),exp),add(principal,div(zeroOrder,p)));
 cases[name]={radialDerivativeCoefficientUpper:hi(principal),zeroOrderCoefficientUpper:hi(zeroOrder),fullH1DualUpper:hi(lo),farH1DualUpper:hi(far),farOnePhysicalAngularDerivativeUpper:hi(mul(add(one,p),far))};
 }
 return {n,physicalStrip:'.017',wholePhysicalClockUpper:12,scope:'Full annulus weak forcing with frozen KW weight. The genuine cap amplitude forcing is additional.',cases};
}
export function anchorTail(n=46) {
 const a=as(.43),u=sq(a),d=sub(one,u),k=I(n+1),f1=div(u,sq(d)),f2=div(mul(u,add(one,u)),mul(d,sq(d))),f3=div(mul(u,add(one,add(mul(I(4),u),sq(u)))),sq(sq(d))),t1=add(div(k,d),f1),t3=add(div(mul(k,sq(k)),d),add(mul(mul(I(3),sq(k)),f1),add(mul(mul(I(3),k),f2),f3)));
 let power=one;for(let j=0;j<n;j++)power=mul(power,u);const pre=div(mul(sq(d),power),I('2.985'));return {n,physicalTailDual:hi(rt(mul(pre,t1))),physicalTailOneDerivative:hi(rt(mul(pre,add(t1,mul(I(9),t3)))))};
}

if(process.argv[1]?.endsWith('R487-low-schur-weak-material-borders.mjs'))console.log(JSON.stringify({matter:materialBorderPrice(),anchors:[0,3,7,24,46].map(anchorTail)},null,2));
