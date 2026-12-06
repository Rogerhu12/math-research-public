import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
export function bridgePrice(a,b,tag='.0375'){
 const {I,as,mul,div,sub,add,sq,ONE,one,two,ep,absTop,upper,cd}=pairedFieldPrimitives(),r=I('.045'),g=I(tag),rho=sub(r,g),warp=as(.43),bot=sub(one,sq(warp)),aa=div(mul(I(3),add(one,sq(warp))),bot),bb=div(mul(I(6),warp),bot),E=ep(g[1]),Ei=ep(-g[0]),ch=div(add(E,Ei),two),J=add(aa,mul(bb,ch)),Jy=mul(bb,ch),mw=I('.9987'),U=I('1.001');
 const AW=add(as(a.price.whole.aW),as(b.price.whole.aW)),PW=add(as(a.price.whole.pW),as(b.price.whole.pW)),de=sub(as(b.states[2].eta),as(a.states[0].eta)),dl=as(b.states[2].lambda),dEta=[0n,absTop(de)],L=add(mul(I('1.235'),dEta),dl),uc=add(mul(I('13.261'),dEta),mul(I(5),dl)),scale=ep(2n*L[1]),s2=sub(scale,one);
 const factor=add(div(J,mul(ep(ONE),rho)),Jy),field=div(add(mul(factor,AW),mul(U,PW)),mw),metric=add(mul(I('8.524'),s2),div(mul(scale,mul(uc,I('1.510'))),I('.9988'))),base=sub(I('.3886175'),mul(I('.144977826'),sq(div(g,r)))),bound=sub(base,add(field,metric)),lo=x=>Number(x)/2**128*(1-4e-15)-1e-15;
 return {tag,physicalRealAngularWidth:tag==='0'?0:undefined,baseNegativeLower:lo(base[0]),fieldUpper:upper(field[1]),metricUpper:upper(metric[1]),newNegativeBttLower:lo(bound[0]),bridgeTargetRadiusLower:.9987};}
export function physicalWidthFits(physical,mobius){const {I,as,ep,mul,sub,div,one}=pairedFieldPrimitives(),x=ep(I(physical)[1]),a=as(.43),rad=div(sub(x,a),sub(one,mul(a,x)));return rad[1]<ep(I(mobius)[0])[0];}

export function finalBridgeRadialComplement(a,b,column){
 const {I,as,add,mul,div,sub,sq,ONE,one,two,ep,upper,absTop}=pairedFieldPrimitives(),up=x=>[0n,as(x)[1]],P=I('1.510'),A=I('.511'),w=I('.9988'),S=I('8.150'),St=I('1.140'),T=I('7.524'),uSum=add(up(a.price.whole.ss),up(b.price.whole.ss)),stSum=add(up(a.price.whole.st),up(b.price.whole.st)),
 de=[0n,absTop(sub(as(b.states[2].eta),as(a.states[0].eta)))],dl=up(b.states[2].lambda),E=add(mul(I('1.235'),de),dl),Uc=add(mul(I('13.261'),de),mul(I(5),dl)),sc=ep(2n*E[1]),r2=sub(sc,one),dk=add(mul(de,[0n,BigInt(column.maxSlope)]),mul(I(43),dl)),co=bridgePrice(a,b,'0'),
 Bs=add(S,add(uSum,add(mul(add(S,one),r2),div(mul(mul(sc,Uc),P),w)))),Bt=add(T,add(up(co.fieldUpper),up(co.metricUpper))),Bst=add(St,add(stSum,add(mul(St,r2),div(mul(mul(sc,Uc),A),w)))),K=add(mul(sc,I('9.55')),div(mul(sc,dk),sq(w))),k=add(I('9.512'),dk),wMax=I('1.722'),Wmin=I('.63100457'),Wmax=I('7.000933'),Tmin=as(co.newNegativeBttLower),
 rt=(n)=>{let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}},sw=a=>[rt(a[0]*ONE),rt(a[1]*ONE)+1n],
 invW=div(one,sw(Wmin)),cube=mul(invW,sq(invW)),D=div(Tmin,mul(Wmax,sw(Wmax))),B=div(Bst,Tmin),d1=mul(add(Bs,div(sq(Bst),Tmin)),cube),d2=div(mul(K,invW),Tmin),d=[0n,d1[1]>d2[1]?d1[1]:d2[1]],V=add(mul(I(3),mul(sq(wMax),mul(add(mul(Bs,Bt),sq(Bst)),mul(cube,sq(invW))))),mul(k,cube)),keep=sub(one,mul(I('.01'),B)),C=sub(sub(mul(D,sq(keep)),mul(I('.0001'),d)),div(V,I(2250000)));
 const dn=x=>Number(x)/2**128*(1-4e-15)-1e-15;
 return {interval:'entire R487 metric bridge including both simple roots',D:dn(D[0]),b:upper(B[1]),d:upper(d[1]),V:upper(V[1]),energy:dn(C[0]),inverse:upper(div(one,C)[1]),shape:{ss:upper(Bs[1]),st:upper(Bst[1]),tt:upper(Bt[1])},curvature:{k:upper(k[1]),K:upper(K[1])}};
}
