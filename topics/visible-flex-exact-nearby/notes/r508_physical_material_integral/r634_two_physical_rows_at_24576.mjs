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
s=exact(s,"obs=Q('.000864')","obs=Q('.00141')");
s=exact(s,"bound(40000)","bound(30000)");
s=exact(s,"mul(6,40000)","mul(6,30000)");
const i=s.indexOf(" let im=Q(0)"),j=s.indexOf(" function tent",i);
if(i<0||j<i)throw Error("root readout");
s=s.slice(0,i)+` const ref=opp?'1.137958':'1.527264',zz=div(1,sub(1,'.000025'));
 const im=mul(exp('.0000635'),area(mul(zz,'.00142'),ref));
 lt(mul('2.011',im),'.0054','physical receiving root strip');
 const deriv=mul('1.031','1.671'),mread=mul(rt(div(mul(2,'1.61','2.23'),mul(m,'.91952'))),pow(deriv,div(5,6)));
`+s.slice(j);

const bytes=readFileSync(process.argv[2]);
if(createHash("sha256").update(bytes).digest("hex")!=="395e8beeb79d5b56c2fb7fe61bd6ebbe34c95f5d809cc07305dd623e247c652a")throw Error("twelve-group original directed prices");
const legs=JSON.parse(bytes).upper;
const io=s.indexOf('beta=max('),ig=s.indexOf(',K0=max(',io);
if(io<0||ig<=io)throw Error('cap coefficients');
s=s.slice(0,io)+`ga=div(mul(q,exp(ht)),mul(wm,'.612')),gd=div(exp(ht),mul(ql,wm,'.612')),
 gt=add(mul(ga,add(1,sq(shear))),gd),
 beta=add(mul(V,sq(l)),div(add(gt,rt(sub(sq(gt),mul(4,ga,gd)))),2))`+s.slice(ig);
