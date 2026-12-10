/** Directed positive estimates on the complete turn collar. All fixed-point
 * operations on nonnegative decimals round upwards at 60 decimal places. */
const SCALE=10n**60n;
function R(x){if(typeof x==='bigint')return x;const [a,b='']=String(x).split('.');if(!/^[0-9]*$/.test(a+b)||b.length>60)throw Error('decimal');return BigInt((a||'0')+b.padEnd(60,'0'));}
const sum=(...x)=>x.map(R).reduce((a,b)=>a+b,0n);
const ceil=(a,b)=>(a+b-1n)/b;
const mul=(...x)=>x.map(R).reduce((a,b)=>ceil(a*b,SCALE),SCALE);
const div=(a,b)=>ceil(R(a)*SCALE,R(b));
function sqrt(x){let n=R(x)*SCALE;if(!n)return 0n;let h=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const t=(h+n/h)/2n;if(t>=h)return h*h===n?h:h+1n;h=t;}}
const lt=(a,b)=>{if(R(a)>=R(b))throw Error('strict price');};
const l=R('.005999'),L=R('.0029995'),s=R('.00000050'),r=div(s,16),u=R('.391');
const K0=R('10.230'),beta=R('30.639'),crc=R('.22269789');
const expH=R('1.12'),q=R('1.007005'),ql=R('.919527'),ps=R('1.584011'),pl=R('.755599');
lt(div(1,sum(1,-mul(l,div(sum(mul('.391','8.218'),div(mul('1.61','1.531','.14'),'.612')),'.242')))),expH);
lt(div(mul(q,ps,expH,sqrt('7.278')),mul('.995','.242')),21);
lt(div(mul(q,ps,expH),mul('.995','.612')),3);
lt(div(expH,mul(ql,pl,'.995','.612')),3);
lt(div(mul('1.61','7.278',expH),mul(ql,pl)),21);
lt(div(mul(21,sum(mul(2,'.125856'),div(mul(3,'1.61','1.61','.14'),'.612'))),mul('.612',R('.7823'))),100);
lt(div(mul('1.61','12.252',expH),mul(ql,pl,'.7823')),div(1,'.024'));
lt(mul(s,3,div(1,mul(2,l,R('.1139')))),'.002');
lt(div(21,'.000080'),263000);
lt(mul('.1139','.1139'),mul(l,'2.167'));
const qy=div(s,mul(8,'.000160'));
lt(div(mul(21,qy,qy),sum(1,-mul(qy,qy))),'.000004');
lt(sum('.022','.000004'),'.024');
lt(div(mul('.14','2.09'),'.242'),'1.22');
lt(mul(2,sum('.128',div('.21','.612'))),1);
const weights=[];
for(let i=0;i<4;i++){
 const [G,B,H,F]=Array.from({length:4},(_,j)=>R(j===i?1:0));
 const lift=mul(G,sum(sqrt(sum(div(1,l),div(l,3))),div(sqrt(div(mul(60,l,l),12)),s)));
 const norm=sum(lift,mul(div(sqrt(K0),crc),sum(B,mul(sqrt('486375.402'),H),mul(21,sqrt(mul(l,K0)),F),mul(beta,sqrt(K0),lift))));
 const evalH=sqrt(sum(1,div(1,mul(3,r))));
 const h=mul(evalH,sum(mul(sqrt(2),G),mul(sqrt(mul(2,L)),'1.002',norm)));
 const x1=div(h,r),x2=div(mul(2,h),mul(r,r));
 const pt=sum(mul('.125856',3,sum(x2,div(x1,r))),mul(100,h),mul(21,F));
 const p=sum(mul(evalH,sqrt(div(2,L)),3,'1.002',norm),mul(L,pt));
 const yt=mul(21,p),ytx=div(mul(42,p),r);
 const th=mul(42,x1),thh=sum(mul(42,42,x2),mul(42,42,42,263000,x1));
 const ht=sum(yt,mul('6.11',th)),htt=sum(mul(42,ytx),mul('6.11',500,th),mul('6.11',thh));
 const st=div(sum(htt,mul(u,th)),mul('.995','.995')),tt=div(sum(thh,mul(u,ht)),mul('.995','.995'));
 const ss=div(sum(mul('8.218',tt),mul(2,'1.477',st),h,mul('1.54',ht),mul('.77',th),mul('20.3','1.22',sum(thh,mul(500,th))),mul('20.3',F)),'.242');
 weights.push([h,div(ht,'.995'),div(th,'.995'),ss,st,tt,div(ht,mul('.995','.995')),div(th,mul('.995','.995'))].map(v=>String(ceil(v,SCALE))));
}
const result={order:['turnHeight','farEnergyDual','polarCutHminusHalf','collarDensity'],slots:['h','radialGradient','angularGradient','Hss','Hst','Htt','radialOverW2','angularOverW2'],atWidth:s===R('.0000005')?'0.000021':null,outputWidth:'0.000000001375',weights};
console.log(JSON.stringify(result));
