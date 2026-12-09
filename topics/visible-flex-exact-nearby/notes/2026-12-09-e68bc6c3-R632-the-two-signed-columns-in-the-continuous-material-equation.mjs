// R632 directed upper costs on the actual continuous field. Inputs are decimal
// bounds from R608, R628 and R632. All internal nonnegative products round up.
const U=10n**42n;
function ceil(n,d){return (n+d-1n)/d;}
function dec(s){let [a,b='']=String(s).split('.');if(b.length>42)throw Error(s);return BigInt(a||0)*U+BigInt((b+'0'.repeat(42)).slice(0,42));}
const plus=(...x)=>x.reduce((u,v)=>u+v,0n);
const times=(...x)=>x.reduce((u,v)=>ceil(u*v,U),U);
const div=(x,y)=>ceil(x*U,y);
const sq=x=>times(x,x);
function check(k,x,y){if(x>=dec(y))throw Error(k+' '+x);out[k]=String(x);}
const out={}, A=dec('.00000138'),B=dec('.00000099'),G=dec('.000006153'),z=dec('.000000000002447'),b=dec('.000000000092'),E=dec('.000000007481');
const r=dec('1.84391'),t=dec('2.30218'),w=dec('2.4'),V=dec('1.69'),v=dec('1.691'),K=dec('10.001');
if(r*r<=dec('3.4')*U||t*t<=dec('5.3')*U)throw Error('square roots');
const expGap=div(2n*z,U-2n*z); // e^x-1 <= x/(1-x)
const ec=U+expGap;
const H=plus(times(dec('19.32'),A),times(dec('59.64'),B));
const Cg=plus(times(expGap,dec('14.75')),times(dec(3),ec,div(b,dec('.19')),V));
const Kg=plus(times(ec,plus(times(dec(2502),dec('.00000000000185154')),div(dec('.00000001349704'),sq(dec('1.58'))))),times(expGap,K));
const Qflux=times(dec('.505'),sq(G),r);
const Qvalue=times(dec('1.00001'),plus(times(dec('1.587'),sq(A)),times(dec('.557'),A,B),times(dec('25.7'),sq(B))));
const Hcross=times(plus(H,times(dec(3),K,w,G)),E);
const transfer=plus(times(Cg,w,G,r),times(dec(3),Kg,sq(w),v,G,r),times(2n*b,plus(times(A+B,t),times(w,G,r))));
check('raw',plus(Qflux,Qvalue,Hcross,transfer),'.00000000007161');
check('raw_nonmean',Hcross+transfer,'.000000000007376');
const WA=dec('.612'), JA=dec('2.090'); // R608
const dWA=times(dec(2),w,dec('13.75'),V);
const multJ=plus(JA,div(times(dec('1.5'),JA,dWA),WA));
check('frozen_weight',multJ,'574');
const gA=times(dec('1.00001'),G), hA=plus(times(dec('1.00001'),H),dec('.00000000000004'));
const c0=A+B+times(V,gA), dc=times(w,plus(gA,times(dec('14.75'),gA),times(V,hA)));
const cm=times(dec(3),plus(div(c0+dc,WA),div(times(c0,dWA),sq(WA))));
check('signed_base_error',times(cm,dec('.000000000000001220')),'.00000000000000001757');
check('normalized_error',plus(times(multJ,plus(Qflux,Qvalue,Hcross,transfer)),times(cm,dec('.000000000000001220'))),'.0000000412');
const x=plus(2n*(A+B),times(dec(2),dec('1.70'),G),sq(G));
const y=times(w,plus(2n*G,times(dec(2),plus(times(dec('14.8'),G),times(plus(dec('1.70'),G),H)))));
const dW=times(dec(2),w,dec('13.8'),dec('1.70')),m=dec('.60'),d=div(x,m);
const change=times(dec('1.5'),U+div(d,dec(2)),plus(d,div(y,m),div(times(dW,x),sq(m))));
check('moving_test_minus_identity',change,'.0151');
console.log(JSON.stringify({unit:String(U),upper:out},null,2));