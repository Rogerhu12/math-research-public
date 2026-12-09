// Northern physical two-temporal first insertion: exact rational certificate.
// Every decimal denotes an exact rational. Roots are enclosed by integer powers.
// No floating-point value enters a gate.
function gcd(a,b){while(b!==0n)[a,b]=[b,a%b];return a<0n?-a:a;}
function f(n,d=1n){if(d<=0n)throw Error("denominator");const g=gcd(n,d);return[n/g,d/g];}
function q(x){if(Array.isArray(x))return x;const[a,b=""]=String(x).split(".");return f(BigInt((a||"0")+b),10n**BigInt(b.length));}
function add(a,b){const[n,d]=q(a),[m,e]=q(b);return f(n*e+m*d,d*e);}
function sub(a,b){const[n,d]=q(a),[m,e]=q(b);return f(n*e-m*d,d*e);}
function mul(a,b){const[n,d]=q(a),[m,e]=q(b);return f(n*m,d*e);}
function div(a,b){const[n,d]=q(a),[m,e]=q(b);if(m<=0n)throw Error("positive divisor");return f(n*e,d*m);}
function pow(a,k){const[n,d]=q(a);return f(n**BigInt(k),d**BigInt(k));}
const sum=(...a)=>a.reduce(add,q(0)),prod=(...a)=>a.reduce(mul,q(1));
function lt(a,b){const[n,d]=q(a),[m,e]=q(b);return n*e<m*d;}
let checks=0;
function gate(a,b,label){if(!lt(a,b))throw Error(label);checks++;console.log(label+(Array.isArray(b)?" verified":" < "+b));}
const precision=10n**45n;
function root(a,n,up){
 const[x,y]=q(a);if(x<0n)throw Error("negative root");
 const target=x*precision**BigInt(n),N=target/y;
 let lo=0n,hi=1n<<((BigInt(N.toString(2).length)+BigInt(n))/BigInt(n));
 while(hi-lo>1n){const m=(lo+hi)>>1n;if(m**BigInt(n)<=N)lo=m;else hi=m;}
 if(up&&lo**BigInt(n)*y<target)lo++;
 return f(lo,precision);
}
const su=x=>root(x,2,true),sl=x=>root(x,2,false),cu=x=>root(x,3,true),cl=x=>root(x,3,false);
function expLow(x,n=128){let s=q(1),t=q(1);for(let k=1;k<=n;k++){t=div(mul(t,x),k);s=add(s,t);}return s;}
function expUp(x){
 if(lt(x,0)||!lt(x,"1.01"))throw Error("exponential range");
 let s=q(1),t=q(1);for(let k=1;k<=40;k++){t=div(mul(t,x),k);s=add(s,t);}
 const next=div(mul(t,x),41);
 return add(s,div(next,sub(1,div(x,42))));
}
const h=q(".0002544"),s0=q(".0000038249"),tk=q(".00015109");
const mu=q("2.25915337"),mu0=q("2.273511263"),muM=q("2.274");
const Qlo=q(".919527"),Qhi=q(".919528"),plo=q(".9015611125"),phi=q("1.139416560");
const H=q(".036717406"),C=q("10.629124"),R=q("5.90826");
const d0lo=q("1.43913"),d0hi=q("1.819013"),dlo=q("1.43455"),dhi=q("1.81904");
gate(d0lo,div(sl(mu0),mul(Qhi,phi)),"lower root density");
gate(div(su(muM),mul(Qlo,plo)),d0hi,"upper root density");
const eh=expUp(mul(H,h));
gate(dlo,div(sl(mu),prod(eh,Qhi,phi)),"lower physical density");
gate(div(mul(eh,su(muM)),mul(Qlo,plo)),dhi,"upper physical density");
gate(s0,prod(div(2,3),dlo,h,sl(h)),"common optical collar fits true material core");
const kap=q("22.388");gate(div(mul(6,"3.364"),plo),kap,"endpoint logarithmic shift");
const b=sum(mul(C,h),mul(kap,s0));
const ell=sum(prod(div(8,3),C,h),prod(div(5,3),kap,s0));
const ab=q(".99452");
gate(expUp(sum(prod(2,C,h),mul(kap,s0))),div(1,ab),"inverse density product");
const cmax=q("1.2161");gate(prod(div(2,3),d0hi,expUp(b)),cmax,"upper optical clock");
const N0=q("118.071"),Na=q("1.84794"),Nb=q("8162.74");
const JH=q(".00000112584"),JB=q(".00000193137"),jg=q(".000001");
const denom=mul(pow(d0lo,2),ab),ag=q(".9"),bg=q("5650");
gate(div(Na,denom),ag,"scaled remainder square-root coefficient");
const pref=prod(div(N0,pow(d0lo,2)),expUp(add(mul(div(2,3),b),ell)));
const dens=mul(pref,add(mul(div(8,3),C),prod(div(5,3),kap,cmax,su(h))));
gate(add(div(Nb,denom),dens),bg,"scaled remainder linear coefficient");
gate(div(add(JB,div(JH,14)),denom),jg,"scaled seam envelope");
gate(add(N0,"2.107"),121,"full real numerator");
gate(sum(mul(ag,su(h)),mul(bg,h),jg),"1.452","scaled real bound");
const complexDen=prod(div(2,3),".718",sl(mu));
const mc=add(div("185.671",mul(mu,pow(".718",2))),div(125,cl(pow(complexDen,2))));
gate(mc,320,"complete fixed-material-time complex scaled remainder");
const lo=sum(C,prod(R,h,su(h)),prod(kap,su(h),dhi));
gate(lo,"11.281","opposite density logarithmic derivative");
const lobar=prod(div(3,5),expUp(mul(2,b)),"11.281");
gate(lobar,"6.81","mean density logarithmic derivative");
gate(add(C,"11.281"),22,"two density logarithmic derivatives");
const T=q("2.502"),physDen=pow(dlo,2);
const chainA=prod(T,add(div("11.644",physDen),ag),cu(cmax));
const rootD=prod(div(N0,pow(d0lo,2)),expUp(mul(div(2,3),b)));
const chainB=mul(T,sum(div(sum("14294",mul(22,121),div(JH,mul(4,tk))),physDen),
 prod(div(2,3),rootD,"6.81"),bg,div(jg,tk)));
