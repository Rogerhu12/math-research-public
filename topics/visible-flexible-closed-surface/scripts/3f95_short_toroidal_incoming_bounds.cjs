'use strict';
// Interval FFT evaluation of the actual quintic-exponential spectral incoming trace.
function prefixProvider(K,raw,cut,domain,kind){
 const nm=raw[2].length/9;if(nm!==961||raw[3].length!==9*nm)throw Error('expected 960 actual native harmonics');
 const {angular,dec,pi,U,pt,add,sub,scale,mul,div}=K, R0=dec(1.0482754171890625),H0=dec(.7266922510173695);
 const tiny=1e-295,epsilon=2**-45,mark=(a,b)=>{let e=epsilon*Math.max(Math.abs(a),Math.abs(b))+tiny;return[a-e,b+e]},
  plus=(a,b)=>mark(a[0]+b[0],a[1]+b[1]),minus=(a,b)=>mark(a[0]-b[1],a[1]-b[0]),
  times=(a,b)=>{let v=a[0]*b[0],w=a[0]*b[1],x=a[1]*b[0],y=a[1]*b[1];return mark(Math.min(v,w,x,y),Math.max(v,w,x,y))},
  ratio=(a,b)=>{if(b[0]<=0)throw Error('denominator');return times(a,mark(1/b[1],1/b[0]))},
  power=(x,n)=>{let y=pt(1);while(n){if(n&1)y=times(y,x);x=times(x,x);n=n>>>1}return y},
  minusSign=a=>[-a[1],-a[0]],ZERO=pt(0),ONE=pt(1),magnitude=x=>Math.max(-x[0],x[1]),sum=zs=>zs.reduce(plus,ZERO);
 const basis=[[1,1,1,0,0,0],[0,.2,.4,0,0,0],[0,0,.05,0,0,0]];
 function basisValues(x,width){
  return Array.from({length:3},(_,a)=>basis.map((v,j)=>{
   let p=v.map(q=>q===0||q===1?pt(q):mark(q,q)),n=p.length-1,xc=minus(ONE,x);
   for(let k=0;k<a;k++){p=p.slice(1).map((v,i)=>times(pt(n-k),minus(v,p[i])));}
   while(p.length>1)p=p.slice(1).map((v,i)=>plus(times(xc,p[i]),times(x,v)));
   const level=j-a;return level>=0?times(p[0],power(width,level)):ratio(p[0],power(width,-level));
  }));
 }
 const h=minus(pt(raw[1]),pt(raw[0])),X=ratio(minus(pt(cut),pt(raw[0])),h);
 if(X[0]<0||X[1]>1)throw Error('true native cut outside given element');
 const left=basisValues(X,h),right=basisValues(minus(ONE,X),h);
 const C=Array.from({length:3},()=>Array.from({length:3},()=>new Array(nm)));
 for(let a=0;a<3;a++)for(let ax=0;ax<3;ax++)for(let k=0;k<nm;k++){
  let z=ZERO;for(let j=0;j<3;j++){
   z=plus(z,times(left[a][j],pt(raw[2][(3*j+ax)*nm+k])));
   let yy=times(right[a][j],pt(raw[3][(3*j+ax)*nm+k]));
   z=plus(z,(a+j)%2?minusSign(yy):yy);
  }C[a][ax][k]=z;
 }
 const L=mark(domain.length,domain.length),frac=mark(domain.fraction,domain.fraction),W=times(L,frac),
  rate=mark(domain.rate,domain.rate),N=2*domain.nu,nu=domain.nu;
 if(N&(N-1)||N<nm)throw Error('use a radix-two grid with room for all actual positive frequencies');
 const eig=Array.from({length:nm},(_,k)=>times(rate,pt(Math.max(0,3*k-domain.threshold))));
 const table=Array.from({length:2*N},(_,k)=>{
  const [s,c]=K.sincos(K.scale(k/N,pi));
  if(Math.max(s[1]-s[0],c[1]-c[0])>3e-11)throw Error('twiddle ball too wide');
  return [(c[0]+c[1])/2,(s[0]+s[1])/2];
 });
 const rev=new Int32Array(N);for(let i=1;i<N;i++)rev[i]=(rev[i>>1]>>1)|((i&1)*(N/2));
 function fft(A,ax,b){
  const real=new Float64Array(N),imag=new Float64Array(N);
  let norm=0,variation=0,rads=0;
  for(let k=0;k<nm;k++){
   const m=3*k,[l,h]=A[k],a=(l+h)/2,wi=m**b,bound=Math.max(-l,h);
   norm+=bound*wi;variation+=bound*wi*m;rads+=(Math.max(a-l,h-a)+epsilon*bound)*wi;
   // Positive material frequencies; the requested physical angle is the
   // half-step plus 2*pi*j/N. The FFT is intentionally unnormalized.
   let [c,s]=table[k],p=a*wi;
   if(b===1)[c,s]=[-s,c];if(b===2){c=-c;s=-s}
   real[rev[k]]=c*p;imag[rev[k]]=s*p;
  }
  for(let len=2;len<=N;len*=2){
   for(let j=0;j<len/2;j++){
    const [co,si]=table[2*N/len*j];
    for(let i=j;i<N;i+=len){
     const h=i+len/2,a=real[h],b=imag[h],x=co*a-si*b,y=si*a+co*b;
     const u=real[i],v=imag[i];real[i]=u+x;imag[i]=v+y;real[h]=u-x;imag[h]=v-y;
    }
   }
  }
  // One initial phase and <=16 butterfly levels. Each computed unit
  // twiddle differs in complex norm by <5e-11; each product/add costs
  // <2e-14 times its path l1 norm. Their telescoping bound is <2e-9.
  const delta=(2e-9*norm+rads+(domain.centerOnly?0:U[1]/(2*nu)*variation))*(1+4e-12)+1e-278;
  const vals=ax===1?imag:real;
  return Array.from({length:nu},(_,j)=>mark(vals[j]-delta,vals[j]+delta));
 }
 function expneg(x){
  function endpoint(t){
   if(t<0||t>1.3)throw Error('exp small argument');
   let s=ONE,w=ONE;for(let j=1;j<=22;j++){w=ratio(times(w,pt(-t)),pt(j));s=plus(s,w)}
   return mark(s[0]-2e-20,s[1]+2e-20);
  }
  return [endpoint(Math.max(0,x[1]))[0],endpoint(Math.max(0,x[0]))[1]];
 }
 const Gamma=angular(nu,1,!!domain.centerOnly),b=dec(.45),center=sub(pt(1),R0);
 const g=Gamma.map(([p,q,d])=>[[add(center,div(p[0],b)),div(p[1],b),sub(pt(cut),H0)],
                                  [div(q[0],b),add(center,div(q[1],b)),ZERO],
                                  [sub(div(d[0],b),center),div(d[1],b),ZERO]]);
 const keys=[[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]];
 return function physical(i,nt,nu0){
  if(nu!==nu0)throw Error('inconsistent angular grid');
  const t=ratio(domain.centerOnly?pt(i+.5):[i,i+1],pt(nt));if(t[0]>=frac[1])return null;
  const x=ratio(t,frac);x[0]=Math.max(0,x[0]);x[1]=Math.min(1,x[1]);
  let base=basisValues(x,W);
  // If the box crosses the support window, every continued trace is zero
  // on its outer subpart, and every relevant boundary derivative vanishes.
  const crossing=t[1]>=frac[0];
  const ebase=expneg(times(times(rate,pt(3)),times(t,L)));
  const modes=Array.from({length:3},()=>Array.from({length:3},()=>new Array(nm)));
  for(let k=0;k<nm;k++){
   const d=eig[k],d2=times(d,d);
   const e=3*k<=domain.threshold?ONE:power(ebase,k-domain.threshold/3);
   if(!Number.isInteger(domain.threshold/3))throw Error('registered threshold divisible by three');
   for(let ax=0;ax<3;ax++){
    const P=C[0][ax][k],V=C[1][ax][k],A=C[2][ax][k],D=[P,plus(V,times(d,P)),sum([A,times(times(pt(2),d),V),times(d2,P)])];
    const h=base.map(v=>sum(v.map((w,j)=>times(w,D[j]))));
    const z=[h[0],minus(h[1],times(d,h[0])),sum([h[2],minusSign(times(times(pt(2),d),h[1])),times(d2,h[0])])];
    for(let a=0;a<3;a++){
     let v=times(e,z[a]);
     modes[a][ax][k]=crossing?[Math.min(v[0],0),Math.max(v[1],0)]:v;
    }
   }
  }
  let D={};
  for(let a=0;a<3;a++)for(let b=0;b<=2-a;b++)D[a+','+b]=modes[a].map((v,ax)=>fft(v,ax,b));
  return keys.map(([a,b])=>{
   const prim=D[a+','+b],p0=D[a+',0'],p1=D[a+',1'];
   let w=base[a][0];if(crossing)w=[Math.min(w[0],0),Math.max(w[1],0)];
   return Array.from({length:3},(_,ax)=>Array.from({length:nu},(_,j)=>{
    let z=prim[ax][j];
    if(b===1&&ax===0)z=minus(z,p0[1][j]);
    if(b===1&&ax===1)z=plus(z,p0[0][j]);
    if(b===2&&ax<2)z=minus(plus(z,times(pt(ax===0?-2:2),p1[1-ax][j])),p0[ax][j]);
    return plus(z,times(w,g[j][b][ax]));
   }));
  });
 };
}

