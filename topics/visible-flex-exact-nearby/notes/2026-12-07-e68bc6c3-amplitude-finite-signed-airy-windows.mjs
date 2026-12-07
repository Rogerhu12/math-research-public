/* Directed finite-window Airy and co-propagating moment truncations. */
const S=1n<<240n;
const ceil=(a,b)=>(a+b-1n)/b;
const integer=n=>BigInt(n)*S;
function dec(str){
 const [w,h='']=String(str).split('.');
 return ceil(BigInt(w+h)*S,10n**BigInt(h.length));
}
const mul=(a,b)=>ceil(a*b,S);
const div=(a,b)=>ceil(a*S,b);
function root(a,k){
 const power=BigInt(k),target=a*S**(power-1n);
 let lo=0n,hi=S;
 while(hi**power<target)hi*=2n;
 while(hi-lo>1n){const m=(lo+hi)/2n;if(m**power>=target)hi=m;else lo=m;}
 return hi;
}
function format(a,p=20){
 const scale=10n**BigInt(p),n=ceil(a*scale,S);
 return String(n/scale)+'.'+String(n%scale).padStart(p,'0');
}
function waveTerms(z,n){
 const z3=mul(z,mul(z,z));
 let p=integer(1),q=p,P=p,Q=p;
 for(let k=1;k<=n;k++){
   p=ceil(mul(p,z3),BigInt(3*k*(3*k-1)));
   q=ceil(mul(q,z3),BigInt(3*k*(3*k+1)));
   P+=p;Q+=q;
 }
 const r=ceil(z3,BigInt((3*n+3)*(3*n+2)));
 if(r>=S)throw Error('tail ratio');
 const tail=div(mul(r,mul(dec('.356'),p)+mul(dec('.26'),mul(z,q))),S-r);
 const whole=mul(dec('.356'),P)+mul(dec('.26'),mul(z,Q))+tail;
 return {whole,tail};
}
function realTaylor(u,p){
 let v=integer(1);
 for(let j=1;j<=p+1;j++)v=ceil(mul(v,u),BigInt(j));
 return v;
}
export function priceWindow(J,airyTerms=10,rotationDegree=20){
 const n=integer(3*J),n13=root(n,3),n23=mul(n13,n13),pi=div(integer(355),integer(113));
 let raw=0n,co=0n,error=0n,quadratic=0n,wave=0n,rot=0n;
 for(const [dd,C0,C1,C2] of [['.00000755310','12.27','1688.981','11783.48'],
                ['.00000918954','72.00','3631.596','128175.65']]){
  const d=dec(dd),d12=root(d,2),hom=dec(C0)+mul(d,dec(C1));
  const z=mul(n23,d),a=waveTerms(z,airyTerms),length=d12;
  const Smax=ceil(2n*mul(d,d12),3n),u=2n*mul(n,Smax),tr=realTaylor(u,rotationDegree);
  const surf=ceil(4n*mul(pi,mul(n13,mul(d,hom))),3n);
  const rawNorm=mul(surf,2n*mul(a.whole,a.whole));
  const coNorm=ceil(2n*mul(d12,hom),3n);
  const eAir=mul(surf,4n*mul(a.whole,a.tail)+2n*mul(a.tail,a.tail));
  const eCo=mul(coNorm,tr);
  const e2=ceil(2n*mul(dec(C2),mul(mul(d,d),length)),3n);
  raw+=rawNorm;co+=coNorm;wave+=eAir;rot+=eCo;quadratic+=e2;error+=eAir+eCo;
 }
 return {J,airyTerms,rotationDegree,directHomogeneous:format(raw,12),coHomogeneous:format(co,12),
   homogeneousDifference:format(raw+co,12),waveTruncation:format(wave,30),coTruncation:format(rot,30),
   combinedTruncation:format(error,30),actualNonlinearNormalRemainder:format(quadratic,14)};
}
export function examples(){return [[200,7,14],[11700,7,14],[262144,9,18],[1000000,10,24],[10000000,18,48],[100000000,40,144]].map(x=>priceWindow(...x));}

