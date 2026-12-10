const Q=1n<<125n;
function Z(x){return Q*BigInt(x)}
function frac(str){const [a,b='']=String(str).split('.');return [BigInt((a||'0')+b),10n**BigInt(b.length)]}
function up(s){let [p,q]=frac(s);return (p*Q+q-1n)/q}
function lo(s){let [p,q]=frac(s);return p*Q/q}
function m(...x){return x.reduce((v,w)=>(v*w+Q-1n)/Q,Q)}
function d(x,l){if(l<=0n)throw Error('denominator');return (x*Q+l-1n)/l}
function out(x){const a=(x*10n**18n+Q-1n)/Q;return (a/10n**18n)+'.'+(a%10n**18n).toString().padStart(18,'0')}
function row(north,wiener){
 const u=m(up(north?'.000184206648':'.000035937466'),up(wiener?'2.626':'1')),mean=up(north?'.000000000006153486':'.000000000001098486');
 const g=north?up('.00000000000008461'):0n,T0=up('.001183'),M0=up('.500803'),dhi=up('2.12'),scale=up(north?'.00012749':'.000710');
 const E=d(Q,Q-2n*g),E1=d(2n*g,Q-2n*g),E2=d(2n*m(g,g),Q-2n*g);
 const us=m(E,u)+m(E1,T0),ms=m(E,mean)+m(E1,M0);
 let free=up(north?'.000015':'.0002'),gextra=north?free:0n,gr=g+gextra,er=d(Q,Q-2n*gr),inc=d(2n*gr,Q-2n*gr);
 let ur=m(er,u+free)+m(inc,T0),mr=m(er,mean+free)+m(inc,M0);
 if(us>=lo('.0005')||ms>=lo('.0005')||ur>=lo('.0005')||mr>=lo('.0005')||d(T0+ur,lo('.998'))>=lo('.00296745')||m(up('.500802'),up('.998'),up('.998'))>=lo('.5')-mr||lo('1.002')*lo('1.002')/(2n*Q)<=M0+mr)throw Error('true chart');
 const f2=lo('.998')*lo('.998')/Q,fac=d(up('1.002'),f2*f2/Q);
 const qr=m(fac,m(up('5.304'),us,us)+m(up('1.109'),us,ms)+m(up('1.516'),ms,ms)),lin=(a,b)=>m(up('.529'),a)+m(up('1.002'),b);
 const rem=m(E2,up('1.759'))+m(E1,lin(u+2n*m(g,T0),mean+2n*m(g,M0)))+m(E,lin(m(E2,T0)+m(E1,u),m(E2,M0)+m(E1,mean))+qr);
 const b=lin(u,mean)+m(up('4.53'),g),dp=d(m(up('.0431'),u)+m(up('.00027'),mean)+m(up('.024533'),g),1065n*(Q-up('.003041408')));
 const ps=b+rem,dc=m(E1,up('3.127'))+m(E,dhi,m(up('1.5'),u)+ps),rho=up('.02'),P=m(dhi,up('.040044')),A=m(rho,dhi,up('.004033'),up('.375'));
 const dP=m(rho,dhi,ps),dA=d(m(rho,dhi,u),Z(2));const dw=2n*m(dhi,dhi,mean)+d(m(scale,u),Z(3))+m(E1,m(P,P)+m(A,A))+m(E,2n*(m(P,dP)+m(A,dA))+m(dP,dP)+m(dA,dA));
 const div=Q-d(dw,lo('4.368')),pol=d(Q,div*div/Q),dn=m(up('.110'),m(dc,pol)+m(up('2.127'),pol-Q));
 if(lo('.110')**2n*lo('4.368')**3n<=Q**5n)throw Error('J');
 const fee=m(scale,m(up('.233'),rem)+m(dn,dp+rem)),full=fee+m(scale,up('.233'),dp);
 return {end:north?'north':'south',weight:wiener?'1.01^j':'1',actualShape:out(u),extraIndependentShapeAndMean:north?'.000015':'.0002',extraIndependentLogScale:north?'.000015':'0',receiverTransformedShape:out(ur),receiverTransformedMean:out(mr),normalizedSlopeRemainder:out(rem),normalizedLinearMismatch:out(dp),physicalRawPortSecondRemainder:out(fee),completeRawPort:out(full)}
}
const rows=[row(false,false),row(true,false),row(false,true),row(true,true)];
console.log(JSON.stringify(rows));
