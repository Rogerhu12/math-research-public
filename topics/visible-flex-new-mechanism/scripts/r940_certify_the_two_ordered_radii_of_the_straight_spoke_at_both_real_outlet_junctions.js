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
function allOrdinarySpokeFeet(g,N,H,i0,i1,settings={}){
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
  const frame=[T,Bv,N0],p=3*N/4,row={jh,good:0,miss:0,local:0,early:0,first:[],largest:0};
  const plus=(a,b)=>a.map((q,i)=>add(q,b[i])),minus=(a,b)=>a.map((q,i)=>sub(q,b[i])),times=(a,f)=>a.map(x=>mul(x,f)),norm2=a=>a.reduce((v,q)=>add(v,sq(q)),zero);
  const unitm=unit([A[0],A[1],zero]),uu=[neg(unitm[1]),unitm[0],zero],dline=div(dot(A,O),norm([A[0],A[1]])),qp=plus(times(unitm,dline),times(uu,add(dot(O,uu),root(sub(sub(sq(ar),sq(O[2])),sq(sub(dline,dot(unitm,O)))))))),el=norm(qp),D=unit(qp),ee=times(minus(qp,O),div(one,ar)),tc=cross(A,ee),nRaw=unit(cross(D,tc)),nf=nRaw[2][0]>0?nRaw:nRaw.map(neg),nzero=[zero,zero,one],target=Q(7,10);
  if(nf[2][0]<=0)throw Error('normal sign');
  function smooth01(t){
    if(t[1]<=0)return zero;
    if(t[0]>=1)return one;
    if(t[0]<.1&&t[1]>.1||t[0]<.9&&t[1]>.9||t[0]<0||t[1]>1){const v=a=>{if(a<=0)return zero;if(a>=1)return one;if(a<.1){const x=scale(I(a),10);return div(mul(mul(x,sq(x)),sub(one,scale(x,.5))),I(9));}if(a>.9)return sub(one,smooth01(sub(one,I(a))));return div(sub(I(a),Q(1,20)),Q(9,10));};return hull(v(t[0]),v(t[1]));}
    if(t[1]<=.1){const v=x=>div(mul(mul(x,sq(x)),sub(one,scale(x,.5))),I(9));return hull(v(scale(I(t[0]),10)),v(scale(I(t[1]),10)));}
    if(t[0]>=.9)return sub(one,smooth01(sub(one,t)));
    return div(sub(t,Q(1,20)),Q(9,10));
  }
  // The plateau and C^2 ramp are evaluated monotonically at box endpoints.
  function monoS(x){if(x<=.02)return zero;if(x>=.98)return one;let t=div(sub(I(x),Q(1,50)),Q(24,25));return smooth01(t);}
  const cache=new Map();
  function spoke(l,r){
    const key=l+','+r;if(cache.has(key))return cache.get(key);
    const W=hull(monoS(l),monoS(r)),vv=unit(plus(times(nzero,sub(one,W)),times(nf,W))),Y=times(qp,[l,r]),a={Y,N:vv,l,r};cache.set(key,a);return a;
  }
  function signed(n,delta,nn){const c=dot(n,delta);return nn[0]>scale(mul(target,I(abs(c))),2)[1];}
  for(let j=0;j<N;j++){
    const w=mem[j],ww=geom[j],dz=add(cum(cz,p,j),mul(mul(dt,I(0,1)),w.v)),db=add(cum(cu,p,j),mul(mul(dt,I(0,1)),w.u)),U=sub(add(w.L,Q(11,10)),mul(h,db));
    const smax=mul(P,w.wi)[1],dw=mul(dt,I(j-p,j+1-p)),rdiff=div(mul(ww.s,add(ww.rr,r0)),mul(om,add(root(sub(ww.E,sq(h))),gg)));
    function price(a,b,k){
      const au=add(add(U,Q(7,100)),[a,b]),phi=mul(om,au),cc=trig(phi,true),ss=trig(phi,false),cminus=scale(sq(trig(scale(phi,.5),false)),-2),V=[add(rdiff,mul(w.r,cminus)),mul(w.r,ss),add(dz,mul(h,au))];
      const Y=frame.map(z=>dot(z,V)),nloc=[sub(mul(w.nr,cc),mul(w.na,ss)),add(mul(w.nr,ss),mul(w.na,cc)),w.nz],ny=frame.map(z=>dot(z,nloc));
      const local= Math.max(Math.abs(a+.07),Math.abs(b+.07))<.15624 && abs(dw)<.18749; if(local){row.local++;return;}
      const tree=(l,r,d)=>{
        
        const X=spoke(l,r),del=minus(Y,X.Y),n2=norm2(del);
        if(n2[0]>scale(sq(target),4)[1]||signed(ny,del,n2)&&signed(X.N,del,n2)){row.good++;return true;}
        if(d<4 || d<9&&k>=3){let m=(l+r)/2;return tree(l,m,d+1)&&tree(m,r,d+1);}
        return false;
      };
      if(tree(0,.5,1)&&tree(.5,1,1))return;
      if(k<(settings.depth||6)){
        const m=(a+b)/2;price(a,m,k+1);price(m,b,k+1);return;
      }
      row.miss++;if(row.first.length<10)row.first.push([j,a,b,Y]);
    }
    price(-smax,0,1);price(0,smax,1);
  }
  rows.push(row);
}
return {N,H,i0,i1,miss:rows.reduce((n,r)=>n+r.miss,0),good:rows.reduce((n,r)=>n+r.good,0),local:rows.reduce((n,r)=>n+r.local,0),missing:rows.filter(r=>r.miss).map(r=>r.jh),first:rows.filter(r=>r.miss).slice(0,1)};
}
function crossingTaylorAtTheOutlet(g,N,H,i0,i1,settings={}){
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
const rows=[];for(let jh=i0;jh<i1;jh++){
  const ra=rootAt(jh),rb=rootAt(jh+1),h=hull(Q(5*jh,4*H),Q(5*(jh+1),4*H)),om=hull(ra.om,rb.om);
  const dot=(a,b)=>a.reduce((z,x,i)=>add(z,mul(x,b[i])),zero);
  const cross=(a,b)=>a.map((_,i)=>sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3])));
  const norm=a=>root(a.reduce((z,x)=>add(z,sq(x)),zero)),unit=a=>{const l=norm(a);return a.map(x=>div(x,l));};
  const A=unit([I(45),I(-968),I(248)]), O=[Q(-175,1000),Q(-288,1000),Q(-90,1000)],ar=Q(7,4);
  const gap0=sub(sq(r0),sq(h)),gg=root(gap0),rp=div(gg,om),m=div(I(5),root(I(89))),rv=div(mul(r0,m),mul(om,gg)),zv=root(div(sub(one,sq(rv)),div(gap0,sq(r0)))),ph=neg(div(mul(h,zv),sq(r0)));
  const T=[zero,neg(div(gg,r0)),neg(div(h,r0))],Bv=[rv,mul(gg,ph),add(zv,mul(h,ph))],N0=cross(T,Bv);
  const frame=[T,Bv,N0];
  const plus=(a,b)=>a.map((q,i)=>add(q,b[i])),minus=(a,b)=>a.map((q,i)=>sub(q,b[i])),times=(a,f)=>a.map(x=>mul(x,f)),norm2=a=>a.reduce((v,q)=>add(v,sq(q)),zero);
  const unitm=unit([A[0],A[1],zero]),uu=[neg(unitm[1]),unitm[0],zero],dline=div(dot(A,O),norm([A[0],A[1]])),qp=plus(times(unitm,dline),times(uu,add(dot(O,uu),root(sub(sub(sq(ar),sq(O[2])),sq(sub(dline,dot(unitm,O)))))))),el=norm(qp),D=unit(qp),ee=times(minus(qp,O),div(one,ar)),tc=cross(A,ee),nRaw=unit(cross(D,tc)),nf=nRaw[2][0]>0?nRaw:nRaw.map(neg),nzero=[zero,zero,one],target=Q(7,10);
  if(nf[2][0]<=0)throw Error('normal sign');
  function smooth01(t){
    if(t[1]<=0)return zero;
    if(t[0]>=1)return one;
    if(t[0]<.1&&t[1]>.1||t[0]<.9&&t[1]>.9||t[0]<0||t[1]>1){const v=a=>{if(a<=0)return zero;if(a>=1)return one;if(a<.1){const x=scale(I(a),10);return div(mul(mul(x,sq(x)),sub(one,scale(x,.5))),I(9));}if(a>.9)return sub(one,smooth01(sub(one,I(a))));return div(sub(I(a),Q(1,20)),Q(9,10));};return hull(v(t[0]),v(t[1]));}
    if(t[1]<=.1){const v=x=>div(mul(mul(x,sq(x)),sub(one,scale(x,.5))),I(9));return hull(v(scale(I(t[0]),10)),v(scale(I(t[1]),10)));}
    if(t[0]>=.9)return sub(one,smooth01(sub(one,t)));
    return div(sub(t,Q(1,20)),Q(9,10));
  }
  // The plateau and C^2 ramp are evaluated monotonically at box endpoints.
  function monoS(x){if(x<=.02)return zero;if(x>=.98)return one;let t=div(sub(I(x),Q(1,50)),Q(24,25));return smooth01(t);}
  const cache=new Map();
  function spoke(l,r){
    const key=l+','+r;if(cache.has(key))return cache.get(key);
    const W=hull(monoS(l),monoS(r)),vv=unit(plus(times(nzero,sub(one,W)),times(nf,W))),Y=times(qp,[l,r]),a={Y,N:vv,l,r};cache.set(key,a);return a;
  }
  function signed(n,delta,nn){const c=dot(n,delta);return nn[0]>scale(mul(target,I(abs(c))),2)[1];}

  const world=v=>frame[0].map((_,i)=>dot(v,frame.map(x=>x[i]))),Dworld=world(D),J=unit([nf[0],nf[1],zero]),Jworld=world(J);
  const span=settings.span||.24, nAxis=settings.directions||20,nrad=settings.radial||3,nint=settings.quad||4,row={jh,pass:0,miss:0,min:1e9,first:[]};
  // Use the actual smooth negative square root on this neighborhood of 3pi.
  function polar(w){
    // w is the increment from 3pi. Trigonometric reduction uses identities before evaluation.
    const sw=neg(trig(w,false)),cw=neg(trig(w,true)),sh=neg(trig(scale(w,.5),true)),ch=trig(scale(w,.5),false),j=add(r0,sw),E=sq(j),gap=sub(E,sq(h)),gg=root(gap),r=div(gg,om),rp=div(mul(j,cw),mul(om,gg)),rpp=neg(add(div(mul(j,sw),mul(om,gg)),div(mul(sq(h),sq(cw)),mul(om,mul(gg,gap))))),K=add(sq(cw),mul(sq(B),sq(sh))),Kp=add(scale(mul(cw,sw),-2),mul(sq(B),mul(sh,ch))),Z=sub(K,sq(rp)),z=neg(root(div(mul(E,Z),gap))),kp=sub(Kp,scale(mul(rp,rpp),2)),zp=scale(mul(z,add(sub(div(scale(cw,2),j),div(scale(mul(j,cw),2),gap)),div(kp,Z))),.5),
    sh2=sq(sh),sh4=sq(sh2),sh6=mul(sh2,sh4),Lw=mul(add(P,mul(Q(7,5),sh6)),ch),Lww=add(mul(Q(21,5),mul(mul(sh,sh4),sq(ch))),neg(scale(mul(add(P,mul(Q(7,5),sh6)),sh),.5))),uv=sub(Lw,div(mul(h,z),E)),uvv=sub(Lww,mul(h,sub(div(zp,E),div(scale(mul(z,cw),2),mul(E,j))))),inv=div(one,mul(j,root(K))),invlog=neg(add(div(cw,j),div(Kp,scale(K,2)))),gp=div(mul(j,cw),gg);
    // Normal agrees with T cross B at p; r,theta,z components before rotation about the screw axis.
    const n=[mul(mul(gg,z),inv),mul(mul(h,rp),inv),neg(mul(mul(gg,rp),inv))],dn=[mul(inv,add(mul(gp,z),mul(gg,zp))),mul(inv,mul(h,rpp)),neg(mul(inv,add(mul(gp,rp),mul(gg,rpp))))].map((v,i)=>add(v,mul(n[i],invlog)));
    return {r,rp,rpp,z,zp,uv,uvv,n,dn};
  }
  const rotate=(v,c,s)=>[sub(mul(v[0],c),mul(v[1],s)),add(mul(v[0],s),mul(v[1],c)),v[2]];
  function bound(dx,dy,rho){
    const wmax=mul(dy,rho),sp=polar(hull(wmax,zero)),phiAt=p=>mul(mul(om,mul(p,rho)),add(dx,mul(dy,sp.uv)));
    let U=[zero,zero,zero],W=[zero,zero,zero],V0=zero,V1=zero;
    const end=polar(wmax),phiQ=phiAt(one),nq=rotate(end.n,trig(phiQ,true),trig(phiQ,false));
    for(let k=0;k<nint;k++){
      const u=[Q(k,nint)[0],Q(k+1,nint)[1]],v=polar(mul(wmax,u)),ph=phiAt(u),co=trig(ph,true),si=trig(ph,false),dchi=add(dx,mul(v.uv,dy)),df=mul(om,dchi),ddb=mul(v.uvv,sq(dy)),Yp=rotate([mul(v.rp,dy),mul(v.r,df),add(mul(v.z,dy),mul(h,dchi))],co,si);
      const Ypp=rotate([sub(mul(v.rpp,sq(dy)),mul(v.r,sq(df))),add(scale(mul(mul(v.rp,dy),df),2),mul(mul(v.r,om),ddb)),add(mul(v.zp,sq(dy)),mul(h,ddb))],co,si);
      const Np=rotate([sub(mul(v.dn[0],dy),mul(v.n[1],df)),add(mul(v.dn[1],dy),mul(v.n[0],df)),mul(v.dn[2],dy)],co,si);
      U=plus(U,times(Yp,Q(1,nint)));W=plus(W,times(Np,Q(1,nint)));
      V0=add(V0,mul(Q(2*nint-2*k-1,2*nint*nint),dot(N0,Ypp)));
      V1=add(V1,mul(Q(2*k+1,2*nint*nint),dot(nq,Ypp)));
    }
    const speed=dot(Dworld,U),uu=norm2(U),cur=dot(W,Dworld),jj=dot(Jworld,U),rx=target;
    function take(c,b,t0,t1){
      for(const sign of [-1,1]){
        const rr=scale(rx,sign),cen=add(speed,mul(rr,b)),bb=sub(uu,scale(mul(rr,c),2))[0],k=Math.max(t0,Math.min(t1,cen[1]));
        const margin=add(I(bb),sub(sq(I(k)),scale(mul(I(k),I(cen[1])),2)))[0];
        if(margin<=0){row.miss++;if(row.first.length<4)row.first.push([dx,dy,rho,margin,t0,t1]);return false;}
        row.min=Math.min(row.min,margin);
      }
      return true;
    }
    if(!take(V1,cur,0,Infinity))return;
    for(let l=0;l<64;l++){
      const lo=l/64,hi=(l+1)/64,nv=spoke(lo,hi).N,a=[Math.max(0,nv[2][0]),Math.min(1,nv[2][1])],lam=mul(el,[lo,hi]),sn=dot(J,nv);
      // Normal is exactly constant through t=.02, later speed has the global bound 1.16.
      const c=[0,lo?div(sn,I(lam[0]))[1]:0],t0=lo?div(I(lam[0]),I(rho[1]))[0]:0,t1=rho[0]>0?div(I(lam[1]),I(rho[0]))[1]:Infinity;
      if(!take(mul(a,V0),mul(c,jj),t0,t1))return;
    }
    row.pass++;
  }
  for(let j=0;j<nAxis;j++)for(let k=0;k<nrad;k++){
    const rho=[span*k/nrad,span*(k+1)/nrad],x1=div(Q(j,nAxis),r0),x2=div(Q(j+1,nAxis),r0),y1=Q(2*j-nAxis,2*nAxis),y2=Q(2*j+2-nAxis,2*nAxis);
    bound(div(one,r0),hull(y1,y2),rho);
    for(const s of [-.5,.5])bound(hull(x1,x2),I(s),rho);
  }
  rows.push(row);
}
return rows;
}
function checkRigidPair(g){const {I,one,zero,Q,pi,neg,add,sub,mul,div,root,sq,scale}=g,pi2=div(pi,I(2));
const hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])],abs=a=>Math.max(-a[0],a[1]);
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
  const dot=(a,b)=>a.reduce((z,x,i)=>add(z,mul(x,b[i])),zero);
  const cross=(a,b)=>a.map((_,i)=>sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3])));
  const norm=a=>root(a.reduce((z,x)=>add(z,sq(x)),zero)),unit=a=>{const l=norm(a);return a.map(x=>div(x,l));};
  const A=unit([I(45),I(-968),I(248)]), O=[Q(-175,1000),Q(-288,1000),Q(-90,1000)],ar=Q(7,4);
  const plus=(a,b)=>a.map((q,i)=>add(q,b[i])),minus=(a,b)=>a.map((q,i)=>sub(q,b[i])),times=(a,f)=>a.map(x=>mul(x,f)),norm2=a=>a.reduce((v,q)=>add(v,sq(q)),zero);
  const unitm=unit([A[0],A[1],zero]),uu=[neg(unitm[1]),unitm[0],zero],dline=div(dot(A,O),norm([A[0],A[1]])),qp=plus(times(unitm,dline),times(uu,add(dot(O,uu),root(sub(sub(sq(ar),sq(O[2])),sq(sub(dline,dot(unitm,O)))))))),el=norm(qp),D=unit(qp),ee=times(minus(qp,O),div(one,ar)),tc=cross(A,ee),nRaw=unit(cross(D,tc)),nf=nRaw[2][0]>0?nRaw:nRaw.map(neg),nzero=[zero,zero,one],target=Q(7,10);
  if(nf[2][0]<=0)throw Error('normal sign');
  function smooth01(t){
    if(t[1]<=0)return zero;
    if(t[0]>=1)return one;
    if(t[0]<.1&&t[1]>.1||t[0]<.9&&t[1]>.9||t[0]<0||t[1]>1){const v=a=>{if(a<=0)return zero;if(a>=1)return one;if(a<.1){const x=scale(I(a),10);return div(mul(mul(x,sq(x)),sub(one,scale(x,.5))),I(9));}if(a>.9)return sub(one,smooth01(sub(one,I(a))));return div(sub(I(a),Q(1,20)),Q(9,10));};return hull(v(t[0]),v(t[1]));}
    if(t[1]<=.1){const v=x=>div(mul(mul(x,sq(x)),sub(one,scale(x,.5))),I(9));return hull(v(scale(I(t[0]),10)),v(scale(I(t[1]),10)));}
    if(t[0]>=.9)return sub(one,smooth01(sub(one,t)));
    return div(sub(t,Q(1,20)),Q(9,10));
  }
  // The plateau and C^2 ramp are evaluated monotonically at box endpoints.
  function monoS(x){if(x<=.02)return zero;if(x>=.98)return one;let t=div(sub(I(x),Q(1,50)),Q(24,25));return smooth01(t);}
  const cache=new Map();
  function spoke(l,r){
    const key=l+','+r;if(cache.has(key))return cache.get(key);
    const W=hull(monoS(l),monoS(r)),vv=unit(plus(times(nzero,sub(one,W)),times(nf,W))),Y=times(qp,[l,r]),a={Y,N:vv,l,r};cache.set(key,a);return a;
  }
  function signed(n,delta,nn){const c=dot(n,delta);return nn[0]>scale(mul(target,I(abs(c))),2)[1];}


  const cosb=dot(nf,ee),sinb=dot(nf,A),F=unit(minus(nzero,times(nf,nf[2]))),dback=D.map(neg),r0=Q(7,10);
  function arc(u){
    const c=trig(u,true),s=trig(u,false),e=plus(times(ee,c),times(tc,s)),t=plus(times(ee,neg(s)),times(tc,c)),cb=sub(mul(c,cosb),mul(s,sinb)),sb=add(mul(s,cosb),mul(c,sinb));
    return {X:plus(O,times(e,ar)),n:plus(times(e,cb),times(A,sb)),e,t,nd:plus(plus(times(t,cb),times(e,neg(sb))),times(A,cb))};
  }
  const N=512,dt=div(scale(pi,2),I(N)),row={good:0,near:0,miss:0,min:1e9,first:[]};
  function near(ang,beta){
    const radius=Math.max(-ang[0],ang[1]),u=hull(ang,zero),v=arc(u),nq=arc(ang).n,W=times(v.nd,I(beta)),U=times(v.t,I(beta*7/4)),V0=mul(Q(-7,8),dot(nf,v.e)),V1=mul(Q(-7,8),dot(nq,v.e)),uu=norm2(U),speed=dot(U,dback),cur=dot(W,dback);
    function check(b,k,l){
      for(let sign of [-1,1]){const rr=scale(r0,sign),bb=sub(uu,scale(mul(rr,b),2))[0],cen=add(speed,mul(rr,k))[1],s=Math.max(cen,l);
        const val=add(I(bb),sub(sq(I(s)),scale(mul(I(cen),I(s)),2)))[0];
        row.min=Math.min(row.min,val);if(val<=0)return false;}
      return true;
    }
    if(!check(V1,cur,0))return false;
    for(let j=0;j<64;j++){
      const l=j/64,r=(j+1)/64,nv=spoke(1-r,1-l).N,lam=mul(el,[l,r]),b=dot(nf,nv),c=l?Math.max(0,div(dot(F,nv),I(lam[0]))[1]):0;
      if(!check(mul(b,V0),mul([0,c],dot(F,U)),l?div(I(lam[0]),I(radius))[0]:0))return false;
    }
    return true;
  }
  for(let i=-N/2;i<N/2;i++){
    const u=hull(scale(dt,i),scale(dt,i+1)),v=arc(u);
    if(abs(u)<.185&&near(u,i<0?-1:1)){row.near++;continue;}
    function price(l,r,k){
      const X=spoke(l,r),dl=minus(v.X,X.Y),ss=norm2(dl);
      if(ss[0]>scale(sq(r0),4)[1]||signed(v.n,dl,ss)&&signed(X.N,dl,ss)){row.good++;return;}
      if(k<10){const m=(l+r)/2;price(l,m,k+1);price(m,r,k+1);return;}
      row.miss++;if(row.first.length<5)row.first.push([i,l,r]);
    }
    for(let j=0;j<8;j++)price(j/8,(j+1)/8,3);
  }
  return row;
}

