/* Physical angular spectrum of the genuine closed material correction.
   The five measured slot rows are outward decimal ceilings from artifact 16355176544. */
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as q from '../2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,toFloat}=q;
const S=(...a)=>a.map(I).reduce(add,Z),M=(...a)=>a.map(I).reduce(mul,U);
const D=(a,b)=>div(I(a),I(b)),pow=(b,p)=>exp(mul(log(I(b)),I(p)));
const min=(a,b)=>a[1]<b[1]?a:b,max=(a,b)=>a[1]>b[1]?a:b,top=x=>toFloat(x)[1];
const inputSha='7d6a7050494f1fd55352d5d6b6bf6ab11fbea3d3469b2b4d5f2c56e555f91012';
const widths=['0','.0009','.00114','.0012','.005'].map(I);
const measured=[
 ['1.368e-12','1.092e-9','2.873e-9','.00006182','.000002985','.00001134','1.899e-9','4.993e-9'],
 ['5.780e-12','5.396e-9','3.458e-8','.00016060','.00003219','.00023271','7.755e-9','4.879e-8'],
 ['1.735e-11','1.602e-8','1.134e-7','.00025475','.00010472','.00079197','2.265e-8','1.585e-7'],
 ['2.312e-11','2.134e-8','1.536e-7','.00028867','.00014158','.00108343','3.149e-8','2.145e-7'],
 ['.542','1308','8362','823638000','20367264','129722776','1685','10739']].map(a=>a.map(I));
if(typeof process!=='undefined'){
 const bytes=readFileSync(process.argv[2]);if(createHash('sha256').update(bytes).digest('hex')!==inputSha)throw Error('two-field contour input');
 const five=JSON.parse(bytes.toString()).fiveStrongWidths;
 if(five.length!==5||five.some((x,i)=>x.eight.length!==8||Math.abs(x.width-top(widths[i]))>1e-14||x.eight.some((z,k)=>I(z)[1]>=measured[i][k][0])))throw Error('slot or contour');
}
const real=['9.874e-10','1.184485e-6','3.546314e-7','.000997626','.000923490','.000311662','.000025544','.000000660'].map(I);
const decayN=(a,k)=>{const e=exp(D(M(a,k),8));let p=e;for(let j=0;j<3;j++)p=sq(p);return p;};
const ratio=(a,b)=>[I(a)[1],I(b)[0]],rmin=(a,b)=>a[0]*b[1]<b[0]*a[1]?a:b;
function ceil6([a,b]){
 const approx=Number(a.toString().slice(0,14))/Number(b.toString().slice(0,14))*10**(a.toString().length-b.toString().length);
 let k=Math.floor(Math.log10(approx))-5,n=a,d=b;if(k<0)n*=10n**BigInt(-k);else d*=10n**BigInt(k);
 const y=(n+d-1n)/d;return y.toString()+'e'+k;
}
function high(k,s){
 let upper=measured.at(-1)[k];for(let i=0;i<4;i++)for(let j=i+1;j<5;j++){
 if(widths[i][0]>s[1]||s[0]>widths[j][1])continue;
 const t=D(sub(s,widths[i]),sub(widths[j],widths[i]));
 upper=min(upper,M(measured[i][k],pow(D(measured[j][k],measured[i][k]),t)));
 }return upper;
}
const small=['.000021','.0009','.00114','.0012','.0016','.002','.0024','.0028','.003','.0031','.0032'];
function box(st){
 const s=I(st),r=I('.985'),margin=sub(M(r,'.00995'),M(3,s));
 if(margin[0]<=0n)throw Error('sleeve margin');
 // Choose either previously priced W_half acceleration or the independent W_.985 bound.
 const rad=.00995/2-3*Number(st);
 const a=rad>.00001?I('.000055'):I(2),am=rad>.00001?sub(I('.004975'),M(3,s)):margin;
 const d=I('.00000172'),dm=sub(I('.00995'),M(3,s));
 const costs=(p,g)=>[p,M(p,D(3,M('2.718',g))),M(p,sq(D(6,M('2.718',g))))];
 const dd=costs(d,dm),aa=costs(a,am),l=I('.0115');
 const f=dd.map((v,j)=>S(M('.2',l,v),M('.018',sq(l),aa[j])));
 const t=dd.map((v,j)=>S(M('1.01',v),M('.07',l,aa[j])));
 const w=I('.018317'),sleeve=[M(sq(w),f[0]),M('1.05',w,t[0]),M('1.05',w,f[1]),
 M('1.05',S(D(M(4,dd[0]),'.0058'),M('1.01',aa[0]),M('1.003',t[0]))),
 M('1.05',S(t[1],M('1.003',f[1]))),M('1.05',S(f[2],M('1.003',t[0])))];
 const L=sleeve.map((v,k)=>S(high(k,s),M(exp(M(1062,s)),S(real[k],measured[0][k])),v));
 const [h,p,y,xx,xy,yy]=L;
 const dw=S(M(2,h),M('1.00000000001',S(M('3.08',p),M('1.44',y),sq(p),sq(y))),'3e-11');
 const wmin=sub(I('.612'),dw);if(wmin[0]<=0n)throw Error('real branch');
 const dj=D(U,M(wmin,sqrt(wmin))),geom=I('4e-8');
 const metric=z=>S(M('1.00000000001',z),'8e-9');
 const [x,m,c]=[xx,xy,yy].map(metric);
 const fmain=S(M('12.252',x),M('8.218',c),M('2.954',m),M(x,c),sq(m));
 const K=I('14.66'),gain=D(I('.612'),wmin);
 const raw=S(M('.79000001',gain,sqrt(gain)),M(dj,S(M('4.01',fmain),M(K,dw),M('4.01',geom,S('7.278',dw)))),'3e-12');
 // The multiplier X is supported away from the polar sleeves. Use its eighth slot directly.
 const xbody=D(S(high(7,s),M(exp(M(1062,s)),S(real[7],measured[0][7]))),'.242');
 const qq=I('1e-8'),gapJ=sub(I('.005'),s);
 const jtail=D(M('4.18',exp(M(-3,2151,gapJ))),sqrt(sub(U,exp(M(-6,gapJ)))));
 const uhead=S(U,M(sqrt(I(2)),exp(M(3,741,s))));
 const utail=D(M(86,exp(S(M(196,log(I(2))),M(-742,log(I('1.3'))),M(4353,s)))),sub(U,D(exp(M(3,s)),'1.3')));
 const bGain=M('19.64',S(M(jtail,uhead),M('2.09',utail)));
 const pGain=sqrt(S(U,sq(bGain)));
 return {s,raw,xbody,r0:M(S(U,qq),raw),xr:M(xbody,pGain,raw),public:{s:st,slotUpper:L.map(top),dW:top(dw),raw:top(raw),x:top(xbody)}};
}
const boxes=small.map(box);
// Real L2 uses the actual complete rational projection; the two output arms are orthogonal.
const pReal=sqrt(S(U,sq(I('.000005'))));
if(pReal[1]>=I('1.00000001')[0])throw Error('projection norm');
const actualR2=I('3.82');
const enhancedDual=S('3.1e-7',M(actualR2,S('1e-8',M(D('.000000660','.388'),pReal))));
const realM=I('1.1'),sMax=I('.005');
const uTail=D(M(86,exp(S(M(196,log(I(2))),M(-742,log(I('1.3'))),M(4353,sMax)))),sub(U,D(exp(M(3,sMax)),'1.3')));
let projHead=M(exp(M(10800,sMax)),realM);
for(const b of boxes)projHead=min(projHead,M(exp(M(10800,sub(sMax,b.s))),b.raw));
const wideProd=M(D(S(measured[4][7],M(exp(M(1062,sMax)),S(real[7],measured[0][7]))),'.242'),
 S(projHead,M('2.09','19.64',S(exp(M(4350,sMax)),uTail),realM)));

