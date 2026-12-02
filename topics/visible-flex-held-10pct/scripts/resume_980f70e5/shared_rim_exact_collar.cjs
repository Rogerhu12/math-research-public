/* Rigorous original R232 Fourier arithmetic/decreasing strip through its radial debit, followed by a fresh geometry check on the bound canonical raw. */
'use strict';
/* Verify the complete original Fourier input of the changed spatial rim, then the decreasing-strip
   Codazzi majorant on every original radial cell through 7/25. No fitted space or angular tail is dropped. */
const fs=require('node:fs');
const crypto=require('node:crypto');
const path=require('node:path');
const DEN=1n<<160n;
const abs=v=>v<0n?-v:v,lo=(n,d)=>n>=0n?n/d:-((-n+d-1n)/d),hi=(n,d)=>-lo(-n,d);
function must(v,msg){
  if(!v)throw Error(msg)
}
function hex(s){
  const m=/^(-?)0x([0-9a-f]+)\.([0-9a-f]+)p([+-]?\d+)$/.exec(s);
  must(m,s);
  let n=BigInt('0x'+m[2]+m[3])*(m[1]?-1n:1n),e=4*m[3].length-Number(m[4]);
  if(e<0){
    n<<=BigInt(-e);
    e=0
  }
  return [n,e]
}
function poly(d=0){
  return {
    d,c:new Map()
  }
}
function place(z,k,a,b){
  if(a===0n&&b===0n)return;
  const old=z.c.get(k)||[0n,0n],x=old[0]+a,y=old[1]+b;
  if(x||y)z.c.set(k,[x,y]);
  else z.c.delete(k)
}
function mono(n,d=0){
  const z=poly(d);
  place(z,0,n,0n);
  return z
}
function exact(v,d){
  return [lo(v*DEN,1n<<BigInt(d)),hi(v*DEN,1n<<BigInt(d))]
}
// The raw Fourier words are dyadic. Laurent products remain exact before their interval evaluation.
function trig(freq,str,sin){
  const h=str.map(hex),d=1+Math.max(...h.map(p=>p[1])),z=poly(d);
  for(let i=0;i<h.length;i++){
    const k=freq[i],v=h[i][0]<<BigInt(d-1-h[i][1]);
    if(k===0){
      place(z,k,2n*v,0n)
    }else if(sin){
      place(z,k,0n,-v);
      place(z,-k,0n,v)
    }else{
      place(z,k,v,0n);
      place(z,-k,v,0n)
    }
  }
  return z
}
function add(a,b,sgn=1n){
  const z=poly(Math.max(a.d,b.d));
  for(const [k,[r,i]] of a.c)place(z,k,r<<BigInt(z.d-a.d),i<<BigInt(z.d-a.d));
  for(const [k,[r,i]] of b.c)place(z,k,sgn*r<<BigInt(z.d-b.d),sgn*i<<BigInt(z.d-b.d));
  return z
}
function mult(a,b){
  const z=poly(a.d+b.d);
  for(const [k,[r,i]] of a.c)for(const [j,[s,t]] of b.c)place(z,k+j,r*s-i*t,r*t+i*s);
  return z
}
function deriv(a){
  const z=poly(a.d);
  for(const [k,[r,i]] of a.c)place(z,k,-BigInt(k)*i,BigInt(k)*r);
  return z
}
function dot(a,b){
  return a.map((x,j)=>mult(x,b[j])).reduce((z,y)=>add(z,y),poly())
}
function cross(a,b){
  return [0,1,2].map(i=>add(mult(a[(i+1)%3],b[(i+2)%3]),mult(a[(i+2)%3],b[(i+1)%3]),-1n))
}
const addi=(a,b)=>[a[0]+b[0],a[1]+b[1]],subi=(a,b)=>[a[0]-b[1],a[1]-b[0]];
function muli(a,b){
  const v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];
  let l=v[0],h=v[0];
  for(const x of v){
    if(x<l)l=x;
    if(x>h)h=x
  }
  return [lo(l,DEN),hi(h,DEN)]
}
function divi(a,b){
  must(b[0]>0n,'positive denominator');
  return muli(a,[lo(DEN*DEN,b[1]),hi(DEN*DEN,b[0])])
}
const zero=[0n,0n],one=[DEN,DEN],two=[2n*DEN,2n*DEN];
function isqrt(n){
  must(n>=0n,'negative sqrt');
  if(n<2n)return n;
  let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));
  for(;;){
    let y=(x+n/x)/2n;
    if(y>=x)return x;
    x=y
  }
}
function sqrt(a){
  return [isqrt(a[0]*DEN),isqrt(a[1]*DEN)+1n]
}
function upperWeights(num,den,n){
  const out=[DEN];
  for(let k=1;k<=n;k++)out.push(hi(out[k-1]*BigInt(den),BigInt(den-num)));
  return out
}
function norm(a,w,diff=false,der=false){
  let z=0n;
  for(const [k,[r,i]] of a.c)z+=(abs(r)+abs(i))*(der?BigInt(Math.abs(k)):1n)*(w[Math.abs(k)]-(diff?DEN:0n));
  return hi(z,1n<<BigInt(a.d))
}
// Half angles and outward square roots give interval enclosures of the exact roots of unity.
function grid(N){
  let c=zero;
  for(let v=4;v<N;v*=2)c=sqrt(divi(addi(one,c),two));
  const s=sqrt(subi(one,muli(c,c)));
  let u=one,v=zero;
  const C=[],S=[];
  for(let j=0;j<N;j++){
    C.push(u);
    S.push(v);
    [u,v]=[subi(muli(u,c),muli(v,s)),addi(muli(v,c),muli(u,s))]
  }
  must(u[0]<=DEN&&u[1]>=DEN&&v[0]<=0n&&v[1]>=0n,'root grid');
  return [C,S]
}
function evalGrid(a,C,S){
  let list=[];
  for(const [k,[r,i]] of a.c)if(k>0){
    if(r)list.push([k,2n*r,C]);
    if(i)list.push([k,-2n*i,S])
  }
  const c=a.c.get(0)||[0n,0n],d=1n<<BigInt(a.d),N=C.length,out=[];
  for(let j=0;j<N;j++){
    let l=c[0]*DEN,u=l;
    for(const [k,v,tab] of list){
      const w=tab[(k*j)%N];
      if(v>0n){
        l+=v*w[0];
        u+=v*w[1]
      }else{
        l+=v*w[1];
        u+=v*w[0]
      }
    }
    out.push([lo(l,d),hi(u,d)])
  }
  return out
}
// The reciprocal of a lower positive Taylor sum is an upper bound for exp(-n/d).
function eMinus(n,d){
  const x=[lo(BigInt(n)*DEN,BigInt(d)),hi(BigInt(n)*DEN,BigInt(d))];
  let s=one,t=one;
  for(let i=1n;i<=240n;i++){
    t=divi(muli(t,x),[i*DEN,i*DEN]);
    s=addi(s,t)
  }
  return hi(DEN*DEN,s[0])
}
function logHalf(x){
  const a=divi(subi(x,one),addi(x,one)),b=muli(a,a);
  must(abs(a[0])*2n<DEN&&abs(a[1])*2n<DEN,'log disk');
  let t=a,s=a;
  for(let i=1n;i<80n;i++){
    t=muli(t,b);
    s=addi(s,divi(t,[(2n*i+1n)*DEN,(2n*i+1n)*DEN]))
  }
  return [s[0]-1n,s[1]+1n]
}
function fourierBound(v,tab,k){
  let l=0n,h=0n,N=v.length;
  for(let j=0;j<N;j++){
    const a=v[j],b=tab[(k*j)%N],p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];
    let x=p[0],y=x;
    for(const n of p){
      if(n<x)x=n;
      if(n>y)y=n
    }
    l+=x;
    h+=y
  }
  return hi(abs(l)>abs(h)?abs(l):abs(h),BigInt(N)*DEN)
}
function prove(raw){
  const R=hex(raw.R_hex),W=hex(raw.W_hex),E=add(mono(1n),mult(mono(...W),mono(...W))),EI=exact(E.c.get(0)[0],E.d);
  const G=[trig(raw.odd,raw.x_odd_cos_hex,false),trig(raw.odd,raw.y_odd_sin_hex,true),trig([0,...raw.even],[raw.z_mean_hex,...raw.z_even_cos_hex],false)],d=G.map(deriv),dd=d.map(deriv),ddd=dd.map(deriv),P=dot(d,d),hx=cross(d,dd),H=dot(hx,hx),J=dot(hx,ddd),A=add(mult(mult(mono(3n),deriv(P)),H),mult(P,deriv(H)),-1n);
  // Analytic large-strip bounds control every omitted and aliased coefficient of the nonlinear rim functions.
  const N=2048,K=640,shn=3,shd=40,sl=35,sd=1000;
  const [C,S]=grid(N),pv=evalGrid(P,C,S),hv=evalGrid(H,C,S),av=evalGrid(A,C,S),jv=evalGrid(J,C,S);
  const weights=upperWeights(shn,shd,1200),Pu=norm(P,weights);
  const dns=eMinus(shn*N,shd),rootPu=sqrt([Pu,Pu])[1],alias=hi(2n*rootPu*dns,DEN-dns);
  const Pmean=P.c.get(0)[0],fluct=norm(add(P,mono(Pmean,P.d),-1n),weights),pM=exact(Pmean,P.d),pl=pM[0]-fluct;
  must(pl>0n,'speed whole strip');
  const speed=pv.map(sqrt);
  let mean=[lo(speed.reduce((v,x)=>v+x[0],0n),BigInt(N)),hi(speed.reduce((v,x)=>v+x[1],0n),BigInt(N))];
  mean=[mean[0]-alias,mean[1]+alias];
  const mu2=muli(mean,mean),mid=(mu2[0]+mu2[1])/2n,rad=mu2[1]-mid+1n,Qc=add(mult(mult(E,mono(mid,160)),H),mult(mult(P,P),P),-1n),Hnorm=norm(H,weights),qnoise=muli(EI,muli([rad,rad],[Hnorm,Hnorm]))[1];
  const vq=evalGrid(Qc,C,S),Nhalf=BigInt(N),unit=Array(1201).fill(DEN);
  function stripLower(poly,data,err=0n){
    let mn=data.reduce((a,b)=>a<b[0]?a:b[0],data[0][0]);
    return mn-hi(22n*norm(poly,unit,false,true),7n*Nhalf)-norm(poly,weights,true)-err
  }
  const hl=stripLower(H,hv),ql=stripLower(Qc,vq,qnoise);
  must(hl>0n&&ql>0n,'large-strip H,Q: '+[Number(hl)/Number(DEN),Number(ql)/Number(DEN)]);
  const qu=norm(Qc,weights)+qnoise,Hu=Hnorm,Au=norm(A,weights),Ju=norm(J,weights);
  const p32=muli([Pu,Pu],sqrt([Pu,Pu]));
  const vu=muli(divi(muli(muli(EI,mean),p32),[hl,hl]),addi(divi([Ju,Ju],sqrt([ql,ql])),divi([Au,Au],[2n*ql,2n*ql])))[1];
  const nlo=divi(sqrt([ql,ql]),muli(sqrt(EI),p32))[0],nhi=divi(sqrt([qu,qu]),muli(sqrt(EI),muli([pl,pl],sqrt([pl,pl]))))[1];
  must(16n*nlo>DEN/4n&&16n*nhi<4n*DEN&&vu<64n*DEN,'large-strip bound');
  const fs=[],vs=[];
  for(let j=0;j<N;j++){
    const p=pv[j],h=hv[j],a=av[j],z=jv[j],p3=muli(muli(p,p),p),qu=subi(muli(muli(EI,mu2),h),p3);
    fs.push(logHalf(divi(muli([256n*DEN,256n*DEN],qu),muli(EI,p3))));
    vs.push(muli(divi(muli(muli(EI,mean),muli(p,sqrt(p))),h),subi(divi(z,sqrt(qu)),divi(a,muli(two,qu)))))
  }
  // Both signs of each nonzero even frequency count. The geometric derivative tail is summed separately.
  const ws=upperWeights(sl,sd*64,K*64).filter((_,i)=>i%64===0);
  const dec=eMinus(40,1000),g=hi(DEN*DEN,DEN-dec),tail0=hi(128n*eMinus(40*(K+1),1000)*g,DEN),tail1=hi(tail0*(BigInt(K+1)*DEN+(g-DEN)),DEN);
  const ad=hi(128n*eMinus(shn*(N-K),shd)*DEN,DEN-dns);
  function ft(v,tab){
    let a=tail0,b=tail1;
    for(let k=0;k<=K;k+=2){
      const c=hi((fourierBound(v,tab,k)+ad)*ws[k]*(k===0?1n:2n),DEN);
      a+=c;
      b+=BigInt(k)*c
    }
    return [a,b]
  }
  const [f,df]=ft(fs,C),[v,dv]=ft(vs,S),c=divi(mean,sqrt([pl,pl]))[1];
  const num=x=>Number(x)/Number(DEN);
  const speedLo=sqrt([pl,pl])[0],speedHi=sqrt([pM[1]+fluct,pM[1]+fluct])[1];
  return {
    Pcenter:[String(speedLo),String(speedHi)],bounds:{
      f:num(f),df:num(df),v:num(v),dv:num(dv),c:num(c)
    },whole_strip_lower:[pl,hl,ql].map(num),point_mu:mean.map(num),raw_shape_norm_larger:num(vu),fixedpoint:[f,df,v,dv,c].map(String),tail:[tail0,tail1].map(num)
  };
}
function dataInterval(x){
  return exact(...hex(x))
}
function rat(n,d=1){
  n=BigInt(n);
  d=BigInt(d);
  return [lo(n*DEN,d),hi(n*DEN,d)]
}
function atmost(x){
  return x[1]
}
const bound=x=>abs(x[0])>abs(x[1])?abs(x[0]):abs(x[1]);
function expHi(x){
  must(x>=0n&&x<3n*DEN,'exp range');
  let term=DEN,sum=DEN;
  for(let j=1n;j<=72n;j++){
    term=hi(term*x,DEN*j);
    sum+=term
  }
  return sum+hi(3n*term,70n)
}
function entrance(raw,summary,phys,end=281){
  const W=dataInterval(raw.W_hex),R=dataInterval(raw.R_hex),cc=muli(rat(15,8),W),W0=[[50,250],[100,280],[100,280],[18,100],[150,285],[200,285],[30,160],[65,220],[45,120],[120,200],[200,250],[30,70],[240,285]];
  must(phys.metric==='c9ab14177a91a7cd49d5ba95f401032abee0d36fb0c2a9395ab4087d480a5159'&&phys.field_sha256==='7e6ea4c0747c634abebc0227fb8318ac6d27e016e76a1d1737020963687c4c0c','original field + metric');
  const coeff=phys.coefficients_hex.map(dataInterval),win=W0.map(([a,b],i)=>[rat(a,1000),rat(b,1000),coeff[i],i===1]);
  const [f,df,v,dv,c]=summary.fixedpoint.map(BigInt),A=DEN/4n,initial=35n*DEN/1000n;
  let G=0n,lost=0n,tilt=0n,tan=0n,move=0n,Kshape=0n,qmax=0n;
  const samples=[];
  const upmul=(a,b)=>hi(a*b,DEN),updiv=(a,b)=>hi(a*DEN,b),sq=x=>muli(x,x);
  function bg(bl,bh){
    const z=[bl[0],bh[1]],u=divi(z,R),u2=sq(u),vi=subi(one,u2);
    let w=muli(cc,muli(u,addi(subi(one,muli(rat(2,3),u2)),muli(rat(1,5),sq(u2)))));
    let wp=muli(divi(cc,R),sq(vi));
    const base=w,db=wp;
    for(const [l,h,a,rel] of win){
      // Compare adjacent cells using their lower integer endpoints; every support endpoint is an explicit grid breakpoint.
      if(bh[0]<=l[0]||bl[0]>=h[0])continue;
      must(bl[0]>=l[0]&&bh[0]<=h[0],'unsplit window');
      const t=divi(subi(z,l),subi(h,l)),g=muli(t,subi(one,t)),b=muli(rat(64),muli(sq(g),g)),p=divi(muli(rat(192),muli(sq(g),subi(one,muli(two,t)))),subi(h,l));
      w=addi(w,muli(a,rel?muli(rat(-1),muli(base,b)):b));
      wp=addi(wp,muli(a,rel?muli(rat(-1),addi(muli(db,b),muli(base,p))):p))
    }
    const E=addi(one,sq(w));
    return [w,divi(muli(muli(z,w),wp),E),E]
  }
  // One original time cell at a time: simultaneous closed supersolution and strip-loss debit.
  let hiR=R;
  for(let k=29499;k>=end*100;k--){
    const loR=rat(k,100000);
    const [w,q,E]=bg(loR,hiR);
    const Q=bound(q),dt=updiv(hiR[1]-loR[0],loR[0]);
    if(Q>qmax)qmax=Q;
    const Y=G+hi(DEN,1000n),F=f+updiv(Y,A),V=v+Y,K=256n*upmul(Q,expHi(2n*F)),ell=upmul(V,V)+K;
    const gain=upmul(c,upmul(upmul(A,V)+K,df)+upmul(A+V,dv))+upmul(A,ell)+upmul(DEN+Q,V)+upmul(V,ell);
    const inc=upmul(dt,gain);
    must(inc<hi(DEN,1000n),'self-map step');
    G+=inc;
    const max=(x,y)=>x>y?x:y,speed=upmul(c,V+max(A,updiv(K,A)))+hi(DEN,1000n);
    lost+=upmul(dt,speed);
    const n=hi(expHi(F),16n),m=upmul(n,V);
    tilt+=upmul(dt,m+upmul(n,ell));
    tan+=upmul(dt,m);
    move+=upmul(hiR[1]-loR[0],sqrt(E)[1]);
    Kshape=max(Kshape,updiv(upmul(n,max(ell+V,DEN+V)),loR[0]));
    hiR=loR;
    if(k%100===0||k===end*100){
      samples.push([k/1e5,Number(initial-lost)/Number(DEN),Number(G)/Number(DEN)])
    }
  }
  must(initial>lost,'positive remaining analytic width'); const num=x=>Number(x)/Number(DEN); return {end:end/1000,strip:num(initial-lost),G:num(G),qmax:num(qmax),shape:num(Kshape),tilt:num(tilt),integer_words:[initial-lost,G,Kshape,tilt,tan,move].map(String)};}

