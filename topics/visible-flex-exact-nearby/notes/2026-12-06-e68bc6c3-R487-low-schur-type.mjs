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
export function certifyMobiusTrial(jets,times,radii){
 const N=256,P=1n<<21n,unit=ONE/P,as=v=>hex(floatHex(v)),ctIndex=x=>((x%(2*N))+2*N)%(2*N),tab=Array(N+1),qt=x=>[Number(fd(x[0],unit)),Number(cd(x[1],unit))],rad=qr(1n,1n<<48n);
 const widen=x=>[x[0]-rad[1],x[1]+rad[1]],A=as(.43),oneMinus=sub(one,sq(A)),dA=div(mul(I(3),add(one,sq(A))),oneMinus),dB=div(mul(I(6),A),oneMinus),halfB=div(dB,two),wInfl=ex([I('-.00000186')[0],I('.00000186')[1]]),eU=I('.00165')[1];
 tab[0]=one;tab[N]=neg(one);tab[N/2]=zero;
 function co(i){i=ctIndex(i);if(i>N)i=2*N-i;if(tab[i])return tab[i];if(i>N/2)return neg(co(N-i));return tab[i]=sqrt(div(add(one,co(i*2)),two));}
 const CT=Array.from({length:2*N},(_,i)=>qt(co(i))),hullAll=a=>a.reduce(hull);
 function timesJ(v,odd){const out=Array.from({length:v.length+1},()=>zero);for(let j=0;j<v.length;j++){
  out[j]=add(out[j],mul(dA,v[j]));if(odd&&j===0)continue;
  out[j+1]=add(out[j+1],mul(halfB,v[j]));const k=j-1;if(k===0&&odd)continue;out[Math.abs(k)]=add(out[Math.abs(k)],mul(halfB,v[j]));}return out;}
 const da=v=>timesJ(v.map((a,j)=>mul(I(-j),a)),true),dda=v=>timesJ(da(v).map((a,j)=>mul(I(j),a)),false);
 function plus(x,y){return Array.from({length:Math.max(x.length,y.length)},(_,j)=>add(x[j]||zero,y[j]||zero));}
 function angles(v,odd=false){const z=v.map(qt),sec=v.reduce((s,a,j)=>s+BigInt(j*j)*abs(a)[1],0n),err=Number(cd(10n*sec*P,8n*BigInt(N*N)*ONE)),sum=z.reduce((a,x)=>a+Math.max(Math.abs(x[0]),Math.abs(x[1])),0);if(sum*Number(P)>=2**52)throw Error('angular accumulator');
 return Array.from({length:N+1},(_,l)=>{let lo=0,hi=0;for(let j=0;j<z.length;j++){const a=z[j],b=CT[ctIndex(odd?N/2-l*j:l*j)],x=a[0]*b[0],y=a[0]*b[1],q=a[1]*b[0],r=a[1]*b[1];lo+=Math.min(x,y,q,r);hi+=Math.max(x,y,q,r);}return [Math.floor(lo/Number(P))-err,Math.ceil(hi/Number(P))+err];});}
 const top=q=>Math.max(...q.map(x=>x[1]))/Number(P),magnitude=q=>Math.max(...q.flat().map(Math.abs))/Number(P);
 let minW=Infinity,maxBtt=-Infinity,upperSS=-Infinity,upperPolarBtt=-Infinity,upperPolarST=0,lowDet=Infinity,panels=0,polarPanels=0;
 const chunk=[];for(let i=0;i<847;i++){
  const l=times[i]-4.63176731631274-1e-12,r=times[i+1]-4.63176731631272+1e-12,ww=radii(l,r),uu=radii.u(l,r),w=mul([as(ww[0])[0],as(ww[1])[1]],wInfl),w2=sq(w),dU=r<.015625||l>2.125?0n:eU,u=[as(uu[0])[0]-dU,as(uu[1])[1]+dU],h=sub(as(times[i+1]),as(times[i])),h2=sq(h),vals=[],vel=[],acc=[];
  for(let j=0;j<47;j++){const a=jets[i].map(z=>widen(as(z[j]))),b=jets[i+1].map(z=>widen(as(z[j]))),del=sub(b[0],a[0]),d=div(mul(h,a[1]),I(5)),e=div(mul(h,b[1]),I(5)),cp=[zero,d,add(mul(two,d),div(mul(h2,a[2]),I(20))),add(sub(del,mul(two,e)),div(mul(h2,b[2]),I(20))),sub(del,e),del];
   const p=cp.slice(1).map((v,k)=>div(mul(I(5),sub(v,cp[k])),h)),q=p.slice(1).map((v,k)=>div(mul(I(4),sub(v,p[k])),h));vals.push(add(a[0],hullAll(cp)));vel.push(hullAll(p));acc.push(hullAll(q));}
  const aw=angles(vals),ap=angles(vel.map(z=>div(z,w))),at=angles(da(vals).map(z=>div(z,w)),true),tt=plus(dda(vals),vel.map(z=>mul(u,z))).map(z=>div(z,w2));tt[0]=sub(tt[0],one);
  const ttop=top(angles(tt));let lw=Infinity;for(let k=0;k<N;k++){const v=Math.min(aw[k][0],aw[k+1][0]),p=Math.max(...ap[k].map(Math.abs),...ap[k+1].map(Math.abs)),t=Math.max(...at[k].map(Math.abs),...at[k+1].map(Math.abs));if(2*Math.abs(v)*Number(P)+p*p+t*t>=2**52)throw Error('energy accumulator');lw=Math.min(lw,(2*v*Number(P)-p*p-t*t)/Number(P*P));}
  minW=Math.min(minW,lw);maxBtt=Math.max(maxBtt,ttop);panels++;
  if(times[i]<.50000001||times[i+1]>times.at(-1)-.50000001){
   const ss=acc.map((q,j)=>div(sub(q,mul(u,vel[j])),w2));ss[0]=sub(ss[0],one);
   const st=da(vel.map((p,j)=>sub(p,mul(u,vals[j])))).map(z=>div(z,w2)),sl=top(angles(ss)),stMax=magnitude(angles(st,true));
   if(!(sl<0&&ttop<0))throw Error('polar diagonal '+i);polarPanels++;upperSS=Math.max(upperSS,sl);upperPolarBtt=Math.max(ttop,upperPolarBtt);upperPolarST=Math.max(stMax,upperPolarST);
   // Inputs here are multiples of 2^-21. Test the signs in exact product arithmetic.
   if((Math.abs(sl*ttop)+stMax*stMax)*Number(P*P)>=2**52)throw Error('det accumulator');
   lowDet=Math.min(lowDet,sl*ttop-stMax*stMax);
  }
  if(i%64===63)chunk.push([i,minW,maxBtt]);
 }
 return {panels,polarPanels,minW,maxBtt,upperSS,upperPolarBtt,upperPolarST,lowDet,angularCells:N,dyadicPrice:'2^-48 per stored scalar jet coefficient',chunk};
}
