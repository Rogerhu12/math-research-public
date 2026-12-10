/* Physical angular spectrum of the genuine closed material correction.
   The five measured slot rows are outward decimal ceilings from artifact 16355176544. */
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {gunzipSync} from 'node:zlib';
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
let measuredGrad=I('3.358e-8'),weightedV=I('2.134e-10'),debt=I('6.605e-9'),actualRealMax=I('.02955'),actualRealNorm=I('.01102');
// Integrate the original normalized material density on the actual full annulus.
if(typeof process!=='undefined'){
 const geoBytes=readFileSync(process.argv[3]);
 if(createHash('sha256').update(geoBytes).digest('hex')!=='fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec')throw Error('4119 original geometry');
 const {rows,nodes}=JSON.parse(gunzipSync(geoBytes).toString());
 if(nodes.length!==4120||rows.length!==4119)throw Error('material domain');
 const state=readFileSync(process.argv[4]);if(createHash('sha256').update(state).digest('hex')!=='d7c752bb33a6af11198b558fc1993a228d363768e218bac2d058c57633f33f6e')throw Error('specified eight physical slots');
 const actual=JSON.parse(state);if(actual.length!==4119||actual.some((r,i)=>r.cell!==i))throw Error('not the complete specified state');
 let area=Z,int2=Z,peak=Z,gain=Z,vmax=Z,excess=Z,pot2=Z,q2=Z,x2=Z,full2=Z,fullMax=Z;
 const b=I('3.243'),allow=I('1.00000000001'),capRows=[['2.48e-14','5.63e-10','6.82e-10','.00002071','.00001564','.00002018'],['3.25e-14','2.98e-9','2.38e-9','.00025122','.00021058','.00011373']];
 for(let i=0;i<rows.length;++i){const {G,F}=rows[i],dt=sub(I(nodes[i+1]),I(nodes[i])),w2=sq(I(G.w)),wj=M(w2,G.J);
 if(dt[0]<=0n)throw Error('radial order'); const m=actual[i].physical.map(I);
 const h=S(G.Amax,G.D0,sqrt(S(sq(sub(I(G.Amax),I(G.D0))),M(4,sq(I(G.E))))));gain=max(gain,D(h,2));
 const v=M(wj,S(M(2,G.K),D(M(3,F[1]),G.W)));vmax=max(vmax,v);
 const dh=[1,2].map(k=>min(M(G.w,m[k]),M(w2,m[k+5])));
 excess=S(excess,M(dt,max(Z,sub(sq(D(h,2)),sq(b))),S(...dh.map(sq))));pot2=S(pot2,M(dt,sq(M(v,m[0]))));
 const side=i<=1?0:(i===4118?1:-1);if(side!==-1&&G.chi)throw Error('a sleeve meets the type cutoff');
 const slots=m.slice(0,6).map((z,k)=>side===-1?z:S(z,capRows[side][k]));
 const [hh,p,y,xx,xy,yy]=slots;
 const dw=S(M(2,hh),M(allow,S(M('3.08',p),M('1.44',y),sq(p),sq(y))),'3e-11');
 const lr=D(G.W,sub(I(G.W),dw)),scale=M(allow,lr,sqrt(lr));
 const [dx,dm,dc]=[xx,xy,yy].map(z=>S(M(allow,z),'8e-9'));
 const lin=S(M(G.Amax,dx),M(G.D0,dc),M(2,G.E,dm));
 const rem=M(G.J,S(M(dx,dc),sq(dm),M(G.K,dw),M('4e-8',S('7.2781',dw))));
 const change=S(M(w2,S(M(sub(scale,U),G.J,F[1]),M(scale,S(lin,rem)))),M(66,'1.21e-14'));
 const orig=M(wj,F[1]);fullMax=max(fullMax,S(orig,change));
 const on=sqrt(M(sq(wj),I(F[1]),min(I(F[0]),M(dt,F[1]))));
 full2=S(full2,sq(S(on,M(sqrt(dt),change))));
 if(G.chi){const x=D(m[7],'.388'),g=S(M('6.844603e-14',G.g),G.shell?I('2.197e-13'):Z),gp=S(G.active?I('1.657e-12'):Z,G.shell?I('6.426e-11'):Z);
 const qm=S(M(2,g,S(U,D(U,'.388'))),M(gp,G.iw,D('1.54','.388')));
 x2=S(x2,M(dt,sq(M('1.00000001',x,change))));q2=S(q2,M(dt,sq(M(qm,change))));}
 area=S(area,M(dt,w2));peak=max(peak,M(wj,F[1]));int2=S(int2,M(sq(wj),F[1],min(I(F[0]),M(dt,F[1]))));}
 measuredGrad=sqrt(S(M(sq(b),sq(I('1.000970e-8'))),excess));weightedV=sqrt(pot2);debt=S(sqrt(x2),sqrt(q2));actualRealMax=fullMax;actualRealNorm=sqrt(full2);
 for(const [a,lim] of [[measuredGrad,'3.358e-8'],[weightedV,'2.134e-10'],[debt,'6.605e-9'],[actualRealMax,'.02955'],[actualRealNorm,'.01102'],[area,'6.268'],[peak,'.001517'],[sqrt(int2),'.000271'],[gain,'6.196'],[vmax,'22.281']])if(a[1]>=I(lim)[0])throw Error('original material area or density');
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
 return {s,raw,xbody,bGain,r0:M(S(U,qq),raw),xr:M(xbody,pGain,raw),public:{s:st,slotUpper:L.map(top),dW:top(dw),raw:top(raw),x:top(xbody)}};
}
const boxes=small.map(box);
// Real L2 uses the actual complete rational projection; the two output arms are orthogonal.
const pReal=sqrt(S(U,sq(I('.000005'))));
if(pReal[1]>=I('1.00000001')[0])throw Error('projection norm');
const actualR2=actualRealNorm;
const realM=actualRealMax,sMax=I('.005');
const uTail=D(M(86,exp(S(M(196,log(I(2))),M(-742,log(I('1.3'))),M(4353,sMax)))),sub(U,D(exp(M(3,sMax)),'1.3')));
let projHead=M(exp(M(10800,sMax)),realM);
for(const b of boxes)projHead=min(projHead,M(exp(M(10800,sub(sMax,b.s))),b.raw));
const wideProd=M(D(S(measured[4][7],M(exp(M(1062,sMax)),S(real[7],measured[0][7]))),'.242'),
 S(projHead,M('2.09','19.64',S(exp(M(4350,sMax)),uTail),realM)));