if(typeof module!=="undefined"&&require.main===module){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),
 K=require("./3f95_short_toroidal_arch_bounds.cjs");
 const file=process.argv[2],kind=process.argv[3]||"pairs",nt=Number(process.argv[4]||640),nu=Number(process.argv[5]||512);
 if(!file||!Number.isSafeInteger(nt)||nt<1||!Number.isSafeInteger(nu)||nu<512||nu>32768)throw Error("manifest kind nt nu");
 const hash=b=>crypto.createHash("sha256").update(b).digest("hex"),bytes=fs.readFileSync(file),rec=JSON.parse(bytes);
 const donor="5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90";
 if(hash(bytes)!=="7953a3b79fa2f372e34bb7fca033b4b7aaebe7fb72b235f1c3cd17861673531e"||
   rec.payload_sha256!==donor||rec.case!=="gentle07"||rec.exact_ramp_fpp!=="49/100"||
   JSON.stringify(rec.shape)!=="[385,3,3,961]")throw Error("expected the original complete R358 fixed field");
 const payload=fs.readFileSync(path.join(path.dirname(file),rec.payload_file));
 if(hash(payload)!==donor||payload.length!==385*9*961*8)throw Error("native harmonic bytes");
 const cut=.7292,j=rec.s.findIndex((v,k)=>v<=cut&&rec.s[k+1]>cut);
 if(j<0)throw Error("source cut outside donor");
 const source=[rec.s[j],rec.s[j+1]];
 for(const i of [j,j+1]){
   const off=i*9*961*8;source.push(Array.from({length:9*961},(_,k)=>payload.readDoubleLE(off+8*k)));
 }
 const d={length:1.4679531693636219,fraction:.44,rate:.6,threshold:12,nu};
 const result=K.prove(nt,nu,kind,prefixProvider(K,source,cut,d,kind));
 const out={schema:"genuine-uncorrected-spline-zero-toroidal-arch-full-cell-v1",donor,manifest_sha:hash(bytes),
  source_sha:hash(fs.readFileSync(__filename)),arch_sha:hash(fs.readFileSync(require.resolve("./3f95_short_toroidal_arch_bounds.cjs"))),
  cut,span:j,knots:source.slice(0,2),physical:d,curvature_threshold:8.65,reach:.115,
  metric:"own zero-spline 181-angle E,G reference with the exact incoming and cylindrical C2 germs",...result};
 const text=JSON.stringify(out);
 if(process.argv[6])fs.writeFileSync(process.argv[6],text+"\n",{flag:"wx"});
 console.log(text);if(!out.pass)process.exitCode=1;
}
if(typeof module!=="undefined")module.exports={prefixProvider};
