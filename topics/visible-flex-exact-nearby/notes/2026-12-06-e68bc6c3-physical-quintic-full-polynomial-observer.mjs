/* Floating full angular-polynomial observer for a physical cos(m theta)
 * C2 scalar. Every angular coefficient of F,W,Btt is retained. The interpolation
 * fee is the exact real second-derivative bound; arithmetic and radial sampling
 * are not interval enclosures. Input metric and nodal scalar identities must be
 * recorded separately. */
export function observePhysicalQuintic(trial,R,times,options={}) {
 const n=trial.data.angularDegree,mode=trial.data.mode,deg=2*n,angles=options.angles??513,radial=options.radial??4;
 const cos=Float64Array.from({length:angles},(_,l)=>Math.cos((l+.5)*Math.PI/angles)),
 sin=Float64Array.from({length:angles},(_,l)=>Math.sin((l+.5)*Math.PI/angles));
 const ev=(a,x)=>{let b=0,c=0;for(let j=a.length-1;j>=1;j--){const v=2*x*b-c+a[j];c=b;b=v;}return x*b-c+a[0];};
 const es=(a,x,s)=>{let b=0,c=0;for(let j=a.length-1;j>=1;j--){const v=2*x*b-c+a[j];c=b;b=v;}return s*b;};
 const result={status:"floating full angular polynomial, radial samples",start:options.start??0,end:options.end??R.length,angles,radial,count:0,maxF:0,minW:Infinity,maxBtt:-Infinity,maxShape:0,maxRadius:0,integral:0,peak:null,formulaDifference:0};
 for(let i=result.start;i<result.end;i++){
  const dt=times[i+1]-times[i],pts=Array.from({length:radial+1},(_,k)=>k/radial);
  for(const tau of options.extraTimes||[])if(tau>times[i]&&tau<times[i+1])pts.push((tau-times[i])/dt);
  pts.sort((a,b)=>a-b);let prev=null;
  for(const t of pts){
   const cf=trial.coefficients(i,t),r=R[i].at(t),w2=r.w*r.w,bs=new Float64Array(n+1),bc=new Float64Array(n+1),bm=new Float64Array(n+1),va=new Float64Array(n+1),p=new Float64Array(n+1),v=new Float64Array(n+1),
    F=new Float64Array(deg+1),W=new Float64Array(deg+1);
   for(let j=0;j<=n;j++){v[j]=cf[j][0];p[j]=cf[j][1];const m=mode*j;bs[j]=(cf[j][2]-r.u*p[j])/w2;bc[j]=(-m*m*v[j]+r.u*p[j])/w2;bm[j]=-m*(p[j]-r.u*v[j])/w2;va[j]=-m*v[j];W[j]=2*v[j];}bs[0]--;bc[0]--;
   for(let j=0;j<=n;j++)for(let k=0;k<=n;k++){
    const sum=j+k,diff=Math.abs(j-k),ab=bs[j]*bc[k]/2,ss=bm[j]*bm[k]/2,pp=p[j]*p[k]/(2*w2),vv=va[j]*va[k]/(2*w2);
    F[sum]+=ab+ss;F[diff]+=ab-ss;W[sum]-=pp-vv;W[diff]-=pp+vv;
   }
   for(let j=0;j<=deg;j++)F[j]-=r.k/w2*W[j];
   let fmax=0,wmin=Infinity,bmax=-Infinity,shape=0,rmax=0;
   for(let l=0;l<angles;l++){const x=cos[l],fv=ev(F,x),wv=ev(W,x),bv=ev(bc,x),av=ev(bs,x),sv=es(bm,x,sin[l]);fmax=Math.max(fmax,Math.abs(fv));wmin=Math.min(wmin,wv);bmax=Math.max(bmax,bv);shape=Math.max(shape,(Math.abs(av+bv)+Math.hypot(av-bv,2*sv))/(2*Math.sqrt(wv)));rmax=Math.max(rmax,Math.sqrt(2*ev(v,x)));}
   let d2f=0,d2w=0,d2b=0;for(let j=1;j<=deg;j++){d2f+=j*j*Math.abs(F[j]);d2w+=j*j*Math.abs(W[j]);if(j<=n)d2b+=j*j*Math.abs(bc[j]);}
   const fee=Math.PI*Math.PI/(8*angles*angles),upper=fmax+fee*d2f;
   if(upper>result.maxF){result.maxF=upper;result.peak={i,t,tau:times[i]+dt*t,w:r.w,k:r.k,sampledF:fmax,angularInterpolationFee:fee*d2f};}
   result.minW=Math.min(result.minW,wmin-fee*d2w);result.maxBtt=Math.max(result.maxBtt,bmax+fee*d2b);result.maxShape=Math.max(result.maxShape,shape);result.maxRadius=Math.max(result.maxRadius,rmax);result.count++;
   if(prev)result.integral+=(upper+prev.f)*dt*(t-prev.t)/2;prev={t,f:upper};
   if(i===result.start&&t===0)for(const phi of [.317,1.179,2.713]){const z=trial.at(i,t,phi/mode);result.formulaDifference=Math.max(result.formulaDifference,Math.abs(z.F-ev(F,Math.cos(phi))),Math.abs(z.W-ev(W,Math.cos(phi))),Math.abs(z.Btt-ev(bc,Math.cos(phi))));}
  }
 }
 return result;
}
