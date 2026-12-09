'use strict';
// Directed scalar enclosures for the short Poisson meridian.
const S=1n<<88n;
const down=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b),up=(a,b)=>-down(-a,b);
const I=(a,b=1n)=>[down(a*S,b),up(a*S,b)],plus=(a,b)=>[a[0]+b[0],a[1]+b[1]],minus=(a,b)=>[a[0]-b[1],a[1]-b[0]],neg=a=>[-a[1],-a[0]],div=(a,k)=>[down(a[0],k),up(a[1],k)];
function mul(a,b){const v=[a[0]*b[0],a[1]*b[0],a[0]*b[1],a[1]*b[1]];return [down(v.reduce((x,y)=>x<y?x:y),S),up(v.reduce((x,y)=>x>y?x:y),S)];}
function atanInv(k){let z=I(0n),p=k;for(let j=0n;j<64n;j++){const x=I(1n,(2n*j+1n)*p);z=plus(z,j%2n?neg(x):x);p*=k*k;}return[z[0],z[1]+I(1n,129n*p)[1]];}
const pi=minus(mul(I(16n),atanInv(5n)),mul(I(4n),atanInv(239n))),a=div(pi,2n);
function trig(x,odd){const two=mul(pi,I(2n)),m=(x[0]+x[1])/(two[0]+two[1]),a0=minus(x,mul(two,I(m)));let a=a0;if(a[0]>pi[1])a=minus(a,two);if(a[1]<-pi[1])a=plus(a,two);if(a[0]<-4n*S||a[1]>4n*S)throw Error('argument reduction failed');let t=odd?a:I(1n),z=t,xx=neg(mul(a,a));for(let j=1n;j<=26n;j++){const k=2n*j+BigInt(odd);t=div(mul(t,xx),k*(k-1n));z=plus(z,t);}return[z[0]-1n,z[1]+1n];}

function ratio(x,y){if(y[0]<=0n)throw Error('denominator');return mul(x,[down(S*S,y[1]),up(S*S,y[0])]);}
function exp(x){if(x[1]<0n)return ratio(I(1n),exp(neg(x)));if(x[0]<0n||x[1]>8n*S)throw Error('exp domain');let t=I(1n),z=t;for(let j=1n;j<=56n;j++){t=div(mul(t,x),j);z=plus(z,t);}return[z[0],z[1]+2n*div(mul(t,x),57n)[1]];}
function sw(x){if(x[0]===S/2n&&x[1]===S/2n)return I(1n,2n);const t=minus(ratio(I(1n),x),ratio(I(1n),minus(I(1n),x)));return ratio(I(1n),plus(I(1n),exp(t)));}
const absMax=(x,n)=>{if(x[1]>=n[0])throw Error('upper check');},lower=(x,n)=>{if(x[0]<=n[1])throw Error('lower check');};
function certify(N=256,M=64){if(M%8||N<2)throw Error('invalid budgets');const R=I(47n,100n),cc=I(7n,5n),s0=I(17n,200n),K=mul(cc,cc),L=I(8n,25n),ss=I(3n,25n),q=mul(cc,ss),r=mul(R,div(plus(exp(q),exp(neg(q))),2n));absMax(r,I(477n,1000n));
 const threshold=ratio(K,plus(K,L));absMax(sw(I(68n,100n)),threshold);lower(sw(I(70n,100n)),threshold);
 let sum=I(0n);for(let i=0;i<M;i++){let w=I(0n);if(i>=M/8&&i<3*M/4)w=sw(I(BigInt(i),BigInt(M)));else if(i>=3*M/4)w=threshold;const u=minus(K,mul(plus(K,L),w));sum=plus(sum,[u[0]>0n?u[0]:0n,u[1]>0n?u[1]:0n]);}
 const z=mul(cc,s0),p=plus(mul(mul(R,cc),div(minus(exp(z),exp(neg(z))),2n)),mul(I(1n,20n),mul(r,div(sum,BigInt(M)))));absMax(p,I(1005n,10000n));const b=I(994n,1000n);lower(minus(I(1n),mul(p,p)),mul(b,b));const height=ratio(mul(minus(mul(I(4n),R),mul(I(3n),r)),b),mul(I(3n),p)),lengthSq=plus(mul(R,R),mul(height,height));lower(lengthSq,mul(I(155n,100n),I(155n,100n)));
 const co=[I(57n,50n),I(57n,125n),I(19n,250n)],nt=BigInt(N),dx=div(a,nt);let sint=I(0n);for(let j=0;j<N;j++){const x=div(mul(a,I(BigInt(2*j+1))),2n*nt);let f=x;for(let k=0;k<3;k++){const m=BigInt(2*k+2);f=plus(f,mul(div(co[k],m),trig(mul(I(m),x),true)));}sint=plus(sint,trig(f,true));}
 const v=co.reduce((x,y)=>plus(x,y),I(1n)),dv=co.reduce((x,y,i)=>plus(x,mul(I(BigInt(2*i+2)),y)),I(0n)),err=div(mul(mul(a,mul(a,a)),plus(mul(v,v),dv)),24n*nt*nt),x0=mul(R,minus(mul(dx,sint),err)),D=ratio(mul(I(10n),R),v);lower(x0,I(619n,1000n));absMax(D,I(1759n,1000n));const C=ratio(I(5n),x0),zb=minus(I(119n,1000n),div(mul(mul(C,C),mul(ss,mul(ss,ss))),6n)),upper=minus(mul(plus(I(1n),a),div(D,2n)),plus(zb,x0));absMax(upper,I(1544n,1000n));
 return{N,M,den:String(S),strongAxisLower:String(x0[0]),rUpper:String(r[1]),pUpper:String(p[1]),referenceHeightLower:String(height[0]),lowerCapLengthSquared:String(lengthSq[0]),strongZLower:String(zb[0]),upperCapLength:String(upper[1]),lowerAbove155:true,upperBelow1544:true};}
module.exports={certify};if(require.main===module)console.log(JSON.stringify(certify()));
