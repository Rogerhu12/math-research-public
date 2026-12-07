// Outward Q128 arithmetic for the complete m=3 solved shell columns.
const U=1n<<128n;
const floor=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b);
const ceil=(a,b)=>-floor(-a,b);
function I(v){
 const [part,ex='0']=String(v).toLowerCase().split('e');
 const [integer,frac='']=part.split('.');
 const power=Number(ex)-frac.length;
 const numerator=BigInt((integer||'0')+frac)*U*10n**BigInt(Math.max(0,power));
 const den=10n**BigInt(Math.max(0,-power));
 return [floor(numerator,den),ceil(numerator,den)];
}
const low=a=>a.reduce((x,y)=>x<y?x:y),high=a=>a.reduce((x,y)=>x>y?x:y);
const plus=(...a)=>a.reduce(([l,h],[s,t])=>[l+s,h+t],I(0));
const minus=(a,b)=>[a[0]-b[1],a[1]-b[0]];
const times=(...a)=>a.reduce((x,y)=>{const t=x.flatMap(v=>y.map(w=>v*w));return[floor(low(t),U),ceil(high(t),U)];},I(1));
const div=(a,b)=>{if(b[0]<=0n)throw Error('denominator');return times(a,[floor(U*U,b[1]),ceil(U*U,b[0])]);};
const sq=a=>times(a,a),abs=a=>[0n,high([-a[0],a[1]])];
function intsqrt(n){
 if(n<0n)throw Error('radicand');if(n<2n)return n;
 let r=1n<<BigInt(Math.ceil(n.toString(2).length/2));
 for(;;){const y=(r+n/r)>>1n;if(y>=r)return r;r=y;}
}
const rt=a=>[intsqrt(a[0]*U),1n+intsqrt(a[1]*U)];
const hyp=(a,b)=>rt(plus(sq(a),sq(b)));
const up=x=>Number(x[1])/Number(U)*(1+3e-15)+1e-30;
const down=x=>Number(x[0])/Number(U)*(1-3e-15)-1e-30;
const fee=(m,r)=>plus(I(m),[-I(r)[1],I(r)[1]]);

function lift(m,a,b,c,inverse){
 const t=div(rt(I(1+9*m*m)),times(I(1449),I('3.14'))),H=rt(plus(I(1),sq(t))),alpha=I(a),beta=I(b);
 const lambda=r=>rt(plus(I(1),sq(times(H,r)),times(I(2),t,r)));
 const left=lambda(alpha),right=lambda(hyp(alpha,beta));
 const B=plus(times(left,I(inverse),right),div(sq(H),I(c)));
 return {m,t:up(t),H:up(H),left:up(left),right:up(right),inverse:up(B)};
}
const material=[
 lift(3,'.304343','.004130','.09738581','2743.60'),
 lift(7,'.366012','.004601','.09294976','1648.10')
];
const B=I('3011.35'),d=I('.000098'),M=div(B,minus(I(1),times(B,d))),n=plus(I(1),times(M,d)),e=I('1.336288e-11');
const reference=plus(e,times(n,I('9.07365e-10')),times(M,plus(I('1.176e-16'),I('4e-16'),I('1e-15'),times(d,e))));
const per=plus(times(n,plus(I('.000077557'),I('.000013634'))),times(M,I('1.435e-10')));
const nonlinear=times(M,I('9.377e-14')),phase=hyp(I('7.675846'),div(I('13.192431'),I(16)));
function face(x){
 x=I(x);const energy=plus(reference,times(per,x),nonlinear);
 const miss=plus(I('2.634925e-10'),times(I('1.004'),phase,energy)),sign=minus(times(x,I('.00517906290')),miss);
 return {absX:up(x),energy:up(energy),referenceAndVolume:up(miss),strictPositiveMargin:down(sign)};
}
const result={material,currentInverse:up(M),base:up(reference),perUnitX:up(per),nonlinear:up(nonlinear),faces:['.00000325','.0000036'].map(face)};
if(material[0].inverse>=3011.35||material[1].inverse>=1885.25||result.currentInverse>=4272.11||result.faces[0].strictPositiveMargin<=1.4e-11)throw Error(JSON.stringify(result));
console.log(JSON.stringify(result,null,2));
