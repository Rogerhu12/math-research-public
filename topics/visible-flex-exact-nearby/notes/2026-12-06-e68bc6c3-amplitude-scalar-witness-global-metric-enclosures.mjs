const ONE=1n<<128n;
function fd(n,d){if(d<0n)return fd(-n,-d);const q=n/d;return n<0n&&n%d?q-1n:q;}
function cd(n,d){return -fd(-n,d);}
const min=(...v)=>v.reduce((a,b)=>a<b?a:b),max=(...v)=>v.reduce((a,b)=>a>b?a:b),hull=(x,y)=>[min(x[0],y[0]),max(x[1],y[1])];
const qr=(n,d=1n)=>[fd(n*ONE,d),cd(n*ONE,d)],I=x=>{if(Array.isArray(x))return x;let s=String(x),neg=s[0]==='-';if(neg)s=s.slice(1);let p=s.split('.'),ne=BigInt(p.join(''));return qr(neg?-ne:ne,10n**BigInt(p[1]?.length||0));};
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>{let p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [fd(min(...p),ONE),cd(max(...p),ONE)];},div=(a,b)=>{if(b[0]<=0n&&b[1]>=0n)throw Error('zero divisor');return mul(a,[fd(ONE*ONE,b[1]),cd(ONE*ONE,b[0])]);};
const sq=a=>a[0]>=0n?mul(a,a):a[1]<=0n?mul(neg(a),neg(a)):[0n,cd(max(a[0]*a[0],a[1]*a[1]),ONE)],abs=a=>[a[0]>=0n?a[0]:a[1]<=0n?-a[1]:0n,max(-a[0],a[1])],zero=I(0),one=I(1),two=I(2),four=I(4);
const hex=s=>{const v=BigInt('0x'+s),sg=v>>63n?-1n:1n,e=Number(v>>52n&2047n),m=e?(1n<<52n)+(v&((1n<<52n)-1n)):v&((1n<<52n)-1n),p=(e||1)-1075;if(!m)return zero;return p>=0?qr(sg*m*(1n<<BigInt(p))):qr(sg*m,1n<<BigInt(-p));};
function expPos(x){if(x===0n)return one;let a=[fd(x,256n),cd(x,256n)],b=one,s=one;for(let k=1;k<=33;k++){b=div(mul(b,a),I(k));s=add(s,b);}s=[s[0],s[1]+2n*b[1]];for(let j=0;j<8;j++)s=sq(s);return s;}
function ep(x){if(x<=-96n*ONE)return [0n,1n];if(x>96n*ONE)throw Error('exp range');return x<0n?div(one,expPos(-x)):expPos(x);}
const ex=a=>[ep(a[0])[0],ep(a[1])[1]];
function isqrt(n){if(n===0n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const sqrt=a=>[isqrt(a[0]*ONE),isqrt(a[1]*ONE)+1n],pt=a=>{let x=(a[0]+a[1])>>1n;return [x,x];};
function stepBox(x,width){x=[max(0n,x[0]),min(ONE,x[1])];if(x[1]<=ONE/32n)return [[0n,I('.00000000000005')[1]],[0n,div(I('.00000000005'),width)[1]]];if(x[0]>=31n*ONE/32n)return [[ONE-I('.00000000000005')[1],ONE],[0n,div(I('.00000000005'),width)[1]]];
 const xm=sub(one,x);if(x[0]<=0n||xm[0]<=0n)return [[0n,ONE],[0n,div(I(8),width)[1]]];const q=sub(div(one,x),div(one,xm));if(q[0]<=-96n*ONE||q[1]>=96n*ONE)return [[0n,ONE],[0n,div(I(8),width)[1]]];const h=div(one,add(one,ex(q))),hd=div(mul(mul(h,sub(one,h)),add(div(one,sq(x)),div(one,sq(xm)))),width);return [h,hd];}
export function supportMetricLadder(data,N=1024){ const P=data.knots.map(row=>row.map(hex)),n=P.length-1,ss=data.seam,d=P.map(p=>p[3]),bb=data.bump.map(hex),gmin=I('.015'),SU=sqrt(sub(one,sq(I('.998'))));
 const pc=P.slice(0,-1).map((p,i)=>{const H=sub(P[i+1][0],p[0]),b=mul(p[2],H),dd=mul(P[i+1][2],H),dif=sub(P[i+1][1],p[1]),c=sub(sub(mul(I(3),dif),mul(two,b)),dd),v=add(add(mul(I(-2),dif),b),dd);return t=>{const x=div(sub(t,p[0]),H);return [add(p[1],mul(x,add(b,mul(x,add(c,mul(x,v)))))),div(add(b,mul(x,add(mul(two,c),mul(I(3),mul(x,v))))),H),div(add(mul(two,c),mul(I(6),mul(x,v))),sq(H))];};});
 function low(t){const q=ex(mul(two,t)),a=add(one,SU),b=mul(sub(one,SU),q),v=div(sub(a,b),add(a,b)),der=sub(sq(v),one);return [v,der,mul(two,mul(v,der))];}
 function high(t){const s=sub(t,P[n][0]),q=ex(mul(two,s)),inv=div(one,q),co=div(add(q,inv),two),si=div(sub(q,inv),two),al=I('.835'),be=I('-.3975'),c=div(al,two),v=add(c,add(mul(sub(one,c),co),mul(I('.75'),si))),up=neg(div(add(mul(sub(one,c),si),mul(I('.75'),co)),v)),x=div(one,v),k=add(mul(al,x),mul(mul(two,be),sq(x)));return [up,neg(k),zero];}

 function raw(t){if(t[0]>=P[n][0][1])return high(t)[0];
  let i=0,j=n;while(j-i>1){const h=(i+j)>>1;if(P[h][0][1]<=t[0])i=h;else j=h;}
  const a=P[i][0],b=P[i+1][0],aa=add(a,d[i]),bb0=sub(b,d[i+1]);
  const blend=(l,h,L,R)=>{const [v]=stepBox(div(sub(t,l),sub(h,l)),sub(h,l)),p=L(t)[0];return add(p,mul(v,sub(R(t)[0],p)));};let v;
  if(i===ss&&t[1]<aa[0]){const end=add(a,div(d[i],I(5)));v=t[1]<=end[0]?pc[i-1](t)[0]:blend(end,aa,pc[i-1],pc[i]);}
  else if(i+1===ss&&t[0]>=bb0[1])v=pc[i](t)[0];
  else if(t[1]<=aa[0])v=i?blend(sub(a,d[i]),aa,pc[i-1],pc[i]):blend(a,aa,low,pc[0]);
  else if(t[0]>=bb0[1])v=i+1<n?blend(bb0,add(b,d[i+1]),pc[i],pc[i+1]):blend(bb0,b,pc[i],high);
  else v=pc[i](t)[0];
  if(t[0]>bb[0][1]&&t[1]<bb[1][0]){const z=div(sub(t,bb[0]),sub(bb[1],bb[0])),e=ex(sub(four,div(one,mul(z,sub(one,z)))));v=sub(v,mul(bb[2],e));}
  const sr=div(sub(t,I('.02732')),I('.001')),ar=abs(sr);if(ar[0]<ONE){if(ar[1]>=ONE)v=add(v,[I('-.000001')[0],I('.000001')[1]]);else if(ar[0]>I('.99')[1])v=add(v,[I('-.0000000000000001')[0],I('.0000000000000001')[1]]);else {const y=div(one,sub(one,sq(sr)));v=add(v,mul(I('-.00000022'),mul(sr,mul(sq(y),ex(sub(one,y))))));}}
  return v;
 }
 const a0=I('.0396513'),b0=I('.0396514'),root=pc[0]([a0[0],b0[1]])[0],T=I(N),M=Math.ceil((Number(P[n][0][1])/2**128+.003)*N),log=[zero],VV=[],wl=[],up=[];let last=raw(zero);VV.push(last);
 for(let j=1;j<=M;j++){const t=qr(BigInt(j),BigInt(N)),p=raw(t),z=hull(last,p),prev=qr(BigInt(j-1),BigInt(N));let range=z;if(prev[0]<=b0[1]&&t[1]>=a0[0])range=hull(z,root);if(prev[0]<=P[ss][0][1]&&t[1]>=P[ss][0][0])range=hull(range,P[ss][1]);if(range[0]<=-ONE||range[1]>=ONE)throw Error('physical slope');log.push(add(log.at(-1),div(range,T)));VV.push(p);last=p;}
 const down=a=>Number(a[0])/2**128-3e-15,hi=a=>Number(a[1])/2**128+3e-15;
 for(const u of log){const a=ex(u);wl.push(down(a));up.push(hi(a));}
 function south(x){const t=hex(floatHex(x)),e=ex(t),w=div(mul(two,e),add(add(one,SU),mul(sub(one,SU),sq(e))));return [down(w),hi(w)];}
 
 const bt=Number(P[n][0][0])/2**128,fac=1.0011;if(N<1024)throw Error("coarse radius table");
 function midAll(l,h){const a=Math.max(0,Math.floor(l*N)),b=Math.min(wl.length-1,Math.ceil(h*N));let lo=Infinity,hi=0;for(let j=a;j<=b;j++){lo=Math.min(lo,wl[j]);hi=Math.max(hi,up[j]);}return [lo/fac-1e-14,hi*fac+1e-14];}
 const W0=midAll(bt,bt),Tlast=P[n][0];
 const northCache=new Map();function wi(t){let got=northCache.get(t);if(got)return got;const s=sub(hex(floatHex(t)),Tlast),e=ex(mul(two,s)),iv=div(one,e),co=div(add(e,iv),two),si=div(sub(e,iv),two),a=I('.4175'),y=add(a,add(mul(sub(one,a),co),mul(I('.75'),si))),x=div(one,sqrt(y));got=[W0[0]*down(x)-1e-14,W0[1]*hi(x)+1e-14];northCache.set(t,got);return got;}
 const window=function(l,h){if(l>h||l< -5||h>bt+5.21)throw Error('metric argument');
 let lo=Infinity,upper=0,merge=x=>{lo=Math.min(lo,x[0]);upper=Math.max(upper,x[1]);};if(l<0){merge([south(l)[0],h<=0?south(h)[1]:1]);}if(h>=0&&l<=bt)merge(midAll(Math.max(0,l),Math.min(bt,h)));if(h>=bt)merge([wi(h)[0],l>=bt?wi(l)[1]:W0[1]]);return [lo,upper];};
 window.u=(l,h)=>{let u=null,merge=x=>u=u?hull(u,x):x;if(l<0){merge(h<=0?hull(low(hex(floatHex(l)))[0],low(hex(floatHex(h)))[0]):hull(low(hex(floatHex(l)))[0],SU));}
 if(h>=0&&l<=bt){let a=Math.max(0,Math.floor(l*N)),b=Math.min(VV.length-1,Math.ceil(h*N));for(let i=a;i<=b;i++)merge(VV[i]);if(l<=.0396515&&h>=.0396512)merge(root);const ssVal=Number(P[ss][0][0])/2**128;if(l<=ssVal+1/N&&h>=ssVal-1/N)merge(P[ss][1]);}
 if(h>=bt){merge(high(hex(floatHex(h)))[0]);merge(l>=bt?high(hex(floatHex(l)))[0]:P[n][1]);}if(!u)throw Error('missing slope');return [down(u),hi(u)];};
 return window;
}

const sharedView=new DataView(new ArrayBuffer(8));function floatHex(x){sharedView.setFloat64(0,x,false);return sharedView.getBigUint64(0,false).toString(16).padStart(16,'0');}