// The evaluator returns mathematical intervals for the two polynomial moments.
// Each true Fourier multiplier of V_0 or V_1 is an independent input.
const downq=(a,b)=>a>=0n?a/b:-ceil(-a,b);
const upq=(a,b)=>-downq(-a,b);
const rat=(a,b=1n)=>[downq(a*S,b),upq(a*S,b)];
const pp=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const mm=a=>[-a[1],-a[0]];
const diff=(a,b)=>pp(a,mm(b));
function prod(a,b){
 const p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]].sort((x,y)=>x<y?-1:x>y?1:0);
 return [downq(p[0],S),upq(p[3],S)];
}
const by=(a,n)=>[downq(a[0],BigInt(n)),upq(a[1],BigInt(n))];
function inv(a){if(a[0]<=0n)throw Error('positive denominator required');return [S*S/a[1],ceil(S*S,a[0])];}
const addErr=(a,e)=>[a[0]-e,a[1]+e];
const rI=(a,i)=>[root(a[0],i)-1n,root(a[1],i)];
const point=(n)=>rat(BigInt(n));
const decI=s=>{const b=dec(s);return[b-1n,b];};
function gammaThird(n){
 let fact=1n,p=1n,total=point(0),odd;
 for(let k=0;k<=700;k++){
   if(k){fact*=BigInt(k);p*=-125n;}
   total=pp(total,rat(3n*p,fact*BigInt(3*k+n)));
   if(k===699)odd=total;
 }
 if(8n**125n<=10n**50n*3n**125n)throw Error('gamma tail');
 return [odd[0]*5n**BigInt(n),total[1]*5n**BigInt(n)+ceil(S,10n**50n)];
}
function atan(q){
 let x=point(0),p=BigInt(q),lo;
 for(let j=0;j<=120;j++){
   x=pp(x,rat(j%2?-1n:1n,p*BigInt(2*j+1)));p*=BigInt(q*q);
   if(j===119)lo=x;
 }
 return [lo[0],x[1]];
}
let cached;
function physicalConstants(){
 if(cached)return cached;
 const c3=rI(point(3),3),sq3=rI(point(3),2);
 const pi=diff(prod(point(16),atan(5)),prod(point(4),atan(239)));
 return cached={A0:inv(prod(prod(c3,c3),gammaThird(2))),amin:inv(prod(c3,gammaThird(1))),sq3,pi,
   alpha:by(diff(point(1114),prod(point(3),sq3)),1693)};
}
function physicalRotation(j,C){
 const a=prod(point(j),C.alpha),h=downq(a[0]+a[1]+S,2n*S);
 const x=prod(diff(a,rat(h)),C.pi),x2=mm(prod(x,x));
 if(x[0]<-2n*S||x[1]>2n*S)throw Error('argument reduction');
 let c=point(1),s=x,tc=c,ts=s;
 for(let k=1;k<=50;k++){
   tc=by(prod(tc,x2),2*k*(2*k-1));ts=by(prod(ts,x2),2*k*(2*k+1));
   c=pp(c,tc);s=pp(s,ts);
 }
 // For |x|<=2 the next term is smaller than 2^-240.
 s=addErr(s,1n);c=addErr(c,1n);return h%2n?[mm(s),mm(c)]:[s,c];
}
function waveSeries(n,d,L,C){
 const scale=prod(rI(prod(point(n),point(n)),3),d),a=[C.A0,prod(C.amin,scale)],b=[prod(C.sq3,C.A0),mm(prod(C.sq3,a[1]))];
 const factor=mm(prod(scale,prod(scale,scale)));
 for(let j=0;j<=3*L+1;j++){
   if(j>=2&&j%3===2){a[j]=b[j]=point(0);continue;}
   if(j>=3){a[j]=by(prod(a[j-3],factor),j*(j-1));b[j]=by(prod(b[j-3],factor),j*(j-1));}
 }
 return {a,b};
}
export function signedWindowWeights(j,k,dText='.00000918954',L=10,P=24){
 if(!Number.isSafeInteger(j)||!Number.isSafeInteger(k)||!j||!k||Math.max(Math.abs(j),Math.abs(k))>100000000)throw Error('nonzero j,k up to 100 million');
 const d=decI(dText),C=physicalConstants(),n=3*Math.abs(j),m=3*Math.abs(k),inA=waveSeries(n,d,L,C).a,out=waveSeries(m,d,L,C),
   [sn,cs]=physicalRotation(Math.abs(k),C),ex=pp(sn,prod(C.sq3,cs)),
   inside=out.a.map((v,i)=>pp(prod(sn,v),prod(cs,out.b[i]))),outside=out.a.map(v=>prod(ex,v)),
   unit=by(prod(point(2),prod(C.pi,rI(prod(point(n),point(m)),6))),3),sqrtD=rI(d,2),
   sd=by(prod(point(2),prod(d,sqrtD)),3),u=prod(point(n-m),sd);
 const ans=[];
 for(let l=0;l<=1;l++){
   let sum=point(0);
   for(let p=0;p<inA.length;p++)for(let q=0;q<inside.length;q++){
     const faces=pp(inside[q],(p+q+l)%2?mm(outside[q]):outside[q]);
     sum=pp(sum,by(prod(inA[p],faces),p+q+l+1));
   }
   const dl=l?d:point(1),raw=prod(unit,prod(prod(dl,d),sum));
   let osc=point(0),term=point(1);
   for(let h=0;h<=P;h++){
     const ph=[sn,cs,mm(sn),mm(cs)][h%4];
     osc=pp(osc,by(prod(term,ph),3*h+2*l+1));
     term=by(prod(term,u),h+1);
   }
   const co=by(prod(point(2),prod(prod(dl,sqrtD),osc)),3);
   ans.push({raw,co,residual:diff(raw,co)});
 }
 return ans;
}

export function repeatedWindowPrices(){
 const rows=[['.00000755310','12.27','1688.981','11783.48'],['.00000918954','72.00','3631.596','128175.65']].map(([sd,s0,s1,s2])=>{
   const d=dec(sd),d12=root(d,2),C0=dec(s0),C1=dec(s1),C2=dec(s2),d2=mul(d,d);
   const bound=C0+mul(C1,d)+mul(C2,d2);
   const k=ceil(4n*mul(d12,bound),3n),delta=mul(C2,mul(d2,d12));
   const twice=div(ceil(8n*delta,15n),mul(S-k,S-k)-2n);
   const co=ceil(2n*delta,15n);
   return {contraction:format(k,12),quadraticChangeInFullReaction:format(twice,16),
     addingSeparatedPrincipal:format(twice+co,16)};
 });
 return rows;
}
