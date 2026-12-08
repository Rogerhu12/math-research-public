/* Same R590 branch, two exact nonlinear cap graphs, constant high-mode extension scales. */
import {readFileSync} from 'node:fs';
import {I,U,Z,div,mul,sub,add,sq,sqrt,scale,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const prod=(...xs)=>xs.reduce(mul,U),sum=(...xs)=>xs.reduce(add,Z);
const read=n=>readFileSync(new URL('./2026-12-07-e68bc6c3-'+n,import.meta.url),'utf8');
// argv[2] is exactly rowsForLocked47 exported by the original R590 checker.
const original=JSON.parse(readFileSync(process.argv[2],'utf8'));

function high(side){
 const e=div(U,I(4096)),K=I(64),q=I(141),k=prod(e,K),w=I(side?'.009734':'.018316'),a=I(side?'9.401417e-11':'7.138424e-11'),b=I(side?'1.326e-8':'1.010e-8'),u=I('1.002'),L=div(k,q),f=exp(mul(u,L)),w2=sq(w),j=div(U,prod(I('4.4'),sqrt(I('4.4'))));
 const v=prod(I('.082'),L,w2,a),p=prod(f,w,a),ha=prod(f,w,I('.082'),L,b);
 const ss=prod(sq(f),sum(prod(I(8),div(add(a,b),k)),mul(u,a))),sm=prod(sq(f),b,add(U,prod(u,I('.082'),L))),cc=prod(sq(f),sum(prod(I('.082'),k,b),mul(u,a)));
 const dw=sum(scale(v,2),prod(I('3.032'),p),sq(p),prod(I('1.032'),ha),sq(ha));
 const dJ=div(prod(I('1.5'),j,dw),I('4.4')),dD=sum(mul(j,cc),mul(I('2.881'),dJ)),D=sum(mul(I(side?'.15':'.23'),I(side?'.000144':'.001211')),mul(I(side?'.07':'.785'),L),dD,I('4e-10'));
 const S=mul(j,add(I(side?'.000704':'.00951'),sm)),G=mul(j,add(I('2.951'),ss));
 const strong=sum(mul(D,ss),prod(I(2),S,sm),mul(G,cc),prod(I('2.521'),j,dw));
 const cut=prod(I(side?'.15':'.23'),I(side?'.00015':'.00122'),a);
 const normP=sqrt(div(I(4),I(63))),normV=sqrt(div(U,I(495))); 
 const ux=mul(k,normV),eRad=sum(mul(D,normP),mul(S,ux)),eAng=sum(mul(S,normP),mul(G,ux)),eVal=prod(I('.01'),div(ux,q));
 const effect=prod(sqrt(k),sqrt(sum(sq(eRad),sq(eAng),sq(eVal)))),highDP=I(side?'.003751':'.022036');
 const amp=side?prod(div(I('2.47'),I(16)),sum(prod(I('.596'),w),prod(highDP,I('2.22')))):Z;
 const field=mul(effect,highDP), drive=prod(effect,w2,div(a,sqrt(q)));
 const dA=sum(mul(j,add(ss,sm)),mul(I('2.97'),dJ)),df=sum(prod(I('2.881'),ss),prod(I('2.95'),cc),prod(I('.022'),sm),mul(ss,cc),sq(sm),prod(I('2.52'),dw)),dv=prod(sq(mul(w,f)),sum(mul(I('5.04'),dJ),prod(I(3),div(j,I('4.4')),df),prod(I('7.5'),I('.000141'),div(j,sq(I('4.4'))),dw)));
 return {L,k,frame:[v,p,ha,ss,sm,cc],dw,D,S,G,strong,cut,field,effect,amplitude:mul(effect,amp),drive,dA,df,dv};
}
function incrementalPositive(outerSource,strongSource,co,original,side,extra,reportedStrong,reportedCut){
 const qsrc=outerSource.replace(/^import .*$/gm,'').replaceAll('export ','').split('if(process.argv')[0];
 function once(s,a,b){if(s.split(a).length!==2)throw Error(a);return s.replace(a,b)}
 // Isolate the difference of the original linear positive maps, keeping their exact kernels.
 let st=once(qsrc,'const cut=capForcing(m,north,E,shell,restored);','const cut={total:0n,angular:0n};');
 st=once(st,'mult(qf,add(F,loads&&!hom?q(loads.strong[i]):0n))','mult(qf,loads&&!hom?q(loads.strong[i]):0n)');
 const core=Function(st+'\nreturn polarDirectionalRows')(),ns=strongSource.replace(/^import .*$/gm,'').replaceAll('export ','').split('if(process.argv')[0];
 const {q,show,mul,add,div,normalizedStrong}=Function(ns+'\nreturn {q,show,mul,add,div,normalizedStrong};')();
 const north=!!side,N=240,d=new Array(N).fill('0'),O=original.polar[side],T=q(north?'3.0599999999':'2.3999999999'),e=q('0.000110815603'),E=q('3.2e-11'),constant=['.156','.668','.603','.0111',north?'2.51':'.997'].map(q),r=O.jets[0],enlarged=r.slice();
 enlarged[3]=show(add(q(r[3]),q(extra)));
 const F=q(reportedStrong),dn=q(normalizedStrong(enlarged,constant,E,false))-q(normalizedStrong(r,constant,E,false))+3n;
 d[0]=show(add(dn,div(mul(F,e,q(N)),T)));
 const answer=core(co,46,north,{energy:'0',cut:reportedCut,strong:d});
 // Monotone nonlinear upper numerator in the confirmed affine jet perturbation: qf=4.481,6.989 on first cell.
 const direct=mul(q('9.644'),q(north?'6.989':'4.481'),F);
 answer.jets[0][3]=show(add(q(answer.jets[0][3]),direct));
 const exp=[['2.544e-12','.000001792'],['1.773e-11','.000056940'],['7.171e-13','.000000639'],['6.779e-10','.0139860'],['1.194e-11','.000128216'],['2.198e-11','.000017180']].map(([x,y])=>add(q(x),mul(q(y),q('3e-7'))));
 const ce=(side?[['1.570e-12','.000007135'],['2.629e-14','5.720e-11'],['9.642e-14','1.716e-10'],['2.167e-10','.000985']]:[['1.996e-12','.00000635'],['3.055e-14','7.478e-10'],['1.499e-13','2.244e-9'],['2.755e-10','.000877']]).map(([x,y])=>add(q(x),mul(q(y),q('3e-7'))));
 let jet=0,cut=0,where=[],all=[];
 for(let i=0;i<N;i++)for(let j=0;j<6;j++){const b=q(O.jets[i][j])-exp[j],exc=i===0&&j===3?q(extra):0n;
 const ratio=Number(show(div(add(mul(q('.887'),b),q(answer.jets[i][j])),b+exc-q('4e-25'))));
 if(ratio>jet){jet=ratio;where=[i,j]};if(i===0)all.push(ratio)}
 for(let j=0;j<4;j++){const y=q(O.cut[j])-ce[j]; cut=Math.max(cut,Number(show(div(add(mul(q('.887'),y),q(answer.cut[j])),y-q('4e-25')))));}
 return {side,jet:jet*(1+1e-12),cut:cut*(1+1e-12),worst:where,first:all,dn:show(dn),deltaCut:answer.cut};
}
function posterior(){let X=I('2.310981e-7'),parts=[];
for(let i=0;i<9;i++){
 const mix=(a,b)=>sum(I(a),prod(X,I(b)));
 const H=mix('1.684775e-11','1.236587e-5'),lift=mix('1.157172e-15','7.824341e-9');
 const r=mix('1.963938e-17','1.473344e-11'),beta=mix('3.774255e-19','2.827149e-12'),amp=mix('1.158981e-11','8.860658e-6');
 const V=sum(I('4.954e-14'),lift,prod(I(209199),sum(prod(I('1.000461'),r),beta,prod(I('1.000461'),I('4.283e-8'),amp),prod(I('1.60320e-7'),add(H,lift)),prod(I('.000128'),lift),prod(X,I('1.361487502e-11')),prod(I('4.807519481e-7'),H),I('9.491e-19'))));
 const E=add(H,V), next=div(sum(I('2.535e-10'),prod(I('31.509222160'),E)),I('.00517906290'));
 if(i===8) parts=[X,E,V,next];X=next;
}
return parts.map(x=>toFloat(x)[1]);}
function negativeRecovery(){
 const j=I('2.006'),G=I('2.065'),D=I('3.213'),M=I('.422'),u=I('.392'),w=I('1.701'),iw=I('1.019'),di=I('4.35'),F=I('.0015'),W=I('.629'),K=I('1.005'),P=I('1.515'),A=I('.515'),n=I(138),g=I('1.235'),gp=I(14),gpp=I('2500'),length=I('1.85');
 const kf=add(K,div(prod(I('1.5'),F),W)),Jk=prod(j,kf);
 const rp=prod(di,sum(prod(u,add(D,G)),prod(I(2),w,P,Jk),prod(I(2),M,n)));
 const ra=prod(di,sum(prod(n,G),prod(I(2),u,M),prod(I(2),w,A,Jk))),rv=prod(di,I(2),sq(w),Jk);
 const xx=add(prod(I(2),g,I('9.154')),prod(gp,P)),mm=add(prod(I(2),g,I('1.144')),prod(gp,A)),cc=add(prod(I(2),g,I('8.61')),prod(gp,P)),kw=add(prod(I(2),g,K),gpp);
 const rEta=div(prod(di,sq(w),sum(prod(I(2),g,j,F),prod(D,xx),prod(I(2),M,mm),prod(G,cc),prod(j,I('4.427'),kw),prod(I(2),g,Jk,add(sq(P),sq(A))))),I(16));
 const rk=prod(di,sq(w),I(11)),R=sqrt(sum(sq(rp),sq(ra),sq(rv),prod(length,add(sq(rEta),sq(rk))))),p= sqrt(add(div(U,length),prod(I(2),R)));
 const d=I('4.954e-14'),v=prod(I('1.000008'),sqrt(I(93))),angle=prod(I('.707108'),sqrt(I(2*Array.from({length:46},(_,i)=>3*(i+1)).reduce((a,b)=>a+b,0)))),angle2=prod(I('.707108'),sqrt(I(2*Array.from({length:46},(_,i)=>(3*(i+1))**3).reduce((a,b)=>a+b,0)))),slopeAngular=sqrt(I(2*Array.from({length:46},(_,i)=>(3*(i+1))**2).reduce((a,b)=>a+b,0)));
 const acc=sum(prod(rp,p),prod(ra,I('.707108'),sqrt(n)),prod(rv,I('1.000008')),sqrt(add(sq(rEta),sq(rk))));
 return Object.fromEntries(Object.entries({rp,ra,rv,rEta,rk,R,p,jet:[v,prod(iw,sqrt(I(93)),p),prod(iw,angle),prod(sq(iw),sqrt(I(93)),add(acc,mul(u,p))),prod(sq(iw),sum(prod(slopeAngular,p),prod(u,angle))),prod(sq(iw),sum(angle2,prod(u,sqrt(I(93)),p)))].map(x=>mul(x,d))}).map(([k,x])=>[k,k==='jet'?x.map(z=>toFloat(z)[1]):toFloat(x)[1]]));
}
const prices=[0,1].map(high), number=x=>toFloat(x)[1];
const polar=prices.map((r,side)=>incrementalPositive(read('R539-outer-polar-green-prices.mjs'),
 read('R539-nonlinear-radial-degree.mjs'),JSON.parse(read('R539-outer-polar-coefficient-receipt.json')),
 original,side,'1.5e-7',side?'2.392e-10':'1.954e-9',side?'2.116e-15':'2.004e-14'));
for(let i=0;i<2;i++){
 if(number(prices[i].strong)>[1.953e-9,2.392e-10][i]||number(prices[i].cut)>[2.004e-14,2.116e-15][i]||
 Math.max(polar[i].cut,polar[i].jet)>[.894845,.888024][i])throw Error('positive continuation domain');
}
const totals=(()=>{const extra=I('1.5e-7'), lowAngular=prod(I('.157'),I('1.000001'),extra),scalarOld=I('5e-8');
const tr=I('1.000009'),oldEta=I('2e-11'),K=I(209199),s=high(0),n=high(1),both=(a,b)=>sqrt(add(sq(a),sq(b)));
const dFixed=sum(n.dA,I('7.1e-9'),I('4e-10'),oldEta,scalarOld),lifted=sum(mul(tr,both(s.field,n.field)),n.amplitude);
const fee=add(dFixed,lifted),M=div(K,sub(U,mul(K,fee))),f=both(s.drive,n.drive),speed=mul(M,f);
const E=add(I('2.989e-11'),speed),xi=div(sum(I('2.535e-10'),prod(I('31.509222160'),E)),I('.00517906290'));
return Object.fromEntries(Object.entries({lowAngular,dFixed,lifted,fee,M,f,speed,E,xi}).map(([k,x])=>[k,toFloat(x)[1]]));})();
const mid=JSON.parse(read('R539-middle-radial-coefficient-receipt.json')),outer=JSON.parse(read('R539-outer-polar-coefficient-receipt.json'));
let source=read('R568-complete-positive-graphs.mjs');
source=source.slice(source.indexOf('const sum='),source.indexOf('export function')).replace("I('1.681389e-9')","I('3.2e-11')").replace("mul(I('1.25'),I(x))","I(x)").replace("i===56,I('1.235')","false,I('1.235')");
const Q={I,U,Z,div,mul,sub,add,sq,sqrt,scale,exp,toFloat};
const natural=Function(...Object.keys(Q),source+'\nreturn natural')(...Object.values(Q));
const ground=natural(mid,outer,{jets:original.middle,s:original.polar[0].jets,n:original.polar[1].jets},
 {field:(_,side,where)=>where==='near'?prices[side].frame.map((a,i)=>i===3?add(a,I('1.5e-7')):a):Array(6).fill(Z),
 amplitude:div(I('3.2e-11'),I(16)),robin:[1.719,1.399],force:.00015});
if(ground.summary.some(x=>x.T>=.005)||totals.M>=392015||totals.speed>=4.954e-14)throw Error('weak gate');
console.log(JSON.stringify({uniform:totals,posterior:posterior(),sameControl:negativeRecovery(),polar:polar.map(x=>[x.jet,x.cut]),ground:ground.summary.map(x=>[x.F,x.T]),robin:ground.robin}));