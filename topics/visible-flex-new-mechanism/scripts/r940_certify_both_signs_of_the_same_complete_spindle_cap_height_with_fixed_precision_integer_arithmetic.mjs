
const D=10n**21n;
const fdiv=(x,y)=>x>=0n?x/y:-((-x+y-1n)/y);
const cd=(x,y)=>-fdiv(-x,y);
function Q(a,b=1){a=BigInt(a);b=BigInt(b);return [fdiv(a*D,b),cd(a*D,b)]}
const plus=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const sub=(a,b)=>[a[0]-b[1],a[1]-b[0]];
const neg=a=>[-a[1],-a[0]];
function mul(a,b){let w=a[0]*b[0],v=a[0]*b[1],y=a[1]*b[0],z=a[1]*b[1],lo=w,hi=w;for(let a of [v,y,z]){if(a<lo)lo=a;if(a>hi)hi=a}return [fdiv(lo,D),cd(hi,D)]}
function div(a,b){if(b[0]<=0n)throw Error('positive denominator');return mul(a,[fdiv(D*D,b[1]),cd(D*D,b[0])])}
function sq(a){if(a[1]<0n)return sq(neg(a));if(a[0]<0n){const t=-a[0]>a[1]?-a[0]:a[1];return [0n,cd(t*t,D)]}return [fdiv(a[0]*a[0],D),cd(a[1]*a[1],D)]}
function pow(a,n){let r=Q(1);while(n){if(n%2)r=mul(r,a);n>>=1;if(n)a=sq(a)}return r}
function widen(a,v){const d=v[1]>-v[0]?v[1]:-v[0];return [a[0]-d,a[1]+d]}
function isqrt(x){if(x<2n)return x;let q=1n<<BigInt((x.toString(2).length+1)>>1);for(;;){let y=(q+x/q)>>1n;if(y>=q)return q;q=y}}
function sqrt(a){if(a[0]<0n)throw Error('positive radicand');return [isqrt(a[0]*D),isqrt(a[1]*D)+1n]}
const sc=(a,m,n=1)=>mul(a,Q(m,n));
function sin(a){let w=a,v=a;for(let k=1;k<=6;k++){w=sc(mul(w,sq(a)),-1,(2*k)*(2*k+1));v=plus(v,w)}return widen(v,sc(mul(w,sq(a)),1,14*15))}
function cos(a){let w=Q(1),v=w;for(let k=1;k<=6;k++){w=sc(mul(w,sq(a)),-1,(2*k)*(2*k-1));v=plus(v,w)}return widen(v,sc(mul(w,sq(a)),1,14*13))}
function atan(a){let v=a;for(let k=1;k<=5;k++)v=plus(v,sc(pow(a,2*k+1),(-1)**k,2*k+1));return widen(v,sc(pow(a,13),1,13))}
function evaluate(N){
const one=Q(1),R=Q(11),h=Q(51,100),a=mul(R,h),pc=Q(64,100),wd=Q(74,100),dp=sc(wd,1,N);
const sums=[Q(0),Q(0)];
for(let j=0;j<N;j++){const p=[plus(pc,sc(dp,j))[0],plus(pc,sc(dp,j+1))[1]], t=[Q(j,N)[0],Q(j+1,N)[1]],u=sc(p,1,22),s2=sq(t),
w=mul(pow(sub(one,t),3),plus(plus(one,sc(t,3)),sc(s2,6))),dw=div(sc(mul(s2,sq(sub(one,t))),-30),wd);
const theta=sc(atan(u),2),d=div(one,plus(one,sq(u))),v=div(theta,h),rt=widen(sc(plus(sub(sc(pow(u,5),1,5),sc(pow(u,3),1,3)),sc(pow(u,7),-1,7)),22),sc(pow(u,9),22,9));
const diff0=plus(rt,widen(mul(a,plus(sc(pow(v,3),-1,6),sc(pow(v,5),1,120))),sc(mul(a,pow(v,7)),1,5040)));
const diff1=widen(sub(rt,sc(mul(mul(R,sq(h)),pow(theta,3)),1,6)),sc(mul(mul(R,plus(sc(sq(h),1,6),sc(pow(h,4),1,2))),pow(theta,5)),1,5));
const c0=cos(v),s0=sin(v),s1=sin(theta),k1=sqrt(sub(one,sq(mul(h,s1))));
const dd0=plus(mul(w,sub(mul(c0,d),one)),mul(dw,diff0)),dd1=plus(mul(w,sub(mul(k1,d),one)),mul(dw,diff1));
const xd0=plus(one,dd0),xd1=plus(one,dd1);
for(let k=0;k<2;k++){let ht=Q(8+k,100);let y0=plus(neg(mul(w,mul(s0,d))),mul(dw,sub(ht,sc(mul(a,sq(sin(sc(v,1,2)))),2))));
let y1=plus(neg(mul(w,mul(h,mul(s1,d)))),mul(dw,sub(ht,sc(mul(a,sq(sin(sc(theta,1,2)))),2))));
let top=plus(mul(sub(dd0,dd1),plus(xd0,xd1)),mul(sub(y0,y1),plus(y0,y1)));
let bot=plus(sqrt(plus(sq(xd0),sq(y0))),sqrt(plus(sq(xd1),sq(y1))));
sums[k]=plus(sums[k],mul(dp,div(top,bot)));
}}
return sums.map(a=>a.map(x=>x.toString()));
}
const sums=evaluate(2048);
if(BigInt(sums[0][0])<=5000000000000000n || BigInt(sums[1][1])>=-5000000000000000n)throw Error("height sign failed");
console.log(JSON.stringify({scale:D.toString(),cells:2048,raised_cap_008_and_009:sums}));
