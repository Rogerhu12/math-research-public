// Exact scaled-integer enclosure for the actual dyadic critical coefficients.
function critical(d,J) {
 const s=4*J, db=BigInt(d); const S1=BigInt(s);
 const f=(n)=>{let x=1n;for(let i=2;i<=n;i++)x*=BigInt(i);return x};
 const len=x=>x.toString(2).length, ceil=(x,y)=> -floor(-x,y),floor=(x,y)=>x>=0n?x/y:-((-x+y-1n)/y);
 const D=db**BigInt(s+2)*f(s);
 const T=2*d*(s+len(48n*db*(1n+2n*db)*D)+18);
 const P=len(D)+(s+5)*len(BigInt(T))+s+90,S=1n<<BigInt(P),sh=BigInt(P);
 function isqrt(n){if(n===0n)return 0n;let a=1n<<BigInt(Math.ceil(len(n)/2));for(;;){const b=(a+n/a)>>1n;if(b>=a)return a;a=b}}
 const sqrt=a=>[isqrt(a[0]*S),isqrt(a[1]*S)+1n];
 const mul=(a,b)=>[a[0]*b[0]>>sh,(a[1]*b[1]+S-1n)>>sh];
 const div=(a,b)=>[a[0]*S/b[1],ceil(a[1]*S,b[0])];
 const scale=(a,k)=>[a[0]*k,a[1]*k];
 const inv=a=>div([S,S],a);
 function pow(a,n){let b=[S,S];while(n){if(n%2)b=mul(b,a);n=Math.floor(n/2);if(n)a=mul(a,a)}return b}
 function atan(k){k=BigInt(k);let lo=0n,hi=0n,z=k;for(let i=0;;i++,z*=k*k){let den=BigInt(2*i+1)*z;let x=S/den,y=ceil(S,den);if(!(i%2)){hi+=y;if(x===0n)break;lo+=x}else{lo-=y;if(x===0n)break;hi-=x}}return[lo,hi]}
 const a5=atan(5),a239=atan(239),pi=[16n*a5[0]-4n*a239[1],16n*a5[1]-4n*a239[0]];
 const root2=sqrt([2n*S,2n*S]), c=div(scale(pi,2n),scale(root2,4n*db));
 const coeff=[[S,S]];let lo=S,hi=S,v=[S,S];for(let k=1;;k++){v=mul(v,c);v=[v[0]/BigInt(k),ceil(v[1],BigInt(k))];if(k<=s)coeff.push(v);if(k%2){lo-=v[1];if(v[1]<=1n&&k>=s)break;hi-=v[0]}else{hi+=v[1];if(v[1]<=1n&&k>=s)break;lo+=v[0]}}
 let ag=[S,S],bg=inv(root2);for(let i=0;i<=len(BigInt(P))+5;i++){let a=[(ag[0]+bg[0])>>1n,(ag[1]+bg[1]+1n)>>1n],b=sqrt(mul(ag,bg));ag=a;bg=b}
 const norm=scale(mul(sqrt([db*S,db*S]),div(pow(mul(root2,[bg[0],ag[1]]),2*s+1),pow(pi,s+1))),4n*D);
 const A=new Array(T+1).fill(0n);
 const zz=(x,y,k)=>{let a=1n,b=0n;while(k){if(k%2){[a,b]=[a*x-b*y,a*y+b*x]}k=Math.floor(k/2);if(k){[x,y]=[x*x-y*y,2n*x*y]}}return a};
 const max=Math.floor(Math.sqrt(T));for(let x=-max;x<=max;x++)if(x%2){let my=Math.floor(Math.sqrt(T-x*x));for(let y=0;y<=my;y+=2){if((x+y-1)%4)continue;A[x*x+y*y]+=(y?2n:1n)*zz(BigInt(x),BigInt(y),2*s+1)}}
 const fac=({1:[],3:[3],137:[137],219:[3,73]})[d];
 const chars=fac.map(p=>{let r=Array(p).fill(-1);r[0]=0;for(let a=1;a<p;a++)r[a*a%p]=1;return r});
 let e0=S,e1=S,l0=0n,l1=0n;
 for(let n=1;n<=T;n++){e0=e0*lo>>sh;e1=(e1*hi+S-1n)>>sh;let a=A[n];if(!a)continue;for(let k=0;k<fac.length;k++)a*=BigInt(chars[k][n%fac[k]]);if(!a)continue;let n0=BigInt(n),w0=0n,w1=0n;for(let k=s;k>=0;k--){w0=w0*n0+coeff[k][0];w1=w1*n0+coeff[k][1]}const den=S*n0**BigInt(s+1);let g=2n*a*w0*e0,h=2n*a*w1*e1;if(a<0n)[g,h]=[h,g];l0+=floor(g,den);l1+=ceil(h,den)}
 if(l0<=0n)throw Error("central sign bound");
 const zy0=l0*norm[0],zy1=l1*norm[1]; // denominator S²; exterior tail less than 2^-16 after scaling
 const sm=S*S;const zlo=ceil(zy0-(sm>>16n),sm),zhi=floor(zy1+(sm>>16n),sm);if(zlo!==zhi)throw Error("integer reconstruction "+String(zhi-zlo));
 let v2=0,q=zlo;while(q%2n===0n){v2++;q/=2n}return {d,J,s,T,P,z:String(zlo),v2_z:v2,v2_B:v2-2*J}
}
for (const J of process.argv.slice(2).map(Number)) for (const d of [1,3,137,219]) console.log(JSON.stringify(critical(d,J)))