gate(chainA,18,"fixed-optical-time chain singular coefficient");
gate(chainB,40000,"fixed-optical-time chain constant");
gate(mul(ag,cu(cmax)),".962","optical singular coefficient");
gate(div(jg,tk),".007","optical seam envelope constant");
gate(pow(prod(div(320,ag),cu(div(cmax,s0))),3),pow(expLow("10.11"),3),"first logarithm");
gate(prod(pow(div(320,bg),3),pow(div(cmax,s0),2)),pow(expLow("5.59"),3),"second logarithm");
gate(div(320,jg),expLow("19.59"),"seam logarithm");
gate(prod(div(jg,tk),"19.59"),".131","logarithmic seam constant");
gate(expUp(1),"2.718282","Euler number");
const delta=q(".02315"),factor=q("4.000002"),lip=div(17,60),strip=q(".00028");
const C2=div(250,pow(".00056",2));
const cases=[
 [22,"6.5410203",".174368",".001212",".000000830",".189191",".4704",".1056"],
 [24,"7.9273146",".082711",".000473",".000000330",".087344","1.4253","1.2547"],
 [26,"9.3136090",".038890",".000187",".000000131",".039683","1.7747","1.6959"]
];
for(const[k,L,coreCut,footCut,jumpCut,labelCut,rootMargin,left]of cases){
 const J=q(2n**BigInt(k)),j13=cl(J),j23=pow(j13,2);
 const logArg=div(mul(s0,J),delta);
 gate(1,logArg,"interior split J2^"+k);gate(logArg,expLow(L),"moment logarithm J2^"+k);
 gate(div(delta,J),prod(div(2,3),dlo,tk,sl(tk)),"seam after splitting point J2^"+k);
 const d23=cu(pow(delta,2)),s13=cl(s0);
 const I0=prod(div(delta,j23),add("1.5",L));
 // The negative endpoint term in I_(1/3) is discarded upward.
 const I1=div(mul(6,d23),j13);
 const L0=prod(div(delta,j23),sum(mul("1.5",L),"2.25",div(pow(L,2),2)));
 const L1=add(prod(6,div(d23,j13),L),div(mul(9,delta),mul(j23,s13)));
 const real=sum(mul(".962",I1),mul("5650.007",I0));
 const three=mul(div("2.718282",strip),sum(
   prod(".962",add(mul("10.11",I1),div(L1,3))),
   prod(bg,add(mul("5.59",I0),mul(div(2,3),L0))),mul(".131",I0)));
 const chain=sum(mul(18,I1),mul(40000,I0));
 const fee=mul(factor,add(real,prod(div(lip,J),add(three,chain))));
 gate(fee,coreCut,"complete continuous coefficient charge J2^"+k);
 const Iminus=prod(3,div(delta,j23),cu(s0));
 const foot=prod(factor,3,add(2364,prod(div(lip,J),C2)),Iminus);
 gate(foot,footCut,"true foot to midpoint charge J2^"+k);
 // BV commutator plus the zero-mean sawtooth compensation; pi cancels.
 const jump=prod(factor,T,JB,div(delta,prod(j23,denom,tk)),add(15,div(17,mul(40,J))));
 gate(jump,jumpCut,"complete seam coarea charge J2^"+k);
 gate(sum(left,coreCut,footCut,jumpCut,labelCut),rootMargin,"retained physical negative margin J2^"+k);
 console.log("PHYSICAL_CORE J=2^"+k+" negative margin > "+left);
}
console.log("Exact rational gates passed: "+checks);
