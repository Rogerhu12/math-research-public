// R630. Outward checks for the two complete physical-wave buffer bounds.
// A nonnegative bigint on this grid denotes an endpoint, never a floating value.
const Z = 10n ** 32n;
function q(s) {
  const [a,b=''] = String(s).split('.');
  if (b.length>32) throw Error('input precision');
  return BigInt(a||0)*Z+BigInt(b.padEnd(32,'0')||0);
}
const ceil=(a,b)=>(a+b-1n)/b;
const mul=(a,b)=>ceil(a*b,Z);
const md=(a,b)=>a*b/Z;
const div=(a,b)=>ceil(a*Z,b);
const product=(...a)=>a.reduce(mul,Z);
function sqrtlo(a) {
  if (!a) return 0n;
  const n=a*Z;
  let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));
  for (;;) {const y=(x+n/x)/2n; if(y>=x)return x; x=y;}
}
const sqrt=(a)=>sqrtlo(a)+1n;
function expHi(x) {
  if(x>q(20)) throw Error('upper exponential domain');
  let t=Z,s=Z;
  for(let n=1n;n<=180n;n++){t=ceil(t*x,n*Z);s+=t;}
  return s+2n*t;
}
function expLo(x) {
  let t=Z,s=Z;
  for(let n=1n;n<=420n;n++){t=t*x/(n*Z);s+=t;}
  return s;
}
function test(b,name) {if(!b)throw Error(name);}
const lt=(x,a,label)=>test(x<q(a),label);
const gt=(x,a,label)=>test(x>q(a),label);
const pi=q('1.733'), I=q('.267336'), d=q('.00001');
const pure=152n*q('.4700')+div(4n*sqrt(q('.00002')),sqrtlo(q('2.1964')));
lt(pure,72,'unweighted actual third derivative with the true root clock');
gt(q('.4700')-q('.469702990')-q('.0000002147170')-q('.000002626104'),0,'TV sum');
lt(div(q('1.531'),md(q('.89'),q('.612'))),'2.82','complex pure multiplier');
lt(q(23122)+div(product(q(4),q('3.025'),q('3.025'),q('2.82'),q(72)),q('.7369748')),34000,'full parent');
lt(div(q(34000),q('.63')),54000,'all orders');
lt(div(q(34000),q(6144)),'5.54','retained range');
lt(div(q(34000),sqrtlo(md(q('.63'),q(6144)))),547,'single finite crossing');
lt(mul(pi,q(54002)+product(expHi(q('5.54')),q(548),q(548))),134000000,'two-ended Duhamel');
lt(product(q(3),q('1.191'),q('1.603'),q('.000048')),'.00028','original low launch');
lt(div(product(q(3),q('.000093'),expHi(2n*I)),q('.87959')),'.000542','larger two-pass launch');
lt(product(q('2.353704'),q('.000093'),expHi(2n*I)),'.000374','larger physical chart');
gt(expLo(q('6.932')),1024,'harmonic sum logarithm');
test(md(md(md(md(md(q('1.24'),q('1.24')),q('1.24')),q('1.24')),q('1.24')),q('1.24'))>div(q('2.4'),q('.668')),'beta amplitude');
const hs=div(q(2),q('.63'))+div(2n*q('7.932'),q(3));
lt(product(q('1.24'),expHi(mul(q('.00056'),q(1024))),sqrt(hs)),7,'all low carriers');
lt(expHi(product(q(1062),q('2.353704'),q('.000093'))),'1.27','finite trigonometric lift');
lt(product(q('1.191'),q(7),mul(q('1.603'),q(79600))+product(q('2.82'),q('1.27'),q(72))),1200000,'integrated input');
lt(q('1.044085')+q('10.693008')+q('727.489304')+q('.146083')+q('15460.261262')+q('63325.055917'),79600,'both physical cores and middle');
const centralGauss=div(product(q(3),q('2.353704'),sqrt(q('1.726')),q('1.726'),q('1.726'),q('.00000004014875')),
  md(md(q('1.11'),md(q('.612'),q('.612'))),sqrtlo(sqrtlo(md(q('2.1964'),d)))));
lt(centralGauss,'.00005','shorter central reciprocal');
gt(expLo(q('2.64')),14,'log14');
lt(q('16.196147')+q('1.32')+centralGauss,18,'all central signs');
lt(mul(q('114.285'),sqrt(sqrt(q(14)))),222,'layer into center');
lt(div(product(q('1.010289'),q('1.61'),q('2.2')),q('.90')),4,'chosen layer A');
gt(md(md(md(q('.91'),q('1.976')),q(3)),md(q('.14'),md(q('1.010'),q('1.010')))),'.7','chosen layer V');
lt(sqrt(div(q('.961'),md(q('.89'),q('.53')))),'1.5','pressure in a layer');
lt(product(q(4),q(2),q(2),q(1200000),q(222),expHi(q(18)),q(5),q(2)),10000000000000000000n,'terminal supremum');
const loss=div(product(q('1.010289'),q('.000056457')+q('.000015512')),14n*sqrtlo(q(14)));
for(const [r,a] of [['.000048','.000065'],['.000093','.000135']]){
  const width=md(q(r),Z*Z/expHi(I))-loss;
  test(width>div(mul(q('1.531'),q(a)),q(3)),r+' terminal contour');
}
const gamma=sqrt(sqrt(q(3))), outer=product(sqrt(q(2)),gamma,sqrt(q('6.012')));
lt(product(outer,q(3),q(3)),100,'root slow multiplier');
lt(product(outer,q(4),q(3),q('1.531'),q(20001)),4000000,'root fast multiplier');
for(const [j,a,den] of [[600000,'.000135',600],[700000,'.000135',131],[2097152,'.000065',1]]) {
  const x=q(j+1),p=100n*x+4000000n*sqrt(x);
  // Avoid a grid floor at a tiny norm: compare cross-multiplied integers.
  const num=134000000n*(10n**19n)**2n*p*p;
  const e=expLo(2n*md(q(a),q(j)));
  const scale=j===600000?10n**8n:j===700000?10n**19n:10n**42n;
  test(num*scale<BigInt(den)*e*Z,'weighted gate '+j);
}
for (const [n,pow,lim] of [[30,10,1694],[36,15,2812],[42,19,180]]) {
  let fact=1n;
  for(let k=1;k<=n+1;k++)fact*=BigInt(k);
  const num=1733n*6144n*34000n**BigInt(n+1)*6144n*BigInt(n+2);
  const den=1000n*6144n**BigInt(n+1)*fact*(6144n*BigInt(n+2)-34000n);
  test(num*10n**BigInt(pow)<BigInt(lim)*den,'finite insertion order '+n);
}
console.log('R630 verified for the complete two-temporal unsheared interaction');
