'use strict';

// The material metric in coordinates (s + L(w), w) is r0(w)^2 d(s+L)^2 + K(w) dw^2.
// A short path may use the full complete screw immersion. For longer paths we check both
// oriented balls on the actual tapered strip, allowing all independent endpoint coordinates.
// The normal-curvature bound at radius 3/4 was established by the companion focal checker.
function outwardGeometry(){
  const err=32*Number.EPSILON,down=x=>x-err*(1+Math.abs(x)),up=x=>x+err*(1+Math.abs(x)),out=(l,h)=>[down(l),up(h)],I=(l,h=l)=>[l,h],Q=(a,b)=>out(a/b,a/b),add=(a,b)=>out(a[0]+b[0],a[1]+b[1]),sub=(a,b)=>out(a[0]-b[1],a[1]-b[0]),neg=a=>[-a[1],-a[0]],mul=(a,b)=>{
    const p=a[0]*b[0],q=a[0]*b[1],r=a[1]*b[0],s=a[1]*b[1];
    return out(Math.min(p,q,r,s),Math.max(p,q,r,s));
  },div=(a,b)=>{
    if(b[0]*b[1]<=0)throw Error('division by zero');
    return mul(a,out(1/b[1],1/b[0]));
  },sq=a=>[a[0]*a[1]<=0?0:down(Math.min(a[0]*a[0],a[1]*a[1])),up(Math.max(a[0]*a[0],a[1]*a[1]))],scale=(a,k)=>k>=0?out(a[0]*k,a[1]*k):out(a[1]*k,a[0]*k),root=a=>{
    if(a[1]<0)throw Error('negative radicand');
    const l=Math.max(0,a[0]),h=Math.max(l,a[1]),v=Math.max(0,down(Math.sqrt(l))),w=up(Math.sqrt(h));
    if(v>0&&v*v*(1+4*Number.EPSILON)>l||w*w*(1-4*Number.EPSILON)<h)throw Error('square root under-expansion');
    return[v,w];
  };
  return{I,Q,one:I(1),zero:I(0),pi:[3.1415926535897927,3.1415926535897936],add,sub,neg,mul,div,sq,scale,root
};
}
function encloseReturn(g,N,H,i0,i1,settings={}){
  const {I,one,zero,Q,pi,neg,add,sub,mul,div,root,sq,scale}=g,pi2=div(pi,I(2)),dt=div(scale(pi,4),I(N));
  function trig(x,cosine){
    const k=Math.round((x[0]+x[1])/Math.PI),u=sub(x,scale(pi2,k));
    const j=(k%4+4)%4,sign=cosine?(j===1||j===2?-1:1):(j===2||j===3?-1:1),co=cosine?(j%2===0):(j%2!==0);
    const m=I((u[0]+u[1])/2),dr=Math.max(sub(m,I(u[0]))[1],sub(I(u[1]),m)[1]),z=sq(m);
    let y=co?one:m,a=y;
    for(let i=1;i<=8;i++){
      const l=2*i+(co?0:1);
      a=div(mul(a,z),I((l-1)*l));
      y=(i%2?sub:add)(y,a);
    }
    const l=18+(co?0:1),dn=div(mul(a,z),I(l*(l-1))),err=add(I(dr),I(Math.max(-dn[0],dn[1])));
    const v=[Math.max(-1,sub(y,err)[0]),Math.min(1,add(y,err)[1])];
    return sign>0?v:neg(v);
  }
  const B=Q(8,5),P=Q(7,20),r0=Q(12,5),half=N/2,span=scale(P,2),grid=[];
  const hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])],abs=a=>Math.max(-a[0],a[1]),loabs=a=>Math.max(0,a[0],-a[1]);
  function rootAt(j){
    if(j===0)return {x:zero,om:one};
    const d=2n**40n,J=BigInt(j),H0=BigInt(H);
    function s(x){
      const B=d*d+x*x,Bd=2n*x*d,P=12n*B-10n*x*d,Pd=12n*Bd-10n*d*d,z=d*d-x*x,zd=-2n*x*d,M=25n*z*z+64n*x*x*B,Md=50n*z*zd+64n*(2n*x*d*B+x*x*Bd),D=16n*P*P*H0*H0-625n*J*J*B*B,Dd=32n*P*Pd*H0*H0-1250n*J*J*B*Bd;
      return (2n*Pd*z+2n*zd*P)*D*M-P*z*(Dd*M+D*Md);
    }
    let a=0n,b=d*2n/5n+1n;
    while(b-a>1n){
      const x=(a+b)/2n;
      if(s(x)>0n)a=x;
      else b=x;
    }
    const x=[Q(Number(a),Number(d))[0],Q(Number(b),Number(d))[1]],den=add(one,sq(x)),co=div(sub(one,sq(x)),den),rr=sub(r0,div(scale(x,2),den)),K=add(sq(co),div(mul(sq(B),sq(x)),den)),pitch=Q(5*j,4*H),om=root(div(mul(sq(rr),sq(co)),mul(sub(sq(rr),sq(pitch)),K)));
    return{x,om
  };
}
const smooth=(function buildMeridianPolynomial(g,h,om,peak){
  const{I,one,zero,add,sub,mul,div,sq,scale,root,neg}=g;
  const polyAdd=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>add(a[i]||zero,b[i]||zero)),polySub=(a,b)=>polyAdd(a,b.map(neg)),cp=(v,a)=>a.map(z=>mul(v,z)),convolve=(a,b)=>{
    let bq=Array.from({length:a.length+b.length-1},()=>zero);
    for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)bq[i+j]=add(bq[i+j],mul(a[i],b[j]));
    return bq;
  };
  const B=[one,zero,one],A=[one,zero,I(-1)],P=[I(12),I(-10),I(12)],X2=convolve(A,A),P2=convolve(P,P),D=polySub(P2,cp(scale(sq(h),25),convolve(B,B))),M=polyAdd(cp(I(25),X2),cp(I(64),[zero,zero,...B])),W=polySub(cp(sq(om),convolve(D,M)),cp(I(25),convolve(P2,X2)));
  function divideByRoot(poly){
    let out=Array(poly.length-1);
    out[out.length-1]=poly.at(-1);
    for(let j=out.length-2;j>=0;j--)out[j]=add(poly[j+1],mul(peak,out[j+1]));
    return out;
  }
  const Q=divideByRoot(divideByRoot(W));
  return {Q,evaluate(w){
    const{sh:s,ch:c,s:sw,c:cw}=w,t=neg(s),n=Q.length-1,S=[one],C=[one];
    for(let i=1;i<=n;i++){
      S.push(mul(t,S.at(-1)));
      C.push(mul(c,C.at(-1)));
    }
    let F=zero,Fa=zero,Fb=zero;
    for(let i=0;i<=n;i++){
      F=add(F,mul(Q[i],mul(S[i],C[n-i])));
      if(i>0)Fa=add(Fa,scale(mul(Q[i],mul(S[i-1],C[n-i])),i));
      if(i<n)Fb=add(Fb,scale(mul(Q[i],mul(S[i],C[n-i-1])),n-i));
    }
    const P=add(I(12),scale(sw,5)),Dp=sub(sq(P),scale(sq(h),25)),dP=scale(cw,5),factor=div(P,mul(scale(om,5),Dp)),groot=root(F),fd=mul(factor,sub(div(dP,P),div(scale(mul(P,dP),2),Dp))),dF=scale(add(mul(Fa,neg(c)),mul(Fb,neg(s))),.5),B=add(s,mul(peak,c)),dB=scale(sub(c,mul(peak,s)),.5),v=mul(mul(factor,B),groot),vd=add(add(mul(mul(fd,B),groot),mul(mul(factor,dB),groot)),mul(mul(factor,B),div(dF,scale(groot,2))));
    return{v,vd,F
  };
}
}
}),tw=Q(2,5),pow7=x=>mul(x,mul(sq(x),sq(sq(x)))),R=Q(143,200),small=Q(2356,1000),zeroToOne=I(0,1),hullAll=list=>[Math.min(...list.map(x=>x[0])),Math.max(...list.map(x=>x[1]))];
const wi=[];
const params={preservedSites:[6,9,10,11,26]};
function clamp01(x){
  return [Math.max(0,Math.min(1,x[0])),Math.max(0,Math.min(1,x[1]))];
}
function blend(t){
  const k=t[0]<=0?zero:I(t[0]),hi=t[1]>=1?one:I(t[1]);
  const value=x=>mul(mul(x,sq(x)),add(I(10),mul(x,sub(scale(x,6),I(15)))));
  return [value(k)[0],value(hi)[1]];
}
for(let j=0;j<N;j++){
  const low=Q(j*72,N),high=Q((j+1)*72,N),x=hull(low,high);
  let prod=one;
  for(let k of params.preservedSites){
    let d=1e5;
    for(let n=-1;n<=2;n++){
      let d0=sub(x,I(k+36*n));
      d=Math.min(d,loabs(d0));
    }
    const v=clamp01(div(sub(I(d),Q(7,25)),I(3)));
    prod=mul(prod,blend(v));
  }
  wi[j]=sub(one,mul(Q(4,5),prod))[1];
}
// Intervals for one entire transverse material period. The taper bound is pointwise on each interval.
const geom=[],twosh=Q(7,10),absI=v=>I(0,abs(v));
for(let j=0;j<N;j++){
  const a=scale(dt,j),b=scale(dt,j+1),w=hull(a,b),c=trig(w,true),s=trig(w,false),sh=trig(div(w,I(2)),false),ch=trig(div(w,I(2)),true),rr=add(r0,s),E=sq(rr),K=add(sq(c),mul(sq(B),sq(sh))),L=add(mul(twosh,sh),mul(tw,pow7(sh))),dL=mul(add(P,mul(Q(7,5),mul(sq(sh),sq(sq(sh))))),ch);
  const wm=mul(dt,add(I(j),Q(1,2))),sm=trig(wm,false),cm=trig(wm,true),hm=trig(div(wm,I(2)),false),km=trig(div(wm,I(2)),true),rm=add(r0,sm),Em=sq(rm),Km=add(sq(cm),mul(sq(B),sq(hm)));
  geom.push({s,c,sh,ch,rr,E,K,L,dL,mid:{s:sm,c:cm,sh:hm,ch:km,rr:rm,E:Em,K:Km}});
}
const twopi=scale(pi,2),fourpi=scale(pi,4);
let ne=0,fa=0,fail=0,split=0,minPower=1e20,minOrd=1e20,examples=[],missing=new Set(),maxDepth=0;
const rows=[];for(let jh=i0;jh<i1;jh++){
  const ra=rootAt(jh),rb=rootAt(jh+1),h=hull(Q(5*jh,4*H),Q(5*(jh+1),4*H)),om=hull(ra.om,rb.om),x=hull(ra.x,rb.x),P0=smooth(g,h,om,x),mem=[],cz=[[zero,zero]],cu=[[zero,zero]];
  for(let j=0;j<N;j++){
    const w=geom[j],values=P0.evaluate(w),v0=values.v,gap=sub(w.E,sq(h)),r=div(root(gap),om),dr=div(mul(w.rr,w.c),mul(om,root(gap))),zz=div(mul(w.E,sub(w.K,sq(dr))),gap),vabs=root([Math.max(0,zz[0]),Math.max(0,zz[1])]),vf=v0[0]>=0?vabs:(v0[1]<=0?neg(vabs):[-vabs[1],vabs[1]]),v=[Math.max(v0[0],vf[0]),Math.min(v0[1],vf[1])],u=div(v,w.E),D=root(mul(w.E,w.K)),wro=mul(om,r),nr=neg(div(mul(wro,v),D)),na=neg(div(mul(h,dr),D)),nz=div(mul(wro,dr),D);
    mem.push({r,u,v,L:w.L,rr:w.rr,K:w.K,nr,na,nz,wi:I(0,wi[j])});
    const ms=w.mid,mg=sub(ms.E,sq(h)),mdr=div(mul(ms.rr,ms.c),mul(om,root(mg))),mv0=P0.evaluate(ms).v,mz2=div(mul(ms.E,sub(ms.K,sq(mdr))),mg),mab=root([Math.max(0,mz2[0]),Math.max(0,mz2[1])]),mv1=mv0[0]>=0?mab:mv0[1]<=0?neg(mab):[-mab[1],mab[1]],mv=[Math.max(mv0[0],mv1[0]),Math.min(mv0[1],mv1[1])],mu=div(mv,ms.E),ud=sub(div(values.vd,w.E),div(scale(mul(v,w.c),2),mul(w.rr,w.E)));
    for(let [arr,vv,vm,vprime] of [[cz,v,mv,values.vd],[cu,u,mu,ud]]){
      // Integrate (v'(s)-center(v'))*(s-mid) on the cell. The constant slope integrates to zero.
      const er=div(mul(sub(I(vprime[1]),I(vprime[0])),dt),I(8))[1],avg=add(vm,[-er,er]),iv=[Math.max(vv[0],avg[0]),Math.min(vv[1],avg[1])];
      if(iv[1]<iv[0])throw Error('inconsistent quadrature');
      const ds=mul(dt,iv),o=arr[j];
      arr.push([add(o[0],I(ds[0])),add(o[1],I(ds[1]))]);
    }
  }
  function straightSum(arr,i,j){
    if(i>j)return neg(straightSum(arr,j,i));
    return [sub(arr[j][0],arr[i][0])[0],sub(arr[j][1],arr[i][1])[1]];
  }
  function cum(arr,i,j){
    if(j-i>N/2)return neg(add(straightSum(arr,j,N),straightSum(arr,0,i)));
    if(i-j>N/2)return add(straightSum(arr,i,N),straightSum(arr,0,j));
    return straightSum(arr,i,j);
  }
  const dot=(a,b)=>a.reduce((z,x,i)=>add(z,mul(x,b[i])),zero);
  const cross=(a,b)=>a.map((_,i)=>sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3])));
  const norm=a=>root(a.reduce((z,x)=>add(z,sq(x)),zero)),unit=a=>{const l=norm(a);return a.map(x=>div(x,l));};
  const A=unit([I(45),I(-968),I(248)]), O=[Q(-175,1000),Q(-288,1000),Q(-90,1000)],ar=Q(7,4);
  const gap0=sub(sq(r0),sq(h)),gg=root(gap0),rp=div(gg,om),m=div(I(5),root(I(89))),rv=div(mul(r0,m),mul(om,gg)),zv=root(div(sub(one,sq(rv)),div(gap0,sq(r0)))),ph=neg(div(mul(h,zv),sq(r0)));
  const T=[zero,neg(div(gg,r0)),neg(div(h,r0))],Bv=[rv,mul(gg,ph),add(zv,mul(h,ph))],N0=cross(T,Bv);
  const frame=[T,Bv,N0],p=3*N/4,row={jh,good:0,miss:0,min:1e6,upperInitial:0,lowerMidFar:0,first:[]};
  if (!(mem[p].v[1]<0 && mem[p].r[0]<=rp[1] && mem[p].r[1]>=rp[0])) throw Error('wrong parabolic sheet');
  for(let j=0;j<N;j++){
    const w=mem[j],dz=add(cum(cz,p,j),mul(mul(dt,I(0,1)),w.v)),db=add(cum(cu,p,j),mul(mul(dt,I(0,1)),w.u)),U=sub(add(w.L,Q(11,10)),mul(h,db));
    const smax=mul(P,w.wi)[1];
    function sample(s){
      const au=add(add(U,Q(7,100)),I(s)),phi=mul(om,au),cc=trig(phi,true),ss=trig(phi,false),V=[sub(mul(w.r,cc),rp),mul(w.r,ss),add(dz,mul(h,au))];
      const y=frame.map((e,i)=>sub(dot(e,V),O[i])),nx=norm(cross(y,A)),ax=dot(y,A);
      return {near:root(add(sq(ax),sq(sub(nx,ar)))),far:root(add(sq(ax),sq(add(nx,ar))))};
    }
    function price(a,b,k){
      const mid=(a+b)/2,q=sample(mid),err=mul(w.rr,sub(I(b),I(a)))[1]/2,near=sub(q.near,I(err))[0],far=add(q.far,I(err))[1];
      if(near>(settings.separation||1.4)&&(jh!==0||far<6.99)){
        row.good++;row.min=Math.min(row.min,near);if(!jh)row.upperInitial=Math.max(row.upperInitial,far);return;
      }
      if(k<(settings.depth||6)){price(a,mid,k+1);price(mid,b,k+1);return;}
      row.miss++;if(row.first.length<4)row.first.push([j,a,b,near,far]);
    }
    price(-smax,0,1);price(0,smax,1);
    if(jh+1===H)row.lowerMidFar=Math.max(row.lowerMidFar,sample(0).far[0]);
  }
  rows.push(row);
}
return {N,H,i0,i1,miss:rows.reduce((n,r)=>n+r.miss,0),good:rows.reduce((n,r)=>n+r.good,0),min:Math.min(...rows.map(r=>r.min)),initialMax:Math.max(...rows.map(r=>r.upperInitial)),terminalMin:Math.max(...rows.map(r=>r.lowerMidFar)),missing:rows.filter(r=>r.miss).map(r=>r.jh),first:rows.filter(r=>r.miss).slice(0,2)};
}

function proof() {
  const g=outwardGeometry(), levels=[[],[],[]];
  for(let i=0;i<128;i+=4) levels[0].push(encloseReturn(g,512,128,i,i+4));
  for(const i of levels[0].flatMap(row=>row.missing)) levels[1].push(encloseReturn(g,1024,256,2*i,2*i+2));
  for(const i of levels[1].flatMap(row=>row.missing)) levels[2].push(encloseReturn(g,2048,1024,4*i,4*i+4));
  if(levels[2].some(row=>row.miss)) throw Error('incomplete pitch cover');
  return {levels:levels.map(b=>({parents:b.length,good:b.reduce((s,q)=>s+q.good,0),
    unresolved_pitches:b.flatMap(q=>q.missing),min:Math.min(...b.map(q=>q.min)),
    initialMax:Math.max(...b.map(q=>q.initialMax)),terminalMin:Math.max(...b.map(q=>q.terminalMin))}))};
}
if(require.main===module)console.log(JSON.stringify(proof(),null,2));
module.exports={proof,encloseReturn,outwardGeometry};