s=exact(s,"const deriv=mul('1.031','1.671')","const deriv=mul('1.031',ref,pow(div('1.671',ref),div(mul(zz,'.00142'),'.00384893')))");
s=exact(s,"return tent(cap.kt,l,v);",`return min(tent(cap.kt,l,v),rt(add(div(1,cap.l),div(cap.l,3),mul("1.5",pow(mul(div(cap.kt,6),sq(div(1,mul("2.71828",width)))),div(1,3))))));`);
s=exact(s,'mul(2,Co.mu,sq(diffTent(Co,sub(Aout,ac))),y)','mul(1,Co.mu,diffTent(Co,sub(Aout,ac)),tent(Co.kt,Co.l,opp?302:104),y)');
s=exact(s,'bound(30000)','bound(24576)');
s=exact(s,'mul(6,30000)','mul(6,24576)');
const check=`
function area(r,M){
 const a=div(log(div('1.671',M)),'.00384893');
 return mul(M,div(sub(exp(mul(a,r)),1),a));
}
lt(area('.00234','1.137958'),mul('.0018','1.671'),'uniform velocity paths');
lt(area('.00294','1.137958'),mul('.0024','1.671'),'base coefficient paths');
lt(div('.00294','.957504389'),'.00401975552','old inverse');
const Dm='1.029765052', remain=add('.0009239954796','.00054');
lt(add('.00142','1.5e-9'),div(remain,Dm),'four heads');
const db=sub(mul(Dm,add(1,div('1.5e-9',sub('.00214','.00142')))),1);
lt(db,'.029768','b derivative');lt('.00141',sub('.00142','.0000061'),'current inverse');
const zmax=div(1,sub(1,'.000025'));
lt(mul(zmax,'.00142','1.671','2.011'),'.0072','old physical'); 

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

// Five bands get different absolute barriers. Work in the original congruence.
const ls=[24576,27500,32000,38000,45000,64000,68500,75000,2**19,2**28,2**34];
const D=[5189,2995,2149,1864,1152,1280,951,654,385,85,26].map((t,i)=>{
 const x=div(mul("3.141592",t),ls[i]),y=sq(x);
 return sub(mul(2,ls[i],x,add(1,neg(div(y,6)),div(sq(y),120),neg(div(mul(sq(y),y),5040)))),"2e-8");
});
function fee(i,j){
 if(Math.max(i,j)<9&&Math.min(i,j)<7)return div(BigInt(legs[i+1][j+1]),1n<<160n);
 if(Math.min(i,j)<4)return Q("1e-8");
 const u=div(rawMicros[i-4][j-4],1000000);
 return Math.min(i,j)>=8&&Math.max(i,j)>=9&&Math.abs(i-j)<=1?sub(u,'25.64'):u
}
const ed=Q('.57145548');
const mix=D.map((v,i)=>i<9?Q("1e-8"):i===9?Q(".030001"):add('.640','.030001','.33',div('.561284',3),mul('8.56',rt(div(v,sub(mul('.010',2**32),'4.46')))),mul('5e-8',rt(mul(v,ed)))));
const FF=D.map((v,i)=>D.map((u,j)=>sub(i===j?sub(v,add(i<9?1700:0,i===0?680:i<5?20:0)):0,div(add(fee(i,j),fee(j,i)),2))).concat([neg(mix[i])]));
FF.push([...mix.map(neg),mul('.1',ed)]);
const piv=[];
for(let i=11;i>=0;i--){
 const p=FF[i][i];lt(0,p,"signed twelve-set pivot "+i);piv.push(-at(neg(p)));
 for(let j=0;j<i;j++)for(let k=0;k<i;k++)FF[j][k]=sub(FF[j][k],div(mul(FF[i][k],FF[j][i]),p));
}
const bb=add(mul(T,'.392'),div(mul('1.6',T,'.000601'),mul('1.0019','.242')),div(mul('1.6','1.593','.000001'),mul('.242','.612')));
lt(bb,'.00003','last collar b');
const ders=[0,1].map(i=>{
 const v=mul('1.3',exp(add(mul('1.5','.267336'),bb)),add(div(1,rt(mul(physical(i).mu,T))),div(mul(3,rt(2)),mul('2.71828','.9109')),mul(T,'2.571')));
 lt(v,i?302:104,'endpoint physical height derivative');return at(v)
});
lt(mul(exp('.0000635'),zmax),mul('1.031',sub(1,'.029768')),'derivative inflation');
const rr=mul(pow(div(27501,24577),div(1,6)),exp(neg(mul('.00141',27500-24576))));
const weighted=div(add(div(1,680),div(sq(rr),20)),rt(3));
lt(weighted,'.000858','asymmetric compression');
const corr=arms[1].map(n=>arms[0].map(s=>add(mul(weighted,n.low,s.low),mul(29,add(mul(n.rest,s.low),mul(n.low,s.rest))))));
const m=[['2.81213','2.03288'],['3.81193','1.44229']].map((row,i)=>row.map((x,j)=>sub(x,corr[i][j])));
const b=[['5.36679','5.05416'],['7.04071','5.24862']].map((row,i)=>row.map((x,j)=>add(x,corr[i][j])));
const det=add(mul(m[0][0],m[1][1]),mul(m[1][0],m[0][1])),inv=div(rt(add(...b.flat().map(sq))),det);
const whole=mul(max(29,inv),...arms.map(r=>add(1,mul(29,rt(add(...r.map(v=>sq(v.low))))))));

const displacement=add(mul(1539,'2.85e-9'),mul(14677,'8.242e-11'),mul(38922,'1.744e-12'),mul(38922,'1.415e-14'),'1e-10','1.5e-9');
lt(displacement,'.0000061','growth and foot');
lt(mul('1.031','1.671','1.008','1.977','.00142'),'.0072','root chart');
lt(mul('1.007005','1.977'),'2.011','inverse');
for(const q of corr.flat())lt(q,'.457','four physical charges');
lt('7.6733',det,'determinant');
lt(inv,'1.610','inverse');
lt(whole,25574000,'full product');
return {piv,ders,weighted:at(weighted),arms:arms.map(r=>r.map(o=>[at(o.low),at(o.rest)])),correction:corr.map(r=>r.map(at)),lower:m.map(r=>r.map(y=>-at(neg(y)))),det:-at(neg(det)),inv:at(inv),whole:at(whole)};
`;
console.log(JSON.stringify(new Function("legs",s+check)(legs)));
