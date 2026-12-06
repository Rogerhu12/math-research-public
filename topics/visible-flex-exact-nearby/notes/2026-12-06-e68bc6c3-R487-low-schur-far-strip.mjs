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

function floatHex(x){const v=new DataView(new ArrayBuffer(8));v.setFloat64(0,x,false);return v.getBigUint64(0,false).toString(16).padStart(16,'0');}
export function priceStrip(jets,times,radii,tag='.065'){
 const as=v=>hex(floatHex(v)),rad=qr(1n,1n<<48n),widen=x=>[x[0]-rad[1],x[1]+rad[1]],A=as(.43),oneMinus=sub(one,sq(A)),dA=div(mul(I(3),add(one,sq(A))),oneMinus),dB=div(mul(I(6),A),oneMinus),halfB=div(dB,two),wInfl=ex([I('-.00000186')[0],I('.00000186')[1]]),eU=I('.00165')[1],hullAll=a=>a.reduce(hull);
 const cosD=Array.from({length:50},(_,j)=>{const b=ex(mul(I(tag),I(j)));return div(add(b,div(one,b)),two)[1]-ONE;}),expo=Array.from({length:50},(_,j)=>ex(mul(I(tag),I(j)))[1]),hi=a=>Number(a)/2**128*(1+1e-15)+1e-15,maxima={};let badW=0n,badT=0n;
 function mark(k,x){if(x>=(maxima[k]||0n))maxima[k]=x;}
 function price(a){let s=0n,d=0n;for(let j=0;j<a.length;j++){const x=abs(a[j])[1];s+=x;d+=cd(x*(expo[j]-ONE),ONE);}return{s,d,p:s+d};}
 function timesJ(v,odd){const out=Array.from({length:v.length+1},()=>zero);for(let j=0;j<v.length;j++){
  out[j]=add(out[j],mul(dA,v[j]));if(odd&&j===0)continue;
  out[j+1]=add(out[j+1],mul(halfB,v[j]));const k=j-1;if(k===0&&odd)continue;out[Math.abs(k)]=add(out[Math.abs(k)],mul(halfB,v[j]));}return out;}
 const da=v=>timesJ(v.map((a,j)=>mul(I(-j),a)),true),dda=v=>timesJ(da(v).map((a,j)=>mul(I(j),a)),false);
 function plus(x,y){return Array.from({length:Math.max(x.length,y.length)},(_,j)=>add(x[j]||zero,y[j]||zero));}
 for(let i=0;i<847;i++){
  const l=times[i]-4.63176731631274-1e-12,r=times[i+1]-4.63176731631272+1e-12,ww=radii(l,r),uu=radii.u(l,r),w=mul([as(ww[0])[0],as(ww[1])[1]],wInfl),w2=sq(w),dU=r<.015625||l>2.125?0n:eU,u=[as(uu[0])[0]-dU,as(uu[1])[1]+dU],h=sub(as(times[i+1]),as(times[i])),h2=sq(h),vals=[],vel=[],acc=[];
  for(let j=0;j<47;j++){const a=jets[i].map(z=>widen(as(z[j]))),b=jets[i+1].map(z=>widen(as(z[j]))),del=sub(b[0],a[0]),d=div(mul(h,a[1]),I(5)),e=div(mul(h,b[1]),I(5)),cp=[zero,d,add(mul(two,d),div(mul(h2,a[2]),I(20))),add(sub(del,mul(two,e)),div(mul(h2,b[2]),I(20))),sub(del,e),del];
   const p=cp.slice(1).map((v,k)=>div(mul(I(5),sub(v,cp[k])),h)),q=p.slice(1).map((v,k)=>div(mul(I(4),sub(v,p[k])),h));vals.push(add(a[0],hullAll(cp)));vel.push(hullAll(p));acc.push(hullAll(q));}
  const vp=price(vals),pp=price(vel.map(z=>div(z,w))),aa=price(da(vals).map(z=>div(z,w))),tt=plus(dda(vals),vel.map(z=>mul(u,z))).map(z=>div(z,w2));tt[0]=sub(tt[0],one);
  const tp=price(tt),dw=2n*vp.d+cd((2n*pp.s+pp.d)*pp.d+(2n*aa.s+aa.d)*aa.d,ONE),ss=acc.map((z,j)=>div(sub(z,mul(u,vel[j])),w2));ss[0]=sub(ss[0],one);
  const st=da(vel.map((p,j)=>sub(p,mul(u,vals[j])))).map(z=>div(z,w2)),dt=tt.reduce((v,a,j)=>v+cd(abs(a)[1]*cosD[j],ONE),0n);
  if(dw>badW)badW=dw;if(dt>badT)badT=dt;mark('deltaV',vp.d);mark('absV',vp.p);mark('absVtW',pp.p);mark('absVaW',aa.p);mark('absBtt',tp.p);mark('absBss',price(ss).p);mark('absBst',price(st).p);mark('radius',w[1]);
 }
 return {tag,deltaW:hi(badW),deltaBtt:hi(badT),bounds:Object.fromEntries(Object.entries(maxima).map(([k,x])=>[k,hi(x)]))};
}
export function borderBounds(H){let upper=0n;for(let j=1;j<H[0].length;j++){let m=0n;for(const row of H)m=max(m,abs(hex(floatHex(row[j])))[1]);const e=ex(mul(I('.025'),I(j))),sh=div(sub(e,div(one,e)),two);upper+=cd(m*sh[1],ONE);}return Number(upper)/2**128+1e-14;}
export function tailBudget(m,N){if(m<0||N<=m)throw Error('separated integer bands');const rate=I('.025'),qn=ex(neg(mul(two,rate))),q=I(1),den=sub(q,qn),a=I(1+3*(N+1)),v=add(div(a,den),div(mul(I(3),qn),sq(den))),factor=sqrt(mul(I(2*(2*m+1)*(1+3*m)),v)),price=mul(mul(add(I(290),div(I(2863),I(3*(N+1)))),factor),ex(neg(mul(rate,I(N+1-m))))),fs=mul(ex(neg(mul(rate,I(N+1)))),sqrt(div(two,mul(den,I(3*(N+1))))));const show=x=>Number(x[1])/2**128*(1+3e-15);return {m,N,homogeneous:show(price),metricBorder:show(mul(I(120000000),fs)),frozenKWBorder:show(mul(I(45),fs))};}
