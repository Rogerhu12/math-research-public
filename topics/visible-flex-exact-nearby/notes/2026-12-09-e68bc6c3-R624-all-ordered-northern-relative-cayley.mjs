// All ordered northern physical high-mask relative Cayley: exact rational certificate.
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

const s0=q(".0000038249"),J0=q(2n**22n),cJ=div(17,mul(60,J0));
const s13=cu(s0),s23=pow(s13,2),s43=mul(s0,s13);
const rootMoment=mul(3,s13),a0=mul("1.5",s23),aLog=mul("2.25",s23),p0=mul(".75",s43);
const C2=div(250,pow(".00056",2));
const absMass=sum(mul("57.232",rootMoment),mul(".962",a0),mul("5650.007",s0),prod(3,2364,p0),mul("6540.1",s0));
const fDer=sum(mul(div("2.718282",".00028"),sum(
 prod(".962",add(mul("10.11",a0),div(aLog,3))),
 prod(5650,s0,add("5.59",div(2,3))),mul(".131",s0))),
 mul(18,a0),mul(40000,s0));
const derivativeMass=sum(mul(2364,rootMoment),fDer,prod(3,C2,p0),mul(1008000000,s0));
const jumpMass=prod("2.502",".00000193137",div(s0,prod(pow("1.43913",2),".99452",".00015109")),add(15,div(17,mul(40,J0))));
const scalarMass=sum(absMass,mul(cJ,derivativeMass),jumpMass);
gate(absMass,"2.74","complete physical absolute multiplier mass");
gate(mul(cJ,derivativeMass),".0004","complete physical weighted angular derivative mass");
gate(jumpMass,".000001","complete physical seam multiplier mass");
gate(scalarMass,3,"full scalar physical multiplier mass");
gate(prod(2,pow("1.000001",2),3),"6.1","full Jost two-carrier multiplier mass");
gate(mul(2,3),"6.1","full plane two-carrier multiplier mass");
const CH=add("57.232",div(2364,J0)),g=q(".59058");
const leading=div(mul("2.126275","57.232"),cl(3));
const angular=div(mul("1.68",669100),J0);
const tail=div(prod(5,CH),mul(36,pow(cl(mul(J0,s0)),2)));
const beta=prod(6,s13,g,div(1,pow(cl(J0),2)),add(2,div(g,J0)),CH);
const firstNorm=sum(leading,angular,tail,beta,".174368",".001212",".000000830",".189191");
gate(firstNorm,100,"complete physical first-insertion norm");
const B=q("12.2"),N=q(100);
const rows=[[22,".1056",".000479",".1051"],[24,"1.2547",".000191","1.2545"],[26,"1.6959",".000076","1.6958"]];
for(const[k,first,fee,left]of rows){
 const J=q(2n**BigInt(k)),c=div(B,mul(6,J)),ec=expUp(c);
 const eta=prod(div(pow(B,2),12),div(1,pow(cl(J),2)),ec);
 const hNorm=add(N,eta),zeta=div(hNorm,prod(12,J,cl(J)));
 const cay=div(mul(hNorm,zeta),sub(1,zeta));
 gate(ec,2,"ordinary Cayley resolvent range J2^"+k);
 gate(zeta,1,"weighted Cayley resolvent range J2^"+k);
 gate(add(eta,cay),fee,"all ordered relative Cayley correction J2^"+k);
 gate(add(left,fee),first,"strict full high-mask Cayley negative margin J2^"+k);
 console.log("ALL_ORDERED_NORTH J=2^"+k+" negative margin > "+left);
}
console.log("Exact rational gates passed: "+checks);
