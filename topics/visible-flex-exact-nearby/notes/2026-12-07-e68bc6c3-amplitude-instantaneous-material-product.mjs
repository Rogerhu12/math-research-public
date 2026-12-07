// Directed upward scalar comparison of the two physical R540 arrow energies.
const S=1n<<210n,ceil=(a,b)=>(a+b-1n)/b;
function q(t){let [l,r='']=String(t).split('.');return ceil(BigInt((l||'0')+r)*S,10n**BigInt(r.length))}
const up=(a,b)=>ceil(a*b,S),dn=(a,b)=>a*b/S,di=(a,b)=>ceil(a*S,b),lo=t=>q(t)-1n;
const D=(x,y)=>di(x,lo(y)), M=(x,y)=>up(x,q(y)),sq=(x)=>up(x,x);
const out=x=>x===0n?0:Number((x>>98n)+1n)/2**112*(1+4*Number.EPSILON);
function rt(x){let n=x*S,u=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let v=(u+n/u)>>1n;if(v>=u)return u+1n;u=v}}
function exp(x){let t=S,y=S;for(let i=1n;i<=80n;i++){t=ceil(up(t,x),i);y+=t}return y+2n*t;}
function price(){
 const gain=rt(di(q('3.89')*389n,lo('65'))); // 3.89 / sqrt(.65), since 3.89*389/65 is its square.
 const full=up(gain,up(q('131.1469841047'),q('1.245'))+up(q('7322.0995530218'),q('4.441')));
 const pure=up(gain,up(q('85.6648373082'),q('.781'))+up(q('4802.3589947341'),q('3.661')));
 const rad=2n*di(rt(q('.01806640625'))-S/32n,rt(lo('1.399'))-2n);
 const Aq=rt(di(q('1.097'),dn(lo('1.1492'),rt(lo('1.1492'))-2n)));
 if(full>=q('157683')||pure>=q('85153')||rad>=q('.176')||Aq>=q('.945'))throw Error('price failure');
 return {fractionBits:210,wholePair:out(full),momentumOnly:out(pure),pulseInverseRoot:out(rad),pulseSqrtA:out(Aq)};
}
export {price};
if(process.argv[1]&&import.meta.url===new URL('file:'+process.argv[1]).href)console.log(JSON.stringify(price(),null,2));
