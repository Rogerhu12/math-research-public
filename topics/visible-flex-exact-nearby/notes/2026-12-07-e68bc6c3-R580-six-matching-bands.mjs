import {I,U,Z,ONE,add,sub,mul,div,log,exp,sqrt,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const A=(...z)=>z.map(I).reduce(add),P=(...z)=>z.map(I).reduce(mul),D=(a,b)=>div(I(a),I(b)),S=x=>sqrt(I(x)),up=x=>toFloat(I(x))[1],lo=x=>toFloat(I(x))[0];
const max=(a,b)=>I(a)[1]>I(b)[1]?I(a):I(b),min=(a,b)=>I(a)[1]<I(b)[1]?I(a):I(b);
import {graphTable,reflectedTable,weightedMass,primitivePrice} from './2026-12-07-e68bc6c3-R580-interior-graph-impulse.mjs';
const centered=process.argv.includes('--retained-border'),peel=centered||process.argv.includes('--free-edge'),layered=peel||process.argv.includes('--layers');
const split=layered||process.argv.includes('--two-primitives'),sharp=split||process.argv.includes('--short-border'),wide=sharp||process.argv.includes('--reflected-green'),full=wide||process.argv.includes('--full-green');
const powers=split?[14,15,19,26,42]:sharp?[15,16,19,42]:wide?[15,16,18,20,23,26,42]:full?[16,18,20,23,26,42]:[18,19,20,22,26,42],J=split?[24576,57344,524288,67108864,2**42]:sharp?[32768,57344,524288,2**42]:powers.map(n=>2**n),n=J.length-1,L=J[0],H=J[n];
const cutoff=a=>Number(45n*BigInt(a)/100n)-29000,c=a=>D(1,3*a), X=P('1.21582','1.21582',1918),Y=P('1.21582',9810),E=P('5e20',exp(P('-.0032547',29000)));
const h1=a=>P(X,c(cutoff(a))),h2=a=>P(h1(a),X,c(cutoff(cutoff(a))));
const s='8.286',B='6.517',beta='2.23',caps=(split?[140.82467,51.37385,5.95542,.81460,.019607]:sharp?[66.76284,51.37385,5.95542,.019607]:wide?[146.21153,53.00817,7.92335,4.59544,2.11598,.81460,.019607]:full?[53.00817,20.42626,12.99781,7.94525,5.42701,.0812991]:[20.42626,16.14620,12.99781,9.38301,5.42701,.0812991]).map(I);
const Ts=split?[2939,1489,642,68]:sharp?[4091,1843,449]:wide?[6900,2950,2255,1920,2070,770]:full?[12800,6180,4330,3400,1110]:[14000,9000,5400,3400,1600],ds=Ts.map((t,i)=>sharp?Number(P('6.28318',t,sub(U,D(P('3.14160','3.14160',t,t),P(6,J[i],J[i]))))[0]/U[0]):4*t);
function chain(a,b){
 const u=h2(a),v=h2(b),eps=P(2,X,E);
 return P(D(2,3),'1.000003',A(D(P(X,h1(a)),2),D(P(X,min(u,P(h1(a),h1(b)))),6),D(P(X,u,h1(b)),24),D(P(X,u,v),120),
  P(5,X,X,X,X,E),P(130,Y,Y,A(D(u,2),eps),A(D(v,2),eps))));
}
// The full retarded operator after the first and before the last insertions.
const [ys,yn]=weightedMass.map(v=>P('1.21582',v)),sy=A(ys,yn);
const im=A(D(P(ys,ys),2),P('.329',ys,yn),P('.052',yn,yn));
const greenCache=new Map();
function g(k){
 if(greenCache.has(k))return greenCache.get(k);
 const table=wide?reflectedTable:graphTable,v=table.filter(([j])=>j<=k).at(-1)[1];
 const value=D(split?min(v,primitivePrice(k)):v,k);greenCache.set(k,value);return value;
}
const edges=layered?[...Array.from({length:63},(_,i)=>4800+125*i),14000,16000,18000,22000,26000,32000,48000,90000]:split?Array.from({length:41},(_,i)=>7800+150*i):wide?[12500,13000,13500,13800,14000,14300,14600,14900,15200,15500,15800,16100,16500,17000,17500]:[20000,20400,20800,21200,21600,22000,22400,22800,23200,23600,24000,24500,25000];
const k0=(a,m)=>Number((centered?7107n:wide?6360n:6200n)*BigInt(a)/10000n)-m,delta=m=>min(sy,P(wide?'7e23':'3e22',exp(P(wide?'-.00362':'-.00231',m))));
const cs=new Map();function loss(a,m){
 const key=split?a+','+m:m;if(cs.has(key))return cs.get(key);
 const z=split?min(sy,A(P(layered?'1.705e11':'4.25e18',exp(P(centered?'-.003732':'-.00362',m))),P(layered?'8.522e18':'2e23',exp(P(centered?'-.003732':'-.00362',A(m,P(centered?'.2293':'.304',a))))))):delta(m);
 cs.set(key,z);return z;
}
function oneFree(a,b){
 const Xh=P('1.21582','1.21582',1918),cache=oneFree.data??=(new Map());
 function prices(v){if(cache.has(v))return cache.get(v);
  const margins=[...Array.from({length:99},(_,i)=>300+150*i),16000,19000,24000,30000,40000,60000,100000].reverse();
  let prior=[],free=[],prev=U,err=Z,rest=null;
  for(const m of margins){
   const k=k0(v,m);
   if(k>0){
    const e=P(sy,loss(v,m));
    let low=P(130,e);
    for(const [g0,h] of prior) low=min(low,A(h,P(g0,e)));
    const gk=g(k);prior.push([gk,low]);const z=A(P(gk,im),low);rest=rest?min(z,rest):z;
   }
   const K=Math.floor(((centered?.7107:.636)*v-m)/(centered?1.2893:1.364));if(K<1)continue;
   const active=sub(P(centered?'.7107':'.636',v),P(centered?'1.2893':'1.364',K)),near=sub(P('.94',v),P('1.06',K));if(active[0]<0n||near[0]<0n)continue;
   const eps=min(Xh,P(32,A(P('1.705e11',exp(P(centered?'-.003732':'-.00362',active))),P('8.522e18',exp(P(centered?'-.003732':'-.00362',near))))));
   const r=D(1,3*K);err=A(err,P(sub(prev,r),eps));prev=r;
   free.push([A(P(Xh,r),err),A(D(P(Xh,Xh,r),2),P(Xh,err))]);
  }
  if(!rest||!free.length)throw Error('one-side projection missing');
  const value={free,rest};cache.set(v,value);return value;
 }
 const left=prices(a),right=prices(b);
 return P(D(2,3),'1.000003',left.free.map(([h,c])=>A(c,P(h,right.rest))).reduce(min));
}
if(centered){
 const asinh=x=>log(A(x,S(A(1,P(x,x))))),sinhc=x=>D(sub(exp(x),exp(P(-1,x))),P(2,x));
 const c=I('.00380'),d=I('1.756'),small=D(P(2,c),A(1,d)),large=P(d,small);
 const af=asinh(D(A('2.883','1.145'),'.558')),ah=asinh(D('.045531','.010295'));
 if(A('1.145',P('.558',sinhc(D(P(af,small),'.010'))))[1]>=d[0])throw Error('finite ratio');
 const err=y=>P('.010295',sinhc(D(P(ah,y),'.0055455')));
 const r=P(d,D(A(1,err(large)),sub(U,err(c))));
 if(D(2,A(1,r))[0]<=I('.7107')[1]||P(c,sub(U,err(large)))[0]<=I('.003732')[1])throw Error('true ratio/height');
}
const memo=new Map();
function R(a,b){
 if(a<b)return R(b,a);if(!full)return chain(a,b);
 const id=a+','+b;if(memo.has(id))return memo.get(id);
 let ans=b>=262144?chain(a,b):null;
 let choices=edges.flatMap(m=>edges.map(p=>[m,p]));
 if(layered){ // A floating minimum selects integers; their cost below is fully directed.
  const rows=v=>edges.map(m=>{const k=k0(v,m);return k>650?[m,up(g(k)),up(g(k-650)),up(loss(v,m)),up(loss(v,m+650))]:null;}).filter(Boolean);
  let best=Infinity, pair;const aa=rows(a),bb=rows(b),iv=up(im),yv=up(sy);
  for(const [m,k,ks,e,es] of aa) for(const [p,l,ls,f,fs] of bb){const cost=k*iv+l*e*yv+ks*e*f+ls*es*f+130*es*fs;if(cost<best){best=cost;pair=[m,p];}}
  choices=pair?[pair]:[];
 }
 for(const [m,p] of choices){const k=k0(a,m),l=k0(b,p),step=650;if(Math.min(k,l)<=step)continue;
  const r=A(P(g(k),im),P(g(l),loss(a,m),sy),P(g(k-step),loss(a,m),loss(b,p)),P(g(l-step),loss(a,m+step),loss(b,p)),P(130,loss(a,m+step),loss(b,p+step)));
  const bound=P(D(2,3),'1.000003',r); ans=ans?min(ans,bound):bound;}
 if(peel){const aux=min(oneFree(a,b),oneFree(b,a));ans=ans?min(ans,aux):aux;}
 if(!ans)throw Error('empty outer projection'); memo.set(id,ans);return ans;
}
const abs=x=>x<0n?-x:x,ceil=(a,b)=>(a+b-1n)/b,mod=(a,q)=>(a%q+q)%q;
const a=add(U,div(add(I(-1114),scale(sqrt(I(3)),3)),I(1693)));
if(peel&&!centered){const js=[16384,18432,24576,32768,49152,65536,131072,262144,524288],bounds=[3067.933,1757.373,641.658,292.441,118.908,69.111,23.050,9.256,4.123];
 const rows=js.map((j,i)=>{const v=up(oneFree(j,j));if(!(v<bounds[i]))throw Error('outer edge');return [j,v];}); console.log(JSON.stringify(rows));process.exit(0);}
if(layered){const {priceLayers}=await import('./2026-12-07-e68bc6c3-R580-layered-comparison.mjs');
 console.log(JSON.stringify(priceLayers(R,count,centered)));process.exit(0);}
const far=(i,j)=>{const k=Math.min(i,j),m=Math.max(i,j);return k<n-1&&.00155*J[m]-.0052*J[k+1]>500;};
const cross=(split?[1.611208,.906303,.300474,.126136,.019607]:sharp?[.906303,.906303,.300474,.019607]:[.927791,.603601,.369442,.282789,.196605,.126136,.019607]).map(I);
const er=(i,j)=>wide&&Math.max(i,j)===n?cross[Math.min(i,j)]:caps[Math.min(i,j)],wave=(i,j)=>{
 const k=Math.min(i,j),m=Math.max(i,j);
 if(full&&far(i,j))return I('1e-10');
 if(!full&&k<n-1&&powers[m]-powers[k]>=5){
   if(.00155*J[m]-.0052*J[k+1]<2000)throw Error('far graph gap');return I('1e-10');}
 return A(10000,P(3,R(J[i],J[j])));};
function raw(i,j){
 let c=i===n&&j===n?A('.136356',P('.578',caps[n])):A(i===n||j===n?'.279943':full&&far(i,j)?30:split&&Math.min(i,j)===n-1?'57.915':split&&Math.max(i,j)===n-1?'248.332':1920,P('1.155',er(i,j)));
 for(let p=0;p<=n;p++){
  c=A(c,D(P('.409',A(P(er(i,p),wave(p,j)),P(wave(i,p),er(p,j)))),J[p]),D(P(er(i,p),er(p,j)),J[p]));
  for(let q=0;q<=n;q++)c=A(c,D(P(er(i,p),wave(p,q),er(q,j)),P(J[p],J[q])));
 }
 return A(c,full&&far(i,j)?0:R(J[i],J[j]),'1e-8');
}
const rawA=J.map((_,i)=>J.map((_,j)=>raw(i,j)));
const col=(i,j)=>A(rawA[i][j],D(A(P(s,A(...rawA.map(row=>row[j]))),P(A(s,beta),B),P(2,s,beta)),sub(I(L),I(s))),D(P(2,beta,beta,beta),P(3,L,L)),'1e-9');
const near=P(4,sub(sub(D(P(H-1e6,'.09615'),1e6),I(Ts.at(-1))),I(2)));
const M=ds.map((a,i)=>ds.map((_,j)=>sub(I(i===j?a:0),A(B,max(col(i,j),col(j,i))))));
const lhs=ds.map((x,j)=>A(P(B,S(D(x,near))),col(n,j))),rhs=ds.map((x,j)=>A(P(B,S(D(x,near))),col(j,n)));
const I0=ds.map((_,i)=>ds.map((_,j)=>I(i===j?1:0))),piv=[];
for(let i=0;i<n;i++){
 const di=M[i][i];piv.push(lo(di));if(di[0]<=0n)throw Error('complement');
 for(let k=0;k<n;k++)if(k!==i){
  const v=D(M[k][i],di);for(let p=0;p<n;p++){if(p!==i)M[k][p]=sub(M[k][p],P(v,M[i][p]));I0[k][p]=sub(I0[k][p],P(v,I0[i][p]));}M[k][i]=Z;}
 for(let p=0;p<n;p++){I0[i][p]=D(I0[i][p],di);M[i][p]=D(M[i][p],di);} }
const sum=(u,v)=>A(...ds.flatMap((_,i)=>ds.map((_,j)=>P(u[i],I0[i][j],v[j])))),ones=ds.map(()=>U);
const m=sub(sub(I('.5714555'),col(n,n)),sum(lhs,rhs)),inverseNorm=A(sum(ones,ones),D(P(A(1,sum(ones,rhs)),A(1,sum(lhs,ones))),m));
if(lo(m)<(split?.28182545:sharp?.23780443:wide?.25432520:full?.015:.128)||up(inverseNorm)>(split?4.086425:sharp?4.911788:wide?4.717935:full?70:8))throw Error('reconstruction');
function convergent(M){let b=(a[0]+a[1])/2n,c=ONE,p0=0n,q0=1n,p1=1n,q1=0n;
 for(;;){const k=b/c, p=k*p1+p0,q=k*q1+q0;if(q>M)return [p1,q1];[p0,p1,q0,q1]=[p1,p,q1,q];[b,c]=[c,b%c];}}
function inverse(p,q){let b=p,c=q,s=1n,t=0n;while(c){const k=b/c;[b,c,s,t]=[c,b-k*c,t,s-k*t];}if(b!==1n)throw Error('not coprime');return mod(s,q);}
function count(M,N,T){const [p,q]=convergent(M),inv=inverse(p,q),B=I('.708')[1],diff=(a[0]*q-p*ONE),dif2=(a[1]*q-p*ONE),er=abs(diff)>abs(dif2)?abs(diff):abs(dif2);
 const W=ceil(2n*q*(BigInt(T)*ONE+B)+2n*N*M*er,M*ONE)+1n;
 let n=0;const bl=I('.69235791178')[0],bh=I('.70735567359')[1],tt=BigInt(T)*ONE;
 for(let r=-W;r<=W;r++){if((q+r)%2n)continue;
  let j=mod((q+r)/2n*inv,q);if(j<M)j+=ceil(M-j,q)*q;
  for(;j<N;j+=q){const k=(2n*p*j-r)/q;if(k%2n!==1n)throw Error('parity');
   const lo=(2n*j*a[0]-k*ONE)*j+2n*bl,hi=(2n*j*a[1]-k*ONE)*j+2n*bh;
   if(lo<=2n*tt&&hi>=-2n*tt)n++;}}
 return n;}

const dyads=Array.from({length:powers[n]-powers[0]+1},(_,k)=>2**(k+powers[0]));
const knots=[...new Set([...dyads,...J])].filter(x=>x>=L).sort((a,b)=>a-b);
const counts=sharp?knots.slice(0,-1).map((a,k)=>{let i=0;while(i+1<n&&J[i+1]<=a)i++;return count(BigInt(a),BigInt(knots[k+1]),Ts[i]);}):Array.from({length:42-powers[0]},(_,k)=>{const p=k+powers[0];let i=0;while(i+1<n&&powers[i+1]<=p)i++;return count(1n<<BigInt(p),1n<<BigInt(p+1),Ts[i]);});
const total=counts.reduce((z,k)=>z+k,L);if(total!==(split?43864:sharp?59840:wide?90436:full?174928:363343))throw Error('count');
console.log(JSON.stringify({piv,margin:lo(m),inverse:up(inverseNorm),counts,total,R:J.map(j=>up(R(j,j)))}));
