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
function certifyOrdinaryFeetOnScrew(g,N=512,H=192,i0=0,i1=H,settings={}){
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
  geom.push({s,c,sh,ch,rr,E,K,L,dL});
}
const twopi=scale(pi,2),fourpi=scale(pi,4);
let ne=0,fa=0,fail=0,split=0,minPower=1e20,minOrd=1e20,examples=[],missing=new Set(),maxDepth=0;
for(let jh=i0;jh<i1;jh++){
  const ra=rootAt(jh),rb=rootAt(jh+1),h=hull(Q(5*jh,4*H),Q(5*(jh+1),4*H)),om=hull(ra.om,rb.om),x=hull(ra.x,rb.x),P0=smooth(g,h,om,x),mem=[],cz=[[zero,zero]],cu=[[zero,zero]];
  for(let j=0;j<N;j++){
    const w=geom[j],v0=P0.evaluate(w).v,gap=sub(w.E,sq(h)),r=div(root(gap),om),dr=div(mul(w.rr,w.c),mul(om,root(gap))),zz=div(mul(w.E,sub(w.K,sq(dr))),gap),vabs=root([Math.max(0,zz[0]),Math.max(0,zz[1])]),vf=v0[0]>=0?vabs:(v0[1]<=0?neg(vabs):[-vabs[1],vabs[1]]),v=[Math.max(v0[0],vf[0]),Math.min(v0[1],vf[1])],u=div(v,w.E),D=root(mul(w.E,w.K)),wro=mul(om,r),nr=neg(div(mul(wro,v),D)),na=neg(div(mul(h,dr),D)),nz=div(mul(wro,dr),D);
    mem.push({r,u,v,L:w.L,rr:w.rr,K:w.K,nr,na,nz,wi:I(0,wi[j])});
    for(let [arr,vv] of [[cz,v],[cu,u]]){
      const ds=mul(dt,vv),o=arr[j];
      arr.push([add(o[0],I(ds[0])),add(o[1],I(ds[1]))]);
    }
  }
  // Dyadic angular boxes, reused over the two independent ordered feet.
  const lumps=new Map();
  function part(i,j){
    const key=i+':'+j;
    if(lumps.has(key))return lumps.get(key);
    let out;
    if(j-i===1){
      out={i,j,...mem[i]};
    }else{
      const mid=(i+j)/2,l=part(i,mid),r=part(mid,j);
      out={i,j};
      for(let k of ['r','u','v','L','rr','K','nr','na','nz','wi'])out[k]=hull(l[k],r[k]);
    }
    lumps.set(key,out);
    return out;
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
  const datacache=new Map();
  // Evaluate actual differences from primitives along the shorter of their periodic routes.
  function data(p,q){
    const ck=p.i+','+p.j+','+q.i+','+q.j;
    if(datacache.has(ck))return datacache.get(ck);
    const left=p.i,right=q.i,dp=mul(dt,I(0,p.j-p.i)),dq=mul(dt,I(0,q.j-q.i));
    const dz=add(cum(cz,left,right),sub(mul(dq,q.v),mul(dp,p.v))),du=sub(sub(q.L,p.L),mul(h,add(cum(cu,left,right),sub(mul(dq,q.u),mul(dp,p.u))))),dw0=mul(dt,I(q.i-p.j,q.j-p.i));
    let dw=dw0;
    for(const k of [-1,1]){
      let z=add(dw0,scale(fourpi,k));
      if(abs(z)<abs(dw))dw=z;
    }
    let lo=Math.min(p.i,q.i),hi=Math.max(p.j,q.j);
    const direct=(Math.abs(dw[1]-dw0[1])<.01);
    let rangeRR=0,rangeK=0;
    const visit=(a,b)=>{
      for(let m=a;m<b;){
        let mstep=1;
        while(m%(2*mstep)===0&&m+2*mstep<=b)mstep*=2;
        const v=part(m,m+mstep);
        rangeRR=Math.max(rangeRR,v.rr[1]);
        rangeK=Math.max(rangeK,v.K[1]);
        m+=mstep;
      }
    };
    if(direct){
      visit(lo,hi);
    }else{
      const u=p.i<q.i?p:q,v=p.i<q.i?q:p;
      visit(0,u.j);
      visit(v.i,N);
    }
    const res={dz,du,dw,dl:sub(q.L,p.L),rangeRR,rangeK};
    if(datacache.size<500000)datacache.set(ck,res);
    return res;
  }
  const wm=Q(7,10),rg=I(0,1.9),globalE=Q(17,5);
  // sqrt(K)≤sqrt(1+2.56)<1.9
  // Split the two material angles and the difference of the two independent axial coordinates.
  function check(p,q,lo,hi,sublev,dep){
    maxDepth=Math.max(dep,maxDepth);
    const wide=mul(P,add(p.wi,q.wi))[1],raw=mul(wm,I(lo,hi)),ss=I(Math.max(-wide,raw[0]),Math.min(wide,raw[1]));
    if(ss[0]>ss[1]){
      fa++;
      return;
    }
    let v=data(p,q),length=root(add(sq(mul(I(v.rangeRR),add(ss,v.dl))),mul(I(v.rangeK),sq(v.dw))));
    if(length[1]<=small[0]){
      ne++;
      return;
    }
    const u=add(ss,v.du),a=mul(om,u),frame=crossAngle(a),co=frame[0],si=frame[1],zz=add(v.dz,mul(h,u)),dx=sub(mul(q.r,co),p.r),dy=mul(q.r,si),r2=add(add(sq(sub(p.r,q.r)),scale(mul(mul(p.r,q.r),sub(one,co)),2)),sq(zz)),proj=add(add(mul(p.nr,dx),mul(p.na,dy)),mul(p.nz,zz)),power=sub(r2,mul(scale(R,2),I(abs(proj)))),bc=add(add(sq(sub(dx,mul(R,p.nr))),sq(sub(dy,mul(R,p.na)))),sq(sub(zz,mul(R,p.nz)))),bl=add(add(sq(add(dx,mul(R,p.nr))),sq(add(dy,mul(R,p.na)))),sq(add(zz,mul(R,p.nz))));
    if(r2[0]>sq(scale(R,2))[1]||power[0]>0||Math.min(bc[0],bl[0])>sq(R)[1]){
      fa++;
      minOrd=Math.min(minOrd,Math.max(power[0],sub(I(Math.min(bc[0],bl[0])),sq(R))[0],sub(r2,sq(scale(R,2)))[0]));
      return;
    }
    if(p.j-p.i===1&&q.j-q.i===1&&sublev>=7){
      fail++;
      missing.add(jh);
      if(examples.length<12)examples.push({jh,p:p.i,q:q.i,lo,hi,power,ell:length,r2});
      return;
    }
    split++;
    const w1=(p.j-p.i)*4*Math.PI/N,w2=(q.j-q.i)*4*Math.PI/N,ts=(hi-lo)*.7,swp=w1*(2.5+abs(p.v)),swq=w2*(2.5+abs(q.v)),swt=ts*2.4;
    if((swt>=Math.max(p.j-p.i===1?0:swp,q.j-q.i===1?0:swq)&&sublev<7)||p.j-p.i===1&&q.j-q.i===1){
      const m=(lo+hi)/2;
      check(p,q,lo,m,sublev+1,dep+1);
      check(p,q,m,hi,sublev+1,dep+1);
    }
    else if((swp>=swq||q.j-q.i===1)&&p.j-p.i>1){
      const m=(p.i+p.j)/2;
      check(part(p.i,m),q,lo,hi,sublev,dep+1);
      check(part(m,p.j),q,lo,hi,sublev,dep+1);
    }
    else{
      const m=(q.i+q.j)/2;
      check(p,part(q.i,m),lo,hi,sublev,dep+1);
      check(p,part(m,q.j),lo,hi,sublev,dep+1);
    }
  }
  function crossAngle(a){
    if(a[1]-a[0]>.8){
      const q=(a[1]-a[0])/2+1e-14,m=I((a[0]+a[1])/2),cs=trig(m,true),sn=trig(m,false);
      return[[Math.max(-1,sub(cs,I(q))[0]),Math.min(1,add(cs,I(q))[1])],[Math.max(-1,sub(sn,I(q))[0]),Math.min(1,add(sn,I(q))[1])]];
    }
    return[trig(a,true),trig(a,false)];
  }
  const init=settings.init??8;
  for(let i=0;i<init;i++)for(let j=0;j<init;j++){
    if(settings.only&&(i!==settings.only[0]||j!==settings.only[1]))continue;
    check(part(i*N/init,(i+1)*N/init),part(j*N/init,(j+1)*N/init),-1,1,0,0);
  }
}
return{N,H,i0,i1,near:ne,far:fa,unresolved:fail,missing:[...missing],first:examples,maxDepth,positiveFarMin:minOrd,split
};
}

function proof() {
  const geometry = outwardGeometry();
  const first = [];
  for (let start = 0; start < 192; start += 8) {
    first.push(certifyOrdinaryFeetOnScrew(geometry, 512, 192, start, start + 8));
  }
  const missing = [...new Set(first.flatMap(row => row.missing))];
  const refined = missing.map(j => certifyOrdinaryFeetOnScrew(geometry, 1024, 768, 4*j, 4*j+4));
  if (refined.some(row => row.unresolved)) throw Error('Incomplete refined ordered-foot cover');
  return { first, refined };
}
if (require.main === module) console.log(JSON.stringify(proof(), null, 2));
module.exports = { proof };
