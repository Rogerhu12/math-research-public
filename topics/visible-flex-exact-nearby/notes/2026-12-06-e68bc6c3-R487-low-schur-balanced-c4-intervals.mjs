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
export function integratedC4Intervals(state,times,trial){
 const as=x=>hex(floatHex(x)),N=times.length-1,e=state.degree+1,z0=state.Z[0],ze=state.Z.at(-1),jq=trial.nodalJets;
 if(trial.panels!==N||jq.length!==N+1||!trial.qpolys||trial.qpolys.length!==N||!trial.balance)throw Error('complete balanced C4 trial required');
 const L=as(trial.balance.interval[0]),R=as(trial.balance.interval[1]),ell=sub(R,L),ell2=sq(ell),end=as(times[N]),start=as(times[0]);
 const bin=(n,k)=>{let x=1;for(let i=1;i<=k;i++)x=x*(n+1-i)/i;return x;};
 const powerToBez=Array.from({length:6},(_,i)=>Array.from({length:i+1},(_,j)=>qr(BigInt(bin(i,j)),BigInt(bin(5,j)))));
 function stream(visit,ca,cb){
  let v=Array.from(z0.slice(0,e),as),p=Array.from(z0.slice(e),as);
  for(let i=0;i<N;i++){const t0=as(times[i]),t1=as(times[i+1]),h=sub(t1,t0),h5=div(h,I(5)),h20=div(sq(h),I(20)),h6=div(h,I(6)),h7=div(h,I(7)),vals=[],vel=[],acc=[];
   for(let j=0;j<e;j++){const l=jq[i],r=jq[i+1],q0=as(l.q[j]),q1=as(r.q[j]),d=mul(h5,as(l.q1[j])),f=mul(h5,as(r.q1[j])),Q=[q0,add(q0,d),add(add(q0,mul(two,d)),mul(h20,as(l.q2[j]))),add(sub(q1,mul(two,f)),mul(h20,as(r.q2[j]))),sub(q1,f),q1],pol=trial.qpolys[i][j].map(as);
    for(let k=0;k<=5;k++){let b=zero;for(let a=0;a<=k;a++)b=add(b,mul(powerToBez[k][a],pol[a]));Q[k]=hull(Q[k],b);}
    const P=[p[j]],V=[v[j]];for(const q of Q)P.push(add(P.at(-1),mul(h6,q)));for(const pp of P)V.push(add(V.at(-1),mul(h7,pp)));v[j]=V.at(-1);p[j]=P.at(-1);
    if(visit){let y=V.reduce(hull),z=P.reduce(hull),a=Q.reduce(hull);
     if(t0[0]>=R[1]){const box=[t0[0],t1[1]],a0=add(div(ell2,I(280)),div(mul(sub(box,R),ell),I(140))),b0=neg(div(ell2,I(2520)));y=add(y,add(mul(ca[j],a0),mul(cb[j],b0)));z=add(z,div(mul(ca[j],ell),I(140)));}
     else if(t1[1]>L[0]){const aq=div(add(abs(ca[j]),abs(cb[j])),I(64)),ap=mul(ell,aq),av=mul(sub(end,start),ap),sym=q=>[-q[1],q[1]];y=add(y,sym(av));z=add(z,sym(ap));a=add(a,sym(aq));}
     vals.push(y);vel.push(z);acc.push(a);}
   }if(visit)visit(i,{vals,vel,acc});
  }return{v,p};
 }
 const last=stream(),ca=[],cb=[];let largestA=0n,largestB=0n;
 for(let j=0;j<e;j++){const dp=sub(last.p[j],as(ze[e+j])),dv=sub(last.v[j],as(ze[j])),a=div(mul(I(-140),dp),ell),b=div(mul(I(2520),sub(dv,mul(sub(end,div(add(L,R),two)),dp))),ell2);ca.push(hull(a,as(trial.balance.accelerationA[j])));cb.push(hull(b,as(trial.balance.accelerationB[j])));largestA=max(largestA,abs(ca[j])[1]);largestB=max(largestB,abs(cb[j])[1]);}
 return {N,e,balanceMax:[Number(largestA)/2**128,Number(largestB)/2**128],forEachPanel:visit=>stream(visit,ca,cb)};
}
