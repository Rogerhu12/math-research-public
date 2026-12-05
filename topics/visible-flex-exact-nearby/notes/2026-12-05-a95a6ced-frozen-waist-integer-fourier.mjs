/** Fixed-point enclosures for the whole R392 frozen waist in raw angle r.
 * The half-period is pi. Each complex coefficient k has physical frequency 2k.
 * theta'(r) = rho(r) psi'(r). All interval calculations below are BigInt.
 * Run: node THIS_FILE.mjs [log2 of angular quadrature size, default 18].
 */
const K=156n,S=1n<<K,H=S>>1n,ONE=[S,S];
const ceil=(x,y)=>-floor(-x,y);
function floor(x,y){if(y<=0n)throw Error('nonpositive denominator');return x<0n?-((-x+y-1n)/y):x/y;}
function rat(x,y){return [floor(x*S,y),ceil(x*S,y)];}
function add(a,b){return [a[0]+b[0],a[1]+b[1]];}
function minus(a){return [-a[1],-a[0]];}
function prod(a,b){const q=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];let l=q[0],h=l;for(const v of q){if(v<l)l=v;if(v>h)h=v;}return [floor(l,S),ceil(h,S)];}
function frac(a,b){if(b[0]<=0n)throw Error('division interval crosses zero');return prod(a,[floor(S*S,b[1]),ceil(S*S,b[0])]);}
function isqrt(x){if(x<0n)throw Error('negative sqrt');if(x<2n)return x;let a=1n<<BigInt(Math.ceil(x.toString(2).length/2));for(;;){let b=(a+x/a)>>1n;if(b>=a)return a;a=b;}}
function iroot3(x){let a=0n,b=1n<<BigInt(Math.ceil(x.toString(2).length/3));while(b-a>1n){let c=(a+b)>>1n;if(c**3n<=x)a=c;else b=c;}return a;}
function atan(n){let s=[0n,0n],a=n;for(let j=0n;;++j){let z=rat(1n,(2n*j+1n)*a);if(z[1]<=1n)return add(s,[-1n,1n]);s=add(s,j%2n?minus(z):z);a*=n*n;}}
const PI=add(prod(rat(16n,1n),atan(5n)),minus(prod(rat(4n,1n),atan(239n))));
function beta(){let term=ONE,tot=[0n,0n];for(let j=0n;j<K+10n;++j){tot=add(tot,prod(term,rat(1n,3n*j+1n)));term=prod(term,rat(3n*j+2n,6n*j+6n));}tot[1]+=2n;const root=iroot3(4n*S**3n);return prod(tot,[root,root+1n]);}
function expneg(x){if(x>=K*S)return [0n,1n];const T=S**3n,n=S;let l=T-x*S,h=ceil(T*S*n,S*n+x);for(let j=0n;j<K;++j){l=l*l/T;h=ceil(h*h,T);}return [floor(l,S*S),ceil(h,S*S)];}
function bump(i,N){const x=prod(PI,rat(500n*BigInt(i),11n*BigInt(N))),z=add(ONE,minus(prod(x,x)));if(z[1]<=0n)return [0n,0n];return [z[0]<=0n?0n:expneg(ceil(S*S,z[0]))[0],expneg(floor(S*S,z[1]))[1]];}
function dft(a){let N=a.length,y=Array(N).fill(0n),j=0;for(let i=1;i<N;i++){let h=N>>1;while(j&h){j^=h;h>>=1;}j^=h;if(i<j)[a[i],a[j]]=[a[j],a[i]];}let cs=-S,sn=0n;
for(let m=2;m<=N;m*=2){if(m===4){cs=0n;sn=S;}else if(m>4){cs=isqrt((S+cs)*S/2n);sn=sn*S/(2n*cs);}let w=S,z=0n;for(let j=0;j<m/2;j++){for(let i=j;i<N;i+=m){let k=i+m/2,r=(w*a[k]-z*y[k]+H)>>K,s=(w*y[k]+z*a[k]+H)>>K;a[k]=a[i]-r;y[k]=y[i]-s;a[i]+=r;y[i]+=s;}[w,z]=[(w*cs+z*sn+H)>>K,(z*cs-w*sn+H)>>K];}}return a;}
function decimal(s){let neg=s.startsWith('-');if(neg)s=s.slice(1);let [a,b]=s.split('.');const z=rat(BigInt((a||'0')+b),10n**BigInt(b.length));return neg?minus(z):z;}
function format(x){let damp=10n**24n,upper=ceil(x*damp,S);return String(upper/damp)+'.'+String(upper%damp).padStart(24,'0');}
const eps=rat(11n,500n),lambda=rat(3n,20n);
const e=['.025787485927693726','-.01396476898176856','-.009436620122505223','-.004508596104744795','-.0004251855697270804','.002526516656604447','.0006175430231490779'].map(decimal);
function calculate(log){
 if(log<17||log>21)throw Error('log-size outside certified range');
 const N=2**log,U=N/4,NB=BigInt(N),a=Array(N).fill(0n);
 let width=0n;
 for(let i=0;i<=N/2;i++){let [l,h]=bump(i,N);if(l===0n&&h===0n)break;a[i]=a[(N-i)%N]=(l+h)/2n;if(h-l>width)width=h-l;}
 dft(a);
 const b=isqrt(33n*NB/1000n);if(b<4n)throw Error('alias exponent too small');
 const alias=ceil(44n*NB*expneg(b*S)[1],500n);
 const rad=2n*NB*(width+2n+12n*NB*BigInt(log))+alias;
 const den=[a[0]-rad,a[0]+rad],B=beta(),rows=[];
 let c=ONE,m=[0n,0n];
 for(let k=1,j=0;k<=U;k+=3,j++){
   const h=frac([a[k]-rad,a[k]+rad],den),num=prod(c,h),kb=prod(rat(BigInt(k),1n),B);
   let f=frac(num,kb);if(j%2)f=minus(f);rows.push([k,f]);
   if(k<=7)m=add(m,prod(prod(rat(BigInt(2*k),1n),e[k-1]),f));
   const jj=BigInt(j);c=prod(c,rat(3n*jj+2n,3n*jj+3n));
 }
 const amp=frac(lambda,add(ONE,minus(m)));
 const rho=rows.map(([k,f])=>[k,prod(amp,f)]);
 const constant=add(ONE,minus(prod(amp,m)));
 const n0=BigInt(2*(U+1)),ex=isqrt(11n*n0/500n);
 let tails={};
 for(const lim of [1024,2048,4096,8192,16384,32768]){if(lim>=U)continue;
   let v=[0n,0n,0n,0n];
   for(const [k,f] of rho){if(k<=lim)continue;let g=2n*(f[1]>-f[0]?f[1]:-f[0]),n=BigInt(2*k);for(let j=0;j<4;j++){v[j]+=g;g*=n;}}
   let far=prod(amp,[0n,24n*expneg(ex*S)[1]])[1];if(ex<6n)throw Error('tail monotonicity');
   for(let j=0;j<4;j++){v[j]+=far;far*=n0;}tails[lim]=v.map(format);
 }
 return {rho,constant,B,rawMean:m,tails,rad,den};
}
export {calculate,S};
if(typeof process!=='undefined' && process.argv[1]?.endsWith('frozen-waist-integer-fourier.mjs')){const x=calculate(Number(process.argv[2]??18));console.log(JSON.stringify({angle_modes_to_full_weighted_tail:x.tails,relative_discrete_kernel_error:format(ceil(x.rad*S,x.den[0])),raw_mean:Array.from(x.rawMean,v=>Number(v)/Number(S))}));}
