import { readFileSync } from 'node:fs';
const file=(tag)=>readFileSync(new URL('./2026-12-07-e68bc6c3-'+tag,import.meta.url),'utf8');
const mid=JSON.parse(file('R539-middle-radial-coefficient-receipt.json'));
const source=file('R539-true-newton-remainder.mjs').replace(/^import .*$/gm,'').split('export function tubeWeakRemainder')[0];
const center={jets:['2.544e-12','1.773e-11','7.171e-13','6.779e-10','1.194e-11','2.198e-11'],energy:'1.68478e-11',param:'1.15899e-11'};
const tube={energy:center.energy,middle:mid.upper.map(()=>center.jets),polar:[0,1].map(n=>{
 const w=n?.009732:.018315,trace=n?1.023e-18:4.125e-18;
 return {jets:Array(240).fill(center.jets),cut:[1.00001*Number(center.jets[1])/w,1.00001*Number(center.jets[2])/w,1.00001*138**1.5*trace/w**2]};
})};
function buildWeak(source,radius,center){
 const once=(s,a,b)=>{if(s.split(a).length!==2)throw Error(a);return s.replace(a,b);};
 let s=source;
 const fix=(a,b)=>{s=once(s,a,b);};
 fix("q(m===3?'1.031':'1.073')","q('1.287')");
 fix("q('1001.1')","q('"+(radius+1)+".1')");fix('q(1001)','q('+(radius+1)+')');fix('q(1998)','q('+(2*(radius-1))+')');
 fix("q(b?'.00000722':'.0000690')","q(b?'7.38e-15':'3.42e-13')");
 fix("const complexFee=div(mult(q('.24'),Pprime),q("+2*(radius-1)+"));","const complexFee=div(mult(q('.24'),Pprime),q("+2*(radius-1)+"));");
 fix("add(q('.00131'),div(mul(q('"+(radius+1)+".1'),A),mul(q('.633'),q('2.06'))))","add(q(b?'.00016':'.00123'),div(mul(q('"+(radius+1)+".1'),A),mul(q(b?'.633':'.9975'),q('2.06'))))");
 fix("const primitive=mul(q(2),ps,dD),drift=mult(q('.00002'),ha);",[
 "const B=tube.polar[b].jets[0].map(q),dwCut=add(mul(q(2),B[0]),mul(q('2.0001'),g,q('2.56')),",
 "mul(q('1.0001'),add(mul(q(2),p0,B[1]),mul(q(2),a0,B[2]),sq(B[1]),sq(B[2]))));",
 "const ds=mul(q('1.0001'),add(mul(q('.156'),B[4]),mul(q('.0111'),add(mult(q('2.00002'),g),mul(q('1.5002'),q('1.588'),dwCut)))));",
 "const leadVariation=mul(div(mult(W2,A),q(3)),add(dD,mul(q('.14'),div(Pprime,W2))));",
 "const primitive=add(mul(q(2),ps,dD),leadVariation),drift=mult(ds,ha);"].join('\n'));
 fix('eta=div(E,q(16))','eta=div(q(center.param),q(16))');
 fix('let op=0n,mass=0n','let densitySquared=0n,op=0n,mass=0n');

 s=once(s,'mass=mx(mass,mul',[
 "const dx=add(mul(q('1.0001'),add(hss,mult(mb,add(p0,hp)))),mul(q('2.0001'),gm,q(23)));",
 "const dc=add(mul(q('1.0001'),add(hcc,mult(mb,add(p0,hp)))),mul(q('2.0001'),gm,q(35)));",
 "const dm=add(mul(q('1.0001'),add(hm,mult(mb,add(a0,ha)))),mul(q('2.0001'),gm,q(5)));",
 "const dK=add(dk,mul(q('2.0001'),gm,K)),nf=mul(q('1.0002'),sq(w),add(mult(d,dx),mult(x,dc),mul(q(2),s,dm),mul(j,add(mult(dx,dc),sq(dm),mult(q('4.425'),dK),mult(K,dw)))));",
 "const dn=add(nf,mul(q('.00001'),add(mult(q('2.001'),gm),rel)));densitySquared+=mult(len,sq(dn));",
 "mass=mx(mass,mul"].join('\n'));
 s=once(s,'const small=mul','const directDensity=div(mul(root(densitySquared),add(mul(q(3),iw0,q(center.jets[0])),mul(gm,shape))),q(2)); const dens=directDensity<fourth?directDensity:fourth; const small=mul');
 s=once(s,'total=add(first,second,third,fourth,small','total=add(first,second,third,dens,small');
 s=once(s,'unprojectedDensityVariation:show(fourth)','unprojectedDensityVariation:show(dens)');
 return Function('center',s+'\nreturn quote;')(center);
}

console.log(JSON.stringify(buildWeak(source,1000000,center)(46,mid,{},tube)));