const sh=I('.000021'),ref=boxes[1];
const Rsmall= M(realM,pow(D(ref.raw,realM),D(sh,ref.s)));
const sampledX=boxes[0].xbody;
const Xd=D(ref.xbody,sub(ref.s,sh));
const dirichlet=n=>S(U,log(I(2*n+1))); // pi/sin-kernel bound and the finite Fourier sum.
const Rhead=M(dirichlet(3600),Rsmall),bRem=M(ref.bGain,ref.raw);
const delta=sub(ref.s,sh),br=exp(M(-6,delta)),den=sub(U,br),firstQ=3601;
const tail1=D(M(2,bRem),M(sqrt(den),decayN(delta,3*firstQ)));
const tailD=D(M(6,bRem,sqrt(S(D(sq(I(firstQ)),den),D(M(2,firstQ,br),sq(den)),D(M(br,S(U,br)),M(sq(den),den))))),decayN(delta,3*firstQ));
const Esmall=S(M(S(U,'1e-8'),Rsmall),M(Xd,S(Rhead,tail1)),M(sampledX,S(M(10800,Rhead),tailD)));
function charge(J,sout,thetaPrime,cap,s){
 const gap=sub(s,I(sout)),n=3*J,r=exp(M(-6,gap)),a=sub(U,r);
 const terms=thetaPrime?S(D(sq(I(J)),a),D(M(2,J,r),sq(a)),D(M(r,S(U,r)),M(sq(a),a))):D(U,a);
 const factor=M(thetaPrime?6:2,cap,sqrt(terms));return ratio(factor,decayN(gap,n));
}

