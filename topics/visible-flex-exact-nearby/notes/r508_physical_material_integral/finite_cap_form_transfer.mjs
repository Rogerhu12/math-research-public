/* Exact interval arithmetic for the q_3,q_7 positive-annulus change. */
const S=1n<<160n;
function down(a,b){const q=a/b;return a<0n&&a%b?q-1n:q;}
const up=(a,b)=>-down(-a,b);
function q(s){s=String(s);const [a,b='']=s.split('.');const n=BigInt(a+b),d=10n**BigInt(b.length);return [down(n*S,d),up(n*S,d)];}
const add=(x,y)=>[x[0]+y[0],x[1]+y[1]],sub=(x,y)=>[x[0]-y[1],x[1]-y[0]];
const mul=(x,y)=>{const p=[x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]].sort((a,b)=>a<b?-1:a>b?1:0);return [down(p[0],S),up(p[3],S)];};
const inv=x=>{if(x[0]<=0n)throw Error('positive divisor required');return [down(S*S,x[1]),up(S*S,x[0])];};
function integerRoot(a){if(a<0n)throw Error('positive square root required');if(a===0n)return 0n;let r=1n<<BigInt((a.toString(2).length+1)>>1);for(;;){const t=(r+a/r)>>1n;if(t>=r)return r;r=t;}}
const rt=x=>[integerRoot(x[0]*S),integerRoot(x[1]*S)+1n];
const plus=(...a)=>a.reduce(add,q(0)),times=(...a)=>a.reduce(mul,q(1)),maxDigits=(x,n=18)=>{const p=up(x[1]*(10n**BigInt(n)),S);return (p/10n**BigInt(n)).toString()+'.'+(p%10n**BigInt(n)).toString().padStart(n,'0');};
export function capTransfer(){
 const b=q('.38822'),W=q('.63157'),B=q('7.526'),M=q('1.142'),w=q('1.723'),WW=q('4.425'),K=q('2.477'),pb=q('1.512'),ab=q('.513'),eps=q('.000000001006'),ew=q('.00000000007012482'),ef=q('.00000001824046'),fa=q('.000000001885'),dp=q('.00000000002047814'),da=q('.000000000002436718');
 const bi=inv(b),wi=inv(W),wr=inv(rt(W)),w3=mul(wi,wr),w5=mul(w3,wi),w7=mul(w5,wi),bi2=mul(bi,bi),bi3=mul(bi2,bi);
 const By=times(q('7.53'),q(98),B),My=times(q('7.53'),q(97),M),Wy=times(q(2),w,plus(times(pb,M),times(ab,B)));
 const dWy=times(q(2),w,plus(times(dp,M),times(da,B),times(plus(pb,ab),eps)));
 const dA=plus(times(w3,eps),times(q('1.5'),B,w5,ew)),dAc=plus(times(w3,eps),times(q('1.5'),M,w5,ew));
 const dc=plus(times(bi,eps),times(M,bi2,eps));
 const dct=plus(times(q(21),eps,bi),times(My,bi2,eps),times(q(21),eps,M,bi2),
  times(plus(By,times(q(21),eps)),bi2,eps),times(q(2),M,By,bi3,eps));
 const fb=times(bi2,wr),fw=times(q('.5'),bi,w3),fbb=times(q(2),bi3,wr),
  fbw=times(q('.5'),bi2,w3),fww=times(q('.75'),bi,w5);
 const dK=times(K,plus(times(fb,eps),times(fw,ew)));
 const dKt=times(K,plus(times(q(21),eps,fb),times(By,plus(times(fbb,eps),times(fbw,ew))),
  times(dWy,fw),times(Wy,plus(times(fbw,eps),times(fww,ew)))));
 const dV=times(w,w,plus(times(q(3),K,w5,ew),times(q(3),w5,ef),times(q('7.5'),fa,w7,ew)));
 const dTan=plus(dK,times(q(2),M,bi,w3,eps),times(M,M,bi2,w3,eps),times(q('1.5'),M,M,bi,w5,ew));
 const aminInv=times(WW,rt(WW),bi),rel=times(dA,aminInv);
 const eu=Object.fromEntries(Object.entries({realBTheta:By,realMTheta:My,deltaWTheta:dWy,deltaA:dA,deltaAC:dAc,deltaC:dc,deltaCTheta:dct,
   deltaKD:dK,deltaKDTheta:dKt,deltaPotential:dV,deltaTangential:dTan,inverseSqrtAMin:rt(aminInv),relativeA:rel}).map(([k,v])=>[k,maxDigits(v)]));
 return eu;
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('finite_cap_form_transfer.mjs'))console.log(JSON.stringify(capTransfer(),null,2));
