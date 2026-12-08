'use strict';
const Fp={n:x=>Number(x),add:(a,b)=>a+b,sub:(a,b)=>a-b,mul:(a,b)=>a*b,div:(a,b)=>a/b,sqrt:Math.sqrt};
function witness(A,C,b,u,v){
 const {n,add,sub,mul,div,sqrt}=A,Z=n(0),O=n(1),T=n(2),Th=n(3),sq=x=>mul(x,x),sum=a=>a.reduce(add,Z),pr=(x,...z)=>z.reduce(mul,x),scale=(a,x)=>mul(n(a),x),minus=x=>sub(Z,x);
 const dot=(a,b)=>sum(a.map((v,i)=>mul(v,b[i]))),cross=(a,b)=>[0,1,2].map(i=>sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3])));
 function trig(x){let den=add(O,sq(x));return [div(scale(2,x),den),div(sub(O,sq(x)),den)];}
 const [w,p]=trig(u),[s,c]=trig(v),s2=pr(T,s,c),c2=sub(sq(c),sq(s)),g=sqrt(add(O,mul(C,sq(w)))),r=div(w,g),z=div(sub(O,div(p,g)),add(O,C)),rho=div(w,add(g,p)),K0=pr(g,g,g),
 B=div(pr(b,r,sq(rho)),T),V=div(pr(b,add(div(pr(p,r),w),T),sq(rho)),pr(T,r)),f=pr(B,add(div(scale(2,p),w),div(O,r))),Bs=mul(w,V),fs=pr(T,p,V),
 Bss=add(pr(K0,p,V),div(pr(Th,K0,B),mul(r,w))),fss=add(pr(n(-2),K0,w,V),div(pr(n(6),p,K0,B),pr(r,w,w)));
 function end(e){const t=(x,...y)=>pr(n(e),x,...y);
 const X=[sub(r,t(T,B,c2)),t(B,s2),add(z,t(f,c2))],U=[sub(p,t(T,Bs,c2)),t(Bs,s2),add(w,t(T,p,V,c2))],W=[t(Th,B,s2),r,t(n(-2),f,s2)],
 AA=[sub(minus(pr(w,K0)),t(T,Bss,c2)),t(Bss,s2),add(mul(p,K0),t(fss,c2))],M=[t(Th,Bs,s2),p,t(n(-2),fs,s2)],N=[sub(t(n(6),B,c2),r),t(Th,B,s2),t(n(-4),f,c2)];
 const normal=cross(U,W),ii=[AA,M,N].map(y=>dot(y,normal));return {X,U,W,normal,ii};}
 const P=end(1),M=end(-1),E=dot(P.U,P.U),F=dot(P.U,P.W),G=dot(P.W,P.W),D=dot(P.normal,P.normal),K=div(sub(mul(P.ii[0],P.ii[2]),sq(P.ii[1])),sq(D));
 const axes=[[c,minus(s),Z],[s,c,Z],[Z,Z,O]];
 function scalar(k,y){return [dot(y,k.U),dot(y,k.W),...k.ii.map(z=>div(pr(dot(y,k.normal),z),D))];}
 const a=scalar(P,P.X),b0=scalar(M,M.X),delta=a.map((x,j)=>sub(x,b0[j])),px=axes.map(x=>scalar(P,x)),mx=axes.map(x=>scalar(M,x));
 function bil(x,y){const h=sub(add(mul(x[2],y[4]),mul(x[4],y[2])),pr(T,x[3],y[3])),grad=sub(add(pr(G,x[0],y[0]),pr(E,x[1],y[1])),pr(F,add(mul(x[0],y[1]),mul(x[1],y[0]))));return div(add(h,pr(T,K,grad)),D);}
 return [div(sub(bil(delta,mx[2]),bil(delta,px[2])),T),div(add(bil(mx[0],px[0]),bil(mx[1],px[1])),T),bil(mx[2],px[2]),K,div(bil(delta,delta),T)];}
module.exports={Fp,witness};