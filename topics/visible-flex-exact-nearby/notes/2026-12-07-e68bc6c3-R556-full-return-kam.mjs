/* Directed Fourier sums for the rotation target, in the full north return. */
const U=1n<<160n;
const ceil=(a,b)=>(a+b-1n)/b;
function decimal(s,upper=true){const [a,b='']=String(s).split('.'),d=10n**BigInt(b.length),n=BigInt(a+b)*U;return upper?ceil(n,d):n/d;}
const up=(a,b)=>ceil(a*b,U),down=(a,b)=>a*b/U,div=(a,b)=>ceil(a*U,b);
function root(n){let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let y=(x+n/x)/2n;if(y>=x)return x; x=y;}}
function upperExp(x){let t=U,z=U;for(let j=1n;j<=64n;j++){t=ceil(t*x,j*U);z+=t;}if(x>U)throw Error('large positive exponential');return z+2n*t;}
function fourier(sig){
 const lo=decimal('3.141592653589793238462643383279',false),hi=decimal('3.141592653589793238462643383280'),sr=root(3n*U*U),
  al=(1114n*U-3n*(sr+1n))/1693n,ar=ceil(1114n*U-3n*sr,1693n),rate=2n*sig,M=Number(ceil(31n*U,sig));
 let pow=U,sum=U;for(let j=1n;j<=14n;j++){pow=pow*rate/(U*j);sum+=pow;}
 const step=div(U,sum);let expn=U,V=0n,D=0n;
 for(let j=1;j<=M;j++){const n=BigInt(j),l=n*al,r=n*ar,m=(l+U/2n)/U;if((r+U/2n)/U!==m)throw Error('nearest integer crossing');
  const m0=m*U,rlo=l>m0?l-m0:m0>r?m0-r:0n,rhi=[r-m0,m0-l].reduce((x,y)=>x>y?x:y);
  const t0=down(lo,rlo),t1=up(hi,rhi),sin=t0-ceil(up(up(t1,t1),t1),6n);
  if(sin<=0n)throw Error('unresolved sine');
  expn=up(expn,step);const w=ceil(expn*U*U,sin*sin);V+=w;D+=n*n*w;}
 const g=decimal('.09615',false);const tail=p=>{let a=div(expn,rate);for(let j=1;j<=p;j++)a=div(expn*BigInt(M)**BigInt(j)+BigInt(j)*a,rate);return div(a,4n*down(g,g));};
 return [root((V+tail(2))*U)+1n,root((D+tail(4))*U)+1n];
}
export function northKAM(radius,error,first=41,ratio=55){
 let r=decimal(radius,false),E=decimal(error),s=r*BigInt(first)/100n,total=0n,lo=U,M=U,used=0n;const rows=[];
 const f=x=>Number(x)/2**160;
 for(let j=0;j<6;j++){const [v,d]=fourier(s),gi=up(v,E),di=up(d,E);if(di>=U||E>s/16n)throw Error('unavailable inverse');
   used+=s+E+gi;lo=down(lo,U-di);M=up(M,U+di);total+=di;
   rows.push({sigma:f(s),error:f(E),derivativeFee:f(di),shift:f(gi)});
   E=2n*up(di,E);s=s*BigInt(ratio)/100n;}
 const C=decimal('11.56'),c0=decimal('6.68'),s2=down(s,s),q=div(8n*up(C,E),s2);
 if(q>=U/2n)throw Error('uniform infinite tail failed');
 const tsum=div(q,U-q),ds=ceil(tsum,8n);total+=ds;
 // All subsequent q_j<=q^(2^j), and s_j=s/2^j.
 const fac=div(c0,8n*C),cost=2n*s+div(2n*up(s2,q),8n*C)+2n*up(up(fac,q),s);
 used+=cost;lo=down(lo,U-ds);M=up(M,upperExp(ds));
 if(used>=r||lo<=0n)throw Error('lost the whole analytic strip');
 return {inputRadius:radius,inputError:error,first,ratio,head:rows,remainingRadius:f(r-used),actualLabelRadius:f((r-used)*U/M),minRealLabelDerivative:f(lo),maxLabelDerivative:f(M),tailScalar:f(q),sumLogDerivativeUpper:f(total)};
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('R556-full-return-kam.mjs'))
 console.log(JSON.stringify([[41,55],[32,47],[30,46],[25,45]].map(([a,b])=>northKAM(process.argv[2]??'.014',process.argv[3]??'.000000685',a,b))));
