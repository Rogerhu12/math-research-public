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

const amax=q("1.24"),diffMax=add(1,amax),dLarge=q(".024"),factorLarge=mul(2,add(1,amax));
gate(add(div(5,216),mul(".59058",s0)),dLarge,"uniform actual amplitude difference numerator");
const Acoef=cu(prod(pow(diffMax,2),dLarge));
const I0large=prod("1.5",Acoef,s23),I1large=prod(3,Acoef,s13);
const IL0=prod("2.25",Acoef,s23),IL1=prod(9,Acoef,s13);
const Ifoot=mul(Acoef,s0);
const derivativeLarge=sum(mul(div("2.718282",".00028"),sum(
prod(".962",add(mul("10.11",I1large),div(IL1,3))),
prod(5650,add(mul("5.59",I0large),mul(div(2,3),IL0))),
mul(".131",I0large))),mul(18,I1large),mul(40000,I0large));
const seamSlow=prod(div(2,3),"1.43455",".00015109",sl(".00015109"));
const seamAmp=div(Acoef,cl(seamSlow));
const rowsLow=[
 [12,"15.8",600,".54",[[24,"1.2547",".7146"],[26,"1.6959","1.1558"]]],
 [14,"14.4",250,".0394",[[22,".1056",".0661"],[24,"1.2547","1.2152"],[26,"1.6959","1.6564"]]]
];
for(const[k,Bcut,Ncut,feeCut,observations] of rowsLow){
 const L=q(2n**BigInt(k)),cLow=div(17,mul(60,L));
 const jumpLow=prod("2.502",".00000193137",div(s0,prod(pow("1.43913",2),".99452",".00015109")),add(15,div(17,mul(40,L))));
 const scalarLow=sum(absMass,mul(cLow,derivativeMass),jumpLow);
 const bLow=prod(2,add(pow(amax,2),1),scalarLow);
 gate(bLow,Bcut,"complete directed parent mass P2^"+k);
 const cH=add("57.232",div(2364,L));
 const rootLow=sum(leading,div(mul("1.68",669100),L),
 div(prod(5,cH),mul(36,pow(cl(mul(L,s0)),2))),
 prod(6,s13,".59058",div(1,pow(cl(L),2)),add(2,div(".59058",L)),cH));
 const continuousLow=mul(factorLarge,sum(mul(".962",I1large),mul("5650.007",I0large),mul(cLow,derivativeLarge)));
 const footLow=prod(factorLarge,3,add(2364,mul(cLow,C2)),Ifoot);
 const labelLow=prod(factorLarge,add("6540.1",mul(cLow,1008000000)),I0large);
 const seamLow=prod(factorLarge,seamAmp,jumpLow);
 const normLow=sum(rootLow,continuousLow,footLow,labelLow,seamLow);
 gate(normLow,Ncut,"complete first-insertion norm P2^"+k);
 const ecLow=expUp(div(Bcut,mul(6,L)));
 gate(ecLow,2,"ordinary buffered Cayley domain P2^"+k);
 const eta=prod(div(pow(Bcut,2),12),div(1,pow(cl(L),2)),ecLow);
 const Hbound=add(Ncut,eta),zeta=div(Hbound,prod(12,L,cl(L)));
 gate(zeta,1,"whole buffered Cayley domain P2^"+k);
 const fee=add(eta,div(mul(Hbound,zeta),sub(1,zeta)));
 gate(fee,feeCut,"every intervening buffered history P2^"+k);
 for(const[j,first,left]of observations){
   gate(sum(left,feeCut),first,"observed high negative margin P2^"+k+" to E2^"+j);
   console.log("BUFFERED_NORTH P>=2^"+k+" E>=2^"+j+" negative margin > "+left);
 }
}
console.log("Exact rational gates passed: "+checks);