function charge(J,sout,thetaPrime,cap,s){
 const gap=sub(s,I(sout)),n=3*J,r=exp(M(-6,gap)),a=sub(U,r);
 const terms=thetaPrime?S(D(sq(I(J)),a),D(M(2,J,r),sq(a)),D(M(r,S(U,r)),M(sq(a),a))):D(U,a);
 const factor=M(thetaPrime?6:2,cap,sqrt(terms));return ratio(factor,decayN(gap,n));
}
function plus(a,b){return[a[0]*b[1]+b[0]*a[1],a[1]*b[1]];}
const rows=[];
for(const J of [355,512,709,1065,1500,2049,3072,4096,8192,12288,24576]){
 const sout='.000021';let raw,enh,dual;
 for(const b of boxes.slice(1)){
 const A=charge(J,sout,false,b.raw,b.s),E=charge(J,sout,false,b.r0,b.s);
 const F=rmin(charge(J,sout,true,b.xr,b.s),charge(J,sout,true,wideProd,I('.005')));
 // L2 of the real exterior, then duality against the flat material H1 annulus.
 const R=ratio(M(sqrt(I(24)),b.raw),M(sqrt(S(U,sq(I(3*J)))),decayN(b.s,3*J)));
 raw=raw?rmin(A,raw):A;const pe=plus(E,F);enh=enh?rmin(pe,enh):pe;dual=dual?rmin(R,dual):R;
 }
 dual=rmin(dual,ratio(I('3.1e-7'),U));
 const enhDual=rmin(ratio(enhancedDual,U),[enh[0]*I(4)[1],enh[1]*BigInt(3*J)*I(1)[0]]);
 rows.push({enhancedFlatDual:ceil6(enhDual),firstJ:J,rawSup:ceil6(raw),completeEnhancedSup:ceil6(enh),rawFlatDual:ceil6(dual)});
}
console.log(JSON.stringify({source:inputSha,projectionReal:top(pReal),unprojectedEnhancedWeak:top(enhancedDual),realRawSup:top(realM),projectedWideProduct:top(wideProd),boxes:boxes.map(b=>b.public),rows}));
