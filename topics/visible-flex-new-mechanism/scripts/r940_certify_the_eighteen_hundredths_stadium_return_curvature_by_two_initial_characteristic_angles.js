// Exact, outward-rounded fixed point. Units are 10^-18. Run with Node.
const Q=10n**18n;
const fl=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b);
const ce=(a,b)=>-fl(-a,b);
const lo=(a,b)=>a<b?a:b, hi=(a,b)=>a>b?a:b;
const ab=x=>x<0n?-x:x;
const exact=x=>[x,x];
function rat(n,d=1){return [fl(BigInt(n)*Q,BigInt(d)),ce(BigInt(n)*Q,BigInt(d))]}
function decimal(s){const [w,f='']=String(s).split('.');
 return rat(BigInt(w+f),10n**BigInt(f.length))}
const zero=rat(0),one=rat(1),two=rat(2),half=rat(1,2);
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b));
function mul(a,b){const t=a[0]*b[0],u=a[0]*b[1],v=a[1]*b[0],w=a[1]*b[1];
 return [fl(lo(lo(t,u),lo(v,w)),Q),ce(hi(hi(t,u),hi(v,w)),Q)]}
function inv(a){if(a[0]<=0n)throw Error('nonpositive denominator');
 return [fl(Q*Q,a[1]),ce(Q*Q,a[0])]}
const div=(a,b)=>mul(a,inv(b));
const by=(a,n,d=1)=>mul(a,rat(n,d));
const abs=a=>[a[0]*a[1]<=0n?0n:lo(ab(a[0]),ab(a[1])),hi(ab(a[0]),ab(a[1]))];
const sq=a=>mul(abs(a),abs(a));
function root(n){if(n<0n)throw Error('negative square root');
 if(n<2n)return n;
 let x=1n<<BigInt((n.toString(2).length+1)>>1);
 for(;;){const y=(x+n/x)>>1n;
 if(y>=x)return x;
 x=y}}
const sqrt=a=>[root(a[0]*Q),root(a[1]*Q)+1n];
const L=a=>exact(a[0]),H=a=>exact(a[1]);
const hull=(a,b)=>[lo(a[0],b[0]),hi(a[1],b[1])];
function pow(a,n){let y=one;
 while(n){if(n&1)y=mul(y,a);
 n>>=1;
 if(n)a=mul(a,a)}return y}
function sum(...terms){return terms.reduce(add,zero)}
// Machin's identity supplies the certified interval. The decimal below only checks transcription.
function atanUnit(k){let s=zero;
 const a=rat(1,k);
 for(let i=0;i<=16;i++){let t=by(pow(a,2*i+1),1,2*i+1);
 s=(i%2?sub:add)(s,t)}return sub(s,[0n,by(pow(a,35),1,35)[1]])}
const pi=[3141592653589793238n,3141592653589793239n];
const piCheck=sub(by(atanUnit(5),16),by(atanUnit(239),4));
if(piCheck[0]>pi[1]||piCheck[1]<pi[0])throw Error('pi sanity');
// A wide, certified Machin interval is used in every actual calculation.
const PI=piCheck;
const bin=Q/8192n, cosCache=new Map();
function cosAtBin(i){const key=i;
 if(cosCache.has(key))return cosCache.get(key);
 const x=exact(i*bin),xx=sq(x);
  let t=one,s=one;
 for(let n=1;n<=12;n++){t=by(mul(t,xx),1,2*n*(2*n-1));
  s=(n%2?sub:add)(s,t)}
 const rest=by(mul(t,xx),1,26*25);
  s=sub(s,[0n,rest[1]]);
 s=[hi(0n,s[0]),lo(Q,s[1])];
  cosCache.set(key,s);
  return s}
const corners=[-2,-1,0,1,2].map(n=>by(PI,n)),turns=[-3,-1,1,3,5].map(n=>by(PI,n,2));
function minDist(x){let a=[10n*Q,10n*Q];
 for(const c of corners){const v=abs(sub(exact(x),c));
 a=[lo(a[0],v[0]),lo(a[1],v[1])]}return a}
const hits=(a,b)=>a[0]<=b[1]&&b[0]<=a[1];
function cos64(l,h){const x=[l,h],d0=minDist(l),d1=minDist(h);
 let dmin=lo(d0[0],d1[0]),dmax=hi(d0[1],d1[1]);
 if(corners.some(c=>hits(c,x)))dmin=0n;
 if(turns.some(c=>hits(c,x)))dmax=by(PI,1,2)[1];
 // The lower bound is zero when the rounded upper bin reaches pi/2.
 let dl=fl(dmin,bin),dh=ce(dmax,bin);
 const c=[dh*bin>=by(PI,1,2)[0]?0n:cosAtBin(dh)[0],cosAtBin(dl)[1]];
  return pow(c,64)}
