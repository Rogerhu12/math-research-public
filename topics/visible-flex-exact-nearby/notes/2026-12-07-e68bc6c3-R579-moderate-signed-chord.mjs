/** Signed arithmetic for the actual moderate R580 solution. */
const Q=10n**30n, A=1693n;
function rat(s){const [a,b='']=s.split('.');return BigInt(a||0)*Q+BigInt((b+'0'.repeat(30)).slice(0,30));}
let root=2n*Q;
for(;;){const next=(root+3n*Q*Q/root)/2n;if(next>=root)break;root=next;}
if(root**2n>3n*Q**2n||(root+1n)**2n<=3n*Q**2n)throw Error('square root');
const lower=rat('.69235791178'),upper=rat('.70735567359'),d=rat('.09095');
const drift=rat('.000968385345')+(rat('22365.31914')*rat('.0000002482509')+Q-1n)/Q;
if(rat('.6988785077340')-drift<=lower||rat('.7008350776317')+drift>=upper)throw Error('physical limits');
const J=200n,alpha=-1114n*Q+3n*root;
if(24n*root*(lower-d)<=25n*Q*Q||
   24n*(root+1n)*(upper+d)*J*J+4n*A*(upper+d)**2n>=37n*Q*Q*J*J)throw Error('infinite orders');
for(let n=26;n<=36;n++)if(n%4===1&&[0,1,4,7].includes(n%9))throw Error('discriminant');
let finite=null,jMin,tMin;
for(let j=1n;j<J;j++)for(let t=-2n*j-3n;t<=2n*j+3n;t+=2n){
 const lo=2n*j*j*alpha-A*Q*j*t+2n*A*lower,hi=2n*j*j*(alpha+3n)-A*Q*j*t+2n*A*upper;
 const dist=lo>0n?lo:hi<0n?-hi:0n;
 if(finite===null||dist<finite){finite=dist;jMin=j;tMin=t;}
}
const short=rat('.10057496');
if(finite<=2n*A*short)throw Error('finite orders');
function chord(j,distance){
 const u=rat('3.14159265358979')*distance,v=Q*Q*j;
 return 2n*j*u*(5040n*v**6n-840n*u**2n*v**4n+42n*u**4n*v**2n-u**6n)*Q/(5040n*v**7n);
}
if(chord(1n,short)<=rat('.6214687')||chord(J,d)<=rat('.5714555'))throw Error('signed chord');
console.log(JSON.stringify({finiteOrder:Number(jMin),oddTranslate:Number(tMin),first199:'.6214687',all:'.5714555'}));
