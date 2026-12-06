import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {I,ONE,one,add,mul,div,sq,sub,ep,upper}=pairedFieldPrimitives();const hi=x=>upper(x[1]),exp=x=>[ep(x[0])[0],ep(x[1])[1]];
function r(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}const rt=x=>[r(x[0]*ONE),r(x[1]*ONE)+1n],pow=(a,n)=>{let z=one;for(let j=0;j<n;j++)z=mul(z,a);return z;};
export function entireReducedColumns(n){
 const specs=n===2048?['.0062','.00209253838','208.435253']:n===4096?['.0064','.00125039506','348.283116']:null;if(!specs)throw Error('no complete complex radial certificate at this index');
 const [s,az,B]=specs.map(I),t=I(12),W=I('.56890833'),h=div(one,I(12000)),iW=div(one,mul(W,rt(W))),Wp=mul(I('3.444'),add(mul(I('1.510108'),I('8.151067')),mul(I('.511009'),I('1.140087')))),
  force2=mul(mul(mul(I(3),rt(mul(I('.000000001885'),I('.000000001004317')))),I('2.966')),iW),
  KW=mul(I('.00000000000004362'),mul(rt(t),I('42.218'))),Fz=mul(h,add(force2,KW)),
  corr=rt(div(B,az)),tail=mul(rt(I(2)),exp(mul(I(-(n+1)),s))),full=mul(rt(I(2)),exp(mul(I(-(n+1)),I('.017')))),loss=I(1+3*(n+1));
 if(pow(I('2.7927'),2)[1]*100n>pow(I('1.885'),2)[0]*243n)throw Error('invalid real/complex residual interpolation');
 const capPower=(n)=>{let q=div(I(100),I(101)),v=one;while(n>0){if(n%2)v=mul(v,q);q=sq(q);n=Math.floor(n/2);}return v;},capDecay=capPower(n+1);
 const costs=[['physicalAmplitude','13.261','2.126','1427.391',rt(mul(I(7260),I(607))),I(12),'17.582'],
 ['physicalPhase','5','1.435','880.740',mul(I(203),rt(I('1.435'))),I('1.435'),'6.630']];
 const out=costs.map(([name,C,area,f,Cprime,areaF,g])=>{
  const gp=add(div(Cprime,rt(W)),mul(mul(mul(I(C),rt(I(area))),Wp),div(iW,I(2)))),
   z=mul(h,add(gp,mul(rt(areaF),I(f)))),un=mul(full,add(mul(rt(I(area)),I(g)),div(mul(rt(areaF),I(f)),I(3*(n+1))))),cn=mul(tail,mul(corr,z)),cap=name==='physicalAmplitude'?mul(mul(I('1.000016'),capDecay),I('.000011164121')):I(0),all=add(add(un,cn),cap);
  return {name,radialTranslatedDual:hi(z),bare:hi(un),truePolar:hi(cap),fromMeridionalElimination:hi(cn),total:hi(all),oneLoss:hi(mul(loss,all))};});
 const outer=mul(I('2.966'),mul(iW,I('.000000027927'))),raw=mul(full,div(mul(rt(t),add(outer,mul(I('.00000000000004362'),I('42.218')))),I(3*(n+1)))),
  cf=mul(tail,mul(corr,Fz)),cap=mul(capDecay,I('.00000000522323')),total=add(add(raw,cf),cap);
 return {n,strip:specs[0],source:{translatedL2:hi(add(force2,KW)),translatedRadialDual:hi(Fz),inverseCross:hi(corr),bare:hi(raw),truePolar:hi(cap),fromMeridionalElimination:hi(cf),total:hi(total),oneLoss:hi(mul(loss,total))},physicalColumns:out};
}