const halfPi=by(PI,1,2);
// R_tau is affine in phase. Both actual endpoints of its interval suffice.
function rad(x,t){let c=cos64(...x),s=cos64(...sub(x,halfPi));
 function mix(u){return add(mul(sub(one,u),c),mul(u,s))}return add(one,by(hull(mix(L(t)),mix(H(t))),22))}
const J0=decimal('.30'),D0=decimal('.04'),linear=decimal('.06');
function smooth(t){return mul(sq(t),sub(rat(3),by(t,2)))}
function ramp(t){
 const t2=sq(t),t3=mul(t2,t),t4=sq(t2),t5=mul(t4,t);
 const q=sum(sq(J0),by(mul(mul(J0,D0),t),2),mul(sq(D0),sum(t2,neg(t4),by(t5,2,5))));
 return [sqrt(q),div(add(J0,mul(D0,sum(t,by(t3,-2),t4))),sqrt(q))]}
// Six positive-y expressions. The middle symmetric interval is split at its maximum.
function clock(x,part){
 if(part===0)return ramp(div(sub(x,J0),D0));
 if(part===1||part===2){const t=sub(x,decimal('.34')),q=sum(sq(J0),by(mul(J0,D0),2),by(sq(D0),2,5),by(mul(J0,t),2),neg(sq(t)));
  return [sqrt(q),div(sub(J0,t),sqrt(q))]}
 if(part===3){let [j,p]=ramp(div(sub(decimal('.98'),x),D0));
  return [j,neg(p)]}
 if(part===4)return [sub(decimal('1.28'),x),neg(one)];
 const z=div(sub(x,decimal('1.22')),decimal('.12')),w=sub(one,z);
 return [mul(linear,mul(pow(w,3),add(one,z))),neg(mul(sq(w),add(one,by(z,2))))]}
function curClock(y,part,j,p){
 if(part===4)return zero;
 if(part>=5){const z=div(sub(y,decimal('1.22')),decimal('.12'));
  return by(mul(z,sub(one,z)),50)}
 let c=neg(one);
  if(part===0||part===3){const get=x=>{const z=div(part===0?sub(x,J0):sub(decimal('.98'),x),D0);
  return sub(one,by(smooth(z),2))};
  c=hull(get(L(y)),get(H(y)))}
 return div(sub(c,sq(p)),j)}
const d=decimal('.18');
function hyper(x,odd){let term=odd?x:one,s=term,xx=sq(x);
 for(let k=1;k<=5;k++){const n=2*k+(odd?1:0);
 term=by(mul(term,xx),1,n*(n-1));
 s=add(s,term)}
 // For x<.1 the rest is less than 1.01 times its first term.
 const n=12+(odd?1:0);
  return add(s,[0n,by(mul(term,xx),101,100*n*(n-1))[1]])}
