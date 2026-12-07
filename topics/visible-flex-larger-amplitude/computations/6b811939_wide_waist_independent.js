function verifyWideCutoff() {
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

 function integral(q) {
  let z=sc(q,10);
  for(const [k,p,d] of [[2,15,2],[4,3,2]])z=add(z,sc(trig(sc(q,k)),p,d));
  const v=sc(q,3);z=add(z,sc(mu(trig(v),trig(v,true)),1,3));
  return sc(z,1,32);
 }
 function isqrt(n) {if(n===0n)return 0n;let x=1n<<BigInt((n.toString(2).length+1)>>1);for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
 check(2905n*1000n<3382n*859n,'waist curvature');
 const results=[];
 for(const [B,ql,delta] of [[90,12,14],[96,17,21],[102,22,27]]) {
  const end=rq(B,100),norm=integral(end);check(norm[0]>0n,'normalization');
  let asum=rq(0),bsum=rq(0);
  for(let i=0;i<N;i++) {
   const q=sc(pi,i,2*N);let f;
   if(q[1]<=end[0]){const v=integral(q);f=[fl(S*(v[0]>0n?v[0]:0n),norm[1]),ce(S*v[1],norm[0])];}
   else {check(q[0]>=end[1],'cut cell');f=rq(1);}
   const ph=add(sc(q,1,5),mu(sc(pi,2,5),f));
   asum=add(asum,trig(ph));bsum=add(bsum,trig(ph,true));
  }
  const dq=sc(pi,1,2*N),a=sc(mu(dq,asum),859,1000)[0],b=sc(mu(dq,bsum),8591,10000)[1];
  const C=rq(3382,1000),lh=rq(8591*ql,1000000),ll=rq(859*ql,100000);
  check(mu(C,lh)[1]<pi[0]/2n,'long-tip turning range');
  const loss=sc(add(rq(1),neg(trig(mu(C,lh),true))),1000,3382)[1];
  const y=sc(trig(mu(C,ll)),1000,3382)[0];
  check(a>loss&&y>0n,'positive coordinate lower bounds');
  const r1=isqrt((a-loss)**2n+y*y),dr=rq(8591*delta,1000000)[1],r2=1n+isqrt(b*b+dr*dr);
  check(add(end,rq(delta,100))[1]<pi[0]/2n,'short-tip circular window');
  const margin=sc(add(add(sc(pi,1,2),rq(ql+delta,100)),neg(sc(end,2))),1,2)[0];
  check(margin>S/100n && r1-r2>rq(5,9)[1],'macro and moving window');
  results.push({B,ql,delta,aLower:a.toString(),bUpper:b.toString(),longRadiusLower:r1.toString(),shortRadiusUpper:r2.toString(),gapLower:(r1-r2).toString(),windowHalfClearanceLower:margin.toString()});
 }

 const Cw=rq(3441,1000);
 check(2955n*1000n<3441n*859n,'perturbed curvature');
 check(trig(rq(72,100),true)[0]>rq(74,100)[1] && 4n*74n**6n*20n>5n*100n**6n,'turn-speed positivity');
 const d=add(rq(1000,3441),neg(rq(301,50000)));
 const chord=add(sc(trig(sc(mu(Cw,rq(859*88,100000)),1,2)),2000,3441),neg(rq(36,25000)));
 const loss=rq(8591n*72n**2n,10000n*20n*100n**2n*2n)[1];
 const gap=BigInt(results.at(-1).gapLower)-loss;
 check(d[0]>rq(5,18)[1] && chord[0]>rq(5,9)[1] && gap>rq(5,9)[1],'full perturbed belt');
 const variableWaist={barrierLower:d[0].toString(),farChordAfterDriftLower:chord[0].toString(),twoLabelLossUpper:loss.toString(),gapLower:gap.toString()};
 return {scale:S.toString(),cells:N,results,variableWaist};

}

console.log(JSON.stringify(verifyWideCutoff()));
