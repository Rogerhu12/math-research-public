// Exact rational gates for the actual complex parent of the R607 regular temporal block.
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a};
const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(!d)throw Error("zero divisor");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return[n/g,d/g]};
const q=x=>{if(Array.isArray(x))return x;const s=String(x);if(!s.includes("."))return Q(s);const t=s.split(".");return Q(t[0]+t[1],10n**BigInt(t[1].length))};
const add=(...v)=>v.map(q).reduce((a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),Q(0));
const neg=x=>{const a=q(x);return Q(-a[0],a[1])};
const sub=(a,b)=>add(a,neg(b));
const mul=(...v)=>v.map(q).reduce((a,b)=>Q(a[0]*b[0],a[1]*b[1]),Q(1));
const div=(a,b)=>{a=q(a);b=q(b);return Q(a[0]*b[1],a[1]*b[0])};
const pow=(x,n)=>{x=q(x);return Q(x[0]**BigInt(n),x[1]**BigInt(n))};
const lt=(a,b)=>{a=q(a);b=q(b);if(a[0]*b[1]>=b[0]*a[1])throw Error("strict gate")};
const up=(x,n=12)=>{x=q(x);const p=10n**BigInt(n),v=(x[0]*p+x[1]-1n)/x[1];return String(v/p)+"."+String(v%p).padStart(n,"0")};
const expLo=(x,n=40)=>{x=q(x);let t=Q(1),s=t;for(let k=1;k<=n;k++){t=div(mul(t,x),k);s=add(s,t)}return[s,t]};
const expHi=x=>{x=q(up(x,24));const [s,t]=expLo(x);return q(up(add(s,div(div(mul(t,x),41),sub(1,div(x,42)))),24))};
const c0=q(5582),b0=q("3.364"),m0=q(".9015611125"),M0=q("1.139416560");
const ratio=q("1.447"),step=q(".000035"),N=16;
lt(9000000,mul(c0,pow(ratio,20)));
let V=Q(0),E=Q(0);
for(let k=0;k<N;k++){const ck=mul(c0,pow(ratio,k+1));V=add(V,mul(step,ck));E=add(E,mul(pow(step,2),sub(N-k,".5"),ck));}
const y=mul(N,step),im=add(mul(y,b0),E);
lt(".87959",sub(m0,E));lt(im,".023851");
lt(add(pow(add(M0,E),2),pow(im,2)),pow("1.16163",2));
const piLo=q("3.141592653589793"),piHi=q("3.141592653589794");
const xx=div(4,mul(piLo,sub(1,div(".00114",".002352")))),zz=div(sub(xx,1),add(xx,1));
const logX=mul(2,add(zz,div(pow(zz,3),mul(3,sub(1,pow(zz,2))))));
const arg=add(mul(div(".267336",piLo),logX),div(".023851",".87959"));
lt(arg,".104501");lt(expHi(".259"),"1.296");
const rAbsLo=div(1,mul("1.296",".919528","1.16163"));
const rRealLo=mul(rAbsLo,sub(1,div(pow(arg,2),2)));
const rAbsHi=div("1.296",mul(".919527",".87959"));
lt(".718",rRealLo);lt(rAbsHi,"1.603");
lt(div(arg,sub(1,div(pow(arg,2),2))),".106");
lt(".44",mul(div(rAbsLo,"1.603"),sub(1,div(pow(mul(2,arg),2),2))));
lt(div("1.603",".718"),"2.233");
const eta=q(".106"),etaPi=mul(eta,piHi),hp=div(etaPi,2);
const coshHi=add(1,div(pow(hp,2),mul(2,sub(1,div(pow(hp,2),12)))));
lt(mul("2.233",expHi(etaPi),coshHi),"3.18");
lt(add(1,expHi(etaPi)),"2.4");
lt(pow(".668",2),div(sub(1,eta),2));
lt("3.18",pow("1.18",7));lt("2.4",pow("1.158",6));
lt(1,mul(pow("1.603",6),pow(".668",7)));
const L=add(1,mul("1.603",add("1.18",div(mul("2.4",".158"),"1.4"))));
lt(L,"3.326");
lt(div("3.233","1.44"),expLo(".81")[0]);lt(pow("1.4142",2),2);
lt("2.718",expLo(1)[0]);lt(1,mul(".44",pow("1.508",2)));
const curve=mul("1.508",add(1,div(".81",mul("1.4142","2.718"))));
lt(curve,"1.827");lt(mul(pow("3.326",2),add(1,"1.827")),"31.28");
lt(mul("7.278",pow(".0805",2)),pow(mul(".898",".242"),2));
lt(30,pow("5.478",2));
const h=q(".0008"),sqrtH=q(".028285"),sqrtHlo=q(".028284");
lt(h,pow(sqrtH,2));lt(pow(sqrtHlo,2),h);
lt(mul(2,"4.59","1.603",div(2,3),"5.478",h,sqrtH),1);lt(mul(4,pow("4.59",2)),1000);
lt(mul(".00028",div("1.531",3),expHi(mul(2,".267335669")),"2.353704"),".00114");
const rows=[
 {mu:"20.35",rootLo:"4.511",rootHi:"4.533",muHi:"20.539",q2:"231.543857",q3:"86.250207",H:".044352370",Htheta:".998182880",weightedB:"2.537447097",weightedDH:".395737604",exterior:"2345.452945"},
 {mu:"2.1964",rootLo:"1.482",rootHi:"1.508",muHi:"2.274",q2:"95.719262",q3:".000001",H:".037796969",Htheta:".157697888",weightedB:".215379718",weightedDH:"1.250534031",exterior:"8755.014641"}
];
let bare=Q(0),label=Q(0),sine=Q(0),exterior=Q(0),pole=Q(0);
const details=[];
for(const e of rows){
 lt(pow(e.rootLo,2),e.mu);lt(e.muHi,pow(e.rootHi,2));
 const l=div(e.q2,mul(4,e.mu)),lp=add(div(e.q3,mul(6,e.mu)),div(pow(e.q2,2),mul(8,pow(e.mu,2))));
 const R=mul(div(mul(2,"5.478"),".0805"),expHi(mul(e.H,h)),e.Htheta);
 const b1=add(l,e.H,mul(R,h,sqrtH)),K=expHi(mul(b1,h)),S1=mul(".4",K,b1),iv=div(1,sub(1,mul(S1,h))),dh=mul(".4",R,pow(h,2),sqrtH);
 lt(mul(S1,h),1);
 const c=add(div(mul(K,pow(b1,2)),14),mul(div(5,16),pow(S1,2),add(3,mul(2,S1,h)),pow(iv,2)),div(pow(l,2),4),div(lp,2),div(mul(e.H,l),2));
 const bi=div(add(div(add(mul(2,sqrtH,lp),e.weightedDH),12),mul(2,sqrtH,c),mul(R,h,add(div(5,32),div(mul(expHi(dh),pow(iv,2)),8))),e.weightedB),mul(".718",e.rootLo));
 const zi=mul(div(2,3),e.rootHi,h,sqrtH);
 bare=add(bare,bi);label=add(label,mul(4980000,"1.603",zi));sine=add(sine,mul(1000,"1.603",zi));
 exterior=add(exterior,div(e.exterior,".718"));
 pole=add(pole,div(mul("1.603",div(5,36),div(pow(piHi,2),4)),mul(pow(".718",2),div(2,3),e.rootLo,h,sqrtHlo)));
 details.push({bare:up(bi),R:up(R),l:up(l),lprime:up(lp)});
}
const footMass=add(bare,label,sine,exterior,pole);
lt(footMass,79600);lt(mul("31.28",footMass),2500000);
const a=q(".00028"),low=q(27500),outer=q(131072),mass=q(2500000);
lt(1,mul(2,a,outer));
const decay=sub(mul(2,a,sub(add(outer,1),low)),div(mass,mul(6,low)));
lt(0,decay);
let term=Q(1),series=term;
for(let k=1;k<=180;k++){term=div(mul(term,decay),k);series=add(series,term);}
const buffer=div(mul("1.733","6.012",outer,pow(mass,2)),mul(2,".63",6,low,series));
lt(3,pow("1.733",2));lt(buffer,".000011");
const receipt={northWidth:".00056",northTaylorRemainder:up(E),northSecond:up(add(b0,V)),northThird:up(mul(c0,pow(ratio,N))),rArgument:up(arg),rRealLower:".718",rModulusUpper:"1.603",heightOperator:up(L),curveOperator:up(curve),details,coreBare:up(bare),coreLabel:up(label),coreSine:up(sine),exterior:up(exterior),referencePole:up(pole),fullFootMass:up(footMass),parentMass:up(mul("31.28",footMass)),statedParentMass:2500000,a:".00028",L:27500,J:131072,decay:up(decay),twoGammaBuffer:up(buffer)};
if(typeof console!=="undefined")console.log(JSON.stringify(receipt,null,2));
export {receipt};
