import {readFileSync} from 'node:fs';
import {physicalSlopeCurvature} from './2026-12-06-e68bc6c3-R487-low-schur-physical-curvature-column.mjs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {ONE,I,qr,add,sub,mul,div,neg,one,zero,two}=pairedFieldPrimitives();
function rootFloor(n){if(n===0n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const rt=a=>[rootFloor(a[0]*ONE),rootFloor(a[1]*ONE)+1n];
export function signedShellTail(data){
 const met=physicalSlopeCurvature(data,4.061398403453756e-6,6.581255954053919e-7);
 const R=[I('6.230920331077976')[0],I('6.230920331077981')[1]],h=qr(1n,256n),a=qr(1n,256n),ell=qr(7n,32n),eps=qr(1n,1024n),width=I('.000001');
 const start=[a,add(a,ell),add(a,mul(I(3),ell))],length=[ell,mul(two,ell),ell];let pos=zero,negmass=zero;
 for(let j=0;j<3;j++){const dy=div(length[j],I(256));for(let k=0;k<256;k++){
   const y=[add(start[j],mul(I(k),dy))[0],add(eps,add(start[j],mul(I(k+1),dy)))[1]];
   const q=neg(met.at(sub(sub(R,mul(h,y)),met.southJoin)).k),den=rt(j===1?sub(q,width):add(q,width));
   const w=div(mul(h,dy),den);if(j===1)negmass=add(negmass,w);else pos=add(pos,w);
 }}
 const bounded=div(sub(mul(I('.999'),pos),div(negmass,I('.999'))),two);
 return {fractionBits:128,panels:768,rootQ128:R.map(String),xiRadius:'0.000001',positiveLowerQ128:String(pos[0]),negativeUpperQ128:String(negmass[1]),leadingLowerQ128:String(bounded[0])};
}
const data=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url),'utf8'));
console.log(JSON.stringify(signedShellTail(data),null,2));
