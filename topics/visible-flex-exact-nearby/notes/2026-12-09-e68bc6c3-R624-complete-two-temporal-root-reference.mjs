// Full two-temporal Bessel root reference: directed scalar gates only.
// Original physical inputs are those of R624, R625, R627 and R629.
// All intervals have denominator 10^70. No floating value enters a gate.
const Q=10n**70n;
const fd=(a,b)=>{if(b<0n){a=-a;b=-b;}let q=a/b;return a<0n&&a%b?q-1n:q;};
const cd=(a,b)=>-fd(-a,b);
const I=(l,h=l)=>{if(l>h)throw Error("reversed interval");return [l,h];};
const q=(a,b=1n)=>I(fd(BigInt(a)*Q,BigInt(b)),cd(BigInt(a)*Q,BigInt(b)));
const add=(a,b)=>I(a[0]+b[0],a[1]+b[1]);
const sub=(a,b)=>I(a[0]-b[1],a[1]-b[0]);
const mul=(a,b)=>{let v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];let l=v.reduce((x,y)=>x<y?x:y),h=v.reduce((x,y)=>x>y?x:y);return I(fd(l,Q),cd(h,Q));};
const div=(a,b)=>{if(b[0]<=0n)throw Error("nonpositive denominator");return mul(a,I(fd(Q*Q,b[1]),cd(Q*Q,b[0])));};
const sq=a=>mul(a,a);
function irt(n,k){if(n<0n)throw Error("negative root");if(n<2n)return n;let l=0n,h=1n;while(h**BigInt(k)<=n)h*=2n;while(h-l>1n){let m=(h+l)/2n;if(m**BigInt(k)<=n)l=m;else h=m;}return l;}
const root=(a,k)=>{if(a[0]<0n)throw Error("root domain");return I(irt(a[0]*Q**BigInt(k-1),k),irt(a[1]*Q**BigInt(k-1),k)+1n);};
const dec=s=>{let neg=s[0]==="-";if(neg)s=s.slice(1);let [a,b=""]=s.split(".");return q((neg?-1n:1n)*BigInt(a+b),10n**BigInt(b.length));};
let gates=0;
function lt(a,b,label){if(!(a[1]<b[0]))throw Error("failed "+label);gates++;}
function gt(a,b,label){lt(b,a,label);}
function taylorIntegral(N){let p=1n,f=1n,s=q(0);for(let k=0;k<=N;k++){if(k){p*=-27n;f*=BigInt(k);}s=add(s,q(27n*p,f*BigInt(3*k+2)));}return s;}
function expLower(x,N){let t=q(1),s=t;for(let k=1;k<=N;k++){t=div(mul(t,x),q(k));s=add(s,t);}return I(s[0]);}
const gLo=taylorIntegral(201),gHi=taylorIntegral(200);
const gamma=I(gLo[0],add(gHi,div(q(1),mul(q(3),expLower(q(27),150))))[1]);
function atan(n){let p=BigInt(n),s=q(0),even=null;for(let k=0;k<=129;k++){let t=q(k%2?-1n:1n,BigInt(2*k+1)*p);s=add(s,t);if(k===128)even=s;p*=BigInt(n)**2n;}return I(s[0],even[1]);}
const pi=sub(mul(q(16),atan(5)),mul(q(4),atan(239)));
const c2=root(q(2),3),c3=root(q(3),3),s3=root(q(3),2);
const CB=div(mul(q(3),sq(gamma)),mul(sq(c2),pi));
const CP=div(mul(q(2),pi),mul(mul(s3,gamma),c2));
const gap=sub(mul(q(2),CB),CP);
gt(gamma,dec("1.354117939425"),"gamma lower");
lt(gamma,dec("1.354117939427"),"gamma upper");
gt(CP,CB,"cross magnitude sign");
gt(gap,dec(".07983778"),"two temporal negative margin");
lt(CB,dec("1.103057"),"CB upper");
lt(CP,dec("2.126275"),"CP upper");
// Integral of min(nu,c/x) and the same-amplitude phase increment.
const ca=mul(q(9,2),root(mul(sq(q(1,6)),q(5,72)),3));
const ct=mul(q(9,4),root(sq(q(385,5184)),3));
lt(add(ca,ct),dec(".96"),"same temporal kernel Lipschitz");
lt(div(add(add(ca,ct),add(CB,div(CP,q(6)))),c3),dec("1.68"),"all four temporal kernel bound");
// Actual northern C(u) is analytic on .00056 and has modulus below 120.
// Parseval handles the first 40000 positive/negative Fourier orders.
const a=dec(".00056"),N=q(40000),one=q(1);
lt(q(80000),sq(q(283)),"finite Fourier Cauchy Schwarz");
gt(expLower(dec("22.4"),120),q(5000000000n),"Fourier tail exponential");
const invOneMinus=div(add(one,a),a);
const tailFourier=mul(q(240,5000000000n),add(mul(q(40001),invOneMinus),sq(invOneMinus)));
lt(tailFourier,q(4),"complete derivative Fourier tail");
const M1=add(mul(q(283),dec("279.26")),tailFourier);
lt(M1,q(80000),"actual northern first Fourier moment");
// Entire label-to-physical path stays in the existing .00114 strip.
lt(div(mul(mul(dec("2.353704"),dec("1.16163")),a),q(3)),dec(".00114"),"physical complex path");
lt(div(mul(dec("1.16163"),a),q(3)),dec(".000759"),"curvature complex path");
lt(sq(mul(dec(".919528"),dec("1.16163"))),dec("2.273511263"),"root analytic fractional power modulus");
lt(dec("117.807162"),q(118),"root Zc modulus");
lt(mul(mul(sq(q(2,3)),q(2,3)),q(3,2)),q(1),"root prefactor cubed");
const s0=dec(".0000038249"),gp=dec(".59058");
lt(sq(s0),mul(mul(q(4,9),sq(dec(".7369748"))),mul(dec("2.2447636438"),mul(sq(dec(".0003")),dec(".0003")))),"full true collar");
lt(mul(dec("4.59"),s0),q(1,2),"finite beta angle");
const lead=div(mul(gap,dec("37.84")),c3),table=[];
const rows=[[21,".1121"],[22,".8540"],[24,"1.6070"],[26,"1.9023"]];
for(const [power,target] of rows){
 const J=q(1n<<BigInt(power)),CH=add(dec("55.34"),div(dec("279.26"),J));
 const angular=div(mul(dec("1.68"),q(80000)),J);
 const tail=div(mul(q(5,36),CH),sq(root(mul(J,s0),3)));
 const beta=div(mul(mul(mul(q(6),root(s0,3)),gp),mul(add(q(2),div(gp,J)),CH)),sq(root(J,3)));
 const margin=sub(sub(sub(lead,angular),tail),beta);
 gt(margin,dec(target),"actual full two temporal collar J=2^"+power);
 table.push({J:"2^"+power,marginLowerNumerator:margin[0].toString(),claimed:target,
 angularUpperNumerator:angular[1].toString(),tailUpperNumerator:tail[1].toString(),betaUpperNumerator:beta[1].toString()});
}