const fromDyadRatio=(f,j,s)=>D(f,decayN(s,j));
// L2 of the complete material gradient and genuine angular exterior, at the anchor.
const fluxMatrix=M('2.09',sqrt(S(sq(I('12.252')),M(2,sq(I('1.477'))),sq(I('8.218')))));
const valueMatrix=S(M(2,'14.66','2.09'),D(M(3,'.79'),'.612'));
const slots=s=>[0,1,2].map(k=>high(k,s));
const hFull=I('1.000970e-8'),sqrtArea=sqrt(I('6.268')),sqrtLength=sqrt(I(12));
const highAt=widths.map(s=>({s,b:slots(s)}));
const g=I('3.05e-13'),gp=S(M('24.2','6.844603e-14',sqrtLength),M('1.879753e-8','.003417969',sqrt(I('.0142'))));
const gmGrad=D(gp,sqrt(I('.612')));
const gmValue=S(M(gp,2,'2.09',S(M('1.54','12.252'),M('.72','1.477'))),
 M(g,sqrtLength,S(M(2,'2.09',S(M(4,S('8.218','12.252')),M(2,'14.66',5.1))),M('.79',S(U,D(M(6,5.1),'.612'))))));
const onlyMetricFrozen=S(gmValue,M(66,'1.209014e-14',sqrtLength));
const enhancedDual=S(sqrt(S(sq(S(measuredGrad,gmGrad)),sq(S(weightedV,onlyMetricFrozen)))),'5.58e-9','1.398e-11','2e-13',M(2,'2.057e-10'),'1.220e-15',debt,'4.5707e-14');
function firstWeak(J){
 const n=3*J,weight=D(U,sqrt(S(U,sq(I(n))))),root2=sqrt(I(2));
 // All high angular tests have trace operator below 1.001/sqrt(3J) at either endpoint.
 const boundary=M(2,'2.21e-9','1.001',D(U,sqrt(I(n))));
 const lowDecay=fromDyadRatio(root2,n-1062,I('.005'));
 let hiGrad,hiValue;
 for(const {s,b:[hh,hp,ha]} of highAt){
 const both=s[1]===0n?U:root2;
 const gn=fromDyadRatio(M(s[1]===0n?I('6.196'):fluxMatrix,both,sqrtArea,sqrt(S(sq(hp),sq(ha)))),n,s);
 const hn=fromDyadRatio(M(s[1]===0n?I('22.281'):valueMatrix,both,sqrtLength,hh),n,s);
 hiGrad=hiGrad?min(hiGrad,gn):gn;hiValue=hiValue?min(hiValue,hn):hn;
 }
 const grad=min(measuredGrad,S(M(min(I('6.196'),M(fluxMatrix,lowDecay)),hFull),hiGrad));
 const val=min(weightedV,S(M(min(I('22.281'),M(valueMatrix,lowDecay)),sqrtLength,real[0]),hiValue));
 const flux=fromDyadRatio(M(root2,S(gmGrad,M(weight,onlyMetricFrozen))),n,I('.005'));
 const d=S(grad,M(weight,val),flux,boundary,'1.398e-11','2e-13',M(2,'2.057e-10'),'1.220e-15');
 return min(I('3.1e-7'),d);
}
const dExtra=min(debt,M(S('1e-8',M(D('.000000660','.388'),pReal)),S('.010735796',M(66,'1.21e-14',sqrtLength))));
const deltaEnhanced=S(dExtra,'4.5707e-14');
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
 dual=rmin(dual,ratio(firstWeak(J),U));
 raw=rmin(raw,ratio(M(S(U,dirichlet(J-1)),Rsmall),U)); enh=rmin(enh,ratio(M(S(U,dirichlet(J-1)),Esmall),U));
 const enhDual=rmin(plus(dual,ratio(deltaEnhanced,U)),[enh[0]*I(4)[1],enh[1]*BigInt(3*J)*I(1)[0]]);
 rows.push({enhancedFlatDual:ceil6(enhDual),firstJ:J,rawSup:ceil6(raw),completeEnhancedSup:ceil6(enh),rawFlatDual:ceil6(dual)});
}
console.log(JSON.stringify({source:inputSha,projectionReal:top(pReal),unprojectedEnhancedWeak:top(min(enhancedDual,S(I('3.1e-7'),deltaEnhanced))),realRawSup:top(realM),smallStripRaw:top(Rsmall),smallStripEnhanced:top(Esmall),projectedWideProduct:top(wideProd),geometryBounds:{realFlux:top(measuredGrad),value:top(weightedV),projectedAddition:top(debt),rawL2:top(actualRealNorm)},boxes:boxes.map(b=>b.public),rows}));
