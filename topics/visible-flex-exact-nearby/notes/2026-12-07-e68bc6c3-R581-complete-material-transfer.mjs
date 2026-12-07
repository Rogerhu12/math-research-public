import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as Q from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {lockedTube} from './2026-12-07-e68bc6c3-R580-interior-physical-lock.mjs';
const {I,U,Z,add,sub,mul,div,sq,sqrt,scale,exp,toFloat}=Q;
const top=x=>toFloat(x)[1],sum=(...a)=>a.reduce(add,Z),prod=(...a)=>a.reduce(mul,U);
const read=n=>readFileSync(new URL('./2026-12-07-e68bc6c3-'+n,import.meta.url),'utf8');
function kernel(n,h){
 const t=read(n+'.mjs');if(createHash('sha1').update('blob '+Buffer.byteLength(t)+'\0'+t).digest('hex')!==h)throw Error(n);
 return t.split('\n').filter(l=>!l.startsWith('import ')).join('\n').replaceAll('export ','').split('if(process.argv')[0];}
function once(s,a,b){if(s.split(a).length!==2)throw Error(a);return s.replace(a,b);}
function compile(s,n){return Function(...Object.keys(Q),s+'\nreturn '+n)(...Object.values(Q));}
function layout(isLock){
 const mid=JSON.parse(read('R539-middle-radial-coefficient-receipt.json')),co=JSON.parse(read('R539-outer-polar-coefficient-receipt.json'));
 if(isLock){const {rows:b}=lockedTube(true,true);mid.upper[56]=mid.upper[56].map((v,j)=>Math.max(v,[2.588,.09,.77,1.13,.34,.14,60,1.594,.633,.391,2.42,.815,.894,.146,.035,.0181][j]));
 return {mid,co,cut:b.polar.map(x=>x.cut),jet:{jets:b.middle,s:b.polar[0].jets,n:b.polar[1].jets}};}
 const a=read('R570-original-twenty-five-mode-degree.mjs'),[middle,polar]=Function('middle','polar','once',a.slice(a.indexOf('const middleRows='),a.indexOf('function weakRow'))+'\nreturn [middleRows,polarRows]')(
 kernel('R539-middle-radial-jet-prices','98a32d31ce81a3b13dcc56ca8b4f22cb11bbc71f'),kernel('R539-outer-polar-green-prices','78896dc4ff8094ec4173b304f67f00d2ae9f06c5'),once);
 const E='2.6e-11',b=[false,true].map(n=>polar(co,24,n,{energy:E,strong:Array(240).fill('0'),cut:'0'}));
 return {mid,co,cut:b.map(x=>x.cut),jet:{jets:middle(mid,24,{energy:E,strong:Array(96).fill('0')}),s:b[0].jets,n:b[1].jets}};
}
function caps(data,E,gain){
 let s=kernel('R562-complete-projected-polar-gap','c88d4464fad50b7424b1de77fb2fd32eeb580d41');
 s=once(s,"baselineFlux=I(north?'4.828840e-14':'8.46263e-13'),baseGap=div(baselineFlux,astar)","baseGap=I(north?'6.979e-19':'1.145e-16')");
 for(const a of ['a','y','p'])s=once(s,'scale(mul(w2hi,'+a+'),2)',"mul(I('"+gain+"'),mul(w2hi,"+a+"))");
 s=once(s,"mul(I(45),I('.11'))","mul(I(138),I('.11'))");const gap=compile(s,'projectedCapGap');
 s=kernel('R562-natural-polar-transfer','f6f0fb23628d89923f344236ce779d5a926932e7');
 s=once(s,"I(north?'4.828840e-14':'8.46263e-13'),prod(I(north?'.143':'.225'),sq(wl))","I(north?'6.979e-19':'1.145e-16'),sq(wl)");
 const natural=compile(s,'compareNatural');
 return data.cut.map((a,i)=>{const p=gap(24,!!i,a,{energy:E,zeroQuintic:true}),t=natural({...p,energy:E});return {
 gap:p.fullSlopeGapOverRadiusSquared,primitive:p.fullRawPrimitiveWiener,natural:t.naturalToNaturalHOneHalf,cutMatrix:t.coefficientDifference,full46:t.completeFieldCutTransfer15};});
}
function price(locked){
 const E=locked?'4.505093e-11':'2.477e-11',gain=locked?'1':'1.20',data=layout(locked),cap=caps(data,E,gain);
 let s=kernel('R562-whole-material-body-transfer','3d79a5ceea9edc4840a3dcb1b0f7d18ec1c6a809');
 s=once(s,"energy:'1.681389e-9',shell:'2.50e-6',width:1/2048,left:6.23048,right:6.233","energy:'"+E+"',shell:'"+(locked?'2.482509e-7':'0')+"',width:7/2048,left:"+(locked?'6.215780':'13')+",right:"+(locked?'6.229946':'14'));
 for(const k of ['2','2.24'])s=once(s,"m===15?'1.25':'"+k+"'","m===15?'"+gain+"':'"+k+"'");
 const op=compile(s,'materialBodyTransfer'),b=op(data.mid,data.co,15,data.jet),a=op(data.mid,data.co,15,data.jet,([l,h],w)=>[l>6.757||h<4.6473?Z:mul(I('13.261'),w),h<4.6473?Z:I('1.235')]);
 const v=I('2.214'),w=I('1.724'),W=I('.629'),g=I('1.235'),Ng=prod(g,I(E),I('.0625')),n=cap[1],wn=I('.009734');
 const dA=add(mul(exp(scale(Ng,3)),I(n.cutMatrix)),mul(I('.30'),sub(exp(scale(Ng,3)),U)));
 const dp=mul(wn,sum(prod(I('1.20'),I(data.cut[1][0]),wn),mul(wn,I(n.gap)),I('8e-13')));
 const shift=sum(mul(dA,I('.001203')),mul(I('.30'),dp),prod(I('.30'),I('1.20'),sq(wn),I(data.cut[1][1])),mul(I(n.natural),v),prod(I('.30'),I('1.000008'),I(E)));
 const north=div(prod(g,I('1.000008'),sum(scale(shift,2),mul(I(50),add(mul(sq(wn),I(n.gap)),I('7e-19'))))),I(16));
 const k=prod(add(I(E),I('4.36e-14')),I('12.1')),R=I(locked?'1.1e-9':'1.954e-10');
 const slope=I('25.467'),av=sub(div(scale(v,6),W),U),da=scale(add(div(mul(w,sqrt(add(sq(I('1.52')),sq(I('.515'))))),W),mul(v,slope)),6);
 const eta=sum(I(a.volumeEtaOver16),north,I('1.6e-7'),div(sum(prod(R,sum(mul(g,av),mul(I('22.87'),av),mul(g,da))),prod(k,sqrt(I('11.971')),g,av)),I(16)));
 const bounds=[24,31,39,46].map(m=>{let c=U;for(let j=1;j<=m;j++)c=add(c,div(I(2),sqrt(I(1+9*j*j))));c=sqrt(mul(I('1.000000001'),c));
 const V=sum(prod(I(3),R,c,add(div(I(2),W),slope)),div(scale(k,3),W),div(prod(I(3),sq(w),I('1.885e-9')),mul(sq(W),sqrt(W))));
 const field=sum(I(Math.max(b.gradientCoefficient,b.pointwise.potential)),V,I(Math.max(...cap.map(x=>x.full46))),I('1e-8')),delta=sqrt(add(sq(field),sq(eta)));
 if(top(field)>=5e-6||top(eta)>=.00008435)throw Error('outside common comparison');
 return {m,field:top(field),eta:top(eta),delta:top(delta),inverse24:m===24?top(div(U,sub(div(U,I('28062.982')),delta))):null};});
 return {locked,cap,gradient:b.gradientCoefficient,geometricValue:b.pointwise.potential,north:top(north),bounds};}