function geometry(raw,collar){
 const R=dataInterval(raw.R_hex),W=dataInterval(raw.W_hex),Z0=dataInterval(raw.z_mean_hex);
 const units=Array(177).fill(DEN);
 const x=add(trig(raw.odd,raw.x_odd_cos_hex,false),trig([1],[raw.R_hex],false),-1n),y=add(trig(raw.odd,raw.y_odd_sin_hex,true),trig([1],[raw.R_hex],true),-1n),z=trig(raw.even,raw.z_even_cos_hex,false);
 const p0=[x,y,z],bounds=[];for(let i=0;i<3;i++){bounds.push(p0.map(q=>norm(q,units)));for(let k=0;k<3;k++)p0[k]=deriv(p0[k]);}
 const [e0,e1,e2]=bounds.map(row=>row[0]+row[1]),[z0,z1,z2]=bounds.map(row=>row[2]);
 const U=(a,b)=>muli([a,a],[b,b])[1],V=(a,b)=>divi([a,a],[b,b])[1];
 const hypo=(a,b)=>sqrt([0n,U(a,a)+U(b,b)])[1],sigma=R[0]-e1,ss=hypo(R[1]+e1,z1);
 const hxy=U(R[1]+e1,z2)+U(R[1]+e2,z1),hd=R[0]*R[0]/DEN-U(R[1],e1+e2)-U(e1,e2),hm=U(ss,hypo(R[1]+e2,z2));
 must(hd>0n&&sigma>0n,'initial determinants');
 const bh=V(hxy,hd),bz=sqrt([DEN-U(bh,bh),DEN])[0],amin=divi(muli(muli([sigma,sigma],[sigma,sigma]),[sigma,sigma]),[U(ss,hm),U(ss,hm)])[0];
 const E=DEN+U(W[1],W[1]),a2=muli([amin,amin],[amin,amin])[0],bm=sqrt([0n,E-a2])[1],num=muli([amin,amin],[bz,bz])[0]-U(bm,bh),nz0=divi([num,num],sqrt([E,E]))[0],w=collar.integer_words.map(BigInt);
 const nz=nz0-w[3],tx=V(e1+(R[1]-sigma>ss-R[0]?R[1]-sigma:ss-R[0]),sigma)+w[4],gain=V(R[1],sigma);
 const px=U(gain,e0)+U(R[1],V((R[1]-sigma>ss-R[0]?R[1]-sigma:ss-R[0]),sigma))+w[5],det=R[0]-U(R[1],tx)-U(px,DEN+tx);
 const zlo=Z0[0]-U(gain,z0)-w[5],zhi=Z0[1]+U(gain,z0)+w[5],radius=hypo(zhi,R[1]+px),nh=sqrt([0n,DEN-muli([nz,nz],[nz,nz])[0]])[1],support=muli([zlo,zlo],[nz,nz])[0]-U(R[1]+px,nh);
 must(nz>rat(9,10)[1]&&det>rat(27,100)[1]&&support>rat(95,100)[1]&&radius<rat(13,10)[0],'fresh global geometry');
 return {normal_lower:nz.toString(),polar_determinant_lower:det.toString(),support_lower:support.toString(),radius_upper:radius.toString(),denominator:DEN.toString()};
}

