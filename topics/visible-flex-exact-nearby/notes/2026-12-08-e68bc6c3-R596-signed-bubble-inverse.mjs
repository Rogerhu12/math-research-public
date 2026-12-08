import {readFileSync} from 'node:fs';
import {I,U,Z,add,sub,mul,div,sq,sqrt,cd,ONE,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {currentCompactBankTape} from './2026-12-08-e68bc6c3-R596-compact-signed-bank-radius.mjs';
const read=n=>readFileSync(new URL(n,import.meta.url),'utf8');
const md=JSON.parse(read('./2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json'));
const rows=currentCompactBankTape(md,read('./2026-12-07-e68bc6c3-R539-middle-radial-jet-prices.mjs'));
export function schedule(layout=false){
const T=(...v)=>v.map(I).reduce(mul,U),A=(...v)=>v.map(I).reduce(add,Z),D=(a,b)=>div(I(a),I(b)),upper=x=>x[1],lower=x=>x[0],up=x=>toFloat(x)[1],low=x=>toFloat(x)[0];
let number=0,minLo=I(1e6),maxHi=Z,maxCond=Z,maxDelta=Z;const retained=[];
for(const [l,r,dc,ds,dg,dv] of rows){
 const c=(l+r)/2,i=md.groups.findIndex((a,j)=>a<=c&&md.groups[j+1]>=c);if(i<0)throw Error('group not found');
 let z=md.upper[i];if(i===56)z=z.map((v,k)=>Math.max(v,[2.588,.09,.77,1.13,.34,.14,60,1.594,.633,.391,2.42,.815,.894,.146,.035,.0181][k]));const t=z.map(x=>A(T(x,'1.000000000002'),'1e-15'));
 const dlo=sub(D(1,t[0]),I(dc)),dhi=A(t[12],dc),sm=A(t[13],ds),gm=A(t[14],dg),vm=A(T(2,t[15],sq(t[7]),t[11]),dv);
 let used=false;for(let p=13;p<=20;p++){
  const h=D(1,2**p),q=D(h,'3.14159'),b=T(61440,q),loss=A(T(2,sm,b),T(gm,sq(b)),T(vm,sq(q)));
  if(upper(T(2,loss))>lower(dlo))continue;
  const lo=sub(dlo,loss),hi=add(dhi,loss),k=D(hi,lo);
  number+=Number(cd(sub(I(r),I(l))[1]*BigInt(2**p),ONE));if(lo[0]<minLo[0])minLo=lo;if(hi[1]>maxHi[1])maxHi=hi;if(k[1]>maxCond[1])maxCond=k;
  const e=A(dc,T(2,ds,b),T(dg,sq(b)),T(dv,sq(q)));if(e[1]>maxDelta[1])maxDelta=e;retained.push(layout ? [l,r,p,low(lo),up(hi),dc,ds,dg,dv,up(dhi),up(sm),up(gm),up(vm)] : [i,p,low(lo),up(hi),up(k),up(e)]);used=true;break;
 }
 if(!used)throw Error('no local contraction');
}
const rt=sqrt(maxCond),rate=D(sub(rt,U),add(rt,U));let er=rate;for(let p=0;p<6;p++)er=sq(er);
return {number,min:low(minLo),max:up(maxHi),condition:up(maxCond),maxDelta:up(maxDelta),cheb64:up(T(2,er)),section:retained.find(row=>row[0]===41),table:retained};
}
const T=(...v)=>v.map(I).reduce(mul,U),A=(...v)=>v.map(I).reduce(add,Z),D=(x,y)=>div(I(x),I(y)),out=x=>toFloat(x)[1];
let leb=D(1417,4096);for(let j=1;j<=2048;j++){const a=D(2834,4096),b=D(2,2*j-1);leb=add(leb,a[1]<b[1]?a:b);}
if(leb[1]>=I('8.63')[0])throw Error('angular interpolation envelope');
const a=schedule(),q=D(1,T(65536,'3.14159')),v=T(61440,q);
const eps=['1.194552976e-9','3.030126951e-10','1.276933757e-10','5.747312517e-11'].map(x=>T('8.63',x));
const bank=A(eps[0],T(2,v,eps[1]),T(sq(v),eps[2]),T(sq(q),eps[3]),'3e-16');
const er=A(bank,a.section[5]),lo=sub(I(a.section[2]),er),hi=add(I(a.section[3]),er),cond=D(hi,lo),r=sqrt(cond);
let t=D(sub(r,U),add(r,U));for(let j=0;j<6;j++)t=sq(t);const cheb=T(2,t),defect=A(cheb,D(T(A(1,cheb),er),lo));
if(a.number>214044||a.condition>=13.735656||out(er)>=6.462374e-7||out(defect)>=2.962211e-6)throw Error('bubble gates');
const {table,...summary}=a;console.log(JSON.stringify({...summary,bank:out(bank),combined:out(er),polynomialDefect:out(defect),lebesgue:out(leb)}));
