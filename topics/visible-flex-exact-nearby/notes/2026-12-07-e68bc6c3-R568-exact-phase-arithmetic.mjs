import {I,U,Z,add,sub,mul,div,sq,sqrt,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {fileURLToPath} from 'node:url';
export function exactModel(){
 const beta=div(I(7),I(10)),ds=I('.09859346'),alpha=div(add(I(-1114),scale(sqrt(I(3)),3)),I(1693)),pi=I('3.14159265358979323846264338327950288419716939937510');
 const Q=scale(sqrt(I(3)),24),h0=sub(beta,ds),h1=add(beta,ds),lo=mul(Q,h0),hi=add(mul(Q,h1),div(scale(sq(h1),6772),I(40000)));
 if(lo[0]<=I(25)[1]||hi[1]>=I(37)[0])throw Error('high arithmetic interval');
 const sq9=new Set([0,1,4,7]);for(let k=26;k<37;k++)if(k%4===1&&sq9.has(k%9))throw Error('non-excluded form value');
 let least=I(1)[0],index=0;
 for(let j=1;j<200;j++){
  let closest=I(4)[0];for(let t=-2*j-3;t<=2*j+3;t++)if(Math.abs(t)%2===1){
   const d=add(mul(I(j),sub(mul(I(j),alpha),div(I(t),I(2)))),beta),abs=d[0]>0n?d[0]:d[1]<0n?-d[1]:0n;if(abs<closest)closest=abs;
  }
  const d=[closest,closest],x=div(mul(pi,d),I(j));if(x[0]>I('1.572')[1])throw Error('wrong nearest half-lattice');
  const trig=mul(I(2*j),sub(x,div(mul(sq(x),x),I(6))));if(trig[0]<least){least=trig[0];index=j}
 }
 const x=div(mul(pi,ds),I(200)),large=scale(sub(x,div(mul(sq(x),x),I(6))),400);
 return {rotation:'(-1114+3sqrt(3))/1693',phase:'7/10',lowLimitingIndex:index,lowLower:toFloat([least,least])[0],
         highNormalizedDistance:'.09859346',highFormLower:toFloat(lo)[0],highFormUpper:toFloat(hi)[1],highChordLower:toFloat(large)[0]};
}
if(process.argv[1]===fileURLToPath(import.meta.url))console.log(JSON.stringify(exactModel(),null,2));