const sinLo=x=>sub(x,by(mul(sq(x),x),1,6));
const sinHi=x=>add(sinLo(x),by(pow(x,5),1,120));
// One box covers every solution point whose two characteristic feet, phase,
// and physical position meet these three bounds. No approximate solutions enter.
function box(turn,t,y,part){
 const x=mul(turn,PI),[j0,jp0]=clock(L(y),part),[j1,jp1]=clock(H(y),part);
 let j=hull(j0,j1);
  j=[hi(j[0],0n),j[1]];
  const jp=hull(jp0,jp1),jpp=curClock(y,part,j,jp),J=H(j),dj=mul(d,J);
 const z=H(div(by(mul(d,hyper(dj,false)),23),sqrt(sub(one,sq(by(mul(d,hyper(dj,true)),23))))));
 const ep=H(by(mul(sq(d),mul(sq(J),z)),1,2)),cs=L(sub(one,by(sq(ep),1,2))),sn=ep;
 // Bound the characteristic angular span by integrating v_theta.
 const w0=L(by(mul(d,L(j)),2)),ww=H(by(mul(d,J),2));
  let w1=H(div(ww,sub(cs,by(mul(d,ep),23))));
 for(let i=0;i<3;i++){const w2=sq(w1);
  w1=H(div(ww,sub(sub(one,by(mul(mul(d,z),w2),23,24)),by(mul(sq(z),sq(w2)),1,640))))}
 const cU=H(mul(d,sqrt(add(one,sq(z))))),am=H(by(mul(d,mul(cU,sq(J))),1,2)),cn=L(sqrt(sub(one,sq(mul(cU,J)))));
 // Enclose the two invariants using the two waist feet separately.
 const pr=r=>{const dp=mul(d,r);
  return [dp[0],div(add(mul(dp,cs),sn),sub(cs,mul(dp,sn)))[1]]};
 const p=pr(rad(x,t)),q=pr(rad(add(x,[w0[0],w1[1]]),t));
 const k=div(by(d,2),add(p,q));
  k[1]=lo(k[1],Q);
 const n=neg(div(by(d,2),add(inv(p),inv(q))));
 const frac=(a,b)=>mul(d,div(sub(a,b),add(a,b)));
  const m=hull(frac(L(p),H(q)),frac(H(p),L(q)));
 // The vertical normal component follows by integrating arcsin(c)_theta.
 let il=zero,iu=zero;
 for(let h=0;h<6;h++){
 const rl=rad(add(x,[by(w0,h,6)[0],by(w0,h+1,6)[1]]),t),ru=rad(add(x,[by(w1,h,6)[0],by(w1,h+1,6)[1]]),t);
 il=add(il,by(mul(w0,L(rl)),1,6));
  iu=add(iu,by(mul(w1,H(ru)),1,6))}
 const ac=div(am,cn),fac=L(sqrt(sub(one,sq(ac))));
 const ell=by(sub(mul(fac,mul(cs,mul(d,il))),mul(ac,w1)),1,2);
 const ema=by(add(mul(d,iu),mul(add(sn,ac),w1)),1,2);
 if(ema[1]>=Q||ell[1]>=Q)throw Error('arcsine comparison branches');
 const ci=[ell[0]<=0n?0n:sinLo(ell)[0],lo(mul(cU,J)[1],sinHi(ema)[1])];
 const bi=[sqrt(sub(sub(one,sq(ci)),sq(am)))[0],sqrt(sub(one,sq(L(ci))))[1]];
 // Resolve the exact second fundamental form in the returned tangent frame.
 const om=sub(one,jp),A=mul(om,[-am[1],am[1]]),B=sub(one,mul(om,sub(one,bi))),C=mul(om,ci);
 const D2=sub(sub(one,by(mul(mul(jp,om),sub(one,bi)),2)),sq(A)),D=sqrt(D2);
 const av=mul(sq(d),j),alpha=[sub(L(av),by(mul(d,pow(dj,3)),1,3))[0],av[1]];
 const Hs=add(mul(k,B),mul(alpha,C));
 const xx=div(Hs,D);
  xx[1]=lo(xx[1],add(k,mul(alpha,[0n,lo(Q,div(C,B)[1])]))[1]);
 const xz=div(sub(mul(mul(jp,m),B),mul(A,Hs)),D2);
 const zz=div(add(sub(mul(mul(sq(jp),n),B),mul(jpp,ci)),sub(mul(sq(A),Hs),by(mul(mul(mul(A,jp),m),B),2))),mul(D2,D));
 const off=abs(xz)[1];
 function eig(a,b){return ce(a+b+sqrt(add(sq(exact(a-b)),sq(exact(2n*off))))[1],2n)}
 return hi(eig(xx[1],zz[1]),eig(-xx[0],-zz[0]))}

// Bisect all three coordinates only where the parent bound is inconclusive.
function solve(){
 const end=['.30','.34','.64','.94','.98','1.22','1.28','1.34'].map(decimal),T=decimal('.95');
 const todo=[];
   let passed=0,visited=0,largest=0n;
  const depths=[];
 function slice(a,b,i,n){return add(a,by(sub(b,a),i,n))}
 for(let x=0;x<16;x++)for(let t=0;t<3;t++)for(let part=0;part<7;part++)for(let y=0;y<8;y++)
    todo.push([[rat(x,16)[0],rat(x+1,16)[1]],[by(T,t,3)[0],by(T,t+1,3)[1]],[slice(end[part],end[part+1],y,8)[0],slice(end[part],end[part+1],y+1,8)[1]],part,0]);
 while(todo.length){const [x,t,y,part,l]=todo.pop(), e=box(x,t,y,part);
  visited++;
  if(e<decimal('1.0524')[0]){passed++;
   largest=hi(largest,e);
   depths[l]=(depths[l]||0)+1;
   continue}
  if(l>=7)throw Error('unresolved box: '+[...x,...t,...y,e].join(','));
  const split=i=>{let m=fl(i[0]+i[1],2n);
   return [[i[0],m],[m,i[1]]]};
  for(const xx of split(x))for(const tt of split(t))for(const yy of split(y))todo.push([xx,tt,yy,part,l+1]);
 }
 return {visited,passed,depths,upper:largest.toString(),fixedPointScale:Q.toString()};
}

console.log(JSON.stringify(solve()));
