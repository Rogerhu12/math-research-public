function verifySixthPower() {
 const S=10n**24n,N=1024;
 const fl=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b),ce=(a,b)=>-fl(-a,b);
 const rq=(p,q=1n)=>[fl(S*BigInt(p),BigInt(q)),ce(S*BigInt(p),BigInt(q))];
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]];
 const sc=(a,p,q=1n)=>{p=BigInt(p);q=BigInt(q);return p<0n?neg(sc(a,-p,q)):[fl(a[0]*p,q),ce(a[1]*p,q)];};
 const mu=(a,b)=>{const p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return[fl(p.reduce((x,y)=>x<y?x:y),S),ce(p.reduce((x,y)=>x>y?x:y),S)];};
 const check=(b,s)=>{if(!b)throw Error(s);};
 const atan=q=>{q=BigInt(q);let a=rq(0);for(let j=0;j<30;j++)a=add(a,rq(j%2?-1:1,BigInt(2*j+1)*q**BigInt(2*j+1)));return[a[0],a[1]+rq(1,61n*q**61n)[1]];};
 const pi=add(sc(atan(5),16),sc(atan(239),-4));
 function trig(x,c=false) {
  check(x.every(z=>z>=-5n*S&&z<=5n*S),'argument');
  let degree=c?64:65,fac=1n;for(let i=2;i<=degree+1;i++)fac*=BigInt(i);
  check(5n**BigInt(degree+1)*S<fac,'Taylor remainder');
  let term=c?rq(1):x,sum=term,y=neg(mu(x,x));
  for(let j=1;j<=32;j++){const n=c?2*j:2*j+1;term=sc(mu(term,y),1,n*(n-1));sum=add(sum,term);}
  return[sum[0]-1n,sum[1]+1n];
 }
 const cache=new Map();
 function gs(i){i%=4*N;if(i>2*N)return neg(gs(i-2*N));if(i>N)return gs(2*N-i);if(!cache.has(i))cache.set(i,trig(sc(pi,i,2*N)));return cache.get(i);}
 function I(x){let a=sc(x,10);for(const[k,p,q]of[[2,15,2],[4,3,2],[6,1,6]])a=add(a,sc(trig(sc(x,k)),p,q));return sc(a,1,32);}
 const iw=I(rq(72,100)),fc=I(rq(3,4));check(2n*pi[1]*1000n<5n*2705n*iw[0],'curvature normalization');
 let sum=rq(0),cut=rq(0);
 for(let i=0;i<N;i++) {
  const q=sc(pi,i,2*N);let ph=q;
  for(const[k,p,d]of[[2,3,5],[4,3,25],[6,1,75]])ph=add(ph,sc(gs(k*i),p,d));
  sum=add(sum,add(trig(ph),neg(trig(ph,true))));
  let ratio;
  if(q[1]<=3n*S/4n){const a=I(q);ratio=[fl(S*(a[0]>0n?a[0]:0n),fc[1]),ce(S*a[1],fc[0])];}
  else{check(q[0]>=3n*S/4n,'cut straddle');ratio=rq(1);}
  ph=add(sc(q,1,5),mu(sc(pi,2,5),ratio));
  cut=add(cut,add(trig(ph),neg(trig(ph,true))));
 }
 const uncut=sc(mu(sc(pi,1,2*N),sum),859,1000)[0];
 const sharp=sc(mu(sc(pi,1,2*N),cut),859,1000)[0];
 const chord=sc(trig(rq(2905n*88n,2n*1000n*100n)),2n*859n,2905n)[0];
 check(uncut>rq(677,1000)[1]&&sharp>rq(7118,10000)[1]&&chord>rq(5662,10000)[1],'reported thresholds');
 return{scale:S.toString(),cells:N,pi:pi.map(String),integralLower:iw[0].toString(),uncutGapLower:uncut.toString(),cutGapLower:sharp.toString(),chordLower:chord.toString()};
}

console.log(JSON.stringify(verifySixthPower()));
