import {I,U,Z,add,sub,mul,div,sq,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {readFileSync} from 'node:fs';
// argv[2] is rowsForLocked47 from R590-physical-rotation-on-forty-seven-meridians.mjs.
const tube=JSON.parse(readFileSync(process.argv[2],'utf8'));
const mid=JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json',import.meta.url),'utf8'));
const sum=(...a)=>a.reduce(add,Z),prod=(...a)=>a.reduce(mul,U),out=x=>toFloat(x)[1];
const z=Array.from({length:8},()=>Z);
function charge(row,iw){const jets=row.map(I);jets.push(mul(iw,jets[1]),mul(iw,jets[2]));jets.forEach((h,i)=>{if(h[1]>z[i][1])z[i]=h;});}
if(tube.middle.length!==96 || tube.polar.some(a=>a.jets.length!==240))throw Error('R590 coverage');
for(let i=0;i<96;i++)charge(tube.middle[i],add(prod(I(mid.upper[i][8]),I('1.000000000001')),I('1e-15')));
for(let s=0;s<2;s++)for(let i=0;i<240;i++){
 const c=I(s?'.00973327':'.01831563'),length=I(s?'3.06':'2.4'),t=div(mul(I(i),sub(length,I('1e-10'))),I(240));
 charge(tube.polar[s].jets[i],div(U,mul(c,exp(mul(I('.97'),t)))));
}
const eta=I('1.387516e-12'),xi=I('2.207085e-7'),l=div(I(7),I(2048)),d=sq(l),w=I('1.58'),iw=div(U,w),u=I('.4'),A=I('2.32'),A1=I('.789'),A2=I('3.132');
const shell=[mul(A,d),prod(iw,A,l),prod(iw,d,A1),prod(sq(iw),A,add(U,mul(u,l))),prod(sq(iw),A1,add(l,mul(u,d))),prod(sq(iw),sum(mul(A2,d),prod(u,A,l)))].map(x=>mul(x,xi));
shell.push(mul(iw,shell[1]),mul(iw,shell[2]));
const gamma=[sum(mul(I('1.235'),eta),mul(xi,d)),sum(mul(I(14),eta),prod(xi,l,iw)),sum(mul(I('2499.092'),eta),prod(xi,sq(iw)))];
console.log(JSON.stringify({z:z.map(out),shell:shell.map(out),total:z.map((x,i)=>out(add(x,shell[i]))),metric:gamma.map(out)}));