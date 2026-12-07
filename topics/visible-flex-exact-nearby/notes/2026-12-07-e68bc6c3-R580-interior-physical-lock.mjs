/* Certified price of the fixed moderate shell at the physical R497 reference. */
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
const own='./2026-12-07-e68bc6c3-';
function read(name){return readFileSync(new URL(own+'R539-'+name,import.meta.url),'utf8');}
function digest(s){return createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0').update(s).digest('hex');}
function kernel(name,sha){
 const s=read(name+'.mjs');if(digest(s)!==sha)throw Error(name);
 return s.split('\n').filter(l=>!l.startsWith('import ')).join('\n').replaceAll('export ','').split('if(process.argv')[0];
}
function once(s,a,b){if(s.split(a).length!==2)throw Error(a);return s.replace(a,b);}
function support(){
 const U=10n**42n,ceil=(a,b)=>(a+b-1n)/b;
 const q=x=>{const [a,p='0']=String(x).split('e'),[b,c='']=a.split('.'),e=Number(p)-c.length, n=BigInt((b||'0')+c);return e>=0?n*10n**BigInt(e)*U:ceil(n*U,10n**BigInt(-e));};
 const sum=(...a)=>a.reduce((x,y)=>x+y,0n),m=(...a)=>a.reduce((x,y)=>ceil(x*y,U),U),d=(x,y)=>ceil(x*U,y),sq=x=>m(x,x);
 const rt=x=>{let l=0n,h=x>U?x:U;while(h>l+1n){const t=(l+h)/2n;if(t*t>=x*U)h=t;else l=t}return h;};
 const u=q('.391'),p=q('2.096'),a=q('.1781'),A=q('2.32'),A1=q('.789'),A2=q('3.132'),w=q('1.594'),iw2=sq(q('.633')),W=q('1.1488'),J=q('.815'),C=q('1.097'),M=q('.1781'),X=q('.0401'),D=q('.894'),K=q('.0181'),v=q('2.213'),n=q(72),B=q('1.000008'),L=d(q(7),q(2048)),ell=q('.01418'),xi=q('1e-6');
 const g=m(sq(L),xi),gp=m(L,xi),ee=m(q('2.000001'),g),dv=m(g,A),dp=m(gp,A),da=m(g,A1);
 const dw=sum(m(q(2),dv),m(ee,q('2.56')),m(U+ee,iw2,sum(m(q(2),p,dp),sq(dp),m(q(2),a,da),sq(da))));
 const hj=(H,b)=>sum(m(ee,U+H),m(U+ee,iw2,b));
 const dc=hj(C,sum(m(g,A2),m(u,gp,A),m(gp,p))),dm=hj(M,sum(m(gp,A1),m(u,g,A1),m(gp,a))),dx=hj(X,sum(m(xi,A),m(u,gp,A),m(gp,p)));
 if(W-dw<=q('1.1487'))throw Error('W margin');
 const dj=d(m(q('1.50001'),J,dw),q('1.1487'));
 const dd=sum(m(J,dc),m(C+dc,dj)),ds=sum(m(J,dm),m(M+dm,dj)),dg=sum(m(J,dx),m(X+dx,dj));
 const dk=sum(m(ee,K),m(U+ee,xi,iw2)),N=sum(q('1.882e-7'),m(J,q('1.885e-9')));
 const dp0=sum(m(q(2),sum(m(K,sq(w),dj),m(J+dj,xi))),m(q(3),sq(w),sum(d(N,q('1.1487')),m(q('.000001'),sum(d(ee,q('1.1487')),d(dw,q('1.319')))))));
 const op=sum(dd,m(q(2),ds,B,rt(m(n,ell))),m(sq(B),ell,sum(m(n,dg),dp0)));
 const d1=sum(m(dd,p),m(D+dd,dp),m(ds,a),m(m(J,M)+ds,da));
 const d2=m(q(2),sum(dg,dd,m(q(2),sum(m(K,J,dv),m(K,v+dv,dj),m(J+dj,v+dv,dk)))));
 const val=m(sq(w),sum(d2,m(N,sum(q(2),d(q('7.68'),q('1.1487')))),m(q('.000003'),sum(d(sum(m(q(2),dv),dw),q('1.1487')),d(m(q('2.56'),dw),q('1.319')))),m(ee,q(150))));
 const et=d(sum(m(rt(ell),q('22.87'),d(dw,q('2.46'))),m(ell,B,sum(m(q('22.87'),d1),m(q('1.234'),val)))),q(16));
 const strong=sum(m(q('1.885e-9'),J),m(xi,iw2,sum(q('.008768'),q('.0000002'),m(L,sum(q('1.02551'),q('.000218'))),m(sq(L),sum(q('2.209'),q('.001117'))))));
 if(rt(sum(sq(op),sq(et)))>=q('.00000090')||strong>=q('6.5e-9'))throw Error('support failed');
 return {field:Number(op)/1e42,amplitude:Number(et)/1e42,strong:Number(strong)/1e42};
}
export function lockedTube(recover=false,includeRows=false){
 const source=readFileSync(new URL(own+'R570-original-twenty-five-mode-degree.mjs',import.meta.url),'utf8');
 if(digest(source)!=='30e707b0de51d2ecb511e657b17096f253b50920')throw Error('reference identity');
 let s=source.slice(source.indexOf('function once'),source.indexOf('if(process.argv[1]')).replace('export function price','function price');
 s=once(s,"const mid=JSON.parse(read('middle-radial-coefficient-receipt.json'));","const mid=JSON.parse(read('middle-radial-coefficient-receipt.json'));mid.upper[56]=mid.upper[56].map((v,j)=>Math.max(v,[2.588,.09,.77,1.13,.34,.14,60,1.594,.633,.391,2.42,.815,.894,.146,.035,.0181][j]));");
 s=once(s,"const loads={energy,strong:Array(96).fill('0')},","const loads={energy,strong:Object.assign(Array(96).fill('0'),{56:'6.5e-9'})},");
 s=once(s,"base,{reference:'0'}","base,{reference:'0',extraStrong:{56:'6.5e-9'}}");
 s=once(s,"let s=once(weak,","const weakShell=once(weak,\"const small=mul(q('.00001')\",\"const small=mul(q('.0001')\");let s=once(weakShell,");
 s=once(s,"const amount=q(energy)-mul(q('28190'),q(r.rawWeak.total));","const amount=q(energy)-mul(q('29400'),q(r.rawWeak.total));");
 s=once(s,'return {energy,scale,admissibleRawFirstResponse:',"const band=base.middle.filter((_,i)=>mid.groups[i]<6.23094&&mid.groups[i+1]>4.6714);const max=a=>a[0].map((_,j)=>Math.max(...a.map(r=>Number(r[j])))*Number(scale)*(1+2e-13));return {band:max(band),all:max([...base.middle,...base.polar.flatMap(d=>d.jets)]),energy,scale,admissibleRawFirstResponse:");

 if(recover){
  const at=s.indexOf('strong+`'), end=s.indexOf('`)(middleRows,polarRows,weakRow(radius))',at);
  if(at<0||end<=at)throw Error('recovery specialization');
  const body="\n return function(mid,out,energy,scale,base){\n const scaleRows=(rows,k)=>rows.map(r=>scaled(r,k));\n let tube={middle:scaleRows(base.middle,q(scale)),polar:base.polar.map(d=>({jets:scaleRows(d.jets,q(scale)),cut:scaled(d.cut,q(scale))}))};\n let E=q('7.017e-11'),xi=q('3.594e-7');const series=[];\n for(let iter=0;iter<4;iter++){\n const density=mul(xi,q('.00494')); // extra FJ beyond the shell-free source\n const rec=estimate(24,mid,out,show(E),'1',tube,{reference:'0',extraStrong:{56:show(density)}});\n const pair=(a,b)=>a.map((r,i)=>r.map((x,j)=>show(q(x)<q(b[i][j])?q(x):q(b[i][j]))));\n tube={middle:pair(tube.middle,rec.next.middle),polar:tube.polar.map((d,i)=>({jets:pair(d.jets,rec.next.polar[i].jets),cut:pair([d.cut],[rec.next.polar[i].cut])[0]}))};\n const den=U-mul(q('28190'),q('1.3e-6'));\n const e0=div(q('2.184060e-11')+mul(q('28190'),q(rec.rawWeak.total)),den);\n const slope=div(q('5.392917e-5')+mul(q('28190'),q('1.435e-10')),den);\n const nextxi=div(q('2.535e-10')+mul(q('22.912'),e0),q('.00517906290')-mul(q('22.912'),slope));\n xi=xi<nextxi?xi:nextxi;const e=e0+mul(xi,slope);E=E<e?E:e;\n const all=[...tube.middle,...tube.polar.flatMap(d=>d.jets)],band=tube.middle.filter((_,i)=>mid.groups[i]<6.23094&&mid.groups[i+1]>4.6714);\n const peak=(rows)=>rows[0].map((_,j)=>show(rows.map(r=>q(r[j])).reduce(mx)));\n series.push({energy:show(E),width:show(xi),weak:rec.rawWeak.total,south:tube.middle[33],north:tube.middle[56],band:peak(band),all:peak(all),cut:tube.polar.map(d=>d.cut),cap:rec.rawWeak.cap.map(c=>c.Pprime)});\n }\n return FINAL_RECOVERY;\n };".replace('FINAL_RECOVERY',includeRows?'{series,rows:tube}':'{series}');
  s=s.slice(0,at)+"strong.replace('return {m,energy,scale,fieldAfterInverse:','return {next:{middle:mr,polar:pr},m,energy,scale,fieldAfterInverse:')+`"+body+s.slice(end);
 }
 const r=Function('kernel','read',s+'\nreturn price;')(kernel,read)('1.1e-10','1.17',9000);
 if(recover)return r;
 if(Number(r.weak)>=8.838e-16||Number(r.admissibleRawFirstResponse)<=8.286e-11)throw Error('degree face');
 return {support:support(),...r};
}
if(process.argv[1]===fileURLToPath(import.meta.url))console.log(JSON.stringify(lockedTube(process.argv.includes('--recover'),process.argv.includes('--rows'))));
