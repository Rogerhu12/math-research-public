// Enclose the two-jets on the entire polar transition for all heights in [.08,.09].
// The coordinates are physical stereographic radius p and material angle u.
// IEEE binary64 endpoint operations are expanded by 4e-15 relative plus 1e-310.
// sqrt brackets are verified by squaring. Trigonometric functions use degree 20/21 Taylor
// enclosures on |u|<1.571 and the remaining angles use |v|<.14.

const zero=[0,0],one=[1,1], eps=x=>Math.abs(x)*4e-15+1e-310, d=x=>x-eps(x),u=x=>x+eps(x);
const I=(a,b=a)=>[d(a),u(b)],A=(a,b)=>[d(a[0]+b[0]),u(a[1]+b[1])],N=a=>[-a[1],-a[0]],S=(a,b)=>[d(a[0]-b[1]),u(a[1]-b[0])];
function M(a,b){let x=a[0]*b[0],y=a[0]*b[1],z=a[1]*b[0],w=a[1]*b[1];return [d(Math.min(x,y,z,w)),u(Math.max(x,y,z,w))]}
function rec(a){if(a[0]<=0)throw Error('interval inverse');return [d(1/a[1]),u(1/a[0])]}
const V=(a,b)=>M(a,rec(b)),sca=(a,b)=>M(a,I(b)),add=(...a)=>a.reduce(A);
function sq(a){return [a[0]*a[1]<=0?0:d(Math.min(a[0]*a[0],a[1]*a[1])),u(Math.max(a[0]*a[0],a[1]*a[1]))]}
function sqrt(a){if(a[0]<=0)throw Error('interval square root');let x=d(Math.sqrt(a[0])),y=u(Math.sqrt(a[1]));while(u(x*x)>a[0])x=d(x);while(d(y*y)<a[1])y=u(y);return [x,y]}
function poly(x,a){let v=I(a[a.length-1]);for(let i=a.length-2;i>=0;i--)v=A(M(v,x),I(a[i]));return v}
const invFact=[1];for(let i=1;i<=24;i++)invFact.push(invFact[i-1]/i);
const sinpoly=Array.from({length:11},(_,i)=>((-1)**i)*invFact[2*i+1]),cospoly=Array.from({length:11},(_,i)=>((-1)**i)*invFact[2*i]);
function sint(x){let b=x*x,xx=I(x),s=I(b);return A(M(xx,poly(s,sinpoly)),I(-2e-16,2e-16))}
function cost(x){return A(poly(I(x*x),cospoly),I(-2e-16,2e-16))}
function sn(a){if(Math.max(Math.abs(a[0]),Math.abs(a[1]))>1.571)throw Error('sin range');let p=sint(a[0]),q=sint(a[1]);return [a[0]<-1.57079632679489?-1:Math.min(p[0],q[0]),a[1]>1.57079632679489?1:Math.max(p[1],q[1])]}
function cs(a){let p=cost(a[0]),q=cost(a[1]);return [Math.min(p[0],q[0]),a[0]*a[1]<=0?1:Math.max(p[1],q[1])]}
const atc=Array.from({length:10},(_,i)=>((-1)**i)/(2*i+1));const asinv=[1];for(let i=1;i<=9;i++)asinv.push(asinv[i-1]*(2*i-1)**2/(2*i*(2*i+1)));
function at(a){if(Math.max(Math.abs(a[0]),Math.abs(a[1]))>.14)throw Error('atan range');return A(M(a,poly(sq(a),atc)),I(-2e-16,2e-16))}
function asi(a){if(Math.max(Math.abs(a[0]),Math.abs(a[1]))>.14)throw Error('asin range');return A(M(a,poly(sq(a),asinv)),I(-2e-16,2e-16))}
function j(v,p=zero,w=zero,pp=zero,pw=zero,ww=zero){return [v,p,w,pp,pw,ww]}
const jadd=(x,y)=>x.map((v,i)=>A(v,y[i])),jneg=x=>x.map(N),jsub=(x,y)=>jadd(x,jneg(y)),jc=(x,z)=>x.map(v=>M(v,z));
function jm(a,b){return [M(a[0],b[0]),A(M(a[1],b[0]),M(a[0],b[1])),A(M(a[2],b[0]),M(a[0],b[2])),
add(M(a[3],b[0]),sca(M(a[1],b[1]),2),M(a[0],b[3])),add(M(a[4],b[0]),M(a[1],b[2]),M(a[2],b[1]),M(a[0],b[4])),
add(M(a[5],b[0]),sca(M(a[2],b[2]),2),M(a[0],b[5]))]}
function jf(x,v,k,kk){return [v,M(x[1],k),M(x[2],k),A(M(x[3],k),M(sq(x[1]),kk)),A(M(x[4],k),M(M(x[1],x[2]),kk)),A(M(x[5],k),M(sq(x[2]),kk))]}
function jin(x){let v=rec(x[0]);return jf(x,v,N(sq(v)),sca(M(v,sq(v)),2))}
function jat(x){let a=rec(A(one,sq(x[0])));return jf(x,at(x[0]),a,sca(M(x[0],sq(a)),-2))}
function jas(x){let a=rec(sqrt(S(one,sq(x[0]))));return jf(x,asi(x[0]),a,M(x[0],M(a,sq(a))))}
const jsin=x=>jf(x,sn(x[0]),cs(x[0]),N(sn(x[0]))),jcos=x=>jf(x,cs(x[0]),N(sn(x[0])),N(cs(x[0])));
const dot=(a,b)=>add(...a.map((v,i)=>M(v,b[i]))),sqsum=a=>add(...a.map(sq));
const cr=(a,b)=>[S(M(a[1],b[2]),M(a[2],b[1])),S(M(a[2],b[0]),M(a[0],b[2])),S(M(a[0],b[1]),M(a[1],b[0]))];
const R=I(11),h=I(.51),ar=M(R,h),L=I(3.16),rr=I(.944),pc=I(.64),dx=I(.74),H=I(4.391,4.394),pi=I(3.141592653589792,3.141592653589794);
function test(p,u,alt){
const P=j(p,one),U=j(u,zero,one),X=jm(P,jcos(U)),Z=jm(P,jsin(U));
const z2=jc(jm(P,P),I(1/484)),den=jadd(j(one),z2),rv=jin(jc(den,R)),cl=jm(jsub(j(one),z2),jin(den)),u1=jm(X,rv),v=jm(Z,rv);
const lt=jas(v),ph=jc(jat(jm(u1,jin(cl))),rec(h)),la=lt[0],cc=sqrt(S(one,sq(M(h,sn(la)))));
const int= S(la,sca(M(sq(h),M(la,sq(la))),1/6));
const ab=Math.max(Math.abs(la[0]),Math.abs(la[1])),err=.01601*ab**5; // (h²/6+h⁴/2)/5<.016
const zz=jf(lt,M(R,A(int,I(-err,err))),M(R,cc),N(V(M(M(R,sq(h)),M(sn(la),cs(la))),cc)));
const xx=jc(jm(jcos(lt),jsin(ph)),ar),yy=jadd(jc(jsub(jm(jcos(lt),jcos(ph)),j(one)),ar),j(alt));
const tt=jc(jsub(P,j(pc)),rec(dx)),t=tt[0],f=S(one,t),w=jf(tt,M(M(f,sq(f)),add(one,sca(t,3),sca(sq(t),6))),sca(M(sq(t),sq(f)),-30),sca(M(M(t,f),S(one,sca(t,2))),-60));
const W=[jadd(X,jm(w,jsub(xx,X))),jadd(j(H),jm(w,yy)),jadd(Z,jm(w,jsub(zz,Z)))];
const col=k=>W.map(y=>y[k]);const g=col(0),a=col(1),b=col(2).map(v=>V(v,p)),wno=cr(b,a);const nrm=sqrt(sqsum(wno)),no=wno.map(v=>V(v,nrm));
if(no[1][0]<=0)return false;
const C=g.map((v,i)=>S(v,M(rr,no[i])));
if(sqsum(g)[1]>=4.7089**2||sqsum(C)[1]>=(4.7089-.944)**2||C[1][0]<=3.160001||S(dot(C,no),M(L,no[1]))[0]<=.001)return false;
const G0=sqsum(a),G1=dot(a,b),G2=sqsum(b),B0=dot(no,col(3)),B1=dot(no,col(4).map((v,i)=>V(S(v,b[i]),p))),B2=dot(no,col(5).map((v,i)=>V(A(v,M(p,a[i])),sq(p))));
for(const s of [-1,1]){const r=sca(rr,s),v=A(G0,M(r,B0)),q=A(G2,M(r,B2));
if(v[0]<=0||q[0]<=0||M(v,q)[0]<=sq(A(G1,M(r,B1)))[1])return false}
return true}
function verifyRange(begin,end){
let passed=0,splits=0,depth=0,bad=[];
function recu(i,nv,j,nu){const p=I(.64+.74*i/2**nv,.64+.74*(i+1)/2**nv),phi=M(pi,I(j/2**(nu+1),(j+1)/2**(nu+1))),alt=I(.08,.09);
let ok=false;try{ok=test(p,phi,alt)}catch(e){if(!String(e).includes('interval'))throw e}
if(ok){passed++;depth=Math.max(depth,nv+nu);return}
if(nv+nu>=26){bad.push([i,nv,j,nu]);return}
splits++;
if(nv<=nu+1){recu(2*i,nv+1,j,nu);if(!bad.length)recu(2*i+1,nv+1,j,nu)}else{recu(i,nv,2*j,nu+1);if(!bad.length)recu(i,nv,2*j+1,nu+1)}
}
for(let i=begin;i<end;i++)for(let j=0;j<8;j++){recu(i,3,j,3);if(bad.length)return {passed,splits,depth,bad}}
return {passed,splits,depth,bad}}

const result=[];
for(let i=0;i<8;i++){
  const cover=verifyRange(i,i+1);
  result.push(cover);
  console.log(JSON.stringify({radial_eighth:i,...cover}));
  if(cover.bad.length)throw Error('unresolved parameter box');
}
console.log(JSON.stringify({radius:.944,diameter_upper:9.4178,total_leaves:result.reduce((a,v)=>a+v.passed,0),unresolved:0}));
