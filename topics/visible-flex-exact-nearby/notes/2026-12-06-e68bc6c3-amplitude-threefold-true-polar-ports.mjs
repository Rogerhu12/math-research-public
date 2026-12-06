/* Integer enclosures for the selected threefold polar data.  No packages. */
const bits=190n,unit=1n<<bits;
function lo(a,b){let x=a/b,r=a%b;return r&&((a<0n)!==(b<0n))?x-1n:x;}
function hi(a,b){return -lo(-a,b);}
function min(a){return a.reduce((x,y)=>x<y?x:y);}
function max(a){return a.reduce((x,y)=>x>y?x:y);}
function rr(a,b=1n){a=BigInt(a);b=BigInt(b);return [lo(a*unit,b),hi(a*unit,b)];}
function dec(s){s=String(s);if(!s.includes('.'))return rr(s);let neg=s.startsWith('-');if(neg)s=s.slice(1);let [a,b]=s.split('.');return rr((neg?-1n:1n)*BigInt((a||'0')+b),10n**BigInt(b.length));}
const zero=rr(0),one=rr(1),two=rr(2);
function add(a,b){return [a[0]+b[0],a[1]+b[1]];}
function neg(a){return [-a[1],-a[0]];}
function sub(a,b){return add(a,neg(b));}
function mul(a,b){let p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [lo(min(p),unit),hi(max(p),unit)];}
function inv(a){if(a[0]*a[1]<=0n)throw Error('zero division');return [lo(unit*unit,a[1]),hi(unit*unit,a[0])];}
function div(a,b){return mul(a,inv(b));}
function iroot(x){let a=1n<<BigInt(Math.ceil(x.toString(2).length/2));for(;;){let b=(a+x/a)>>1n;if(b>=a)return a;a=b;}}
function sqrt(a){if(a[0]<0n)throw Error('negative sqrt');return [iroot(a[0]*unit),iroot(a[1]*unit)+1n];}
function exp(a){/* scale down by 32; |x|<1, first 59 terms and uniform tail */let x=div(a,rr(32)),s=one,v=one;if(max([x[1],-x[0]])>=unit)throw Error('exp argument');for(let i=1;i<=58;i++){v=div(mul(x,v),rr(i));s=add(s,v);}s=[s[0]-1n,s[1]+1n];for(let i=0;i<5;i++)s=mul(s,s);return s;}
function atanInverse(n){const x=rr(1,n),x2=mul(x,x);let v=x,z=zero;for(let j=0;j<150;j++){const t=div(v,rr(2*j+1));z=add(z,j%2?neg(t):t);v=mul(v,x2);}return [z[0]-2n,z[1]+2n];}
const pi=sub(mul(rr(16),atanInverse(5)),mul(rr(4),atanInverse(239)));
function trigSmall(x){/* |x| <= pi. Tail after degree 95 <2^-190. */if(max([x[1],-x[0]])>4n*unit)throw Error('trig argument');let c=one,s=x,tc=one,ts=x,y=neg(mul(x,x));for(let i=1;i<=48;i++){tc=div(mul(tc,y),rr((2*i)*(2*i-1)));ts=div(mul(ts,y),rr((2*i)*(2*i+1)));c=add(c,tc);s=add(s,ts);}return [[c[0]-1n,c[1]+1n],[s[0]-1n,s[1]+1n]];}
function D(v,p=zero){return [v,p];}
const da=(a,b)=>D(add(a[0],b[0]),add(a[1],b[1])),dn=a=>D(neg(a[0]),neg(a[1])),dm=(a,b)=>D(mul(a[0],b[0]),add(mul(a[0],b[1]),mul(a[1],b[0])));
function certPeriod(u,A,B,h){
 const rho=sqrt(sub(one,mul(u,u))),ds=div(pi,rr(222)),d2=mul(ds,ds);let X=D(zero),Y=D(one),Z=D(zero);
 for(let j=0;j<74;j++){const x=div(mul(rr(2*j+1),pi),rr(148)),[co,si]=trigSmall(x),co2=sub(mul(co,co),mul(si,si)),si2=mul(two,mul(si,co)),ac=add(mul(A,co),mul(B,co2)),bs=add(mul(A,si),mul(B,si2));
  const l=D(neg(mul(rho,add(one,add(ac,h)))),neg(rho)),v=D(mul(rho,bs)),w=D(neg(u));
  const t2=da(dm(l,l),da(dm(v,v),dm(w,w))),y=dn(dm(D(d2),t2));
  let cos=D(one),sinc=D(one),tc=D(one),ts=D(one);
  for(let k=1;k<=12;k++){tc=dm(dm(tc,y),D(rr(1,2*k*(2*k-1))));ts=dm(dm(ts,y),D(rr(1,2*k*(2*k+1))));cos=da(cos,tc);sinc=da(sinc,ts);}
  for(let p=0;p<2;p++){cos[p]=[cos[p][0]-1n,cos[p][1]+1n];sinc[p]=[sinc[p][0]-1n,sinc[p][1]+1n];}
  const S=dm(D(ds),sinc),cl=dm(D(d2),da(D(rr(1,2)),da(dm(y,D(rr(1,24))),dm(dm(y,y),D(rr(1,720))))));
  const d=dm(cl,da(dm(l,X),da(dm(v,Y),dm(w,Z))));
  const mult=(z,a,b,c,e,m)=>da(dm(cos,z),da(dm(S,da(dm(a,b),dn(dm(c,e)))),dm(m,d)));
  const nx=mult(X,v,Z,w,Y,l),ny=mult(Y,w,X,l,Z,v);Z=mult(Z,l,Y,v,X,w);X=nx;Y=ny;
 }return D(sub(Y[0],rr(1,2)),Y[1]);
}
function simple(a){return a.map(x=>Number(x)/Number(unit));}
function assert(a,x){if(!a)throw Error(x);}
function capRun(A,B,u,e,tag,bracket,uFake=u){
 const R=add(A,[max([B[1],-B[0]]),max([B[1],-B[0]])]);
 const a0lin=div(mul(A,A),dec('3.9994')),nmax=add(R,a0lin),tail=max([B[1],-B[0]]),absB=[tail,tail];
 const dilute=add(mul(two,mul(A,absB)),mul(absB,absB));
 const nonideal=add(dilute,add(mul(two,mul(R,a0lin)),mul(a0lin,a0lin)));
 const rem=add(div(add(nonideal,add(mul(mul(A,A),nmax),mul(e,mul(nmax,nmax)))),sub(one,nmax)),mul(e,nmax));
 const gain=dec('1.11'),mix=mul(rem,gain),width=mul(dec('.401'),mix),a0=[sub(div(mul(dec('.9997'),mul(A,A)),dec('4.0012')),width)[0],add(a0lin,width)[1]];
 const p0=certPeriod(uFake,A,B,dec(bracket[0])),p1=certPeriod(uFake,A,B,dec(bracket[1])),whole=certPeriod(uFake,A,B,[dec(bracket[0])[0],dec(bracket[1])[1]]);
 assert(p0[0][0]>0n&&p1[0][1]<0n&&whole[1][1]<0n,'root bracket '+tag+JSON.stringify([simple(p0[0]),simple(p1[0])]));
 const rootDiff=max([a0[1]-dec(bracket[0])[0],dec(bracket[1])[1]-a0[0]]);
 assert(mix[1]<dec(tag==='south'?'.000000002843':'.000000003410')[0],tag+' impedance');
 assert(rootDiff<dec(tag==='south'?'.000000001632':'.000000001447')[0],tag+' mean');
 return {tag,exactDimensionlessPhysicalA1:simple(A),u:simple(u),cMinus1Abs:simple(e),fullRelativeAngularP_RobinDifference:simple(mix),trueMean:simple(a0),oldMeanBracket:bracket,derivative:simple(whole[1]),oldMeanDifference:Math.max(Number(a0[1]-dec(bracket[0])[0]),Number(dec(bracket[1])[1]-a0[0]))/Number(unit)};
}
function polarData(){
 const oldE=exp(rr(-8)),r2=mul(mul(dec('.998'),dec('.998')),oldE),us=sqrt(sub(one,r2)),U=dec('.75'),a=dec('.835'),b=dec('-.3975'),ex=exp(dec('10.4')),cin=div(add(ex,inv(ex)),two),sin=div(sub(ex,inv(ex)),two),y=add(div(a,two),add(mul(sub(one,div(a,two)),cin),mul(U,sin))),x2=inv(y),un=sqrt(sub(one,mul(x2,add(a,mul(b,x2))))),en=neg(div(mul(b,x2),add(a,mul(b,x2))));
 const qfun=x=>neg(mul(x,sqrt(sub(one,mul(mul(x,x),add(a,mul(b,mul(x,x)))))))),dt=rr(1,15);let xn=one;
 for(let i=0;i<78;i++){let A=qfun(xn),B=qfun(add(xn,div(mul(dt,A),two))),C=qfun(add(xn,div(mul(dt,B),two))),D=qfun(add(xn,mul(dt,C)));xn=add(xn,div(mul(dt,add(add(A,D),mul(two,add(B,C)))),rr(6)));}
 const unen=sqrt(sub(one,mul(mul(xn,xn),add(a,mul(b,mul(xn,xn))))));
 let s=capRun(dec('.001194384448192'),dec('.000000000598'),us,zero,'south',['.0000003562','.0000003569']);
 let n=capRun(dec('.000141047518768'),dec('-.000000000000208'),un,en,'north',['.00000000490','.00000000505'],unen);

 const rhoe=sqrt(sub(one,mul(un,un))),rhon=sqrt(sub(one,mul(unen,unen))),dr=sub(rhon,rhoe),dx=sub(xn,sqrt(x2));
 assert(dx[1]<dec('.000000004791')[0]&&dr[1]<dec('.000000004378')[0],'cap clock');
 return {south:s,north:n,ratioRadiusTruncation:simple(dx),rhoTruncation:simple(dr)};
}

console.log(JSON.stringify(polarData()));
