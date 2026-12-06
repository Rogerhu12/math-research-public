/** R501. Exact rational prices on the physical angular Banach scale. */
function rat(s) {
  const [a,b='']=String(s).split('.'); return [BigInt((a||'0')+b),10n**BigInt(b.length)];
}
function add(a,b){return [a[0]*b[1]+a[1]*b[0],a[1]*b[1]]}
function sub(a,b){return [a[0]*b[1]-a[1]*b[0],a[1]*b[1]]}
function mul(a,b){return [a[0]*b[0],a[1]*b[1]]}
function div(a,b){if(b[0]<=0n)throw Error('denominator');return [a[0]*b[1],a[1]*b[0]]}
function lt(a,b){return a[0]*b[1]<a[1]*b[0]}
function positiveUpper(a,n=12){
  if(a[0]<0n)throw Error('negative bound');
  const t=10n**BigInt(n),v=((a[0]*t+a[1]-1n)/a[1]).toString().padStart(n+1,'0');
  return v.slice(0,-n)+'.'+v.slice(-n);
}
export function angularRowBudget(){
  const R=rat,U=R(1),two=R(2),h=R('.00001'),a=R('.00025'),
    ch=div(U,R('.24325')),jy=add(mul(R('1.001'),ch),div(ch,R('.008'))),
    w1=R('6.046'),tw=div(add(w1,mul(two,h)),R('.5689')),
    cLin=R('4.112'),wLin=R('10.64'),xb=mul(cLin,h),wb=mul(wLin,h),
    qq=div(U,mul(sub(U,xb),mul(sub(U,wb),sub(U,wb)))),
    p1=div(sub(qq,U),h),
    p2=add(div(sub(sub(sub(qq,U),xb),mul(two,wb)),mul(h,h)),div(R(3),R('.5689'))),
    linF=add(R('17.959'),mul(R('9.582'),w1)),quadF=R('21.164'),
    B0=R('.00000022'),coef=R('9.6'),E0=mul(coef,B0),
    E1=mul(coef,add(R(76),mul(B0,add(cLin,mul(R('1.5'),wLin))))),
    E2=mul(coef,add(mul(two,quadF),add(mul(R(40),R(76)),mul(R(1400),B0)))),
    xx=div(cLin,a),yy=R(519),
    x2=add(mul(R('1.5'),mul(xx,xx)),add(mul(xx,yy),mul(R('.5'),mul(yy,yy)))),
    rem=mul(R('1.006'),add(E2,add(mul(add(xx,yy),E1),mul(x2,E0)))),
    kwPrime=mul(R('7.525'),div(mul(R(4),cLin),R('.002'))),
    kwExtra=mul(R('.0000000000000437'),add(mul(R(4),yy),mul(kwPrime,cLin)));
  for(const [key,v,upper] of [['flow',ch,'4.112'],['weight',jy,'519'],['Wrel',tw,'10.64'],['P',qq,'2'],['P1',p1,'40'],['P2',p2,'1400'],['LF',linF,'76'],['E1',E1,'730'],['E2',E2,'29600'],['remainder',rem,'12500000'],['KW-extra',kwExtra,'.0000000113']])if(!lt(v,R(upper)))throw Error(key);
  // 9.6 > 1/(.24325*.56890^(3/2)); e^(.00519)<1.006 via its geometric majorant.
  if(!lt(U,mul(mul(mul(R('9.6'),R('9.6')),mul(R('.24325'),R('.24325'))),mul(R('.5689'),mul(R('.5689'),R('.5689'))))))throw Error('analytic weight');
  if(!lt(div(U,sub(U,mul(yy,h))),R('1.006')))throw Error('exponential');
  return Object.fromEntries(Object.entries({flow:ch,weight:jy,P1:p1,P2:p2,first:E1,second:E2,composedSecond:rem,extraKW:kwExtra}).map(([k,x])=>[k,positiveUpper(x,16)]));
}
if(typeof process!=='undefined'&&import.meta.url==='file://'+process.argv[1])console.log(JSON.stringify(angularRowBudget(),null,2));