// Full signed root-leading density: the additional R625 terms are retained.
const mu0=dec("2.273511263"),qnPsi=mul(dec(".919528"),dec("1.16163"));
const prefCube=div(mul(q(4,9),sq(sq(qnPsi))),sq(mu0));
lt(prefCube,q(1,8),"actual complex leading prefactor below one half");
const Lmu=div(dec("95.719262"),mul(q(2),mu0));
const deltaZ=add(add(mul(q(3,7),div(dec(".000001"),mul(q(6),mu0))),mul(q(6,35),mul(dec(".036445105"),Lmu))),add(mul(q(11,140),sq(dec(".036445105"))),div(dec("1.823234824"),q(14))));
lt(deltaZ,dec(".27"),"complete signed leading density difference");
const deltaC=mul(q(1,2),deltaZ);
lt(deltaC,dec(".135"),"complex leading angular difference");
const fullM1=add(q(80000),mul(dec(".27"),sq(invOneMinus)));
lt(fullM1,q(950000),"complete signed leading Fourier moment");
const fullL=add(dec("279.26"),div(dec(".27"),a));
lt(fullL,q(762),"complete signed leading real derivative");
const fullLead=div(mul(gap,dec("37.32868")),c3),fullTable=[];
for(const [power,target] of [[22,".4667"],[24,"1.4874"],[26,"1.8505"]]){
 const J=q(1n<<BigInt(power)),CH=add(dec("55.822"),div(q(762),J));
 const angular=div(mul(dec("1.68"),q(950000)),J);
 const tail=div(mul(q(5,36),CH),sq(root(mul(J,s0),3)));
 const beta=div(mul(mul(mul(q(6),root(s0,3)),gp),mul(add(q(2),div(gp,J)),CH)),sq(root(J,3)));
 const margin=sub(sub(sub(fullLead,angular),tail),beta);
 gt(margin,dec(target),"full signed leading actual collar J=2^"+power);
 fullTable.push({J:"2^"+power,marginLowerNumerator:margin[0].toString(),claimed:target,
 angularUpperNumerator:angular[1].toString(),tailUpperNumerator:tail[1].toString(),betaUpperNumerator:beta[1].toString()});
}


