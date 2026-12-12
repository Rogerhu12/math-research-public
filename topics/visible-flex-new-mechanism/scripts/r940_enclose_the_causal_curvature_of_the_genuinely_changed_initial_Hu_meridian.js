'use strict';
function certifyChangedHuRamp(N=3200,deltaNumerator=0,geometryOnly=false){
 const buf=new ArrayBuffer(8),view=new DataView(buf);
 function adjacent(x,up){
  if(!Number.isFinite(x))throw Error('nonfinite interval endpoint');
  if(x===0)return up?Number.MIN_VALUE:-Number.MIN_VALUE;
  view.setFloat64(0,x,false);let bits=view.getBigUint64(0,false);
  bits+=(x>0)===up?1n:-1n;view.setBigUint64(0,bits,false);return view.getFloat64(0,false);
 }
 const I=(a,b=a)=>[a,b],out=(a,b)=>[adjacent(a,false),adjacent(b,true)];
 const add=(x,y)=>out(x[0]+y[0],x[1]+y[1]),sub=(x,y)=>out(x[0]-y[1],x[1]-y[0]);
 function mul(x,y){const a=[x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]];return out(Math.min(...a),Math.max(...a));}
 function div(x,y){if(y[0]<=0)throw Error('nonpositive divisor');return mul(x,out(1/y[1],1/y[0]));}
 function root(x){
  if(x[1]<0)throw Error('negative radicand');let l=Math.max(0,x[0]),h=x[1];
  const a=out(Math.sqrt(l),Math.sqrt(h));a[0]=Math.max(0,a[0]);
  // Confirm directed squares independently of the approximation returned by Math.sqrt.
  if((a[0]>0&&a[0]*a[0]>=l)||a[1]*a[1]<=h){
   for(let i=0;i<8&&a[0]>0&&mul(I(a[0]),I(a[0]))[1]>l;i++)a[0]=Math.max(0,adjacent(a[0],false));
   for(let i=0;i<8&&mul(I(a[1]),I(a[1]))[0]<h;i++)a[1]=adjacent(a[1],true);
  }
  // Protect tiny subnormal endpoints with a harmless uniform enclosure.
  if(a[1]<1.e-100)return I(0,1.e-100);
  while(a[0]>0&&mul(I(a[0]),I(a[0]))[1]>l)a[0]=Math.max(0,adjacent(a[0],false));
  while(mul(I(a[1]),I(a[1]))[0]<h)a[1]=adjacent(a[1],true);return a;
 }
 function expneg(x){
  let term=one,sum=one;
  if(x[1]>=5)throw Error('exp range');
  for(let j=1;j<=26;j++){term=div(mul(term,x),I(j));sum=add(sum,term);}
  const tail=div(div(mul(term,x),I(27)),sub(one,Q(5,28)));
  return div(one,[sum[0],add(sum,tail)[1]]);
 }

 const Q=(n,d)=>div(I(n),I(d)),one=I(1),zero=I(0),neg=x=>[-x[1],-x[0]],sq=x=>x[0]>=0?mul(x,x):x[1]<=0?mul(neg(x),neg(x)):I(0,Math.max(mul(x,x)[1],0)),scale=(x,n)=>mul(x,I(n)),add3=(x,y,z)=>add(add(x,y),z);
 const k=Q(997,310),R=Q(270259,1000000),a=Q(28,100),pi=I(Q(103993,33102)[0],Q(104348,33215)[1]),W=mul(Q(12,100),pi),A=Q(65,1000),mix=Q(65,100),U=mul(Q(16,100),pi),h=mul(Q(76,100),k),L=Q(335,1000),half=Q(39,1000),du=div(W,I(N)),q0=div(pi,U),invW=div(one,W);
 function powers(x,n){const a=[one];for(let i=1;i<=n;i++)a.push(mul(a[i-1],x));return a;}
 function bin(n,m){let y=1;for(let i=1;i<=m;i++)y=y*(n+1-i)/i;return y;}
 function scalarTrig(x,cos){
  const sqr=mul(x,x);let p=cos?one:x,y=p;
  for(let j=1;j<=20;j++){const t=2*j+(cos?0:1);p=div(mul(p,sqr),I(t*(t-1)));y=j%2?sub(y,p):add(y,p);}
  const n=42+(cos?0:1),r=div(mul(p,sqr),I(n*(n-1)));return [sub(y,r)[0],add(y,r)[1]];
 }
 function trig(x,cos){if(x[0]<-1.e-8||x[1]>6.4)throw Error('trigonometric range');const m=(x[0]+x[1])/2,err=Math.max(sub(I(m),I(x[0]))[1],sub(I(x[1]),I(m))[1]),val=scalarTrig(I(m),cos);return [Math.max(-1,sub(val,I(err))[0]),Math.min(1,add(val,I(err))[1])];}
 const sinc=x=>I(sub(one,div(sq(x),I(6)))[0],1);
 function law(x){const p=powers(x,16),y=powers(sub(one,x),16);let kr=zero,th=zero;for(let i=8;i<=15;i++)kr=add(kr,scale(mul(p[i-8],y[15-i]),bin(15,i)));for(let i=9;i<=16;i++)th=add(th,scale(mul(p[i-9],y[16-i]),(i-8)*bin(16,i)/16));return {kr,th,p};}
 function angle(bound){const x=Math.max(0,bound),u=mul(I(x),invW),ext=add(div(W,scale(a,2)),div(sub(I(x),W),a));
  if(u[0]>=1)return {t:ext,r:div(one,a)};
  const X=[Math.min(u[0],1),Math.min(u[1],1)],{kr,th,p}=law(X),t=mul(div(W,a),mul(p[9],th)),r=div(mul(p[8],kr),a);
  if(u[1]<=1)return {t,r};return {t:[Math.min(t[0],ext[0]),Math.max(t[1],ext[1])],r:[r[0],div(one,a)[1]]};}
 function data(v,small){
  const V=mul(q0,v),sa=trig(V,false),c2=trig(scale(V,2),true),s2=trig(scale(V,2),false),shift=mul(mul(A,U),sq(sa)),ds=mul(mul(A,pi),s2),dd=mul(scale(mul(A,mul(pi,q0)),2),c2),ddd=neg(mul(scale(mul(A,mul(pi,sq(q0))),4),s2)),ratio=mul(mul(mul(A,U),sq(q0)),mul(v,sq(sinc(V))));
  let out=Array.from({length:6},()=>zero);
  for(const i of [-1,0,1]){const w=add(v,scale(shift,i)),d=add(one,scale(ds,i)),d2=scale(dd,i),d3=scale(ddd,i),weight=i?div(mix,I(2)):sub(one,mix),y=[Math.max(0,w[0]),Math.max(0,w[1])],U0=mul(y,invW),X=[Math.min(1,U0[0]),Math.min(1,U0[1])];
   let st,ct,kr,kd,st9,kr8,kd7;
   if(small){const rat=add(one,scale(ratio,i)),pu=powers(mul(rat,invW),9),b=law(X),Y=powers(sub(one,X),7),vv=powers(v,9);
    kr8=mul(div(pu[8],a),b.kr);kd7=mul(scale(div(pu[7],mul(a,W)),8*bin(15,8)),Y[7]);const t9=mul(div(W,a),mul(pu[9],b.th)),theta=mul(t9,vv[9]);
    st9=mul(t9,sinc(theta));st=mul(st9,vv[9]);ct=trig(theta,true);kr=mul(kr8,vv[8]);kd=mul(kd7,vv[7]);
   }else{const A=angle(y[0]),B=angle(y[1]),th=[A.t[0],B.t[1]];st=trig(th,false);ct=trig(th,true);kr=[A.r[0],B.r[1]];kd=mul(scale(div(one,mul(a,W)),8*bin(15,8)),mul(powers(X,7)[7],powers(sub(one,X),7)[7]));}
   const a1=small?st9:st,b1=small?kr8:kr,c1=small?kd7:kd,V1=small?v:one;
   const tx=neg(mul(a1,d)),tz=mul(ct,d),ax=neg(add(mul(mul(b1,ct),sq(d)),mul(mul(V1,a1),d2))),az=add(neg(mul(mul(kr,st),sq(d))),mul(ct,d2));
   const bx=add3(mul(sub(mul(mul(mul(V1,b1),kr),st),mul(c1,ct)),mul(sq(d),d)),neg(scale(mul(mul(mul(V1,b1),ct),mul(d,d2)),3)),neg(mul(mul(sq(V1),a1),d3)));
   const bz=add3(neg(mul(add(mul(sq(kr),ct),mul(kd,st)),mul(sq(d),d))),neg(scale(mul(mul(kr,st),mul(d,d2)),3)),mul(ct,d3));out=out.map((x,j)=>add(x,mul(weight,[tx,tz,ax,az,bx,bz][j])));}
  const [txS,tz,axS,az,bxS,bz]=out,vp=small?powers(v,9):Array(10).fill(one),tx=mul(vp[9],txS),ax=mul(vp[8],axS),D=add(sq(tx),sq(tz)),K=sub(mul(mul(vp[1],txS),az),mul(tz,axS)),T=sub(mul(mul(vp[2],txS),bz),mul(tz,bxS)),acc=add(mul(tx,ax),mul(tz,az));
  const Jv=neg(mul(k,tx)),H=root(D),jp=div(Jv,H),jpp=mul(vp[8],div(mul(k,mul(tz,K)),sq(D)));
  return {H,jp,jpp,Jv,signedCurvatureUnit:K,deriv(J){return add3(mul(mul(add(scale(mul(Jv,tz),3),mul(J,az)),mul(vp[1],K)),D),mul(mul(J,mul(tz,T)),D),neg(scale(mul(mul(J,tz),mul(mul(vp[1],K),acc)),4)));}};}
 if(geometryOnly)return {I,out,add,sub,mul,div,root,expneg,Q,one,zero,neg,sq,scale,add3,k,R,W,pi,powers,data};
 // Each shifted argument has positive derivative. The original angles stay in [0,pi/2], so J is nondecreasing on every cell.
 const delta=Q(deltaNumerator,10000),lower=sub(h,delta);
 let stateJ=one,travel=zero,up=null,end=null,margin=Infinity;
 for(let i=0;i<N;i++){const lo=scale(du,i),hi=scale(du,i+1),v=[Math.max(0,lo[0]),hi[1]],small=(i+1)/N<=.02,d=data(v,small),J1=add(stateJ,mul(du,d.Jv)),J=[Math.min(stateJ[0],J1[0]),Math.max(stateJ[1],J1[1])],s=d.deriv(J);
  if(!(s[0]>0))throw Error('curvature derivative sign unresolved in bin '+i+' '+s);margin=Math.min(margin,s[0]);
  const c=root(div(d.jpp,J)),den=root(sub(sq(lower),sq(d.jp)));travel=add(travel,mul(du,div(mul(d.H,c),den)));stateJ=J1;
  if(50*(i+1)===21*N||i+1===N){const e=data(hi,false),r={jp:e.jp,J:J1,c:root(div(e.jpp,J1)),travel};if(i+1===N)end=r;else up=r;}
 }if(!up||up.travel[1]>=half[0]||end.travel[1]>=L[0])throw Error('travel window');
 const highest=x=>div(mul(k,h),add(h,mul(sub(k,h),expneg(mul(I(6),x)))));
 const H=add(highest(scale(L,2)),delta),Hu=add(highest(add(L,half)),delta),q=(e,n)=>div(e.J,root(sub(sq(n),sq(e.jp))));
 const P=q(end,H),gain=mul(root(div(up.c,end.c)),sub(q(up,Hu),q(up,H))),Qv=add(P,gain);
 const focal=div(scale(mul(R,sq(end.c)),2),add(div(one,P),div(one,Qv)));
 if(focal[0]<=1||gain[0]<=0)throw Error('curvature excess not certified '+focal);
 return {N,deltaNumerator,up,end,H,Hu,P,Q:Qv,focal,margin};
}
if(typeof module!=='undefined')module.exports=certifyChangedHuRamp;
if(typeof require!=='undefined'&&require.main===module)console.log(certifyChangedHuRamp(Number(process.argv[2]||3200),Number(process.argv[3]||0)));
