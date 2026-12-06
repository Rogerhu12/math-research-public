// All terminating decimals below are interpreted as rational numbers.
function gcd(a,b){while(b){const t=a%b;a=b;b=t;}return a<0n?-a:a;}
function rat(n,d=1n){const t=gcd(n,d);if(d<=0n)throw Error("positive denominator required");return {n:n/t,d:d/t};}
function R(x){if(typeof x==="object")return x;const s=String(x),p=s.split("."),e=(p[1]||"").length;return rat(BigInt(p.join("")),10n**BigInt(e));}
function add(...xs){return xs.map(R).reduce((a,b)=>rat(a.n*b.d+b.n*a.d,a.d*b.d),R("0"));}
function mul(...xs){return xs.map(R).reduce((a,b)=>rat(a.n*b.n,a.d*b.d),R("1"));}
function div(a,b){a=R(a);b=R(b);return rat(a.n*b.d,a.d*b.n);}
function sub(a,b){b=R(b);return add(a,rat(-b.n,b.d));}
function lt(a,b){a=R(a);b=R(b);return a.n*b.d<b.n*a.d;}
function bound(name,v,x){if(!lt(v,x))throw Error(name);return {name,upper:x};}
const r=".02",cu=".9997",x=".003",dc=".013",db=".0315",d=".0000012",cr=".007",out=[];
const gl=add(div(mul(2,cr),sub(1,cr)),div(mul(cr,cr),mul(sub(1,cr),sub(1,cr))),".000022");
const lip=div(mul(2,gl),sub(1,mul("6.42",gl)));
out.push(bound("curvature mixed error derivative",lip,db),bound("curvature mean derivative",mul(".401",lip),dc));
const beta=mul(x,add(1,db)),aa=mul(x,add(1,dc)),Lb=add(x,mul(add(1,aa),d),div(mul(beta,add(1,d)),3));
const h=add(div(add(r,mul(r,add(1,mul(x,dc),mul(x,d)))),cu),div(mul(r,Lb),8),div(mul(r,beta,add(1,d)),3));
const im=add(div(mul(r,beta,h),3),div(mul(r,r,add(1,aa),Lb),8));
const Ld=add(1,aa,div(beta,3)),hd=add(div(mul(r,x),cu),div(mul(r,Ld),8),div(mul(r,beta),3));
const Dd=add(div(mul(r,beta,hd),3),div(mul(r,r,add(1,aa),Ld),8));
const La=add(1,mul(d,add(1,dc)),div(mul(add(1,db),add(1,d)),3));
const ha=add(div(mul(r,add(dc,d)),cu),div(mul(r,La),8),div(mul(r,add(1,db),add(1,d)),3));
const di=div(add(div(mul(r,add(mul(add(1,db),h),mul(beta,ha))),3),div(mul(r,r,add(mul(add(1,dc),Lb),mul(add(1,aa),La))),8)),sub(1,Dd));
const diff=add(mul(add(1,aa),di),mul(d,add(1,dc)),div(add(db,mul(add(1,db),d),mul(beta,di)),3));
out.push(bound("L norm",Lb,".004033"),bound("h norm",h,".040044"),bound("D image",im,".000001029"),bound("D contraction",Dd,".000050410"),bound("D response",di,".000343201"),bound("complete scalar chart defect derivative",diff,".010847"));
const invrad=mul(x,sub(1,".010847"));out.push(bound("scalar data radius", ".00296745",invrad));
const direct=div(mul(r,beta,r),mul(3,cu,sub(1,Dd))),dhA=div(add(".00296745",mul(Ld,direct)),sub(1,".010847")),dhD=add(mul(di,dhA),direct);
const dhMean=mul(dc,dhA),dhB=mul(add(1,db),dhA);
const hPair=add(div(mul(r,add(1,mul(x,dc),mul(x,d),dhMean,mul(dhA,d),mul(x,dhD))),cu),div(mul(r,add(mul(add(beta,dhB),add(1,d)),mul(beta,dhD))),3));
out.push(bound("fixed-curvature explicit center derivative",direct,".0000004128"),bound("total curvature derivative",dhA,".003000411"),bound("total normal component derivative",dhD,".000001443"),bound("total mean correction derivative",dhMean,".000039006"),bound("total mixed trace derivative",dhB,".003094925"),bound("h plus center derivative",hPair,".02004883"),bound("normalized scalar mean derivative error",add(mul(d,d),mul(d,dhD),mul(".040044",hPair)),".00080284"));
const meanHold=div(add(mul(h,add(ha,mul(hd,di))),div(mul(r,r,9,Lb,add(La,mul(Ld,di))),64),mul(d,di)),sub(1,".010847"));
const E0=add(mul(x,add(db,diff)),mul(beta,d)),EA=add(db,diff,mul(add(1,db),d),mul(beta,di));
const EX=add(E0,mul(EA,dhA),mul(add(beta,Ld),direct)),iv=div(1,sub(1,".00080284"));
const meanA=div(add(dc,d,mul(x,di)),sub(1,".010847")),meanX=add(mul(x,dc),mul(x,d),mul(dc,dhA),mul(dhA,d),mul(x,dhD));
out.push(bound("full angular to mixed principal error",add(div(EA,sub(1,".010847")),mul(EX,iv,meanHold)),".0431"),
 bound("mean to mixed principal error",mul(EX,iv),".00027"),
 bound("full angular to mean principal error",add(meanA,mul(add(1,meanX),iv,meanHold)),".0141"),
 bound("mean to mean principal error",mul(add(".00080284",meanX),iv),".0010"));
console.log(JSON.stringify(out,(_,v)=>typeof v==="bigint"?String(v):v));