// The designated pure third-radial derivative at the same actual root.
function expUpper(x,N){
 let t=q(1),s=t;
 for(let k=1;k<=N;k++){t=div(mul(t,x),q(k));s=add(s,t);}
 const first=div(mul(t,x),q(N+1)),ratio=div(x,q(N+2));
 if(ratio[1]>=Q)throw Error("exponential tail ratio");
 return add(s,div(first,sub(q(1),ratio)));
}
const pureComplex=mul(dec("1.41"),expUpper(mul(q(1062),dec(".00114")),48));
lt(pureComplex,dec("4.75"),"actual pure root complex coefficient");
lt(add(add(q(120),dec(".135")),dec("4.75")),q(125),"entire root coefficient analytic bound");
const thetaPrime=div(mul(dec("2.353704"),dec("1.139416560")),q(3));
lt(thetaPrime,dec(".895"),"actual northern physical angular derivative");
const aPrime=div(mul(q(2,3),dec("3.364")),dec(".9015611125"));
const pureDerivative=add(mul(aPrime,dec("2.82")),mul(mul(q(1,2),dec(".895")),add(q(564),mul(dec("2.82"),q(1062)))));
lt(pureDerivative,q(1602),"entire pure coefficient real derivative");
lt(add(q(762),pureDerivative),q(2364),"whole physical root real derivative");
const entireTail=mul(q(25,24),tailFourier);
lt(entireTail,q(5),"entire root complete Fourier tail");
const entireM1=add(mul(q(283),q(2364)),entireTail);
lt(entireM1,q(669100),"entire root first Fourier moment");
const entireLead=div(mul(gap,dec("35.91868")),c3),entireTable=[];
for(const [power,target] of [[22,".4704"],[24,"1.4253"],[26,"1.7747"]]){
 const J=q(1n<<BigInt(power)),CH=add(dec("57.232"),div(q(2364),J));
 const angular=div(mul(dec("1.68"),q(669100)),J);
 const tail=div(mul(q(5,36),CH),sq(root(mul(J,s0),3)));
 const beta=div(mul(mul(mul(q(6),root(s0,3)),gp),mul(add(q(2),div(gp,J)),CH)),sq(root(J,3)));
 const margin=sub(sub(sub(entireLead,angular),tail),beta);
 gt(margin,dec(target),"whole physical leading root J=2^"+power);
 entireTable.push({J:"2^"+power,marginLowerNumerator:margin[0].toString(),claimed:target,
 angularUpperNumerator:angular[1].toString(),tailUpperNumerator:tail[1].toString(),betaUpperNumerator:beta[1].toString()});
}

console.log(JSON.stringify({allGatesPassed:true,gates,denominator:Q.toString(),gamma:gamma.map(String),CB:CB.map(String),CP:CP.map(String),twoTemporalGap:gap.map(String),firstFourierMomentUpper:M1[1].toString(),table,fullLeadingFirstMomentUpper:fullM1[1].toString(),fullTable,pureCoefficientComplexUpper:pureComplex[1].toString(),pureCoefficientDerivativeUpper:pureDerivative[1].toString(),wholeRootFirstMomentUpper:entireM1[1].toString(),entireTable},null,2));