function lift(m,d0,bubble,p0,p1,gap){
 const s=div(sqrt(I(1+9*m*m)),I('4549.86')),H=sqrt(add(U,sq(s))),d=I(d0),r=I('.000128'),lo=sub(d,mul(r,sq(H)));
 const a=div(add(sqrt(mul(I(bubble),d)),mul(r,sq(H))),lo),b=div(add(sqrt(add(sq(add(div(I(p0),I(16)),mul(I('.00008435'),H))),sq(I(p1)))),mul(H,I('4.283e-8'))),lo);
 const L=x=>sqrt(add(U,add(mul(sq(H),sq(x)),scale(mul(s,x),2))));
 return {m,gap,alpha:top(a),beta:top(b),inverse:top(add(div(mul(L(a),L(sqrt(add(sq(a),sq(b))))),sub(I(gap),I('4.283e-8'))),div(sq(H),lo)))};}
const lifts=[lift(31,".0878855",0.018545328855940908,0.0033898021070368884,0.00009031666945110991,"1.59897340368e-6"),lift(39,".0824319",0.031683192716479826,0.003390443456141056,0.00009031718134285619,"6.44502037687e-7"),lift(46,".0769113",0.04758405181465257,0.0033910060537627345,0.00009031763045994285,"8.03507968339e-6")];
console.log(JSON.stringify({lifts,fields:[price(false),price(true)]},null,2));