function proof() {
  const g=outwardGeometry(),split=(n,step,fn)=>{const a=[];for(let i=0;i<n;i+=step)a.push(fn(i,i+step));return a;};
  const nn=split(64,2,(a,b)=>crossingTaylorAtTheOutlet(g,512,64,a,b,{span:.375,directions:20,radial:4,quad:4})).flat();
  const nr=nn.filter(r=>r.miss).flatMap(r=>crossingTaylorAtTheOutlet(g,512,256,4*r.jh,4*r.jh+4,{span:.375,directions:28,radial:8,quad:6}));
  const fb=split(128,2,(a,b)=>allOrdinarySpokeFeet(g,1024,128,a,b,{depth:4}));
  const fr=fb.flatMap(q=>q.missing).map(i=>allOrdinarySpokeFeet(g,2048,256,2*i,2*i+2,{depth:5}));
  const circle=checkRigidPair(g);
  if(nr.some(r=>r.miss)||fr.some(r=>r.miss)||circle.miss)throw Error('incomplete directed cover');
  return {near:[nn,nr].map(x=>({boxes:x.reduce((s,r)=>s+r.pass,0),missing:x.filter(q=>q.miss).map(q=>q.jh),min:Math.min(...x.map(q=>q.min))})),far:[fb,fr].map(x=>({accepted:x.reduce((s,r)=>s+r.good,0),local:x.reduce((s,r)=>s+r.local,0),missing:x.flatMap(r=>r.missing)})),circle};
}
if(require.main===module)console.log(JSON.stringify(proof(),null,2));
module.exports={proof};