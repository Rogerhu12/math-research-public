// Outward arithmetic for the R607 full-cap four-derivative exterior.
const gates = [];
function rational(x) {
  if (Array.isArray(x)) return x;
  const [a,b=''] = String(x).split('.');
  return [BigInt(a+b),10n**BigInt(b.length)];
}
function add(...x) {
  return x.map(rational).reduce(([a,b],[c,d])=>[a*d+c*b,b*d],[0n,1n]);
}
function mul(...x) {
  return x.map(rational).reduce(([a,b],[c,d])=>[a*c,b*d],[1n,1n]);
}
function div(a,b) {
  const [c,d]=rational(b);
  if(c<=0n) throw Error('positive divisor required');
  return mul(a,[d,c]);
}
function lt(a,b,label) {
  const [p,q]=rational(a), [r,s]=rational(b);
  if(p*s>=r*q) throw Error(label);
  gates.push(label);
}
const pow2=n=>2n**BigInt(n), square=x=>mul(x,x);
const L=75000, H=pow2(48), S=pow2(54), delta=div(1,pow2(120));
const ell='.005999', r='1.69', me='1.73', dm=2031;
lt(add(div(1,ell),div(ell,3)),square(13),'mean tent radical');
lt(5,square('2.24'),'derivative multiplier radical');
lt(add(mul(r,me,13),mul(r,dm,ell,'2.24')),100,'whole cap lift');
const cap=mul('1.32',add(mul(1034,100,100),mul(36000,square(me),square(r))));
lt(cap,pow2(25),'unweighted true physical cap');
// Check the preceding root without decimal roundoff.
lt(mul(9,100**3),mul(4,132**3),'direct two-thirds power');
const X=mul(square('1.21582'),2150),Y=mul('1.21582',8827);
lt(X,3180,'first-insertion mass'); lt(Y,10740,'second weighted mass');
const edge=add(div(square(X),2),div(mul('96.086',X,square(Y)),2));
const V=add(6000,mul(3,div(2,3),'1.000003',edge));
lt(add(2,mul(10000,V)),pow2(59),'full free and nonfree propagation');
lt(mul(4,pow2(59)),pow2(62),'two Frobenius components with scalar normalizations');
lt(mul(256,pow2(26),pow2(62),pow2(26)),pow2(132),'all unweighted arms');
lt(mul(S,pow2(132)),pow2(187),'bounded rectangle before shifting');
lt(mul(4,delta,S),1,'small weight on central rectangle');
lt(mul(...Array(4).fill(add(1,mul(delta,S)))),2,'actual shifted central weight');
lt(div('.000795',64),'.000013','full two-foot aperture');
lt(mul(1000,1),mul('.000010',S),'absorb all tail polynomials at initial cutoff');
lt(div(10,S),'.000010','tail logarithmic derivative');
lt(add(mul(2,pow2(187)),1),pow2(200),'each weighted outward arm');
lt(add(3,mul(3,pow2(200)),mul(2,pow2(400))),pow2(404),'finite-arm difference');
const N=div('39.321250',add(1,div('-17.1',L)));
lt(N,'39.34','new weak raw inverse including the left row');
const extra=div(mul('51.091534',N,pow2(404)),pow2(440));
lt(add('51.091534',extra),'51.091535','new strong raw inverse');
const row=add(1,div(add('2.23','17.1','.000000000000001'),L));
lt(mul('51.091535',row),'51.105','compensated graph norm');
lt(mul(16,'51.105'),819,'single shifted-polynomial norm');
const units=add(1,div(pow2(230),L));
lt(mul(819,units,units,units,units),23n*10n**259n,'ordinary D fourth norm');
console.log('R619_COMPLETE_CAP_STRONG '+JSON.stringify({gates:gates.length,
  masks:[91316,92010,96858],weakRaw:'39.34',raw:'51.091535',compensated:'51.105',
  weight:'sqrt(1+2^(-880)*(1+2^(-120)*D)^8)',shiftExponent:-230,
  shifted:'819',ordinary:'2.3e260'}));
