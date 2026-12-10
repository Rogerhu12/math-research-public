// R634. Run with node from this file's directory or by its absolute pathname.
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const p=readFileSync(new URL('../2026-12-10-e68bc6c3-R634-two-physical-coordinates-through-all-exterior-histories.mjs',import.meta.url),'utf8');
if(createHash('sha1').update('blob '+Buffer.byteLength(p)+'\0').update(p).digest('hex')!=='24db22845e5b63de165a9561db383aaf440d375e')throw Error('physical source digest');
function exact(s,a,b){if(s.split(a).length!==2)throw Error('source mismatch '+a);return s.replace(a,b)}
let s=p.split('function main')[0];
for(const [a,b] of [
 ["'.0023625'","'.00264'"],["'.7654'","exp(neg(side?'.100':'.168'))"],
 ["Q(opp?'.0017452':'.0017441')","sub(Aout,'.00004')"],
 ["mul(13000000,P)","mul(side?975000:321000,P)"],
 ["lt(64,P,","lt(rt(add(sq(P),8192)),mul('1.04',P),"],
 ["mul(6,45000)","mul(6,40000)"],
 ["bound(45000)","bound(40000)"]])s=exact(s,a,b);
const check=`
const h=mul('1.561','.0017'),T='.00002',r='.024495',f='.000001';
lt(add('.255926759',h,log(div('.919528','1.007003'))),'.168','S-clock');
lt(add('.006101509',h,log(div('1.007005','.919527'))),'.100','N-clock');
const x=mul(50,'3.141593','.0063');
lt('.0026464',div(mul('.0063',add(1,neg(div(sq(x),6)),div(sq(sq(x)),120),neg(div(mul(sq(x),sq(sq(x))),5040)))),mul('1.977','1.017')),'image height');
lt(mul('.79',pow('7.278','1.5'),'1.561'),25,'outer F');
lt(mul(pow('4.014875e-8',div(29,32)),pow(25,div(3,32))),f,'actual F');
lt(mul(pow('.775490','.58'),pow('13.434','.42')),'2.571','tilt');
lt(add('.232',div(mul('1.6','.344883'),mul('1.0019','.242')),div(mul('1.6','1.593',f),mul('.242','.612'))),'2.51','b');
lt(mul(div('1.017','.242'),add(mul(2,'.344883'),div(mul(3,sq('1.593'),f),'.612'))),'2.90','B');
const g=div(exp(add(mul('1.5','.267336'),'2.51',mul('2.571',add('.734',mul(r,T))),div(add(div('2.9','1.3'),div(mul('1.561','1.3'),'.9109')),2))),'.85');
for(const i of [0,1]){
 const v=i?703:231;
 lt(div(mul('.396','6.092','1.926'),rt(mul(T,physical(i).mu))),v,'positive variation');
 lt(mul(v,g),i?932178:306306,'joint energy');
 lt(mul('1.04',v,g),i?975000:321000,'named energy')
}
const arms=[0,1].map(e=>realNorm(e).rows.map((row,j)=>traceNorm(e,j+2,row[1])));
const corr=arms[1].map(n=>arms[0].map(s=>add(mul('.002489',n.low,s.low),mul(29,add(mul(n.rest,s.low),mul(n.low,s.rest))))));
const m=[['2.81213','2.03288'],['3.81193','1.44229']].map((row,i)=>row.map((x,j)=>sub(x,corr[i][j])));
const b=[['5.36679','5.05416'],['7.04071','5.24862']].map((row,i)=>row.map((x,j)=>add(x,corr[i][j])));
const det=add(mul(m[0][0],m[1][1]),mul(m[1][0],m[0][1])),inv=div(rt(add(...b.flat().map(sq))),det);
const whole=mul(max(29,inv),...arms.map(r=>add(1,mul(29,rt(add(...r.map(v=>sq(v.low))))))));
for(const q of corr.flat())lt(q,'.889316','two-sided correction');
lt("4.59594",det,"signed");lt(inv,"2.861","inverse");lt(whole,16773000,"all");
return {arms:arms.map(r=>r.map(o=>[at(o.low),at(o.rest)])),correction:corr.map(r=>r.map(at)),lower:m.map(r=>r.map(y=>-at(neg(y)))),det:-at(neg(det)),inv:at(inv),whole:at(whole)};
`;
console.log(JSON.stringify(new Function(s+check)()));
