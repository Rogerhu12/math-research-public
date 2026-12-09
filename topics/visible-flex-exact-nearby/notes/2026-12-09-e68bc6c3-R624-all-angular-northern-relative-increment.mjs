// Northern relative increment with every angular order, including both means.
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


// Full angular intermediate space; the zero pair uses an exact Sigma-unitary squeeze.
const s0=q(".0000038249"),s13=cu(s0),s23=pow(s13,2),s43=mul(s0,s13);
const rootMoment=mul(3,s13),a0=mul("1.5",s23),aLog=mul("2.25",s23),p0=mul(".75",s43);
const C2=div(250,pow(".00056",2));
const absMass=sum(mul("57.232",rootMoment),mul(".962",a0),
 mul("5650.007",s0),prod(3,2364,p0),mul("6540.1",s0));
const fDer=sum(mul(div("2.718282",".00028"),sum(
 prod(".962",add(mul("10.11",a0),div(aLog,3))),
 prod(5650,s0,add("5.59",div(2,3))),mul(".131",s0))),
 mul(18,a0),mul(40000,s0));
const derivativeMass=sum(mul(2364,rootMoment),fDer,prod(3,C2,p0),mul(1008000000,s0));
const coarea=prod("2.502",".00000193137",
 div(s0,prod(pow("1.43913",2),".99452",".00015109")));
const jumpVariation=prod(3,div(22,7),coarea);
gate(absMass,"2.733","complete physical multiplier absolute time mass");
gate(derivativeMass,5423,"complete physical AC derivative time mass");
gate(jumpVariation,".00000056","complete seam total variation time mass");

const nu=div(1,6),squeeze=q(".32"),zeroAmplitude=q(".23");
gate(prod(2,"4.59",s0),pow(div(zeroAmplitude,"1.25"),6),"complete true zero-frequency beta amplitude");
gate(div(sub(2,sl(3)),4),pow(".259",2),"true mean amplitude sector sine");
const planeSquared=prod(div(6,".63"),pow(squeeze,2));
const trueSquared=prod(div(6,".63"),pow(zeroAmplitude,2),
 add(pow(squeeze,2),pow(div(".259",squeeze),2)));
gate(planeSquared,1,"transformed full plane mean column amplitude");
gate(trueSquared,pow(".62",2),"transformed full true mean column amplitude");

const beta=q(".499"),epsilon=sub(".5",beta),delta=sub(beta,div(1,6));
const sawComm=div(add(div(1,epsilon),"2.5"),"3.14159");
gate(add(".5",sawComm),320,"unit-jump sawtooth norm including zero input and output");
const V=q(".00000056"),A=add("2.733",div(V,2)),L=add(5423,V);
const multiplierMass=add(su(mul(A,add(mul(2,A),L))),mul(320,V));
const parentMass=prod(2,add(1,pow("1.24",2)),multiplierMass);
const ordinaryMass=div(prod(2,add(1,pow("1.24",2)),"2.733"),6);
gate(parentMass,620,"both directed complete fractional parent time masses");
gate(ordinaryMass,"2.312","both directed ordinary generator time masses");
const growth=pow(expUp(div("2.312",4)),4);
gate(growth,"10.1","all intervening ordinary ordered histories");
const coefficient=div(mul(pow(620,2),growth),12);
const rows=[[28,18,"1.24",".4558","2.195"],
 [30,19,".62","1.0758",".930"],
 [32,21,".155","1.5408",".650"]];
for(const[k,integerPower,fee,left,inverse]of rows){
 gate(integerPower,mul(mul(2,delta),k),"integer lower exponent at J2^"+k);
 const eta=div(coefficient,q(2n**BigInt(integerPower)));
 gate(eta,fee,"all angular return histories at J2^"+k);
 gate(add(fee,left),"1.6959","strict real coercivity at J2^"+k);
 gate(div(1,left),inverse,"bounded high increment inverse at J2^"+k);
 console.log("ALL_ANGULAR_NORTH J>=2^"+k+" coercivity > "+left+" inverse < "+inverse);
}
console.log("Exact rational gates passed: "+checks);