function run(raw,phys){const initial=prove(raw),collar=entrance(raw,initial,phys,280),shape=geometry(raw,collar);must(BigInt(collar.integer_words[0])>rat(4,1000)[1]&&BigInt(collar.integer_words[2])<rat(481,1000)[0],'uniform real layer');return {initial,collar,shape};}
if(require.main===module){const [r,g,p,o]=process.argv.slice(2);const digest=s=>crypto.createHash('sha256').update(s).digest('hex'),read=f=>JSON.parse(fs.readFileSync(f)),sha=f=>digest(fs.readFileSync(f));const c=read(p);must(sha(r)==='9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7'&&sha(r)===c.base_raw&&sha(g)==='acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5','original inputs');const sf=path.resolve(path.dirname(p),c.shared_definition.file);must(sha(sf)===c.shared_definition.sha256,'signed common curve');const {install,canonical}=require('./joint_cap_extended_dirichlet.cjs');const actual=install(read(r),c,read(sf)),id=digest(JSON.stringify(canonical(actual))+'\n');must(id===c.complete_cartesian_words_sha256&&['cbb27defcd54a25056252978b81015b9758900f5c19bebb5827fb07aa57a7551','31083c31ce5d0f63bd4a3fa375b7216db0debd19623b8eee5124c83ddc8e6db5','988d24cabff99e833bb21c13587717870cfa550e5e0aa07bce9caf83c18ba278'].includes(id),'unpaid curve');const data=run(actual,read(g));Object.assign(data,{canonical_curve:id,source:sha(__filename),controls:sha(p),signed:sha(sf),fixed_metric:read(g).metric});fs.writeFileSync(o,JSON.stringify(data)+'\n');}
module.exports={run};
