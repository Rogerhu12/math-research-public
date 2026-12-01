// The true selected finite head, on all original R321/R325 supports. Node.js v24.
const S=1n<<160n;
function ceil(a,b){if(a<0n||b<=0n)throw Error('positive ceiling');return (a+b-1n)/b}
function q(a,b=1){return ceil(BigInt(a)*S,BigInt(b))}
function dec(a){let [p,t='']=String(a).split('.');return q(BigInt((p||'0')+t),10n**BigInt(t.length))}
function mul(a,b){return ceil(a*b,S)}
function prod(...a){return a.reduce(mul,S)}
function min(...a){return a.reduce((x,y)=>x<y?x:y)}
function root(a,b,n){a*=S**BigInt(n);let lo=0n,hi=S;while(hi**BigInt(n)*b<a)hi*=2n;while(hi-lo>1n){let m=(hi+lo)/2n;if(m**BigInt(n)*b>=a)hi=m;else lo=m}return hi}
function sqrt(a){return root(a,S,2)}
function exp(a){if(a>q(2))throw Error('exponent');let t=S,v=S;for(let k=1;k<=36;k++){t=prod(t,a,q(1,k));v+=t}return v+prod(q(2),t,a,q(1,37))}
function fmt(a){let t=ceil(a*10n**12n,S).toString().padStart(13,'0');return t.slice(0,-12)+'.'+t.slice(-12)}
function pack(d){return Object.fromEntries(Object.entries(d).map(([k,v])=>[k,fmt(v)]))}
const one=S, sqrt2=sqrt(q(2)),x=dec('10063.007'),y=dec('2870.560'),J=dec('.014921130'),D=dec('.000009736');
const h=dec('1.180704'),e=prod(h,dec('1.335'),q(1,388));
const growth=root(1348803n**31n,1000000n**31n,100);
const xs=dec('.847')+prod(dec('3.844'),dec('.2334'),q(1,2))+dec('.008');
const strong=prod(dec('.00238'),dec('.92510'),dec('1.164'),exp(xs),q(924437,668120),growth);
const weak=prod(dec('.571'),dec('7.83')), mean=prod(dec('.571'),dec('8.120197'));
const w=mul(weak,root(1n,388n**5n,6)),C=dec('134.205547');
const scalar=mul(strong,C),coupled=mul(strong,sqrt2)+w;
const Jgain=scalar+sqrt(mul(scalar,scalar)+mul(coupled,coupled));
const positive=mul(Jgain,J)+prod(strong,sqrt(q(1+384**2)),D);
const onGrid=mul(dec('3.877496'),J)+D;
const pair=(a,b)=>mul(dec(a),x)+mul(dec(b),y);
const taper=mul(pair('.0000006516045','.00000001734248'),q(1,208));
const pilot=pair('.00000004344590263','.00000004759415492');
const positiveWeak=onGrid+mul(dec('19.464492'),taper)+pilot;
const hTaper=mul(mul(strong,dec('1263.110255'))+mul(coupled,dec('4.70032')),taper);
const rootRaw=pair('.0000007662823732','.0000002549679702');
const rootMean=mul(dec('.7625'),rootRaw)+mul(x+y,dec('.000000000000000000000001'));
const negRaw=dec('.032083950')+pair('.000000034334712218','.000000014256601933')+pair('.0000001505974674','.00000006505573599');
const negMean=dec('.054460990')+pair('.00000005811106223','.000000024158790419')+pair('.0000002522583336','.0000001084687206');
const rho=dec('.004762427')+prod(h,weak,positiveWeak)+mul(dec('.876'),negRaw+rootRaw);
const inverse=ceil(S*S,S-rho);
const high=dec('.025573351')+positive+hTaper+mul(weak,pilot)+dec('.000549336')+dec('.006261164');
const M=mul(high,inverse);
const mu=dec('.0000000000645')+mul(mean,positiveWeak)+negMean+rootMean,muInv=mul(mu,inverse);
const kappa=sqrt(mul(mul(M,h),mul(M,h))+mul(S+mul(M,e),S+mul(M,e)));
const raw=prod(kappa,dec('.73524954'),root(1000n,983n,2));
const results={derived:pack({growth,strong,weak,mean,high_stable:w,Jgain,positive,positiveWeak,taper,hTaper,pilot,negRaw,rootRaw,negMean,rootMean,rho,inverse,high,M,mu,muInv,kappa,raw}),coordinates:{},physical:{}};
for(const [name,hi,rev] of [['all','.430681820','.515527950'],['C6or7','.280058355','.278655612'],['C17','.280058355','.278239540']]){
 results.coordinates[name]=fmt(dec(hi)+mul(M,dec(rev)))
}
for(const [name,R,H,A] of [['all','.649944','.477871','.495582'],['only99','.648597','.476880','.494554'],['off99','.041838','.030761','.031902'],['ge106','.014499','.010660','.011055'],['ge170','.006272','.004612','.004782'],['negative','.006478691','.001936950','.000610219']]){
 const r=dec(R),lo=mul(dec('.876'),r);
 results.physical[name]=pack({high:min(mul(raw,r),dec(H)+mul(M,lo)),low:lo,each_mean:dec(A)+mul(muInv,lo)})
}
console.log(JSON.stringify(results));
