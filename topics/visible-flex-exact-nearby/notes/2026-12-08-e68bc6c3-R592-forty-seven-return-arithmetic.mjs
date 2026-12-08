import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {northKAM} from './2026-12-07-e68bc6c3-R556-full-return-kam.mjs';

export function certifyReturn(A,northKAM){
 const {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,toFloat}=A;
 const delta=mul(I('2.57'),I('.030')); let ca=Z;
 for(let j=1;j<=46;j++){
  const x=mul(I(j),delta),ch=div(add(exp(x),exp(sub(Z,x))),I(2));
  ca=add(ca,mul(I(2),sq(ch)));
 }
 const ee=exp(mul(I(92),delta)),ra=div(ca,mul(I(92),ee)),rv=div(add(U,ca),mul(I(93),ee));
 if(ra[0]<rv[1])throw Error('positive mode-sum ordering');
 const scalar=mul(I('400.387576'),sqrt(ra));
 const body=add(add(mul(sqrt(add(sq(scalar),sq(div(I('51.239937'),I(16))))),I('2.989e-11')),mul(I('2.307967047e-7'),I('.007238376'))),I('1.223558e-10'));
 const im=exp(add(I('.255926759'),I('.006101509')));
 const raw=mul(I(3),add(div(mul(add(U,im),body),I('.739814705')),mul(add(U,I('1.963846524')),I('3.982818561e-9'))));
 const t=div(sub(I('.0072'),I('.0027')),sub(I('.042'),I('.0027')));
 const old=exp(add(mul(sub(U,t),log(I('4.62e-10'))),mul(t,log(I('.164')))));
 const error=add(old,mul(I('1.138'),raw));
 if(error[1]>=I('.000000089')[0])throw Error('complete return error');
 const rows=[[42,53],[33,47],[28,44],[23,44]].map(([f,r])=>northKAM('.0072','.000000089',f,r));
 const h2=div(I('.014204046'),I('.00264056563')),h3=div(mul(I(2),I('.023453533')),sq(I('.00347439830')));
 const image=mul(I('.00401975552'),sub(I(2),I('1.042495611')));
 if(h2[1]>=I('5.38')[0]||h3[1]>=I(3886)[0]||image[0]<=I('.00384893')[1])throw Error('derivative or inverse image');
 const named={ca,ra,scalar,body,raw,old,error,h2,h3,image};
 return {status:'R590 full physical northern conjugacy; curvature-label composition separately priced',
  modeSum:Object.fromEntries(Object.entries(named).map(([k,v])=>[k,{interval:v.map(String),float:toFloat(v)}])),
  schedules:rows,hReal:['.9926651','1.0073413','5.38','3886'],hAnalyticRadius:'.00401975552',hImageRadius:'.00384893'};
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const manifest={'2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs':'7f6bc48900087f2fd2fe174210849a15fe3d9ab9',
 '2026-12-07-e68bc6c3-R556-full-return-kam.mjs':'a53a9b4d78c7b637e015696ff7454a7f4a3c6fa4'};
 for(const [n,h]of Object.entries(manifest)){
  const s=readFileSync(new URL(n,import.meta.url));
  if(createHash('sha1').update('blob '+s.length+'\0').update(s).digest('hex')!==h)throw Error('different input '+n);
 }
 process.stdout.write(JSON.stringify(certifyReturn(A,northKAM))+'\n');
}
