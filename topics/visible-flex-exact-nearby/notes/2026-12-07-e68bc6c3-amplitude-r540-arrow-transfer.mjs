// Directed upward scalar comparison of the two physical R540 arrow energies.
const S=1n<<210n,ceil=(a,b)=>(a+b-1n)/b;
function q(t){let [l,r='']=String(t).split('.');return ceil(BigInt((l||'0')+r)*S,10n**BigInt(r.length))}
const up=(a,b)=>ceil(a*b,S),dn=(a,b)=>a*b/S,di=(a,b)=>ceil(a*S,b),lo=t=>q(t)-1n;
const D=(x,y)=>di(x,lo(y)), M=(x,y)=>up(x,q(y)),sq=(x)=>up(x,x);
const out=x=>x===0n?0:Number((x>>98n)+1n)/2**112*(1+4*Number.EPSILON);
function rt(x){let n=x*S,u=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let v=(u+n/u)>>1n;if(v>=u)return u+1n;u=v}}
function exp(x){let t=S,y=S;for(let i=1n;i<=80n;i++){t=ceil(up(t,x),i);y+=t}return y+2n*t;}
function price(sumBound='.000008215'){
 const sum=q(sumBound),h=S/64n,l=q('.21875'),L=lo('.995'),W=lo('.63'),b=lo('.387');
 const J=dn(L,L),pi=q('3.64'),uu=q('1.011'),Y=q('1.143'),X=q('8.153'),maxb=q('7.54'),wm=q('1.723'),Wm=q('7.01'),F0=q('.000000001885');
 function area(shell){
  const g=shell?up(sum,sq(up(h,l))):0n, g1=shell?up(sum,up(h,l)):0n,g2=shell?sum:0n;
  const K=shell?q('.03'):q('9.543'),E=S+M(g,'2.00001'), dw=up(wm,M(g,'1.00001'));
  const z=q('.000000000003')+M(g,'2.32'),p=q('.000000000021')+di(M(g1,'2.32'),L),a=q('.0000000000025')+di(M(g,'.789'),L);
  const dW=2n*z+up(E,M(p,'3.022')+sq(p)+M(a,'1.024')+sq(a))+M(E-S,'2.547');
  const hs=q('.000000001006'), e11=hs+di(M(g2+M(g1,'1.01'),'2.32'),J),e22=hs+di(M(g,'3.132')+M(g1,'2.3432'),J),e12=hs+di(M(g1+M(g,'1.01'),'.789'),J);
  const dX=up(E,e11+di(up(g1,q('1.511')+p),L))+M(E-S,'9.153');
  const db=up(E,e22+di(up(g1,q('1.511')+p),L))+M(E-S,'8.54');
  const dY=up(E,e12+di(up(g1,q('.512')+a),L))+M(E-S,'1.143');
  const dp=up(wm,p), dKterm=di(up(E,up(g2,Wm+dW)+up(K,dW))+up(E-S,up(K,Wm)),J);
  const df=up(maxb,dX)+up(X,db)+up(dX,db)+2n*up(Y,dY)+sq(dY)+dKterm;
  const dG=di(dp,dn(J,b))+up(pi,di(E-S,dn(J,b))+di(db,dn(J,dn(b,b))));
  const dH=di(up(df+2n*F0,pi),dn(W,b));
  const dh=di(up(g1,X)+up(uu,dX),b)+di(up(up(uu,X),db),dn(b,b));
  const g0=di(pi,dn(J,b));
  const len=shell?q('.018'):q('1.561'),ki=shell?q('.00054'):q('.346'),ks=shell?q('.00324'):q('.662'),inv=shell?q('.395'):q('5.14');
  const diag=up(len,g1+2n*up(g2,g0)+3n*dH+dh)+2n*up(ki,dG);
  // sqrt(k1)-sqrt(k0) is bounded by |d k|/.09 throughout the support.
  const xz=16n*up(ks,dW+db)+(shell?12n*up(len,D(g2,'.09')):0n)+45n*up(inv,F0+df);
  const yz=6n*up(len,dw+dW+dY+db);
  return {g,g1,g2,db,dX,dY,dW,df,nonlog:diag+xz+yz};
 }
 const A=area(false),B=area(true),dv=di(9n*sum,lo('.0021')-sum);
 const south=A.nonlog,north=A.nonlog+B.nonlog+dv;
 if(south>=q('.00002')||north>=q('.045')) throw Error(JSON.stringify([out(south),out(north)]));
 const print=a=>Object.fromEntries(Object.entries(a).map(([k,v])=>[k,out(v)]));
 const sg=exp(ceil(q('8.129')+south,2n)),ng=exp(ceil(q('9.865')+north,2n));
 const northK=up(q('3.661'),rt(di(q('.0021'),lo('.0021')-sum)));
 const d=rt(di(S,dn(lo('.65'),lo('.15579'))))+M(rt(di(up(Wm,rt(Wm)),b)),'.780')+up(up(up(wm,Y),rt(di(rt(Wm),b))),northK);
 if(sg>=q('58.237')||ng>=q('141.472')||d>=q('27.45')||northK>=q('3.67'))throw Error('invalid norm or mass bound');
 return {fractionBits:210,newSouthNorm:out(sg),newNorthNorm:out(ng),northInverseRootIntegral:out(northK),newNorthDisplacement:out(d),outside:print(A),pulse:print(B),logVariationOnPulse:out(dv),
   addedSouthSquaredLog:out(south),addedNorthSquaredLog:out(north)};
}
export {price};
if(process.argv[1]&&import.meta.url===new URL('file:'+process.argv[1]).href) console.log(JSON.stringify(price(),null,2));
